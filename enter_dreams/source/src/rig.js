/* bones: jointed tubes (arms, legs, fingers) and a full five finger hand with knuckles and nails */
import {T,mesh,sph,grp,clamp,lerp,ease} from './engine.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
/* a limb whose skin is rebuilt every frame around its joints, so elbows, knees and knuckles really bend */
export class Tube{
 constructor(m,nj,o={}){this.nj=nj;this.sg=o.seg||12;this.bn=o.bend||5;this.cp=o.cap||3;
  /* centre line samples: start, (bone middle, joint bend...)*, middle, end + round caps */
  this.n=1+(nj-2)*(1+this.bn)+1+1+this.cp*2;const S=this.sg,N=this.n;this.P=new Float32Array(N*S*3);this.N=new Float32Array(N*S*3);const ix=[];for(let i=0;i<N-1;i++)for(let j=0;j<S;j++){const a=i*S+j,b=i*S+(j+1)%S,c=a+S,d=b+S;ix.push(a,b,c,b,d,c)}
  const g=this.g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(this.P,3).setUsage(T.DynamicDrawUsage));g.setAttribute('normal',new T.BufferAttribute(this.N,3).setUsage(T.DynamicDrawUsage));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(N*S*2),2));const uv=g.attributes.uv;for(let i=0;i<N;i++)for(let j=0;j<S;j++)uv.setXY(i*S+j,j/S,i/(N-1)*(o.uv||1));g.setIndex(ix);
  this.m=mesh(g,m,{to:o.to,ink:o.ink});this.m.frustumCulled=false;this.m.children.forEach(c=>c.frustumCulled=false);this.c=[];this.r=[];for(let i=0;i<N;i++){this.c.push(V());this.r.push(0)}this.sq=o.sq||1}
 /* J joints, R radius at joints, M radius mid bone, X reference side axis */
 set(J,R,M,X){const {n,sg,bn,cp,c,r}=this,nj=this.nj;let k=cp;const d0=V().subVectors(J[1],J[0]).normalize(),dn=V().subVectors(J[nj-1],J[nj-2]).normalize();c[k].copy(J[0]);r[k++]=R[0];
  for(let b=0;b<nj-1;b++){c[k].copy(J[b]).lerp(J[b+1],.5);r[k++]=M[b];if(b<nj-2){const A=J[b],B=J[b+1],C=J[b+2];const la=A.distanceTo(B),lc=B.distanceTo(C),q=Math.min(la*.38,lc*.38,R[b+1]*1.25);const p=V().copy(B).addScaledVector(V().subVectors(A,B).normalize(),q),s=V().copy(B).addScaledVector(V().subVectors(C,B).normalize(),q);
    for(let i=0;i<bn;i++){const u=i/(bn-1),w=1-u;c[k].set(0,0,0).addScaledVector(p,w*w).addScaledVector(B,2*w*u).addScaledVector(s,u*u);r[k++]=lerp(lerp(M[b],R[b+1],.6),R[b+1],Math.sin(u*Math.PI))*(u>.5?lerp(1,lerp(M[b+1],R[b+1],.6)/lerp(M[b],R[b+1],.6),(u-.5)*2*.9):1)}}}
  c[k].copy(J[nj-1]);r[k++]=R[nj-1];
  for(let i=0;i<cp;i++){const a=(i+1)/cp*Math.PI/2*.98;c[cp-1-i].copy(J[0]).addScaledVector(d0,-Math.sin(a)*R[0]);r[cp-1-i]=Math.cos(a)*R[0];c[k].copy(J[nj-1]).addScaledVector(dn,Math.sin(a)*R[nj-1]);r[k++]=Math.cos(a)*R[nj-1]}
  const t=V(),x=V().copy(X),y=V(),P=this.P,N=this.N;let o=0;
  for(let i=0;i<n;i++){t.subVectors(c[Math.min(n-1,i+1)],c[Math.max(0,i-1)]);if(t.lengthSq()<1e-12)t.copy(d0);const dl=t.length();t.normalize();x.addScaledVector(t,-x.dot(t));if(x.lengthSq()<1e-6)x.set(t.y,t.z,t.x).addScaledVector(t,-(t.y*t.x+t.z*t.y+t.x*t.z));x.normalize();y.crossVectors(t,x);
   let sl=(r[Math.max(0,i-1)]-r[Math.min(n-1,i+1)])/Math.max(dl,1e-4);sl=clamp(sl,-6,6);if(i===0)sl=-30;if(i===n-1)sl=30;const nl=1/Math.hypot(1,sl);
   for(let j=0;j<sg;j++){const a=j/sg*Math.PI*2,ca=Math.cos(a),sa=Math.sin(a)*this.sq;const nx=x.x*ca+y.x*sa,ny=x.y*ca+y.y*sa,nz=x.z*ca+y.z*sa;P[o]=c[i].x+nx*r[i];P[o+1]=c[i].y+ny*r[i];P[o+2]=c[i].z+nz*r[i];N[o]=(nx+t.x*sl)*nl;N[o+1]=(ny+t.y*sl)*nl;N[o+2]=(nz+t.z*sl)*nl;o+=3}}
  this.g.attributes.position.needsUpdate=true;this.g.attributes.normal.needsUpdate=true;return this}}
/* hand shapes: curl index,middle,ring,pinky | spread | thumb folded | palm down | palm forward | wrist back */
export const SH={rest:[.17,.23,.29,.34,.3,.3,0,0,0],open:[.03,0,.02,.06,1,0,0,.9,0],fist:[.96,.98,1,1,0,1,.75,0,.1],point:[.03,.97,1,1,0,1,.85,0,0],talk:[.1,.17,.23,.29,.6,.12,0,0,.18],grip:[.66,.66,.67,.68,.1,.85,.4,0,.1],flat:[.08,.08,.1,.12,.15,.35,1,0,0],cup:[.3,.32,.34,.36,.1,.35,0,-.9,0]};
const sp=(v,p)=>Math.sign(v)*Math.pow(Math.abs(v),p);
const palmG={};const palm=q=>palmG[q]||(palmG[q]=(()=>{const g=new T.SphereGeometry(1,28,20),a=g.attributes.position;for(let i=0;i<a.count;i++){let x=a.getX(i),y=a.getY(i),z=a.getZ(i);const u=clamp((y+1)/2),Y=.056+.066*sp(y,.85);const w=lerp(.043,.073,ease(clamp(u*1.35)));const th=lerp(.04,.034,u);let X=sp(x,.82)*w,Z=sp(z,.9)*th;
  /* heel, thumb muscle, slightly hollow palm, arched knuckles */const tx=-q*X;if(tx>0){const m=Math.exp(-((u-.32)**2)/.035)*tx/.06;X+=-q*.012*m;if(Z>0)Z+=.014*m}if(Z>0)Z-=.009*Math.exp(-(X*X)/.0012-((u-.6)**2)/.05);if(Z<0)Z-=.005*Math.exp(-((u-.8)**2)/.03);const Y2=Y-.1*X*X/.073*(u>.5?1:0)*.9;a.setXYZ(i,X,Y2,Z)}
  g.computeVertexNormals();return g})());
const LEN=[.105,.117,.107,.084],RAD=[.0218,.0228,.0215,.0188];
export class Hand{
 constructor(h,q,skin,nail){this.q=q;this.h=h;mesh(palm(q),skin,{to:h,ink:.72});sph(.039,skin,{to:h,ink:0,p:[0,-.004,0]});
  this.F=[0,1,2,3].map(()=>new Tube(skin,4,{to:h,ink:.55,seg:10,bend:4}));this.Th=new Tube(skin,4,{to:h,ink:.55,seg:10,bend:4});
  this.nl=[0,1,2,3,4].map(()=>{const n=sph(.0125,nail,{to:h,cast:false,seg:12});n.scale.set(1,1.25,.38);return n});this.M=new T.Matrix4()}
 nail(i,a,b,back,r){const y=V().subVectors(b,a).normalize(),z=V().copy(back).addScaledVector(y,-back.dot(y)).normalize(),x=V().crossVectors(y,z);const n=this.nl[i];this.M.makeBasis(x,y,z);n.quaternion.setFromRotationMatrix(this.M);n.position.copy(b).addScaledVector(z,r*.86).addScaledVector(y,-r*.05);const s=r/.0215;n.scale.set(s,s*1.25,s*.38)}
 set(c){const q=this.q;const X=V(1,0,0);
  for(let i=0;i<4;i++){const cu=Math.max(-.06,c[i]),a1=1.4*cu,a2=a1+1.8*cu+.05,a3=a2+1.05*cu+.03,s=-q*(1.35-i)*-1*-.15*c[4],L=LEN[i];const bx=-q*(.0535-.0355*i),by=[.108,.115,.111,.099][i];const J=[V(bx,by-.012,-.001)];let p=V(bx,by,-.001);J[0]=p.clone();[[a1,.46],[a2,.3],[a3,.24]].forEach(([a,l])=>{p=p.clone().add(V(Math.sin(s)*Math.cos(Math.min(a,1.5)),Math.cos(a)*Math.cos(s),Math.sin(a)).multiplyScalar(L*l*1.0));J.push(p)});
   const r=RAD[i];this.F[i].set(J,[r*1.08,r*1.07,r*1.0,r*.86],[r*.97,r*.93,r*.93],X);this.nail(i,J[2],J[3],V(0,Math.sin(a3),-Math.cos(a3)),r*.88)}
  const t=clamp(c[5]);const D=(a,b)=>V(-q*lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)).normalize();const p0=V(-q*.034,.02,.01),p1=p0.clone().addScaledVector(D([.78,.62,.12],[.42,.62,.66]),.06),p2=p1.clone().addScaledVector(D([.62,.78,.12],[-.35,.75,.55]),.046),p3=p2.clone().addScaledVector(D([.42,.9,.1],[-.85,.5,.12]),.036);
  this.Th.set([p0,p1,p2,p3],[.029,.0262,.0248,.0208],[.0275,.0235,.0235],X);this.nail(4,p2,p3,V(-q*lerp(.35,.2,t),0,lerp(-1,1,t)).normalize().addScaledVector(V(-q,0,0),lerp(.9,.3,t)),.0215)}}
