/* Pure deterministic helpers: no DOM, no network. */
const ChronoModel=(()=>{
 const clamp=(n,a,b)=>Math.max(a,Math.min(b,n));
 const hash=s=>{let h=2166136261;for(const c of String(s)){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0};
 const rng=seed=>()=>{seed=(seed+0x6D2B79F5)|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return ((t^t>>>14)>>>0)/4294967296};
 const daily=(date=new Date())=>hash(date.toISOString().slice(0,10));
 const specs={gravity:[0,2.4,.05,1.2],speed:[-2,2,.05,.6],tilt:[.12,.8,.01,.32],glow:[0,2,.05,1],twist:[.5,4,.05,1.5]};
 const clean=p=>Object.fromEntries(Object.entries(specs).map(([k,[lo,hi,,d]])=>[k,typeof p?.[k]==='number'&&Number.isFinite(p[k])?clamp(p[k],lo,hi):d]));
 const lens=(x,y,g)=>{const r=Math.hypot(x,y)||.0001;const d=g*.09/(r+.12);return [x*(1+d/r),y*(1+d/r)]};
 const attract=(x,y,z,dt)=>[x+10*(y-x)*dt,y+(x*(28-z)-y)*dt,z+(x*y-8*z/3)*dt];
 const stars=(seed,n)=>{let r=rng(seed);return Array.from({length:n},()=>({x:r()*2-1,y:r()*2-1,z:r(),a:r(),h:r(),p:r()*Math.PI*2}))};
 return {clamp,hash,rng,daily,specs,clean,lens,attract,stars};
})();
if(typeof module!=='undefined')module.exports=ChronoModel;
