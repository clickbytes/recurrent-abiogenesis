from pathlib import Path
import requests, gzip,collections,hashlib,threading,concurrent.futures
d=Path(__file__).parent
def quant(c,q):
 n=sum(c.values());j=(n-1)*q;i=int(j)
 def at(k):
  tot=0
  for x in sorted(c):
   tot+=c[x]
   if tot>k:return x
 return at(i)+(j-i)*(at(min(i+1,n-1))-at(i))
def handle(v):
 url='https://steineggerlab.s3.amazonaws.com/afdb-cluster/'+v+'/2-repId_isDark_nMem_repLen_avgLen_repPlddt_avgPlddt_LCAtaxId.tsv.gz'
 p=d/(v+'.gz')
 if not p.exists():
  r=requests.get(url,timeout=120);r.raise_for_status();p.write_bytes(r.content)
 cs=collections.defaultdict(lambda:[collections.Counter(),collections.Counter()]); n=collections.Counter()
 with gzip.open(p,'rt') as f:
  for i,row in enumerate(f):
   a=row.split()
   if i<2:print(v,a,flush=True)
   if not a[2].isdigit():continue
   nm=int(a[2]); rc=int(a[3]); dark=a[1]
   cs[dark][0][nm]+=1;cs[dark][1][rc]+=1;n[dark]+=nm
 for dark,(counts,lens) in cs.items():
  print(v,dark,'cl',sum(counts.values()),'members',n[dark],'quart sizes',[quant(counts,x) for x in [.25,.5,.75]],'quart lengths',[quant(lens,x) for x in [.25,.5,.75]],'single',counts[1],flush=True)
 print(v,'SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
with concurrent.futures.ThreadPoolExecutor(2) as ex:list(ex.map(handle,['v3','v6']))

