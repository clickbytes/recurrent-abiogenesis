"""Provenance and OOXML inspection of Peng et al. 2022 supplements.

Default CLI: verify the five bundled workbooks and their extracted tables offline.
--extract: regenerate the five JSON cell tables from bundled workbooks offline.
--download: explicitly retrieve the original seven supplements, including the
two third-party code archives that are not bundled with this repository.
Source workbooks are never modified.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib
import json
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parent
FILES = {'s006':'xlsx','s008':'xlsx','s010':'xlsx','s013':'xlsx','s014':'xlsx','s027':'zip','s028':'zip'}
N = {'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

def read_sheet(path):
    with zipfile.ZipFile(path) as z:
        strings = []
        if 'xl/sharedStrings.xml' in z.namelist():
            strings = [''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si', N)]
        wb = ET.fromstring(z.read('xl/workbook.xml'))
        names = [x.attrib['name'] for x in wb.findall('m:sheets/m:sheet', N)]
        sheets = {}
        for i, name in enumerate(names, 1):
            rows = []
            for r in ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')).findall('m:sheetData/m:row', N):
                row = {}
                for c in r.findall('m:c', N):
                    v = c.find('m:v', N)
                    value = v.text if v is not None else ''
                    if c.attrib.get('t') == 's' and value:
                        value = strings[int(value)]
                    elif c.attrib.get('t') == 'inlineStr':
                        value = ''.join(c.find('m:is', N).itertext())
                    row[c.attrib['r']] = value
                rows.append(row)
            sheets[name] = rows
    return sheets

def fetch(item):
    suffix, ext = item
    url = f'https://journals.plos.org/ploscompbiol/article/file?type=supplementary&id=10.1371/journal.pcbi.1010498.{suffix}'
    path = ROOT/'raw'/f'pcbi.1010498.{suffix}.{ext}'
    if not path.exists():
        with urllib.request.urlopen(url, timeout=45) as r:
            data = r.read()
        assert data[:2] == b'PK', (suffix, data[:100])
        path.write_bytes(data)
    data = path.read_bytes()
    result = {'url':url,'path':str(path.relative_to(ROOT)), 'bytes':len(data), 'sha256':hashlib.sha256(data).hexdigest()}
    if ext == 'xlsx':
        sheets = read_sheet(path)
        (ROOT/f'{suffix}.json').write_text(json.dumps(sheets, indent=2))
        result['sheets'] = {k:{'rows':len(v),'preview':v[:5]} for k,v in sheets.items()}
    else:
        with zipfile.ZipFile(path) as z:
            result['members'] = z.namelist()
            for n in z.namelist():
                if n.endswith('.py'):
                    target = ROOT/'code'/suffix/Path(n).name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(z.read(n))
    return result

def offline_extract(write=False):
    manifest = json.loads((ROOT/'manifest.json').read_text())
    checked = []
    for record in manifest:
        if not record['path'].endswith('.xlsx'):
            continue
        path = ROOT/record['path']
        data = path.read_bytes()
        assert hashlib.sha256(data).hexdigest() == record['sha256'], path
        assert len(data) == record['bytes'], path
        suffix = path.stem.split('.')[-1]
        extracted = read_sheet(path)
        target = ROOT/f'{suffix}.json'
        if write:
            target.write_text(json.dumps(extracted, indent=2))
        else:
            assert extracted == json.loads(target.read_text()), target
        checked.append(suffix)
    assert set(checked) == {s for s, ext in FILES.items() if ext == 'xlsx'}
    return {'offline':True, 'workbooks':checked,
            'action':'extracted' if write else 'verified',
            'source_workbooks_unchanged':True}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--extract', action='store_true', help='Regenerate JSON tables from bundled workbooks offline.')
    mode.add_argument('--download', action='store_true', help='Retrieve and inspect all seven original supplements; requires network.')
    args = parser.parse_args()
    if args.download:
        (ROOT/'raw').mkdir(parents=True, exist_ok=True)
        manifest = list(ThreadPoolExecutor(max_workers=4).map(fetch, FILES.items()))
        (ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2))
        print(json.dumps(manifest,indent=2))
    else:
        print(json.dumps(offline_extract(write=args.extract),indent=2))
