import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export {T};
export const INK=0x24104a;
let seed=7;export const srand=s=>{seed=s};
export const rnd=(a=1,b)=>{seed=(seed*1664525+1013904223)>>>0;const u=seed/4294967296;return b===undefined?u*a:a+u*(b-a)};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,u)=>a+(b-a)*u;
export const ease=u=>{u=clamp(u);return u*u*(3-2*u)};
export const eout=u=>1-Math.pow(1-clamp(u),3);
export const ein=u=>Math.pow(clamp(u),2.2);
export const back=u=>{u=clamp(u);const c=1.5;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
export const lin=u=>clamp(u);
export const pulse=(t,a,d)=>t<a||t>a+d?0:Math.sin(Math.PI*(t-a)/d);
export const win=(t,a,b,f=.2)=>clamp((t-a)/f)*clamp((b-t)/f);
export const noise=(x,s=0)=>Math.sin(x*1.7+s*3.1)*.5+Math.sin(x*2.9+s*7.7)*.3+Math.sin(x*5.3+s*1.3)*.2;
/* fold track */
export class Track{constructor(v){this.k=[{t:-1e9,v,d:0}]}
 add(t,v,d=.3,e=ease){this.k.push({t,v,d,e});this.k.sort((a,b)=>a.t-b.t);return this}
 at(t){let v=this.k[0].v;for(let i=1;i<this.k.length;i++){const k=this.k[i];if(t<k.t)break;const u=k.d>0?k.e(clamp((t-k.t)/k.d)):1;
  if(Array.isArray(v))v=v.map((a,j)=>a+(k.v[j]-a)*u);else if(typeof v==='number')v=v+(k.v-v)*u;else v=k.v}return v}}
/* ---------- renderer & post ---------- */
export let R,W=1920,H=1080,rt,ao,b1,b2,post={};
const fsV='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const fsq=(f,u)=>{const m=new T.ShaderMaterial({vertexShader:fsV,fragmentShader:f,uniforms:u,depthTest:false,depthWrite:false});const s=new T.Scene();const q=new T.Mesh(new T.PlaneGeometry(2,2),m);q.frustumCulled=false;s.add(q);return{s,m,u}};
const oc=new T.OrthographicCamera(-1,1,1,-1,0,1);let AO,BR,BL,CO;
export function initR(w,h){W=w;H=h;R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(w,h,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.outputColorSpace=T.LinearSRGBColorSpace;document.body.appendChild(R.domElement);
 rt=new T.WebGLRenderTarget(w,h,{samples:4,type:T.HalfFloatType});rt.depthTexture=new T.DepthTexture(w,h,T.UnsignedIntType);
 const o={type:T.HalfFloatType,depthBuffer:false};
 ao=new T.WebGLRenderTarget(w>>1,h>>1,{depthBuffer:false});b1=new T.WebGLRenderTarget(w>>2,h>>2,o);b2=new T.WebGLRenderTarget(w>>2,h>>2,o);
 AO=fsq(`varying vec2 v;uniform sampler2D d;uniform float n,f,asp,th,rad;
 float z(vec2 p){float q=texture2D(d,p).x;return n*f/(f-q*(f-n));}
 void main(){float c=z(v);if(c>60.){gl_FragColor=vec4(1.);return;}
 vec3 P=vec3((v*2.-1.)*vec2(asp,1.)*th*c,c);vec3 N=normalize(cross(dFdx(P),dFdy(P)));if(N.z>0.)N=-N;
 vec2 ip=mod(floor(gl_FragCoord.xy),4.);float r0=(ip.x*4.+ip.y)/16.*6.283;float a=0.;
 for(int i=0;i<10;i++){float fi=(float(i)+.5)/10.;float an=r0+fi*6.283*2.4;vec2 o=vec2(cos(an)/asp,sin(an))*rad*fi/(c*th)*.5;float s=z(v+o);vec3 Q=vec3(((v+o)*2.-1.)*vec2(asp,1.)*th*s,s);vec3 D=Q-P;float l=length(D);a+=max(0.,dot(N,D)/(l+.001)-.12)*smoothstep(rad*1.6,rad*.4,l);}
 gl_FragColor=vec4(vec3(clamp(1.-a/10.*2.2,0.,1.)),1.);}`,{d:{value:rt.depthTexture},n:{value:.1},f:{value:200},asp:{value:w/h},th:{value:1},rad:{value:.8}});
 BR=fsq(`varying vec2 v;uniform sampler2D c;uniform vec2 px;uniform float thr;void main(){vec3 s=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(float(i-(i/2)*2)*2.-1.,float(i/2)*2.-1.)*px;s+=min(texture2D(c,v+o).rgb,vec3(6.));}s*=.25;float l=max(s.r,max(s.g,s.b));gl_FragColor=vec4(s*smoothstep(thr,thr+.7,l),1.);}`,{c:{value:rt.texture},px:{value:new T.Vector2(1/w,1/h)},thr:{value:.8}});
 BL=fsq(`varying vec2 v;uniform sampler2D c;uniform vec2 d;void main(){vec3 s=texture2D(c,v).rgb*.16;for(int i=1;i<7;i++){float w=.16*exp(-float(i*i)/14.);s+=w*(texture2D(c,v+d*float(i)*1.6).rgb+texture2D(c,v-d*float(i)*1.6).rgb);}gl_FragColor=vec4(s/1.02,1.);}`,{c:{value:null},d:{value:new T.Vector2()}});
 CO=fsq(`varying vec2 v;uniform sampler2D c,a,b;uniform float aoK,bl,rb,vig,fade,sat,con,time,wave;uniform vec3 fc,tint,lift;uniform vec2 px,ctr;
 vec3 S(vec2 p){return texture2D(c,p).rgb;}
 void main(){vec2 p=v;if(wave>0.)p+=wave*vec2(sin(v.y*14.+time*5.),cos(v.x*12.+time*4.))*.012;
 vec3 x=S(p);if(rb>0.){for(int i=1;i<10;i++){x+=S(p+(ctr-p)*rb*float(i)/10.);}x/=10.;}
 float o=0.;for(int i=0;i<4;i++)for(int j=0;j<4;j++)o+=texture2D(a,p+(vec2(float(i),float(j))-1.5)*px*2.).r;o/=16.;
 x*=mix(vec3(1.),mix(vec3(.16,.1,.3),vec3(1.),o),aoK);
 x+=texture2D(b,p).rgb*bl;x=x*tint+lift;
 float l=dot(x,vec3(.3,.59,.11));x=mix(vec3(l),x,sat);
 x=x/(1.+max(max(x.r,max(x.g,x.b))-.85,0.)*.75);
 x=pow(max(x,0.),vec3(1./2.2));x=mix(x,x*x*(3.-2.*x),con);
 vec2 q=v-.5;x*=1.-vig*smoothstep(.25,.85,length(q*vec2(1.15,1.)));
 x=mix(x,fc,fade);
 x+=(fract(sin(dot(gl_FragCoord.xy+time*37.,vec2(12.98,78.23)))*43758.5)-.5)*.012;
 gl_FragColor=vec4(x,1.);}`,{c:{value:rt.texture},a:{value:ao.texture},b:{value:b1.texture},aoK:{value:.85},bl:{value:.55},rb:{value:0},vig:{value:.4},fade:{value:0},sat:{value:1.12},con:{value:.3},time:{value:0},wave:{value:0},fc:{value:new T.Color(0,0,0)},tint:{value:new T.Color(1,1,1)},lift:{value:new T.Color(0,0,0)},px:{value:new T.Vector2(1/w,1/h)},ctr:{value:new T.Vector2(.5,.5)}});
 post=CO.u;post.rad=AO.u.rad;post.thr=BR.u.thr;}
const pass=(q,t)=>{R.setRenderTarget(t);R.render(q.s,oc)};
export function draw(scene,cam){R.setRenderTarget(rt);R.render(scene,cam);AO.u.n.value=cam.near;AO.u.f.value=cam.far;AO.u.th.value=Math.tan(cam.fov*Math.PI/360);pass(AO,ao);pass(BR,b1);
 for(let i=0;i<2;i++){BL.u.c.value=b1.texture;BL.u.d.value.set((1+i*1.5)/(W>>2),0);pass(BL,b2);BL.u.c.value=b2.texture;BL.u.d.value.set(0,(1+i*1.5)/(H>>2));pass(BL,b1)}
 pass(CO,null)}
/* ---------- materials ---------- */
const gm=(()=>{const n=64,d=new Uint8Array(n*4);for(let i=0;i<n;i++){const u=i/(n-1);const v=(ease((u-.53)/.05)*.88+ease((u-.74)/.12)*.12)*255;d.set([v,v,v,255],i*4)}const t=new T.DataTexture(d,n,1);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t})();
export const toon=(c,o={})=>new T.MeshToonMaterial({color:c,gradientMap:gm,...o});
export const lam=(c,o={})=>new T.MeshLambertMaterial({color:c,...o});
export const glowM=(c,k=1,o={})=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k),...o});
const inkM={};
export function ink(w=1,c=INK){const key=w+'_'+c;if(!inkM[key])inkM[key]=new T.ShaderMaterial({side:T.BackSide,uniforms:{w:{value:w},c:{value:new T.Color(c)}},vertexShader:`uniform float w;void main(){vec4 q=vec4(position,1.);vec3 n=normal;
#ifdef USE_INSTANCING
q=instanceMatrix*q;n=mat3(instanceMatrix)*n;
#endif
vec4 m=modelViewMatrix*q;vec3 N=normalize(normalMatrix*n);float d=-m.z;float sc=length(modelMatrix[0].xyz);m.xyz+=N*w*smoothstep(0.,.3,sc)*clamp(d*.0036+.006,.006,.12);gl_Position=projectionMatrix*m;}`,fragmentShader:'uniform vec3 c;void main(){gl_FragColor=vec4(c,1.);}'});return inkM[key]}
export function mesh(g,m,o={}){const x=new T.Mesh(g,m);x.castShadow=o.cast!==false;x.receiveShadow=o.recv!==false;if(o.p)x.position.set(...o.p);if(o.r)x.rotation.set(...o.r);if(o.s)Array.isArray(o.s)?x.scale.set(...o.s):x.scale.setScalar(o.s);
 if(o.ink){const h=new T.Mesh(g,ink(o.ink===true?1:o.ink));h.castShadow=false;x.add(h)}if(o.to)o.to.add(x);return x}
const gc={};const G=(k,f)=>gc[k]||(gc[k]=f());
export const box=(w,h,d,m,o={})=>mesh(o.rd===0?G(`b${w},${h},${d}`,()=>new T.BoxGeometry(w,h,d)):G(`r${w},${h},${d},${o.rd}`,()=>new RoundedBoxGeometry(w,h,d,2,Math.min(o.rd||.03,w/2.01,h/2.01,d/2.01))),m,o);
export const sph=(r,m,o={})=>mesh(G('s'+r+(o.seg||''),()=>new T.SphereGeometry(r,o.seg||32,(o.seg||32)*.75|0)),m,o);
export const cyl=(a,b,h,m,o={})=>mesh(G(`c${a},${b},${h},${o.seg}`,()=>new T.CylinderGeometry(a,b,h,o.seg||28)),m,o);
export const cap=(r,l,m,o={})=>mesh(G(`p${r},${l}`,()=>new T.CapsuleGeometry(r,l,6,16)),m,o);
export const tor=(r,q,m,o={})=>mesh(G(`t${r},${q},${o.arc}`,()=>new T.TorusGeometry(r,q,10,32,o.arc||Math.PI*2)),m,o);
export const plane=(w,h,m,o={})=>mesh(new T.PlaneGeometry(w,h),m,{cast:false,...o});
export const lathe=(pts,m,o={})=>mesh(new T.LatheGeometry(new T.SplineCurve(pts.map(p=>new T.Vector2(...p))).getPoints(28),36),m,o);
export const grp=(to,p,r)=>{const g=new T.Group();if(p)g.position.set(...p);if(r)g.rotation.set(...r);if(to)to.add(g);return g};
/* ---------- textures ---------- */
export function tex(w,h,f,rep,o={}){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;if(rep)t.repeat.set(...rep);t.anisotropy=o.an||4;return t}
const shade=(hex,k)=>{const c=new T.Color(hex);const h={};c.getHSL(h);c.setHSL(h.h,h.s,clamp(h.l*k));return '#'+c.getHexString()};
export const grain=(g,w,h,n,a)=>{for(let i=0;i<n;i++){g.fillStyle=rnd()<.5?`rgba(0,0,0,${a})`:`rgba(255,255,255,${a})`;g.fillRect(rnd(w),rnd(h),1+rnd(3),1+rnd(3))}};
export const woodT=(col,rep,n=6)=>tex(1024,1024,(g,w,h)=>{for(let i=0;i<n;i++){const y=i*h/n;const off=rnd(w);for(let j=0;j<2;j++){g.fillStyle=shade(col,rnd(.82,1.16));g.fillRect((off+j*w/2)%w-w,y,w,h/n);g.fillRect((off+j*w/2)%w,y,w/2,h/n)}
 for(let k=0;k<16;k++){g.strokeStyle=`rgba(40,10,10,${rnd(.04,.13)})`;g.lineWidth=rnd(1,3);g.beginPath();const yy=y+rnd(h/n);g.moveTo(0,yy);for(let x=0;x<=w;x+=64)g.lineTo(x,yy+Math.sin(x*.012+k)*5);g.stroke()}
 g.fillStyle='rgba(30,8,20,.55)';g.fillRect(0,y,w,4);g.fillRect(off,y,4,h/n);g.fillRect((off+w/2)%w,y,4,h/n);g.fillStyle='rgba(255,240,200,.14)';g.fillRect(0,y+4,w,3)}grain(g,w,h,5000,.035)},rep);
export const wallT=(col,rep,kind='dots',c2)=>tex(512,512,(g,w,h)=>{g.fillStyle=col;g.fillRect(0,0,w,h);const a=c2||shade(col,1.1);g.fillStyle=a;
 if(kind=='dots')for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.beginPath();g.arc(i*128+(j%2?96:32),j*128+64,11,0,7);g.fill()}
 if(kind=='stripes')for(let i=0;i<4;i++)g.fillRect(i*128,0,64,h);
 if(kind=='stars')for(let i=0;i<4;i++)for(let j=0;j<4;j++)star(g,i*128+(j%2?96:32),j*128+64,17,a);
 if(kind=='tiles')for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.fillStyle=shade(col,rnd(.95,1.08));g.fillRect(i*128+3,j*128+3,122,122)}
 grain(g,w,h,3000,.03)},rep);
export const checkT=(a,b,rep)=>tex(512,512,(g)=>{for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.fillStyle=(i+j)%2?shade(a,rnd(.95,1.05)):shade(b,rnd(.95,1.05));g.fillRect(i*128,j*128,128,128);g.fillStyle='rgba(40,10,40,.25)';g.fillRect(i*128,j*128,128,3);g.fillRect(i*128,j*128,3,128)}grain(g,512,512,3000,.03)},rep);
export const star=(g,x,y,r,c,ro=0)=>{g.fillStyle=c;g.beginPath();for(let i=0;i<10;i++){const a=i*Math.PI/5-Math.PI/2+ro,q=i%2?r*.45:r;g.lineTo(x+Math.cos(a)*q,y+Math.sin(a)*q)}g.fill()};
export const gradT=(stops,o={})=>tex(8,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);stops.forEach(([p,c])=>q.addColorStop(p,c));g.fillStyle=q;g.fillRect(0,0,w,h)});
export const sky=(scene,stops,r=150)=>{const m=new T.Mesh(new T.SphereGeometry(r,32,24),new T.MeshBasicMaterial({map:gradT(stops),side:T.BackSide,depthWrite:false,fog:false}));m.renderOrder=-10;scene.add(m);return m};
const softT=(()=>{let t;return()=>t||(t=tex(128,128,(g)=>{const q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.35,'rgba(255,255,255,.45)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128)}))})();
export const halo=(c,s,k=1,o={})=>{const m=new T.Sprite(new T.SpriteMaterial({map:softT(),color:new T.Color(c).multiplyScalar(k),blending:o.normal?T.NormalBlending:T.AdditiveBlending,transparent:true,depthWrite:false,opacity:o.op??1,fog:!!o.normal}));m.scale.setScalar(s);if(o.p)m.position.set(...o.p);if(o.to)o.to.add(m);return m};
/* particle field: f(i,t)->[x,y,z,size,alpha] */
export class Parts{constructor(scene,n,c,f,o={}){this.f=f;this.n=n;this.g=new T.BufferGeometry();this.p=new Float32Array(n*3);this.s=new Float32Array(n*2);this.g.setAttribute('position',new T.BufferAttribute(this.p,3));this.g.setAttribute('sz',new T.BufferAttribute(this.s,2));
 this.m=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:o.normal?T.NormalBlending:T.AdditiveBlending,uniforms:{c:{value:new T.Color(c).multiplyScalar(o.k||1)},hh:{value:1080}},vertexShader:'attribute vec2 sz;varying float a;uniform float hh;void main(){vec4 m=modelViewMatrix*vec4(position,1.);a=sz.y*smoothstep(.5,2.2,-m.z);gl_PointSize=min(sz.x*hh/max(.2,-m.z),700.);gl_Position=projectionMatrix*m;}',fragmentShader:o.hard?'varying float a;uniform vec3 c;void main(){float d=length(gl_PointCoord-.5);if(d>.5)discard;gl_FragColor=vec4(c,a);}':'varying float a;uniform vec3 c;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c,a*pow(max(0.,1.-d),1.6));}'});
 this.o=new T.Points(this.g,this.m);this.o.frustumCulled=false;scene.add(this.o)}
 up(t){this.m.uniforms.hh.value=H;for(let i=0;i<this.n;i++){const r=this.f(i,t);this.p.set([r[0],r[1],r[2]],i*3);this.s.set([r[3],r[4]??1],i*2)}this.g.attributes.position.needsUpdate=true;this.g.attributes.sz.needsUpdate=true}}
export const hash=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
/* light beam quad volume */
export const beam=(scene,c,a,b,r0,r1,k=.25)=>{const A=new T.Vector3(...a),B=new T.Vector3(...b),l=A.distanceTo(B);const g=new T.CylinderGeometry(r0,r1,l,28,1,true);const m=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,uniforms:{c:{value:new T.Color(c)},k:{value:k}},vertexShader:'varying vec2 u;varying vec3 n,e;void main(){u=uv;vec4 m=modelViewMatrix*vec4(position,1.);n=normalMatrix*normal;e=-m.xyz;gl_Position=projectionMatrix*m;}',fragmentShader:'varying vec2 u;varying vec3 n,e;uniform vec3 c;uniform float k;void main(){float f=pow(abs(dot(normalize(n),normalize(e))),1.8);gl_FragColor=vec4(c*k*f*u.y*u.y,1.);}'}));
 m.position.copy(A).add(B).multiplyScalar(.5);m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),A.clone().sub(B).normalize());scene.add(m);return m};
export function key(scene,c,k,p,l=[0,0,0],s=10,o={}){const d=new T.DirectionalLight(c,k);d.position.set(...p);d.target.position.set(...l);d.castShadow=true;const q=o.map||2048;d.shadow.mapSize.set(q,q);Object.assign(d.shadow.camera,{left:-s,right:s,top:s,bottom:-s,near:.5,far:o.far||60});d.shadow.normalBias=.09;d.shadow.bias=-.0008;d.shadow.radius=2.5;scene.add(d,d.target);return d}
export const hemi=(scene,a,b,k)=>{const h=new T.HemisphereLight(a,b,k);scene.add(h);return h};
export const pt=(scene,c,k,p,d=0)=>{const l=new T.PointLight(c,k,d,1.6);l.position.set(...p);scene.add(l);return l};
/* camera path */
export class Cam{constructor(){this.k=[];this.c=new T.PerspectiveCamera(40,16/9,.1,300);this.sh=[];this.sway=1}
 key(t,p,l,f=40,o={}){this.k.push({t,p,l,f,roll:o.roll||0,cut:o.cut});this.k.sort((a,b)=>a.t-b.t);return this}
 shake(t,a=.15,d=.5){this.sh.push([t,a,d]);return this}
 at(t){const K=this.k;let i=0;while(i<K.length-1&&K[i+1].t<=t)i++;const a=K[i],b=K[i+1];let v;const vec=k=>[...k.p,...k.l,k.f,k.roll];
  if(!b||b.cut||t<=a.t){v=vec(a);if(b&&b.cut||!b){const p=K[i-1];const e=t-a.t;if(e>0&&p&&!a.cut){const A=vec(a),P=vec(p);v=A.map((x,j)=>x+(x-P[j])/(a.t-p.t)*.25*(1-Math.exp(-e*1.5)))}}}
  else{const z=K[i-1]&&!a.cut?K[i-1]:null,c=K[i+2]&&!K[i+2].cut?K[i+2]:null;const A=vec(a),B=vec(b),d=b.t-a.t,u=(t-a.t)/d;const Z=z&&vec(z),C=c&&vec(c);
   v=A.map((x,j)=>{const s=(B[j]-x)/d;const f=(q,r)=>q*r<=0?0:2*q*r/(q+r);
    const m0=Z?f((x-Z[j])/(a.t-z.t),s):s*.35,m1=C?f(s,(C[j]-B[j])/(c.t-b.t)):s*.35;const u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*x+(u3-2*u2+u)*d*m0+(-2*u3+3*u2)*B[j]+(u3-u2)*d*m1})}
  const s=this.sway,c=this.c;let sx=0,sy=0;for(const[q,A,d]of this.sh)if(t>=q&&t<q+d){const e=A*(1-(t-q)/d);sx+=e*noise(t*31,1);sy+=e*noise(t*37,2)}
  c.position.set(v[0]+noise(t*.55,1)*.05*s+sx,v[1]+noise(t*.5,2)*.05*s+sy,v[2]+noise(t*.6,3)*.04*s);c.up.set(0,1,0);c.lookAt(v[3]+noise(t*.7,4)*.03*s+sx*.6,v[4]+noise(t*.65,5)*.03*s,v[5]);c.rotateZ(v[7]+noise(t*.4,6)*.006*s+sx*.05);c.fov=v[6];c.updateProjectionMatrix();c.updateMatrixWorld();return c}}

export class Rain{constructor(sc,n,c,box,o={}){this.n=n;this.b=box;this.a=new Float32Array(n*6);this.g=new T.BufferGeometry();this.g.setAttribute('position',new T.BufferAttribute(this.a,3));this.m=new T.LineBasicMaterial({color:c,transparent:true,opacity:.5,fog:false});this.o=new T.LineSegments(this.g,this.m);this.o.frustumCulled=false;sc.add(this.o);this.v=o.v||22;this.l=o.l||.55}
 up(t,k=1){this.o.visible=k>.02;this.m.opacity=.5*k;if(k<=.02)return;const[x,y,z,w,h,d]=this.b;for(let i=0;i<this.n;i++){const px=x+(hash(i)-.5)*w,pz=z+(hash(i+1400)-.5)*d,py=y+((hash(i+700)*h-t*this.v*(.8+.4*hash(i+9)))%h+h)%h;this.a.set([px,py,pz,px+.06,py+this.l,pz],i*6)}this.g.attributes.position.needsUpdate=true}}
