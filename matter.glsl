// IMPOSSIBLE / original procedural SDF engine, WebGL 1
uniform float zoom, seed, material, detail, immersive;
mat2 spin(float a){return mat2(cos(a),-sin(a),sin(a),cos(a));}
float ball(vec3 p,float r){return length(p)-r;}
float box3(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.);}
float torus3(vec3 p,vec2 r){return length(vec2(length(p.xz)-r.x,p.y))-r.y;}
float merge3(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
float field(vec3 p,int s){
 float t=time*.24+seed*.8; p.xz=spin(t*.5)*p.xz;
 if(s==0){p.xy=spin(.35)*p.xy; p.yz=spin(.9)*p.yz;float d=torus3(p,vec2(.88,.075)); d=min(d,torus3(p,vec2(1.05,.014)));return d;}
 if(s==1){p.xy=spin(.22*sin(t))*p.xy;float d=20.;for(int i=0;i<5;i++){float k=float(i);vec3 q=p;q.xy=spin(k*.28)*q.xy;float a=box3(q,vec3(1.02-k*.13,1.02-k*.13,.09));float b=box3(q,vec3(.85-k*.13,.85-k*.13,.25));d=min(d,max(a,-b));p.z+=.31;}return d;}
 if(s==2){float d=ball(p,.49);for(int i=0;i<9;i++){float k=float(i);float a=k*2.39996;float y=(k/8.)*2.-1.;vec3 v=vec3(cos(a)*sqrt(max(0.,1.-y*y)),y,sin(a)*sqrt(max(0.,1.-y*y)));d=merge3(d,ball(p-v*(.64+.10*sin(t+k)),.28+.07*cos(t*2.+k)),.22);}return d+.036*sin(p.x*19.)*sin(p.y*18.)*sin(p.z*17.);}
 if(s==3){p.xy=spin(.45)*p.xy;float d=ball(p,.55);for(int i=0;i<5;i++){float k=float(i);float a=k*1.2566+t;vec3 v=vec3(cos(a)*.67,sin(a)*.67,.27*sin(a*2.+t));d=merge3(d,ball(p-v,.40),.34);}return d+.045*sin(p.x*5.+t)*cos(p.y*6.-t)*sin(p.z*5.);}
 if(s==4){float d=box3(p,vec3(.88));float scale=1.;for(int i=0;i<3;i++){vec3 q=mod(p*scale+1.,2.)-1.;scale*=3.;vec3 a=abs(1.-3.*abs(q));float cut=(min(max(a.x,a.y),min(max(a.y,a.z),max(a.z,a.x)))-1.)/scale;d=max(d,cut);}return d;}
 if(s==5){float d=ball(p,.20);for(int i=0;i<12;i++){float k=float(i);float a=k*2.39996;float y=(k/11.)*2.-1.;vec3 v=vec3(cos(a)*sqrt(max(0.,1.-y*y)),y,sin(a)*sqrt(max(0.,1.-y*y)))*.95;float h=clamp(dot(p,v)/dot(v,v),0.,1.);d=min(d,length(p-h*v)-.025-.018*sin(h*9.+t));d=min(d,ball(p-v,.115+.025*sin(t+k)));}return d;}
 if(s==6){p.xy=spin(t*.25)*p.xy;float g=dot(sin(p*7.),cos(p.yzx*7.));return max(abs(g)*.055-.028,ball(p,1.05));}
 p.yz=spin(.7)*p.yz;float a=atan(p.y,p.x);float r=length(p.xy);vec3 q=vec3(r-.72,p.z,0.);q.xy=spin(a*3.+t)*q.xy;return box3(q,vec3(.21,.105,1.));
}
vec3 surfaceNormal(vec3 p,int s){vec2 e=vec2(.002,0.);return normalize(vec3(field(p+e.xyy,s)-field(p-e.xyy,s),field(p+e.yxy,s)-field(p-e.yxy,s),field(p+e.yyx,s)-field(p-e.yyx,s)));}
float occlusion(vec3 p,vec3 n,int s){float o=0.,w=1.;for(int i=1;i<=4;i++){float h=.035*float(i);o+=(h-field(p+n*h,s))*w;w*=.7;}return clamp(1.-o*2.5,.25,1.);}
vec3 sky(vec3 r){float a=pow(max(0.,dot(r,normalize(vec3(-.6,.8,.2)))),9.);float b=pow(max(0.,dot(r,normalize(vec3(.8,-.25,.5)))),16.);float strip=exp(-abs(r.y-.3)*15.);return vec3(.035,.045,.08)+a*vec3(1.5,1.8,2.4)+b*vec3(2.2,.72,.28)+strip*vec3(.55,.65,.82);}
vec3 sceneTone(int s){if(s==0)return vec3(.21,.57,1.);if(s==1)return vec3(.9,.48,.19);if(s==2)return vec3(.12,.95,.58);if(s==3)return vec3(.74,.32,.95);if(s==4)return vec3(.95,.65,.25);if(s==5)return vec3(.36,.43,1.);if(s==6)return vec3(.21,.83,.88);return vec3(1.,.28,.45);}
vec3 matterWorld(int s,vec2 p){
 vec3 tone=sceneTone(s);vec3 c=vec3(.005,.007,.013)+stars(p)*.65;
 float az=(mouse.x-.5)*1.6+time*.035,el=(mouse.y-.5)*.8;
 vec3 ro=vec3(sin(az)*cos(el),sin(el),cos(az)*cos(el))*(4.4/zoom);
 vec3 f=normalize(-ro),r=normalize(cross(f,vec3(0.,1.,0.))),u=cross(r,f);
 vec3 rd=normalize(f*1.8+r*p.x*2.5+u*p.y*2.5);
 float travel=0.,d=1.,nearD=10.;vec3 pos=ro;bool hitSurface=false;
 for(int i=0;i<96;i++){if(float(i)>=detail)break;pos=ro+rd*travel;d=field(pos,s);nearD=min(nearD,abs(d));if(abs(d)<.0025){hitSurface=true;break;}travel+=max(.0015,abs(d)*.62);if(travel>10.)break;}
 c+=tone*.04*exp(-length(p)*3.);c+=tone*.15*exp(-nearD*19.);
 if(hitSurface){vec3 n=surfaceNormal(pos,s);vec3 light=normalize(vec3(-.5,.8,1.));float diffuse=max(0.,dot(n,light));float rim=pow(1.-max(0.,dot(n,-rd)),3.);float spec=pow(max(0.,dot(reflect(-light,n),-rd)),35.);float ao=occlusion(pos,n,s);vec3 env=sky(reflect(rd,n));float stripes=.5+.5*sin(9.*pos.x+6.*pos.y+5.*pos.z+time*.5);vec3 base=mix(tone*.55,tone*1.3,stripes);vec3 metal=env*(.35+.65*base)+base*(.09+.35*diffuse)+spec*1.3+rim*tone*.75;vec3 ceramic=base*(.12+diffuse*.85)+spec*.65+rim*tone*.35;vec3 hologram=base*(.18+rim*1.8)+spec*.65+tone*pow(stripes,18.)*.55; c=(material<.5?metal:material<1.5?ceramic:hologram)*ao;c+=tone*.045;}
 return c;
}
