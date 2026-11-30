from pathlib import Path
import re,sys
for i in range(1,len(sys.argv),2):
 p=Path(__file__).parent/(sys.argv[i]+'.txt');print('\n',p.name)
 if not p.exists():continue
 for j,line in enumerate(p.read_text(encoding='utf8').splitlines()):
  if j<=3:print(line[:160]);continue
  expr=sys.argv[i+1]
  for m in list(re.finditer(expr,line,re.I))[:3]:
   print(str(j)+' '+line[max(0,m.start()-145):m.end()+180]); 

