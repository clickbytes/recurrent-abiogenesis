// FM-004 illustrative probability models. No external dependencies.
// Run with node model.js; parameters are synthetic, not estimates.
function fm004(){
 const log95=-Math.log(.05), N=100,T=30,q=.8,r=.01;
 const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 const near=(a,b,tol=1e-10)=>Math.abs(a-b)<=tol*Math.max(1,Math.abs(a),Math.abs(b));
 function exposure(n,t,f,q){return n*t*f*q}
 function pzero(r,E){return Math.exp(-r*E)}
 function upper(E){return E>0?log95/E:null}
 // Independent Poisson arrivals. Each seed has at most one first event or dies.
 // q thins FIRST events, not recurrent copies. n is expected viable unestablished seeds.
 function arrivals(segments,n=0){
  let M=0, events=0;
  for(const s of segments){
   const {dt,lambda,k,d,q}=s, h=k+d;
   let area;
   if(h===0){area=n*dt+lambda*dt*dt/2;n+=lambda*dt;}
   else{
    const w=-Math.expm1(-h*dt)/h;
    area=n*w+lambda/h*(dt-w);
    n=n*Math.exp(-h*dt)+lambda*w;
   }
   events+=k*area;M+=q*k*area;
  }
  return {liveSeeds:n,meanFirstEvents:events,meanDetected:M,p0:Math.exp(-M),positive:-Math.expm1(-M)}
 }
 // Already competent tracked parent: copies at Poisson rate while alive, detection thins copies.
 // Missed copies do not change tracked parent or create counted descendants.
 function existing(segments){
  let atRisk=1,F=0,D=0;
  for(const s of segments){
   const h=s.r*s.q+s.d;
   if(h===0)continue;
   const hit=atRisk*(-Math.expm1(-h*s.dt));
   F+=hit*s.r*s.q/h;D+=hit*s.d/h;atRisk*=Math.exp(-h*s.dt);
  }
  return {positive:F,p0:1-F,noEventAlive:atRisk,lostBeforeDetection:D}
 }
 function seed(segments){
  let live=1,F=0;
  for(const s of segments){
   const h=s.k+s.d;
   if(h===0)continue;
   F+=live*s.q*s.k/h*(-Math.expm1(-h*s.dt));
   live*=Math.exp(-h*s.dt);
  }
  return F;
 }
 // Stationary two-state CTMC, no mortality, known competent fixed parent count.
 // h is total detectable copy rate when gate is on.
 function gateP0(alpha,beta,h,t){
  if(h===0||t===0)return 1;
  const f=alpha/(alpha+beta);
  const a=alpha+beta+h, disc=Math.sqrt(a*a-4*alpha*h);
  const slow=-2*alpha*h/(a+disc), fast=-(a+disc)/2;
  if(disc===0)return Math.exp(fast*t)*(1+(-f*h-fast)*t);
  const cs=(-f*h-fast)/(slow-fast);
  return cs*Math.exp(slow*t)+(1-cs)*Math.exp(fast*t);
 }
 const rows=[1,.1,.01,0].map(f=>{let E=exposure(N,T,f,q);return {fraction:f,effectiveUnitDays:E,p0:pzero(r,E),upper95PerFavourableUnitDay:upper(E),daysFor95:r*f*q>0?log95/(N*r*f*q):null}});
 const gateRows=[.001,.01,.1,1,100].map(speed=>({switchRateSumPerDay:speed,shared:gateP0(.1*speed,.9*speed,N*r*q,T),independent:gateP0(.1*speed,.9*speed,r*q,T)**N}));
 const fixedGate={shared:.9+.1*Math.exp(-N*r*q*T),independent:(.9+.1*Math.exp(-r*q*T))**N,deterministic:pzero(r,exposure(N,T,.1,q))};
 const a={dt:27,lambda:.1,k:0,d:.05,q:.8},b={dt:3,lambda:.1,k:.5,d:.05,q:.8};
 const schedule=[["early",[b,a]],["late",[a,b]]].map(([label,s])=>({label,arrival:arrivals(s),seededIncrement:seed(s),trackedParent:existing(s.map(v=>({dt:v.dt,r:v.k===0?0:.01,d:v.d,q:v.q}))),immortalParentP0:pzero(.01,3*.8)}));
 const examples=[[1,1,2],[.5,2,1]].map(([lambda,k,d])=>{let s=[{dt:1,lambda,k,d,q:1}];let a=arrivals(s),F=seed(s);return {lambda,k,d,pUnseeded:a.positive,F,pSeeded:1-a.p0*(1-F)}});
 const independentLoss=existing([{dt:30,r:.01,q:.8,d:.05}]);
 assert(near(examples[0].pUnseeded,examples[1].pUnseeded),"non-identifiability");
 assert(near(examples[1].F,2*examples[0].F),"single-seed intervention");
 assert(near(arrivals([{dt:4,lambda:.2,k:.3,d:.1,q:.7}]).meanDetected,arrivals([{dt:1,lambda:.2,k:.3,d:.1,q:.7},{dt:3,lambda:.2,k:.3,d:.1,q:.7}]).meanDetected),"segment split invariance");
 assert(near(arrivals([{dt:2,lambda:.2,k:0,d:0,q:1}]).liveSeeds,.4),"zero rate");
 assert(near(existing([{dt:10,r:.01,d:0,q:.8}]).p0,Math.exp(-.08)),"immortal parent");
 assert(near(independentLoss.positive+independentLoss.noEventAlive+independentLoss.lostBeforeDetection,1),"mass probability");
 assert(gateRows.every(x=>x.shared>=fixedGate.deterministic-1e-10&&x.independent>=fixedGate.deterministic-1e-10),"Jensen");
 assert(gateRows.every(x=>x.shared>=x.independent-1e-10),"shared vs independent by convexity");
 assert(near(pzero(upper(240),240),.05),"upper");
 assert(schedule[1].arrival.meanDetected>schedule[0].arrival.meanDetected,"order matters for arrivals");
 assert(schedule[1].trackedParent.positive<schedule[0].trackedParent.positive,"loss before later window");
 let state=20261130>>>0;
 function rand(){state=(Math.imul(1664525,state)+1013904223)>>>0;return (state+.5)/4294967296}
 function mcGate(alpha,beta,h,t){
  let on=rand()<alpha/(alpha+beta),remain=t,active=0;
  while(remain>0){const wait=-Math.log(rand())/(on?beta:alpha);const dur=Math.min(remain,wait);if(on)active+=dur;remain-=dur;on=!on;}
  return rand()<Math.exp(-h*active);
 }
 const reps=50000;let count=0;
 for(let i=0;i<reps;i++)count+=mcGate(.01,.09,N*r*q,T);
 const p=gateP0(.01,.09,N*r*q,T),est=count/reps,se=Math.sqrt(p*(1-p)/reps);
 assert(Math.abs(est-p)<5*se,"Monte Carlo agreement");
 const ratio=[90,12.8,25.6].map(c=>({dha_uM:c,ratio:35000/c,maxOutputVolume_uL_from1mL:1000*c/35000}));
 const thresholds=[1,10,1001.001].map(R=>({splitStepRatio:R,thresholds:[2,12].map(m=>{let lo=0,hi=2;for(let i=0;i<80;i++){let x=(lo+hi)/2;if(2*(1+x)**(-m)*R/(R+x)>1)lo=x;else hi=x;}return {m,dOverA:(lo+hi)/2};})}));
 return {note:"Synthetic illustrative model; no empirical parameter fit. Units days except incoming example dimensionless. DHA ratios are arithmetic on supplied audit values, not independent source extraction.",inputs:{N,T,q,r},knownWindows:rows,randomGateFixed:fixedGate,markovGate:gateRows,windowOrder:schedule,incomingExamples:examples,independentLoss,monteCarlo:{reps,seed:20261130,count,estimate:est,exact:p,se},dha:ratio,thresholds,checks:"11 analytic checks and one Monte Carlo agreement check passed"};
}
console.log(JSON.stringify(fm004(),null,2));
