from pathlib import Path
import gzip,collections,requests,hashlib
p=Path(__file__).parent
dark=set();other=set()
with gzip.open(p/'v6.gz','rb') as f:
 for line in f:
  rep,flag,*_=line.split()
  (dark if flag==b'1' else other).add(rep)
url='https://steineggerlab.s3.amazonaws.com/afdb-cluster/v6/5-allmembers-repId-entryId-cluFlag-taxId.tsv.gz'
r=requests.get(url,stream=True,timeout=(15,90));r.raise_for_status()
print('len',r.headers.get('Content-Length'),r.headers.get('ETag'),flush=True)
c=collections.Counter()
with gzip.GzipFile(fileobj=r.raw) as f:
 for row in f:
  rep,_,fl,*_=row.split()
  c[('dark' if rep in dark else 'annot' if rep in other else 'outside',fl)]+=1
print(c,sum(c.values()),flush=True)
