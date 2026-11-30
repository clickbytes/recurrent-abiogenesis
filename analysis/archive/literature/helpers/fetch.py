from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import requests, sys, re, time, json
from lxml import etree as E
from html import unescape
base=Path(__file__).parent
def get(url,params=None):
 for i in range(2):
  try:
   r=requests.get(url,params=params,timeout=22);r.raise_for_status();return r
  except Exception:
   if i:raise
def xml(n):
 p=base/(n+'.txt')
 if p.exists(): return
 for url in ['https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id='+n.replace('PMC',''),'https://www.ebi.ac.uk/europepmc/webservices/rest/'+n+'/fullTextXML']:
  try:
   doc=E.fromstring(get(url).content)
   out=[]
   for el in doc.xpath('(//article)[1]//article-id|(//article)[1]//article-title|(//article)[1]//p[not(ancestor::p)]|(//article)[1]//sec/title|(//article)[1]//tr|(//article)[1]//ref'):
    if el.tag=='article-title' and el.xpath('ancestor::ref'):continue
    s=' '.join(''.join(el.itertext()).split())
    if s:out.append(s)
   if len(out)<10:raise ValueError('too short')
   p.write_text('\n'.join(out),encoding='utf8');print(n,len(out),flush=True);return
  except Exception as e:err=e
 print(n,str(err)[:160],flush=True)
def pm(q):
 r=get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',{'query':q,'resultType':'core','format':'json','pageSize':3}).json()
 return [(x.get('title',''),x.get('doi',''),x.get('pmcid',''),x.get('id'),unescape(re.sub('<[^>]*>','',x.get('abstractText','')))) for x in r['resultList']['result']]
if __name__=='__main__':
 if sys.argv[1]=='xml':
  with ThreadPoolExecutor(4) as pool:list(pool.map(xml,sys.argv[2:]))
 if sys.argv[1]=='pm':
  def run(q):
   try:
    res=pm(q);(base/('q'+re.sub('[^a-zA-Z0-9]','_',q)[:130]+'.json')).write_text(json.dumps(res,ensure_ascii=False),encoding='utf-8');print(q,str([x[:4] for x in res])[:900],flush=True)
   except Exception as e:print(str(e))
  with ThreadPoolExecutor(6) as ex:list(ex.map(run,sys.argv[2:]))

