// FM-005, illustrative finite-state maintenance/branching model + exact motif arithmetic. Node.js, no dependencies.
function fm005(){
 const N=24,m=4,d=.1,aOn=.6,ton=2,pSplit=.5,n0=12;
 const assert=(x,s)=>{if(!x)throw Error(s)}, sum=x=>x.reduce((a,b)=>a+b,0), mean=x=>sum(x.map((p,i)=>p*i)), tail=(x,m)=>sum(x.slice(m)), basis=(i,N)=>Array.from({length:N+1},(_,j)=>+(i===j));
 function binom(n,p){let v=[1];for(let i=0;i<n;i++){let w=Array(i+2).fill(0);for(let j=0;j<v.length;j++){w[j]+=v[j]*(1-p);w[j+1]+=v[j]*p;}v=w;}return v;}
 // Uniformization of the finite birth/death chain; a seed-free pool cannot activate.
 // killBelow: probability mass entering n<m is removed (continuous-functional survival).
 function prop(v,a,d,T,N,killBelow=0){
  let b=Array.from({length:N+1},(_,n)=>a*n*(1-n/N)), l=Array.from({length:N+1},(_,n)=>d*n);
  let u=Math.max(...b.map((x,i)=>x+l[i]));
  if(u===0||T===0)return v.slice();
  let steps=Math.ceil(u*T/12), mu=u*T/steps;
  function step(x){let out=Array(N+1).fill(0);for(let n=killBelow;n<=N;n++){
   out[n]+=x[n]*(1-(b[n]+l[n])/u);
   if(n<N)out[n+1]+=x[n]*b[n]/u;
   if(n>killBelow)out[n-1]+=x[n]*l[n]/u;
  }return out;}
  let w=v.slice();for(let j=0;j<steps;j++){
   let x=w.slice(),po=Math.exp(-mu),y=x.map(z=>z*po),mass=po;
   for(let k=1;k<200;k++){x=step(x);po*=mu/k;mass+=po;for(let i=0;i<=N;i++)y[i]+=po*x[i];if(k>mu&&po<1e-16)break;}
   assert(Math.abs(1-mass)<1e-13,"Poisson tail");w=y;
  }return w;
 }
 function state(a,t,d,N,n,m){let v=prop(basis(n,N),a,d,t,N);let old=n*Math.exp(-d*t),f=tail(v,m);return {a,t,d,N,n,meanActive:mean(v),anyActive:tail(v,1),functionalAtEnd:f,functionalThroughout:sum(prop(basis(n,N),a,d,t,N,m)),meanOld:old,probFunctionalAndNoOldLower:Math.max(0,f-old),oldFractionOfExpectedActive:mean(v)>0?old/mean(v):null};}
 function cycleMatrix(N,m,aOff,tOff,aOn,tOn,d,pSplit){
  const B=Array.from({length:N+1},(_,n)=>binom(n,.5));
  return Array.from({length:N-m+1},(_,i)=>{
   const w=prop(prop(basis(i+m,N),aOff,d,tOff,N),aOn,d,tOn,N);
   let row=Array(N-m+1).fill(0);
   for(let n=m;n<=N;n++){
    row[n-m]+=w[n]*(1-pSplit);
    for(let k=m;k<=n;k++)row[k-m]+=w[n]*pSplit*2*B[n][k];
   }return row;
  });
 }
 // Collatz-Wielandt bounds with a positive right vector (up to floating point error).
 function perron(M){
  let x=Array(M.length).fill(1),lo=0,hi=0;
  for(let k=0;k<2000;k++){
   let y=M.map(row=>sum(row.map((v,j)=>v*x[j])));
   const ratios=y.map((v,j)=>v/x[j]);lo=Math.min(...ratios);hi=Math.max(...ratios);
   if(hi-lo<1e-10*Math.max(1,hi))return {rho:(lo+hi)/2,lower:lo,upper:hi,iterations:k+1};
   let s=Math.max(...y); if(s===0)return {rho:0,lower:0,upper:0,iterations:k+1};x=y.map(v=>v/s);
  }throw Error("Perron not converged");
 }
 const wait=[10,30,100,200].map(t=>[0,.05,.1,.2,.3].map(a=>state(a,t,d,N,n0,m)));
 const core=state(.3,100,d,N,n0,m),passive=state(0,100,d,N,n0,m);
 // Match passive survival endpoint, not all other properties.
 let lo=0,hi=d;
 for(let k=0;k<70;k++){let mid=(lo+hi)/2;let f=tail(binom(n0,Math.exp(-mid*100)),m);if(f>core.functionalAtEnd)lo=mid;else hi=mid;}
 const matched=state(0,100,(lo+hi)/2,N,n0,m);
 const cycles=[];
 for(const aOff of [.05,.1,.2,.3])for(const tOff of [10,30,100,200]){
  const M=cycleMatrix(N,m,aOff,tOff,aOn,ton,d,pSplit);
  const x=perron(M);
  const end=prop(prop(basis(n0,N),aOff,d,tOff,N),aOn,d,ton,N);
  const probBoth= sum(end.map((v,n)=>v*pSplit*sum(binom(n,.5).slice(m,n-m+1))));
  cycles.push({aOff,tOff,...x,expectedViableDescendantsInitial12:sum(M[n0-m]),probBothViableDaughtersFirstCycle:probBoth});
 }
 const sensitivity=[];
 for(const N2 of [8,12,24,48])for(const m2 of [2,4,6].filter(x=>x<=N2/2)){
  let M=cycleMatrix(N2,m2,.3,100,aOn,ton,d,pSplit);
  sensitivity.push({N:N2,m:m2,...perron(M)});
 }
 const pSweep=[0,.05,.1,.25,.5,1].map(p=>({pSplit:p,...perron(cycleMatrix(N,m,.3,100,aOn,ton,d,p))}));
 const pShort=1-Math.pow(1-pSplit,1/10), shorter=perron(cycleMatrix(N,m,.3,10,aOn,.2,d,pShort)), longer=perron(cycleMatrix(N,m,.3,100,aOn,2,d,pSplit));
 const near=(a,b,tol=1e-9)=>Math.abs(a-b)<tol*Math.max(1,Math.abs(a),Math.abs(b));
 assert(near(sum(prop(basis(n0,N),.3,d,100,N)),1),"conservation");
 assert(prop(basis(0,N),.3,d,100,N)[0]>1-1e-10,"zero absorbing");
 const exact=binom(n0,Math.exp(-d*30));const pv=prop(basis(n0,N),0,d,30,N);assert(exact.every((p,i)=>near(p,pv[i])),"passive exact binomial");
 const v=prop(basis(n0,N),.3,d,30,N),v2=prop(prop(basis(n0,N),.3,d,13,N),.3,d,17,N);assert(v.every((p,i)=>near(p,v2[i])),"semigroup");
 assert(core.functionalThroughout<=core.functionalAtEnd+1e-10,"path bound");
 assert(near(matched.functionalAtEnd,core.functionalAtEnd),"matched passive");
 assert(cycles.every(z=>z.rho<=1+pSplit+1e-9),"offspring max");
 assert(pSweep[0].rho<1,"no split no net increase");
 assert(sensitivity.every(z=>z.upper-z.lower<1e-8),"Perron bounds");
 // Independent exact stochastic trajectories for core, with original molecules tracked as a subset.
 let rng=20261130>>>0;function rand(){rng=(Math.imul(rng,1664525)+1013904223)>>>0;return(rng+.5)/4294967296;}
 let reps=10000,fun=0,through=0,noOldFun=0,oldTotal=0,activeTotal=0;
 for(let i=0;i<reps;i++){let n=n0,old=n0,t=0,ok=true;while(t<100&&n>0){let B=.3*n*(1-n/N),D=d*n;t+=-Math.log(rand())/(B+D);if(t>100)break;if(rand()*(B+D)<B)n++;else{if(rand()*n<old)old--;n--;}if(n<m)ok=false;}fun+=+(n>=m);through+=+ok;noOldFun+=+(n>=m&&old===0);oldTotal+=old;activeTotal+=n;}
 const se=Math.sqrt(core.functionalAtEnd*(1-core.functionalAtEnd)/reps);
 assert(Math.abs(fun/reps-core.functionalAtEnd)<5*se+1/reps,"MC endpoint");
 assert(Math.abs(through/reps-core.functionalThroughout)<5*Math.sqrt(core.functionalThroughout*(1-core.functionalThroughout)/reps)+1/reps,"MC continuous");
 return {parameters:{N,m,d,aOn,ton,pSplit,n0},core,passive,matched,wait,cycles,sensitivity,pSweep,frequencyComparison:{shortCycleP:pShort,shortRho:shorter.rho,tenCycleGrowth:shorter.rho**10,longRho:longer.rho},monteCarlo:{reps,seed:20261130,functional:fun/reps,throughout:through/reps,functionalNoOld:noOldFun/reps,meanOld:oldTotal/reps,meanActive:activeTotal/reps},checks:"11 analytic and stochastic consistency checks passed; uniformization Poisson tail checked per chunk; Perron interval recorded"};
}
function motif(p){
 let states=new Map([["0,0,0",1]]);
 for(let i=0;i<30;i++){
  const next=new Map();
  for(const [key,w] of states){const [run,end,long]=key.split(",").map(Number);
   for(const a of [0,1]){const r=a?run+1:0;const e=(end||([6,7,28,29].includes(i)&&r>=7))?1:0;const l=(long||r>=20)?1:0;const k=[r,e,l].join(",");next.set(k,(next.get(k)||0)+w*(a?p:1-p));}
  }states=next;
 }
 let end=0,long=0,union=0,both=0,total=0;
 for(const [key,w] of states){const [,e,l]=key.split(",").map(Number);total+=w;if(e)end+=w;if(l)long+=w;if(e||l)union+=w;if(e&&l)both+=w;}
 const endFormula=1-(1-p**7*(2-p))**2,longFormula=p**20*(1+10*(1-p));
 if(Math.abs(total-1)>1e-12||Math.abs(end-endFormula)>1e-12||Math.abs(long-longFormula)>1e-12||Math.abs(union-end-long+both)>1e-12)throw Error("DP check");
 return {p,end,long,both,union};
}
console.log(JSON.stringify({model:fm005(),motif:[motif(.25),motif(.76)],motifNote:'Exact probability under iid base synthesis model specified in Machatzke et al.; not sequencing data or probability of functional phenotype.'},null,2));
