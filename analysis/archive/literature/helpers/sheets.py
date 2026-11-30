from zipfile import ZipFile
from pathlib import Path
from lxml import etree as E
import re,sys
ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def sheet(name,idx):
 with ZipFile(Path(__file__).parent/name) as z:
  ss=[''.join(t.itertext()) for t in E.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
  doc=E.fromstring(z.read('xl/worksheets/sheet'+str(idx)+'.xml'))
  for row in doc.xpath('//s:sheetData/s:row',namespaces=ns):
   vals={}
   for cell in row.findall('s:c',ns):
    k=re.sub('[0-9]','',cell.get('r'));v=cell.findtext('s:v',default='',namespaces=ns)
    if cell.get('t')=='s' and v:v=ss[int(v)]
    if v:vals[k]=v
   if vals:yield vals
if __name__=='__main__':
 for fn,sh in [('borg24_4.xlsx',3),('borg24_4.xlsx',2),('borg25.xlsx',1),('borg25.xlsx',2),('borg25.xlsx',7)]:
  print(fn,sh)
  for i,r in enumerate(sheet(fn,sh)):
   print(str(r)[:1500])
   if i==2:break

