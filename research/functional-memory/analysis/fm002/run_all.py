#!/usr/bin/env python3
"""Reproduce FM-002 calculations offline with the Python standard library.

Run from the repository root:
  python research/functional-memory/analysis/fm002/run_all.py

Captured results are checked, not overwritten. Source workbooks are read-only.
The optional Liu upstream static audit is not repeated without its source ZIP;
the complete captured static audit remains in liu_results.json.
"""
import importlib.util
import json
import math
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parent

def module(name, path):
    spec=importlib.util.spec_from_file_location(name,path)
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj

def same(actual, expected, path='root'):
    if isinstance(expected,dict):
        assert set(actual)==set(expected), (path,'keys')
        for k in expected:same(actual[k],expected[k],path+'.'+k)
    elif isinstance(expected,list):
        assert len(actual)==len(expected),(path,'length')
        for i,(a,e) in enumerate(zip(actual,expected)):same(a,e,path+f'[{i}]')
    elif isinstance(expected,(int,float)) and not isinstance(expected,bool):
        assert math.isclose(actual,expected,rel_tol=1e-10,abs_tol=1e-12),(path,actual,expected)
    else:
        assert actual==expected,(path,actual,expected)

def main():
    read=module('sdas_extract',ROOT/'sdas/fetch_and_inspect.py')
    manifest=json.loads((ROOT/'sdas/manifest.json').read_text())
    for row in manifest:
        if not row['path'].endswith('.xlsx'):continue
        source=ROOT/'sdas'/row['path']
        assert hashlib.sha256(source.read_bytes()).hexdigest()==row['sha256'],source
        name=source.stem.split('.')[-1]
        same(read.read_sheet(source),json.loads((ROOT/'sdas'/f'{name}.json').read_text()),name)
    print('PASS: five original PLOS workbooks match recorded hashes and extracted cell tables.')
    sdas=module('sdas_analysis',ROOT/'sdas/audit_sdas.py')
    same(sdas.audit(),json.loads((ROOT/'sdas/results.json').read_text()),'SDAS')
    print('PASS: SDAS closures, forty flux witnesses, sensitivity checks and dilute-growth certificates.')
    liu=module('liu_analysis',ROOT/'liu_reanalysis.py')
    computed=liu.run(None)
    saved=json.loads((ROOT/'liu_results.json').read_text())
    for obj in [computed,saved]:obj.pop('source_audit')
    # JSON stringifies integer molecule labels; normalize both representations.
    same(json.loads(json.dumps(computed)),saved,'Liu numerical analysis')
    print('PASS: 32 SSA trajectories, 90,000 branching trials, thresholds, first-arrival and composition calculations.')
    print('NOTE: Liu static-source audit is preserved from the original run; upstream MATLAB was never executed.')
    empirical=module('empirical_analysis',ROOT/'empirical_reanalysis.py')
    base=ROOT/'empirical_sources'
    computed={'date':'2026-11-30','selection_data':empirical.data_results(base),'model_boundary':empirical.model_boundary(base)}
    same(computed,json.loads((ROOT/'empirical_results.json').read_text()),'Empirical source tables')
    print('PASS: final figure peak-area ratios and conditional permutation references; normalized-model boundary.')
    micro=module('micro_audit',ROOT/'microkinetics/audit.py')
    same(micro.run(),json.loads((ROOT/'microkinetics/results.json').read_text()),'Microkinetic input')
    print('PASS: 28-reaction carbon balance, pinned input and conditional first-C2-passage reduction.')
    print('All four analysis modules reproduced. No laboratory data were generated and no natural origination rate was estimated.')

if __name__=='__main__':
    main()
