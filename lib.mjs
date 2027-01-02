import {createCanvas} from '@napi-rs/canvas'
export const W=2560,H=1440
export let g=null,cv=null
let sd=7
export const R=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296}
export const rr=(a,b)=>a+(b-a)*R(), pick=a=>a[Math.floor(R()*a.length)]
export const st={ink:'#1c1014'}
export const cam={f:1400,h:1.7,hy:700,cx:1280}
export function nuevo(seed,ink){sd=seed;st.ink=ink||'#1c1014';cv=createCanvas(W,H);g=cv.getContext('2d');g.lineJoin='round';g.lineCap='round';LG.length=0;return g}
export function conLienzo(c,fn){const a=g,b=cv;cv=c;g=c.getContext('2d');g.lineJoin='round';g.lineCap='round';fn();g=a;cv=b}
const hx=c=>{const n=parseInt(c.slice(1),16);return[n>>16,n>>8&255,n&255]}
const th=a=>'#'+a.map(v=>Math.max(0,Math.min(255,Math.round(v))).toString(16).padStart(2,'0')).join('')
export const mix=(a,b,t)=>{a=hx(a);b=hx(b);return th(a.map((v,i)=>v+(b[i]-v)*t))}
export const dk=(c,t=.25)=>mix(c,'#1a0a28',t), lt=(c,t=.25)=>mix(c,'#fff2cf',t)
export const al=(c,a)=>{const[r,g,b]=hx(c);return`rgba(${r},${g},${b},${a})`}
export const lerp=(a,b,t)=>a+(b-a)*t, L2=(a,b,t)=>[lerp(a[0],b[0],t),lerp(a[1],b[1],t)]
// ---- trazo
export function ruta(p,c=true){g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));if(c)g.closePath()}
function wob(p,c,k){const o=[];const n=p.length;for(let i=0;i<(c?n:n-1);i++){const a=p[i],b=p[(i+1)%n],d=Math.hypot(b[0]-a[0],b[1]-a[1]);o.push(a);const m=d>70?Math.min(6,Math.floor(d/70)):0;for(let j=1;j<=m;j++){const q=L2(a,b,j/(m+1));o.push([q[0]+rr(-k,k),q[1]+rr(-k,k)])}}if(!c)o.push(p[n-1]);return o}
export function poly(p,f,lw=4,col){const q=wob(p,true,lw*.22);ruta(q);if(f){g.fillStyle=f;g.fill()}if(lw){g.strokeStyle=col||st.ink;g.lineWidth=lw;g.stroke()}}
export function line(p,lw=3,col){ruta(wob(p,false,lw*.22),false);g.strokeStyle=col||st.ink;g.lineWidth=lw;g.stroke()}
export function hueco(out,holes,f,lw=4){g.beginPath();for(const p of[out,...holes]){p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath()}g.fillStyle=f;g.fill('evenodd');g.strokeStyle=st.ink;g.lineWidth=lw;g.stroke()}
export function clip(p,fn){g.save();ruta(p);g.clip();fn();g.restore()}
export const ell=(x,y,rx,ry=rx,a0=0,a1=Math.PI*2,n=40)=>Array.from({length:n+1},(_,i)=>{const a=a0+(a1-a0)*i/n;return[x+Math.cos(a)*rx,y+Math.sin(a)*ry]})
export const lin=(x0,y0,x1,y1,...s)=>{const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach((c,i)=>Array.isArray(c)?q.addColorStop(c[0],c[1]):q.addColorStop(i/(s.length-1),c));return q}
export const rad=(x,y,r0,r1,...s)=>{const q=g.createRadialGradient(x,y,r0,x,y,r1);s.forEach((c,i)=>Array.isArray(c)?q.addColorStop(c[0],c[1]):q.addColorStop(i/(s.length-1),c));return q}
export function capa(op,fill,a=1,x=0,y=0,w=W,h=H){g.save();g.globalCompositeOperation=op;g.globalAlpha=a;g.fillStyle=fill;g.fillRect(x,y,w,h);g.restore()}
// ---- luces (se pintan al final)
export const LG=[];const GS={}
function gs(c){if(!GS[c]){const k=createCanvas(256,256),q=k.getContext('2d'),r=q.createRadialGradient(128,128,0,128,128,128);r.addColorStop(0,al(c,.95));r.addColorStop(.12,al(c,.55));r.addColorStop(.35,al(c,.2));r.addColorStop(.7,al(c,.05));r.addColorStop(1,al(c,0));q.fillStyle=r;q.fillRect(0,0,256,256);GS[c]=k}return GS[c]}
export const luz=(x,y,r,c='#ffb347',a=.6)=>LG.push([x,y,r,c,a])
export function luces(){g.save();g.globalCompositeOperation='screen';for(const[x,y,r,c,a]of LG){g.globalAlpha=a;g.drawImage(gs(c),x-r,y-r,r*2,r*2)}g.restore();LG.length=0}
export function bomb(x,y,r,c='#ffd98a',a=.8){LG.push([x,y,r*5.5,c,a*.75]);LG.push([x,y,r*1.7,'#fff8e0',1]);g.fillStyle='#fff3cc';g.beginPath();g.arc(x,y,r,0,7);g.fill()}
// ---- 3D
export const pr=(x,y,z)=>[cam.cx+cam.f*x/z,cam.hy-cam.f*(y-cam.h)/z]
export const lwz=s=>Math.max(1.7,Math.min(6,1.5+s*.018))
export function muro(x0,z0,x1,z1){const L=Math.hypot(x1-x0,z1-z0),dx=(x1-x0)/L,dz=(z1-z0)/L;let nx=-dz,nz=dx;const mx=(x0+x1)/2,mz=(z0+z1)/2;if(nx*-mx+nz*-mz<0){nx=-nx;nz=-nz}
 const p3=(u,v,d=0)=>[x0+dx*u+nx*d,v,z0+dz*u+nz*d]
 const M={L,p3,p:(u,v,d=0)=>pr(...p3(u,v,d)),s:(u,d=0)=>cam.f/p3(u,0,d)[2],dx,dz,nx,nz}
 M.q=(u0,v0,u1,v1,d=0)=>[M.p(u0,v0,d),M.p(u1,v0,d),M.p(u1,v1,d),M.p(u0,v1,d)];M.lw=(u,d=0)=>lwz(M.s(u,d));M.m=(pts,d=0)=>pts.map(q=>M.p(q[0],q[1],d));return M}
export function rect(M,u0,v0,u1,v1,f,d=0,k=1){poly(M.q(u0,v0,u1,v1,d),f,k?M.lw((u0+u1)/2,d)*k:0)}
export function box(M,u0,v0,u1,v1,d0,d1,c,o={}){const lw=M.lw((u0+u1)/2,d1)*(o.k||1),C=[0,cam.h,0];
 const F=[[[u0,v1,d0],[u1,v1,d0],[u1,v1,d1],[u0,v1,d1],0,1,0,o.top||lt(c,.28)],[[u0,v0,d0],[u1,v0,d0],[u1,v0,d1],[u0,v0,d1],0,-1,0,dk(c,.42)],[[u0,v0,d0],[u0,v1,d0],[u0,v1,d1],[u0,v0,d1],-1,0,0,dk(c,.24)],[[u1,v0,d0],[u1,v1,d0],[u1,v1,d1],[u1,v0,d1],1,0,0,dk(c,.24)],[[u0,v0,d1],[u1,v0,d1],[u1,v1,d1],[u0,v1,d1],0,0,1,c]]
 for(const[a,b,e,h,U,V,D,col]of F){const q=M.p3(...a),n=[M.dx*U+M.nx*D,V,M.dz*U+M.nz*D];if((C[0]-q[0])*n[0]+(C[1]-q[1])*n[1]+(C[2]-q[2])*n[2]<=0)continue;poly([a,b,e,h].map(w=>M.p(...w)),col,lw)}}
// arco polilobulado en coordenadas (u,v)
export function arco(u0,v0,u1,vs,va,n=4,b=.34){const c=(u0+u1)/2,w=(u1-u0)/2,h=va-vs,nod=[];for(let i=0;i<=n;i++){const a=i/n*Math.PI/2;nod.push([c-w*Math.cos(a)*(1-.0*i),vs+h*.9*Math.pow(Math.sin(a),.85)])}nod[n]=[c,va]
 const L=[[u0,v0]];for(let i=0;i<n;i++){const a=nod[i],e=nod[i+1],dx=e[0]-a[0],dy=e[1]-a[1];for(let k=0;k<8;k++){const t=k/8,s=Math.sin(t*Math.PI)*b*(n===1?.3:1);L.push([a[0]+dx*t-dy*s,a[1]+dy*t+dx*s])}}L.push(nod[n]);const Rr=L.slice(0,-1).reverse().map(q=>[2*c-q[0],q[1]]);return[...L,...Rr]}
export const medio=(u0,v0,u1,vs,k=1)=>[[u0,v0],...ell((u0+u1)/2,vs,(u1-u0)/2,(u1-u0)/2*k,Math.PI,0,20).map(q=>q),[u1,v0]]
// ---- torno
export function suave(p,k=6){const o=[];for(let i=0;i<p.length-1;i++){const a=p[Math.max(0,i-1)],b=p[i],c=p[i+1],d=p[Math.min(p.length-1,i+2)];for(let j=0;j<k;j++){const t=j/k,t2=t*t,t3=t2*t;o.push([0,1].map(m=>.5*(2*b[m]+(c[m]-a[m])*t+(2*a[m]-5*b[m]+4*c[m]-d[m])*t2+(3*b[m]-a[m]-3*c[m]+d[m])*t3)))}}o.push(p[p.length-1]);return o}
export function torno(x,y,s,prof,c,o={}){const t=o.tilt??.16,lw=o.lw??Math.max(1.6,Math.min(5,1.2+s*.02)),P=o.recto?prof:suave(prof),r0=P[0][0],e=P[P.length-1]
 const pts=[...P.map(q=>[x-q[0]*s,y-q[1]*s]),...P.slice().reverse().map(q=>[x+q[0]*s,y-q[1]*s]),...ell(x,y,r0*s,r0*s*t,0,Math.PI,12)]
 ruta(pts);g.fillStyle=c;g.fill();clip(pts,()=>{g.fillStyle=al(o.sh||dk(c,.45),.62);ruta([...P.map(q=>[x+q[0]*s*.42,y-q[1]*s]),...P.slice().reverse().map(q=>[x+q[0]*s*1.1,y-q[1]*s]),[x+r0*s,y+r0*s*t*1.3],[x+r0*s*.4,y+r0*s*t*1.3]]);g.fill()
  g.fillStyle=al(lt(c,.6),.65);ruta([...P.map(q=>[x-q[0]*s*.76,y-q[1]*s]),...P.slice().reverse().map(q=>[x-q[0]*s*.56,y-q[1]*s])]);g.fill()
  for(const h of o.band||[]){const q=P.reduce((a,b)=>Math.abs(b[1]-h)<Math.abs(a[1]-h)?b:a);line(ell(x,y-h*s,q[0]*s,q[0]*s*t,0,Math.PI,12),lw*.7)}})
 ruta(pts);g.strokeStyle=st.ink;g.lineWidth=lw;g.stroke()
 if(o.top)poly(ell(x,y-e[1]*s,e[0]*s,e[0]*s*t),o.top,lw);return{x,y:y-e[1]*s,r:e[0]*s,ry:e[0]*s*t}}
// ---- flores
const FS={}
function flor(c,t){const k=c+t;if(FS[k])return FS[k];const S=112,K=createCanvas(S,S);const a0=sd;conLienzo(K,()=>{const m=S/2
  const ring=(r,n,f,lw,ph)=>{const p=[];for(let i=0;i<=n*6;i++){const a=i/(n*6)*Math.PI*2+ph,q=r*(1+.1*Math.abs(Math.sin(a*n/2))*1.6-.06);p.push([m+Math.cos(a)*q,m+Math.sin(a)*q])}poly(p,f,lw,lw>4?st.ink:dk(c,.5))}
  if(t===0){ring(46,11,c,6,0);ring(35,9,lt(c,.16),3.2,.4);ring(24,8,c,3,.9);ring(13,6,dk(c,.16),3,.2);g.fillStyle=al('#ffffff',.25);ruta(ell(m-14,m-18,13,8));g.fill()}
  else if(t===1){ring(45,6,c,6,.3);g.strokeStyle=dk(c,.5);g.lineWidth=3.5;for(let j=0;j<4;j++){g.beginPath();g.arc(m+rr(-3,3),m+rr(-3,3),35-j*9,j*1.7,j*1.7+4.3);g.stroke()}g.fillStyle=al('#ffffff',.28);ruta(ell(m-13,m-20,15,7));g.fill()}
  else{for(let i=0;i<5;i++){const a=i*1.2566-1.57;poly(ell(m+Math.cos(a)*25,m+Math.sin(a)*25,20),i%2?c:lt(c,.12),5)}poly(ell(m,m,11),'#ffc62e',3.5)}
 });sd=a0;return FS[k]=K}
export const MAR=['#ff9a1f','#ffb52b','#ff7f16','#ffc93a'],ROS=['#f0468a','#ff7fae','#d92c6e','#ffd9e6','#ffe9d6']
export function fl(x,y,r,c,t=0){g.save();g.translate(x,y);g.rotate(rr(0,6.28));const k=r*1.15;g.drawImage(flor(c,t),-k,-k,2*k,2*k);g.restore()}
export function hoja(x,y,l,a,c='#3f8f3a',lw=2.4){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(l*.5,-l*.32,l,0);g.quadraticCurveTo(l*.5,l*.32,0,0);g.fillStyle=c;g.fill();g.strokeStyle=st.ink;g.lineWidth=lw;g.stroke();g.beginPath();g.moveTo(l*.1,0);g.lineTo(l*.85,0);g.lineWidth=lw*.5;g.stroke();g.restore()}
export const cat=(a,b,s,n=40)=>Array.from({length:n+1},(_,i)=>{const t=i/n;return[lerp(a[0],b[0],t),lerp(a[1],b[1],t)+s*4*t*(1-t)]})
export function camino(p,sp){const o=[];let ac=0;for(let i=1;i<p.length;i++){const a=p[i-1],b=p[i],d=Math.hypot(b[0]-a[0],b[1]-a[1]);let k=sp-ac;while(k<=d){o.push(L2(a,b,k/d));k+=sp}ac=(ac+d)%sp}return o}
export function guir(p,r,cs=MAR,t=0){const q=camino(p,r*1.25);q.forEach((w,i)=>fl(w[0]+rr(-1,1)*r*.12,w[1]+rr(-1,1)*r*.12,r*rr(.92,1.08),cs[Math.floor(i/3)%cs.length],t))}
export function tira(x,y,l,r,cs=MAR,o={}){line([[x,y],[x+(o.dx||0),y+l]],Math.max(1.3,r*.14));guir([[x,y],[x+(o.dx||0),y+l]],r,cs,0);const ex=x+(o.dx||0),ey=y+l+r*.6;if(o.fin!==0){for(const a of[1.1,2.04,1.57])hoja(ex,ey,r*2.1,a,'#4d9a3c',Math.max(1.2,r*.14));fl(ex,ey,r*1.15,o.cf||'#e0307a',1)}}
// ---- telas: L(t) y R(t) son los bordes
export function tela(A,B,n,c,o={}){const s=o.st||26,lw=o.lw||4,pt=(t,k)=>L2(A(t),B(t),k),col=(k0,k1,t0=0,t1=1)=>{const a=[],b=[];for(let i=0;i<=s;i++){const t=lerp(t0,t1,i/s);a.push(pt(t,k0));b.push(pt(t,k1))}return[...a,...b.reverse()]}
 const all=col(0,1);ruta(all);g.fillStyle=c;g.fill();for(let i=0;i<n;i++){const w=1/n,j=rr(-.12,.12)*w;g.fillStyle=al(dk(c,.42),.6);ruta(col(Math.max(0,i*w+j),i*w+w*.36+j));g.fill();g.fillStyle=al(lt(c,.5),.55);ruta(col(i*w+w*.56,i*w+w*.74));g.fill()}
 for(let i=1;i<n;i++){const k=i/n+rr(-.1,.1)/n,t0=rr(0,.25),t1=rr(.65,1),p=[];for(let j=0;j<=s;j++)p.push(pt(lerp(t0,t1,j/s),k));line(p,lw*.55)}
 ruta(all);g.strokeStyle=st.ink;g.lineWidth=lw;g.stroke()
 if(o.trim){for(const E of o.trim===2?[A,B]:[B]){const p=[];for(let i=0;i<=s;i++)p.push(E(i/s));line(p,lw*3);line(p,lw*1.5,'#f5c542')}}}
export const swag=(a,b,s0,s1,n,c,o)=>tela(t=>{const q=L2(a,b,t);return[q[0],q[1]+s0*4*t*(1-t)]},t=>{const q=L2(a,b,t);return[q[0],q[1]+6+s1*4*t*(1-t)]},n,c,o)
// cortina recogida: cae de [x0,x1] en y0, se ata en (xt,yt) y cuelga hasta y1. m = función opcional de mapeo
export function cortina(x0,x1,y0,xt,yt,y1,wt,c,o={}){const m=o.m||((x,y)=>[x,y]),s=x0<x1?1:1,f=(xa,lado)=>t=>{const T=.62;if(t<T){const k=t/T,e=Math.pow(k,lado?1.9:1.1);return m(lerp(xa,xt+(lado?wt/2:-wt/2)*s,lado===o.ext?k*k*(3-2*k):e),lerp(y0,yt,k))}const k=(t-T)/(1-T);return m(xt+(lado?1:-1)*lerp(wt/2,wt*.95,Math.sqrt(k)),lerp(yt,y1,k))};tela(f(x0,0),f(x1,1),o.n||7,c,o);const a=m(xt-wt*.62,yt),b=m(xt+wt*.62,yt);line([a,b],(o.lw||4)*4.4);line([a,b],(o.lw||4)*2.6,'#f5c542')}
// ---- luces colgadas
export function guirluz(p,sp,r,c='#ffd98a',lw=2){line(p,lw,dk('#3a2a30',.3));camino(p,sp).forEach(q=>bomb(q[0],q[1]+r*1.2,r*rr(.85,1.15),typeof c==='string'?c:pick(c)))}
export function farol(x,y,s,c='#e88f1c',o={}){const lw=Math.max(1.8,s*.045);if(o.cad)line([[x,y-o.cad],[x,y-s*.95]],lw);const B=o.metal||'#b9822c'
 poly([[x-s*.12,y-s*.95],[x+s*.12,y-s*.95],[x+s*.5,y-s*.5],[x-s*.5,y-s*.5]],B,lw);const q=[[x-s*.5,y-s*.5],[x+s*.5,y-s*.5],[x+s*.42,y+s*.35],[x+s*.16,y+s*.6],[x-s*.16,y+s*.6],[x-s*.42,y+s*.35]];poly(q,c,lw)
 clip(q,()=>{g.fillStyle=rad(x,y,0,s*.55,'#fff6c8',al(lt(c,.55),.9),al(c,0));g.fillRect(x-s,y-s,2*s,2*s)});for(const k of[-.17,.17])line([[x+s*k*1.1,y-s*.5],[x+s*k,y+s*.58]],lw*.8);line([[x-s*.5,y-s*.5],[x+s*.5,y-s*.5]],lw*1.8);line([[x-s*.43,y+s*.33],[x+s*.43,y+s*.33]],lw);for(let i=-1;i<2;i++)poly(arco(i*.3-.1,-.12,i*.3+.1,.1,.32,2).map(a=>[x+a[0]*s,y-a[1]*s]),al('#fff6c8',.5),lw*.5);poly(ell(x,y+s*.68,s*.09),B,lw);if(o.borla!==0)line([[x,y+s*.76],[x,y+s*1.05]],lw*1.6,'#d92c6e');luz(x,y,s*3.1,lt(c,.15),.62)}
export function arana(x,y,s,o={}){const lw=Math.max(2,s*.016),Au='#e8b23a';if(o.cad)for(let k=y-o.cad;k<y-s*.95;k+=s*.07)poly(ell(x,k,s*.018,s*.036,0,6.283,8),Au,lw*.7)
 const tier=(ty,rx,n,dr)=>{const pts=[];for(let i=0;i<n;i++){const a=(i+.5)/n*Math.PI*2;pts.push([x+Math.cos(a)*rx,ty+Math.sin(a)*rx*.2,Math.sin(a)])}pts.sort((a,b)=>a[2]-b[2]);for(const[px,py,z]of pts){const mx=(x+px)/2;const c=[];for(let i=0;i<=14;i++){const t=i/14;c.push([lerp(x,px,t),ty-s*.08+Math.sin(t*Math.PI*1.1)*s*.13+(py-ty+s*.05)*t])}line(c,lw*3.4);line(c,lw*1.8,z<0?dk(Au,.25):Au);poly([[px-s*.05,py-s*.03],[px+s*.05,py-s*.03],[px+s*.025,py+s*.02],[px-s*.025,py+s*.02]],Au,lw);poly([[px-s*.016,py-s*.13],[px+s*.016,py-s*.13],[px+s*.016,py-s*.03],[px-s*.016,py-s*.03]],'#fff4dc',lw*.8);g.beginPath();g.moveTo(px,py-s*.21);g.quadraticCurveTo(px+s*.035,py-s*.14,px,py-s*.13);g.quadraticCurveTo(px-s*.035,py-s*.14,px,py-s*.21);g.fillStyle='#fff3b8';g.fill();luz(px,py-s*.16,s*.26,'#ffc766',.75);gota(px,py+s*.06,s*.035)}
  for(let i=0;i<n;i++){const a=(i+.5)/n*6.283,b=(i+1.5)/n*6.283;if(Math.sin(a)+Math.sin(b)<-.9)continue;camino(cat([x+Math.cos(a)*rx,ty+Math.sin(a)*rx*.2],[x+Math.cos(b)*rx,ty+Math.sin(b)*rx*.2],dr),s*.045).forEach(q=>gota(q[0],q[1],s*.017))}}
 const gota=(a,b,r)=>{poly([[a,b-r*1.3],[a+r*.8,b],[a,b+r*1.5],[a-r*.8,b]],'#fff1d4',lw*.55);}
 torno(x,y+s*.25,s,[[.05,0],[.11,.08],[.05,.2],[.07,.38],[.15,.5],[.06,.62],[.04,.85],[.1,.95],[.03,1.2]],Au,{band:[.5,.95]})
 tier(y-s*.45,s*.42,8,s*.12);tier(y,s*.82,12,s*.16);for(let i=0;i<9;i++){const a=i/8*Math.PI;camino(cat([x+Math.cos(a)*s*.45,y+Math.sin(a)*s*.06],[x,y+s*.42],s*.05),s*.05).forEach(q=>gota(q[0],q[1],s*.017))}poly(ell(x,y+s*.46,s*.055),'#fff1d4',lw);luz(x,y-s*.1,s*2.1,'#ffb552',.55)}
// ---- suelo
export const gp=(x,z)=>pr(x,0,z)
export function suelo(z0,z1,xm,fn){for(let z=z1;z>z0;z--)for(let x=-xm;x<xm;x++)fn(x,z)}
export function sombra(x,y,rx,ry,a=.4,c='#180820'){g.save();g.translate(x,y);g.scale(1,ry/rx);g.fillStyle=rad(0,0,0,rx,al(c,a),[.6,al(c,a*.7)],al(c,0));g.fillRect(-rx,-rx,2*rx,2*rx);g.restore()}
export function reflejo(y0,a,blur=5,k=1,h=H){const c=createCanvas(W,H),q=c.getContext('2d');q.filter=`blur(${blur}px)`;q.translate(0,y0);q.scale(1,-k);q.drawImage(cv,0,-y0);q.setTransform(1,0,0,1,0,0);q.filter='none';q.globalCompositeOperation='destination-in';const m=q.createLinearGradient(0,y0,0,h);m.addColorStop(0,`rgba(0,0,0,${a})`);m.addColorStop(1,`rgba(0,0,0,${a*.15})`);q.fillStyle=m;q.fillRect(0,0,W,H);q.clearRect(0,0,W,y0);return c}
export function vineta(a=.5,c='#12061e'){capa('multiply',rad(W/2,H*.5,H*.55,W*.66,'#ffffff',mix('#ffffff',c,a)))}
export function estrellas(n,y1){for(let i=0;i<n;i++){const x=rr(0,W),y=rr(0,y1),r=Math.pow(R(),3)*3+1;g.fillStyle=al(pick(['#ffffff','#fff0cc','#d6e4ff']),rr(.55,1));ruta(ell(x,y,r,r,0,6.283,8));g.fill();if(r>3.1){luz(x,y,26,'#cfe0ff',.5);line([[x-9,y],[x+9,y]],1.3,'#ffffff');line([[x,y-9],[x,y+9]],1.3,'#ffffff')}}}
// nube con festones: borde inferior
export function nube(pts,c,lw=0){g.beginPath();g.moveTo(pts[0][0],-20);g.lineTo(...pts[0]);for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i],r=Math.hypot(b[0]-a[0],b[1]-a[1])/2;const an=Math.atan2(b[1]-a[1],b[0]-a[0]);g.ellipse((a[0]+b[0])/2,(a[1]+b[1])/2,r,r*.62,an,Math.PI,0,true)}g.lineTo(pts[pts.length-1][0],-20);g.closePath();g.fillStyle=c;g.fill();if(lw){g.strokeStyle=st.ink;g.lineWidth=lw;g.stroke()}}
export function mata(x,y,r,c='#3c7d3a',o={}){const p=[],n=o.n||11;for(let i=0;i<=n*5;i++){const a=i/(n*5)*Math.PI*2,q=r*(.86+.2*Math.abs(Math.sin(a*n/2)))*(1+.08*Math.sin(a*3+x));p.push([x+Math.cos(a)*q,y+Math.sin(a)*q*(o.k||.85)])}poly(p,c,Math.max(2,r*.045));clip(p,()=>{g.fillStyle=al(dk(c,.5),.5);ruta(ell(x+r*.25,y+r*.5,r*1.1,r*.6));g.fill();for(let i=0;i<r*.35;i++){const a=rr(0,6.28),q=r*Math.sqrt(R())*.85;hoja(x+Math.cos(a)*q,y+Math.sin(a)*q*.85,r*.22,rr(-2.6,-.5),pick([c,lt(c,.18),dk(c,.15)]),Math.max(1,r*.018))}});if(o.fl)for(let i=0;i<(o.nf||12);i++){const a=rr(0,6.28),q=r*Math.sqrt(R())*.85;fl(x+Math.cos(a)*q,y+Math.sin(a)*q*.8,r*.14,pick(o.fl),1)}}
export function maceta(x,y,s,c='#c8643a',o={}){sombra(x,y,s*.75,s*.2,.45);torno(x,y,s,[[.3,0],[.42,.5],[.46,.55],[.5,.56],[.5,.7]],c,{recto:1,top:'#4a2c22',band:[.55]});if(o.tipo==='palma'){for(let i=0;i<11;i++){const a=-Math.PI/2+(i-5)*.27,l=s*rr(1.1,1.5),p=[];for(let j=0;j<=10;j++){const t=j/10;p.push([x+Math.cos(a)*l*t,y-s*.68+Math.sin(a)*l*t+t*t*l*.35*Math.abs(Math.cos(a))])}const w=s*.1,N=p.map((v,j)=>{const A=p[Math.max(0,j-1)],B=p[Math.min(10,j+1)],d=Math.hypot(B[0]-A[0],B[1]-A[1])||1;return[-(B[1]-A[1])/d,(B[0]-A[0])/d]}),q=p.map((v,j)=>[v[0]-N[j][0]*w*Math.sin(j/10*Math.PI),v[1]-N[j][1]*w*Math.sin(j/10*Math.PI)]),b=p.map((v,j)=>[v[0]+N[j][0]*w*Math.sin(j/10*Math.PI),v[1]+N[j][1]*w*Math.sin(j/10*Math.PI)]).reverse();poly([...q,...b],pick(['#3f8a3c','#56a144','#2f7038']),Math.max(1.6,s*.02));line(p,1.4)}}else mata(x,y-s*.98,s*(o.r||.55),o.v||'#3c7d3a',{fl:o.fl,nf:14})}
// diya: lamparita de barro
export function diya(x,y,s,o={}){const c=o.c||'#c4602c',lw=Math.max(1.3,s*.07);sombra(x,y+s*.12,s*1.05,s*.3,.5);poly([...ell(x,y-s*.3,s*.8,s*.12,Math.PI,0,10).reverse(),...ell(x,y-s*.3,s*.8,s*.62,0,Math.PI,14)].map(q=>q),c,lw);poly(ell(x,y-s*.32,s*.8,s*.2),dk(c,.2),lw);poly(ell(x,y-s*.3,s*.6,s*.12),'#ffb52e',0);for(let i=-2;i<3;i++){g.fillStyle='#ffe08a';ruta(ell(x+i*s*.25,y-s*.05+Math.abs(i)*-s*.05,s*.06,s*.06,0,6.3,7));g.fill()}
 const fx=x,fy=y-s*.34;for(const[k,col]of[[1,'#ff8a1f'],[.68,'#ffd24a'],[.38,'#fffbe0']]){g.beginPath();g.moveTo(fx,fy-s*1.15*k);g.bezierCurveTo(fx+s*.42*k,fy-s*.45*k,fx+s*.3*k,fy,fx,fy);g.bezierCurveTo(fx-s*.3*k,fy,fx-s*.42*k,fy-s*.45*k,fx,fy-s*1.15*k);g.fillStyle=col;g.fill();if(k===1){g.strokeStyle='#a33c10';g.lineWidth=lw*.7;g.stroke()}}luz(fx,fy-s*.4,s*4.6,'#ff9d33',.62);luz(fx,fy-s*.4,s*1.5,'#ffe9a8',.7)}
// columna labrada con mapeo de muro
export function columna(M,u,w,v0,v1,c,o={}){const s=M.s(u,o.d||0),p=M.p(u,v0,o.d||0),h=v1-v0;torno(p[0],p[1],s,[[w*.95,0],[w*.95,.22],[w*.8,.25],[w*.72,.34],[w*.9,.42],[w*.9,.5],[w*.6,.56],[w*.55,h*.5],[w*.6,h*.5+.02],[w*.6,h*.5+.14],[w*.54,h*.5+.16],[w*.5,h-.52],[w*.72,h-.44],[w*.72,h-.36],[w*.6,h-.32],[w*1.02,h-.14],[w*1.02,h]],c,{recto:1,tilt:.1,band:[.22,.42,.5,h*.5+.02,h*.5+.14,h-.44,h-.36,h-.14]})
 const lw=Math.max(1,s*.009);for(const k of[-.34,-.12,.1,.32]){line([[p[0]+k*w*s,p[1]-s*.62],[p[0]+k*w*s*.95,p[1]-s*(h*.5-.06)]],lw);line([[p[0]+k*w*s,p[1]-s*(h*.5+.24)],[p[0]+k*w*s*.9,p[1]-s*(h-.6)]],lw)}
 for(const k of[-.6,-.2,.2,.6]){poly(arco(-.15,0,.15,.06,.2,1).map(q=>[p[0]+(k*w*.9+q[0]*w*.9)*s,p[1]-(h-.32+q[1]*.9)*s]),lt(c,.25),lw)}}
// friso con florones
export function friso(M,u0,u1,v0,v1,d,c,c2,sp=.34){rect(M,u0,v0,u1,v1,c,d);const n=Math.max(1,Math.round((u1-u0)/sp)),w=(u1-u0)/n,h=v1-v0,vm=(v0+v1)/2;for(let i=0;i<n;i++){const u=u0+w*(i+.5),l=M.lw(u,d)*.45;poly(M.m([[u-w*.4,vm],[u-w*.1,vm+h*.12],[u,vm+h*.38],[u+w*.1,vm+h*.12],[u+w*.4,vm],[u+w*.1,vm-h*.12],[u,vm-h*.38],[u-w*.1,vm-h*.12]],d),c2,l);poly(M.m(ell(u,vm,w*.1,h*.1,0,6.283,8),d),c,l*.8)}}
export function ladrillos(M,u0,v0,u1,v1,n,c){for(let i=0;i<n;i++){const u=rr(u0,u1),v=rr(v0,v1),l=M.lw(u)*.45;for(let r=0;r<Math.ceil(rr(1,4));r++){const o=rr(-.15,.15),a=u+o,b=u+o+rr(.25,.6),y=v+r*.11;if(b>u1||y>v1)continue;line([M.p(a,y),M.p(b,y)],l,c);if(R()<.7){const m=lerp(a,b,.5);line([M.p(m,y),M.p(m,y+.11)],l,c)}}}}
export async function guarda(f){const fs=await import('fs');fs.writeFileSync(f,await cv.encode('jpeg',92))}
