/* IMPOSSIBLE SDK / Math — original implementation */
(function(root){'use strict';const TAU=Math.PI*2,clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),mix=(a,b,t)=>a+(b-a)*t;
function hash(s){let h=2166136261;for(const c of String(s)){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}return h>>>0}
function random(seed){let s=seed>>>0;return()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296}}
const v=(x=0,y=0,z=0)=>[x,y,z],sub=(a,b)=>a.map((n,i)=>n-b[i]),dot=(a,b)=>a.reduce((s,n,i)=>s+n*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=a=>{let n=Math.hypot(...a)||1;return a.map(x=>x/n)};
function camera(p,c){const x=p[0]-c.x,y=p[1]-c.y,z=p[2]-c.z,cs=Math.cos(c.yaw),sn=Math.sin(c.yaw),u=cs*x-sn*z,w=sn*x+cs*z,ct=Math.cos(c.pitch),st=Math.sin(c.pitch);return[u,ct*y-st*w,st*y+ct*w]}
function clip(poly,near=.16){let out=[];for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length],ai=a[2]>=near,bi=b[2]>=near;if(ai)out.push(a);if(ai!==bi){const t=(near-a[2])/(b[2]-a[2]);out.push(a.map((x,j)=>mix(x,b[j],t)))}}return out}
function project(p,w,h,f){return[w/2+f*p[0]/p[2],h/2-f*p[1]/p[2]]}
root.ImpossibleSDK=root.ImpossibleSDK||{};root.ImpossibleSDK.math={TAU,clamp,mix,hash,random,v,sub,dot,cross,unit,camera,clip,project};if(typeof module!=='undefined')module.exports=root.ImpossibleSDK.math;})(typeof globalThis!=='undefined'?globalThis:this);
