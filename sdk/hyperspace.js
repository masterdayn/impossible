/* IMPOSSIBLE SDK / HyperSpace — Poincare disc isometries */
(function(root){'use strict';
function mobius(z,a){const [x,y]=z,[u,v]=a,dr=1+u*x+v*y,di=u*y-v*x,d=dr*dr+di*di;return [((x+u)*dr+(y+v)*di)/d,((y+v)*dr-(x+u)*di)/d]}
function geodesic(a,b,n=24){const q=mobius(b,[-a[0],-a[1]]),r=Math.hypot(...q);if(r<1e-10)return [a,b];const dist=Math.atanh(Math.min(.999999999,r));return Array.from({length:n+1},(_,i)=>{const s=Math.tanh(dist*i/n)/r;return mobius([q[0]*s,q[1]*s],a)})}
function distance(a,b){return 2*Math.atanh(Math.min(.999999999,Math.hypot(...mobius(b,[-a[0],-a[1]]))))}
function lattice(rings=9,sectors=24){const paths=[],nodes=[];for(let j=1;j<=rings;j++){const r=Math.tanh(j*.235);const row=Array.from({length:sectors},(_,i)=>{const a=2*Math.PI*(i+(j%2)*.5)/sectors;return [r*Math.cos(a),r*Math.sin(a)]});nodes.push(row);for(let i=0;i<sectors;i++){paths.push({p:geodesic(row[i],row[(i+1)%sectors],10),j,kind:0});if(j>1){let prev=nodes[j-2];for(const k of [i,(i+(j%2?sectors-1:1))%sectors])paths.push({p:geodesic(row[i],prev[k],10),j,kind:1})}else paths.push({p:geodesic([0,0],row[i],10),j,kind:1})}}return paths}
const api={mobius,geodesic,distance,lattice};root.ImpossibleSDK=root.ImpossibleSDK||{};root.ImpossibleSDK.hyperspace=api;if(typeof module!=='undefined')module.exports=api;
})(globalThis);
