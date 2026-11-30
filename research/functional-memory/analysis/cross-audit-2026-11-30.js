// Cross-audit numerical checks; no external dependencies. Inputs transcribed from pinned repository reports; no independent raw-data acquisition.
function crossAudit(){
  const F=x=>-(250/63)*(x-.1)*(x-.3)*(x-.6),m=x=>(x+.02)/2;
  let lo=.580000000000001,hi=.599999999999999;
  for(let i=0;i<60;i++){let x=(lo+hi)/2;if(2*F(m(x))-F(x)<0)lo=x;else hi=x;}
  const y=(lo+hi)/2,roots=[.1,.3,.6];
  const G=x=>roots.reduce((s,z)=>s+Math.log(Math.abs(x-z))/(-(250/63)*roots.filter(r=>r!==z).reduce((a,r)=>a*(z-r),1)),0);
  const T=G(y)-G(m(y));
  const bin=(n,k)=>{if(k<0||k>n)return 0;let a=1;for(let i=1;i<=Math.min(k,n-k);i++)a=a*(n-i+1)/i;return a;};
  let v=Array(97).fill(0);v[96]=1;const norms=[];
  for(let i=0;i<10;i++){
    let w=Array(97).fill(0);
    for(let k=1;k<=96;k++)if(v[k])for(let j=Math.ceil(k/2);j<=Math.min(k,48);j++)w[j]+=v[k]*bin(48,j)*bin(j,k-j)*2**(2*j-k)/bin(96,k);
    norms.push(w.reduce((a,b)=>a+b,0));v=w;
  }
  const quantile=p=>{let s=0;for(let i=0;i<v.length;i++){s+=v[i];if(s>=p)return i;}};
  let forward=Array(97).fill(0);forward[1]=1;
  for(let g=0;g<10;g++){let w=Array(97).fill(0);for(let n=0;n<=96;n++)if(forward[n])for(let k=Math.max(0,48-(96-n));k<=Math.min(n,48);k++)w[2*k]+=forward[n]*bin(n,k)*bin(96-n,48-k)/bin(96,48);forward=w;}
  const mean=v.reduce((s,p,i)=>s+p*i,0),forwardMean=96*(1-forward[0]);
  const field=[{site:"LC4",sal:[321.54,163.23],p:[21.11,5.11],cl:[879.69,249.06]},{site:"LC2",sal:[458.88,97.87],p:[20.16,3.16],cl:[1747.14,134.95]}].map(x=>({...x,ratio:(x.p[1]/x.cl[1])/(x.p[0]/x.cl[0]),salinityFactor:x.sal[1]/x.sal[0],phosphateFactor:x.p[1]/x.p[0],chlorideFactor:x.cl[1]/x.cl[0]}));
  const bounds=[1,10,30,58,59,60].map(n=>({n,upper:Math.min(1,-Math.expm1(Math.log(.05)/n)/.5),pzeroAt10Pct:Math.pow(.95,n)}));
  const min=Math.ceil(Math.log(.05)/Math.log(.95)),norm=Math.max(...norms.map(x=>Math.abs(x-1)));
  if(Math.abs(2*F(m(y))-F(y))>1e-12||Math.abs(T-20.03838727)>1e-7||norm>1e-12||Math.abs(mean-forwardMean)>1e-10||quantile(.025)!==10||quantile(.975)!==17||min!==59||bounds[3].upper<=.1||bounds[4].upper>=.1)throw Error("Cross-check failed");
  return {scope:"Recalculations from pinned master report and model assumptions, not source XLSX or lab data.",threshold:{y,m:m(y),T,condition:2*F(m(y))-F(y)},neutral:{mean,forwardMean,quantiles:[quantile(.025),quantile(.975)],maxNormalizationError:norm},field,bounds,minimumEpisodes:min,checks:"Stationary condition, numerical threshold, probability mass, backward/forward mean, quantiles and exposure boundary verified."};
}
console.log(JSON.stringify(crossAudit(),null,2));
