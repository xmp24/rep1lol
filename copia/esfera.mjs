// ESFERA: planeta de dibujos (vectorial) + países de un reparto (muestreo por píxel: bandera plana y contorno grueso)
import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
import * as N from './nucleo.mjs';const{createCanvas,loadImage,Path2D,INK,clamp,lerp,seg,eo,eio,back,rnd}=N;
const D=path.dirname(fileURLToPath(import.meta.url))+'/';
export const SIL=JSON.parse(fs.readFileSync(D+'dat/sil.json'));
export const RK={pluto:1188.3,europa:1560.8,moon:1737.4,mercury:2439.7,titan:2574.7,mars:3389.5,venus:6051.8,earth:6371};
// ---------- banderas 4x3 en tres tamaños
const FL={};const fdir=fs.existsSync(D+'banderas43')?D+'banderas43/':D+'node_modules/flag-icons/flags/4x3/';
export async function bandera(k){if(FL[k])return FL[k];const c=k.toLowerCase();let f;const p=fdir+c+'.svg';if(!fs.existsSync(p)){f=null}else{let s=fs.readFileSync(p,'utf8').replace('<svg ','<svg width="1024" height="768" ');f=await loadImage(Buffer.from(s))}
 const o={t:[]};for(const w of[1024,256,64]){const h=w*.75,cv=createCanvas(w,h),q=cv.getContext('2d');q.fillStyle=c=='np'?'#dc143c':'#fff';q.fillRect(0,0,w,h);if(f){q.imageSmoothingQuality='high';if(c=='np'){q.fillStyle='#dc143c';q.fillRect(0,0,w,h);q.drawImage(f,w*.1,0,w*.8,h)}else q.drawImage(f,0,0,w,h)}const d=q.getImageData(0,0,w,h).data;o.t.push({w,h,d});if(w==1024)o.cv=cv;if(w==64){let r=0,g=0,b=0;for(let i=0;i<d.length;i+=4){r+=d[i];g+=d[i+1];b+=d[i+2]}const n=d.length/4;o.m=[r/n,g/n,b/n].map(v=>Math.round(v*.72))}}
 o.piel=`rgb(${o.m.join(',')})`;return FL[k]=o}
// ---------- repartos
const PK={};let COLA=[];
export async function pack(n){if(PK[n])return PK[n];const J=JSON.parse(fs.readFileSync(D+'dat/'+n+'.json'));const rd=async(f)=>{const im=await loadImage(fs.readFileSync(D+'dat/'+f)),W=im.width,H=im.height,o=new Uint8Array(W*H),B=512;const cv=createCanvas(W,B),q=cv.getContext('2d',{willReadFrequently:true});for(let y=0;y<H;y+=B){q.clearRect(0,0,W,B);q.drawImage(im,0,-y);const d=q.getImageData(0,0,W,Math.min(B,H-y)).data;for(let i=0,j=y*W;i<d.length;i+=4)o[j++]=d[i]}return{o,W,H}};
 const a=await rd(n+'_id.png'),b=await rd(n+'_d.png');const P={n,m:J.m,R:J.R,id:a.o,W:a.W,H:a.H,ds:b.o,dw:b.W,dh:b.H,P:J.P,by:{},idx:new Array(256).fill(null)};for(const c of J.P){P.by[c.k]=c;P.idx[c.id]=c;const w=c.bb[2]-c.bb[0],h=c.bb[3]-c.bb[1],q=Math.max(w/4,h/3);c.q=q;c.fx=(c.bb[0]+c.bb[2])/2;c.fy=(c.bb[1]+c.bb[3])/2;await bandera(c.k);c.area=SIL[c.k]?SIL[c.k].a:1e5;c.rad=Math.sqrt(c.area/Math.PI)/J.R}
 COLA.push(n);if(COLA.length>(+process.env.PACKS||3)){const x=COLA.shift();delete PK[x]}return PK[n]=P}
// ---------- geometria: M = [derecha, arriba, frente]
export const ll=(lo,la)=>{lo*=Math.PI/180;la*=Math.PI/180;const c=Math.cos(la);return[c*Math.cos(lo),c*Math.sin(lo),Math.sin(la)]};
export const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];export const nor=a=>{const l=Math.hypot(...a)||1;return a.map(v=>v/l)};
export function mira(c,roll=0){c=nor(c);let e=nor([-c[1],c[0],0]);if(Math.hypot(c[0],c[1])<1e-4)e=[1,0,0];const u=cross(c,e),k=Math.cos(roll),s=Math.sin(roll);return[e.map((v,i)=>v*k+u[i]*s),u.map((v,i)=>v*k-e[i]*s),c]}
export const pro=(V,v)=>[V.cx+V.R*dot(V.M[0],v),V.cy-V.R*dot(V.M[1],v),dot(V.M[2],v)];
// ---------- países sobre la esfera. st[id]={r: radio angular visible (rad) alrededor de cara, f: destello 0..1}; V={cx,cy,R,M} en 1920
let OC=null;
export function paises(x,V,P,st,o={}){const esc=V.esc,R=V.R*esc,cx=V.cx*esc+(V.ox||0),cy=V.cy*esc+(V.oy||0);const W=Math.round(1920*esc),H=Math.round(1080*esc);const x0=Math.max(0,Math.floor(cx-R)),x1=Math.min(W,Math.ceil(cx+R)),y0=Math.max(0,Math.floor(cy-R)),y1=Math.min(H,Math.ceil(cy+R));const w=x1-x0,h=y1-y0;if(w<2||h<2)return;
 if(!OC||OC.w!=w||OC.h!=h){OC={w,h,cv:createCanvas(w,h)};OC.x=OC.cv.getContext('2d');OC.im=OC.x.createImageData(w,h)}const o8=OC.im.data;o8.fill(0);
 const[A,B,C]=V.M,{id,W:iw,H:ih,ds,dw,dh,idx}=P,PI=Math.PI,iR=1/R,hue=o.hueco;const ppr=R;// px por radian
 const bw=(o.borde||3.2)*esc*Math.min(1.7,Math.pow(V.R/430,.45));const px2=PI/180*.02*ppr;// unidad de dist -> px
 // nivel de bandera por pais
 for(const c of P.P){c.s=st[c.id];if(c.s){c.cr=c.s.r>=3?-2:Math.cos(c.s.r);const ta=c.q*4*ppr;c.lv=FL[c.k].t[ta<90?2:ta<380?1:0];c.kx=c.lv.w/(c.q*4);c.ky=c.lv.h/(c.q*3);c.gr=c.s.g||0;c.bf=clamp(c.rad*ppr/(26*esc),.28,1)}}
 for(let j=0;j<h;j++){const ny=-(j+y0+.5-cy)*iR,ry=1-ny*ny;if(ry<=0)continue;const s=Math.sqrt(ry)*R,a=Math.max(0,Math.ceil(cx-s-x0-.5)),b=Math.min(w-1,Math.floor(cx+s-x0-.5));let k=(j*w+a)*4;
  for(let i=a;i<=b;i++,k+=4){const nx=(i+x0+.5-cx)*iR,nz=Math.sqrt(Math.max(0,ry-nx*nx));const X=A[0]*nx+B[0]*ny+C[0]*nz,Y=A[1]*nx+B[1]*ny+C[1]*nz,Z=A[2]*nx+B[2]*ny+C[2]*nz;
   const u=(Math.atan2(Y,X)/(2*PI)+.5),v=.5-Math.asin(Z>1?1:Z<-1?-1:Z)/PI;let ix=(u*iw)|0,iy=(v*ih)|0;if(ix>=iw)ix=iw-1;if(iy>=ih)iy=ih-1;const q=id[iy*iw+ix];if(!q)continue;const c=idx[q];if(!c)continue;const S=c.s;
   if(!S&&!hue)continue;
   if(S&&c.cr>-1.5){const d=X*c.ca[0]+Y*c.ca[1]+Z*c.ca[2];if(d<c.cr)continue}
   // distancia al borde (bilineal)
   let du=u*dw-.5,dv=v*dh-.5;if(du<0)du+=dw;if(dv<0)dv=0;let i0=du|0,j0=dv|0;const fu=du-i0,fv=dv-j0;const i1=i0+1>=dw?0:i0+1;if(i0>=dw)i0=0;if(j0>=dh-1)j0=dh-2;const r0=j0*dw,r1=r0+dw;const ds_=((ds[r0+i0]*(1-fu)+ds[r0+i1]*fu)*(1-fv)+(ds[r1+i0]*(1-fu)+ds[r1+i1]*fu)*fv)*px2;
   const fo=.35+.65*nz;const bq=bw*(S?c.bf:.6);let ink=bq*fo+.6-ds_*fo;ink=ink<0?0:ink>1?1:ink;let r,g,bb;
   if(!S){r=hue[0];g=hue[1];bb=hue[2];ink*=.55}
   else if(ink<1){const B_=c.B;const a1=X*B_[0]+Y*B_[1]+Z*B_[2],a2=X*B_[3]+Y*B_[4]+Z*B_[5],a3=X*B_[6]+Y*B_[7]+Z*B_[8],sn=Math.sqrt(a1*a1+a2*a2),t=sn>1e-9?Math.atan2(sn,a3)/sn:1;const L=c.lv;let fx=(a1*t-c.fx)*c.kx+L.w*.5-.5,fy=-(a2*t-c.fy)*c.ky+L.h*.5-.5;fx=fx<0?0:fx>L.w-1.001?L.w-1.001:fx;fy=fy<0?0:fy>L.h-1.001?L.h-1.001:fy;const p=fx|0,z=fy|0,gx=fx-p,gy=fy-z,m=(z*L.w+p)*4,n=m+L.w*4,d=L.d,w0=(1-gx)*(1-gy),w1=gx*(1-gy),w2=(1-gx)*gy,w3=gx*gy;r=d[m]*w0+d[m+4]*w1+d[n]*w2+d[n+4]*w3;g=d[m+1]*w0+d[m+5]*w1+d[n+1]*w2+d[n+5]*w3;bb=d[m+2]*w0+d[m+6]*w1+d[n+2]*w2+d[n+6]*w3;
    // volumen de dibujo: franja de sombra junto al borde
    const e=ds_*fo-bq*fo;if(e<bq*1.5){const k_=.84;r*=k_;g*=k_;bb*=k_}
    if(c.gr){r=lerp(r,70,c.gr);g=lerp(g,70,c.gr);bb=lerp(bb,86,c.gr)}
    if(S.f){r+=(255-r)*S.f;g+=(255-g)*S.f;bb+=(255-bb)*S.f}}else r=g=bb=0;
   o8[k]=r*(1-ink)+23*ink;o8[k+1]=g*(1-ink)+18*ink;o8[k+2]=bb*(1-ink)+31*ink;o8[k+3]=255}}
 OC.x.putImageData(OC.im,0,0);x.save();x.setTransform(1,0,0,1,0,0);x.beginPath();x.arc(cx,cy,R-.5,0,7);x.clip();x.drawImage(OC.cv,x0,y0);x.restore()}
// ---------- planeta vectorial
const circulo=(x,V,c,a,n=26)=>{// circulo angular a alrededor de c; recorta en el limbo
 const e=nor(Math.abs(c[2])<.95?[-c[1],c[0],0]:[1,0,0]),u=cross(c,e),ca=Math.cos(a),sa=Math.sin(a);let vis=false;const p=[];for(let i=0;i<n;i++){const g=i/n*6.28318,k=Math.cos(g)*sa,s=Math.sin(g)*sa,v=[c[0]*ca+e[0]*k+u[0]*s,c[1]*ca+e[1]*k+u[1]*s,c[2]*ca+e[2]*k+u[2]*s];let[X,Y,Z]=pro(V,v);if(Z<0){const dx=X-V.cx,dy=Y-V.cy,l=Math.hypot(dx,dy)||1;X=V.cx+dx/l*V.R;Y=V.cy+dy/l*V.R}else vis=true;p.push([X,Y])}if(!vis)return false;x.beginPath();p.forEach((q,i)=>x[i?'lineTo':'moveTo'](...q));x.closePath();return true};
const mancha=(x,V,c,a,s,n=46)=>{const r=rnd(s),f=[r()*6,r()*6,r()*6],e=nor(Math.abs(c[2])<.95?[-c[1],c[0],0]:[1,0,0]),u=cross(c,e);let vis=false;x.beginPath();for(let i=0;i<n;i++){const g=i/n*6.28318,b=a*(1+.2*Math.sin(g*2+f[0])+.14*Math.sin(g*3+f[1])+.09*Math.sin(g*5+f[2])),ca=Math.cos(b),sa=Math.sin(b),k=Math.cos(g)*sa*1.3,z=Math.sin(g)*sa*.8,v=nor([c[0]*ca+e[0]*k+u[0]*z,c[1]*ca+e[1]*k+u[1]*z,c[2]*ca+e[2]*k+u[2]*z]);let[X,Y,Z]=pro(V,v);if(Z<0){const dx=X-V.cx,dy=Y-V.cy,l=Math.hypot(dx,dy)||1;X=V.cx+dx/l*V.R;Y=V.cy+dy/l*V.R}else vis=true;x[i?'lineTo':'moveTo'](X,Y)}x.closePath();return vis};
const linea=(x,V,ps)=>{let on=false;x.beginPath();for(const v of ps){const[X,Y,Z]=pro(V,v);if(Z<.02){on=false;continue}x[on?'lineTo':'moveTo'](X,Y);on=true}};
const fib=(n,s)=>{const r=rnd(s),o=[];for(let i=0;i<n;i++){const z=1-2*(i+.5)/n,p=2.39996*i+r()*.5,q=Math.sqrt(1-z*z);o.push([nor([q*Math.cos(p)+r()*.12,q*Math.sin(p)+r()*.12,z+r()*.1]),r()])}return o};
const HE=ll(178,18);export const PLA={moon:{c:'#d9dbe3',s:'#b3b6c8',m:'#a7abc0',k:60,n:8},pluto:{c:'#e3c9a4',s:'#c29b74',m:'#a8683f',k:22,n:7},europa:{c:'#e6f1f7',s:'#b5d2e2',m:'#cfdfe9',k:4,n:6},mercury:{c:'#b99f8a',s:'#927663',m:'#a08571',k:64,n:7},titan:{c:'#f0a63a',s:'#cc7c22',m:'#d88b2a',k:0,n:9},mars:{c:'#e0673a',s:'#b34525',m:'#a63f25',k:26,n:8},venus:{c:'#f2cf63',s:'#cf9a35',m:'#e2b04a',k:0,n:0},jupiter:{c:'#f0d3a6',s:'#c39160',m:'#c97f4a',k:0,n:0},earth:{c:'#3a86d8',s:'#2561b0',m:'#3a86d8',k:0,n:0},saturn:{c:'#f0d9a0',s:'#c9a965',m:'#d8b872',k:0,n:0}};
export function planeta(x,V,n,o={}){const p=PLA[n],{cx,cy,R}=V,lw=clamp(R*.017,3,9);x.save();x.lineJoin=x.lineCap='round';
 if(n=='saturn'){x.save();x.translate(cx,cy);x.rotate(-.35);for(const[a,b,c]of[[2.1,.52,INK],[2.05,.49,'#dcc188'],[1.75,.4,INK],[1.72,.385,'#b9965a'],[1.45,.3,INK]]){x.fillStyle=c;x.beginPath();x.ellipse(0,0,R*a,R*b,0,0,7);x.fill()}x.restore()}
 x.beginPath();x.arc(cx,cy,R,0,7);x.fillStyle=p.c;x.fill();x.save();x.clip();
 if(['venus','jupiter','titan','saturn'].includes(n)){const bs={venus:[['#e5b64c',-.62,.1],['#fbe08a',-.3,.09],['#e0a840',.02,.14],['#fbe08a',.34,.07],['#dca03a',.6,.14]],jupiter:[['#c98250',-.72,.1],['#fbe9cb',-.5,.1],['#b9653a',-.27,.13],['#fbe9cb',.02,.14],['#c7774a',.3,.13],['#e9bd8a',.58,.1],['#a95c38',.8,.1]],titan:[['#e0922f',-.55,.13],['#f8bd5c',-.1,.1],['#dd8d2c',.35,.15]],saturn:[['#dcbd78',-.4,.12],['#fbecc4',0,.1],['#d1ab62',.4,.14]]}[n];
  for(const[c,y,h]of bs){x.fillStyle=c;x.beginPath();const w=(X,s)=>cy+R*(y+s*h)+Math.sin(X/R*5+s*2+y*9+(o.t||0)*.25)*R*.028;for(let i=0;i<=40;i++){const X=cx-R+i/40*2*R;x[i?'lineTo':'moveTo'](X,w(X,-1))}for(let i=40;i>=0;i--){const X=cx-R+i/40*2*R;x.lineTo(X,w(X,1))}x.fill();x.lineWidth=lw*.45;x.strokeStyle='rgba(60,25,20,.5)';x.stroke()}
  if(n=='jupiter'){x.fillStyle='#d2502f';x.beginPath();x.ellipse(cx+R*.35,cy+R*.3,R*.24,R*.14,0,0,7);x.fill();x.lineWidth=lw*.7;x.strokeStyle=INK;x.stroke();x.beginPath();x.ellipse(cx+R*.35,cy+R*.3,R*.13,R*.07,0,0,7);x.strokeStyle='#f6b08a';x.stroke()}}
 if(p.n){fib(p.n,n.length*7+3).forEach(([c,r],i)=>{if(mancha(x,V,c,.2+r*.28,i+n.length*11)){x.fillStyle=n=='titan'&&i>6?'#3b2b2a':p.m;x.globalAlpha=n=='titan'&&i>6?1:.75;x.fill();x.globalAlpha=1;if(n=='titan'&&i>6){x.lineWidth=lw*.6;x.strokeStyle=INK;x.stroke()}}})}
 if(n=='pluto'){// el corazon
  const e=HE,E=nor([-e[1],e[0],0]),U=cross(e,E);x.beginPath();let v=true;for(let i=0;i<=60;i++){const g=i/60*6.28318,a=.034*16*Math.pow(Math.sin(g),3),b=.034*(13*Math.cos(g)-5*Math.cos(2*g)-2*Math.cos(3*g)-Math.cos(4*g)),d=nor([0,1,2].map(j=>e[j]+E[j]*a+U[j]*b)),[X,Y,Z]=pro(V,d);if(Z<.0)v=false;x[i?'lineTo':'moveTo'](X,Y)}if(v){x.fillStyle='#fbeedb';x.fill();x.lineWidth=lw*.75;x.strokeStyle=INK;x.stroke()}}
 if(n=='europa'){const r=rnd(5);for(let i=0;i<26;i++){const a=nor([r()-.5,r()-.5,r()-.5]),b=nor(cross(a,[r()-.5,r()-.5,r()-.5])),c=cross(a,b),g0=r()*6,L=.8+r()*2;const ps=[];for(let k=0;k<=26;k++){const g=g0+k/26*L,w=.05*Math.sin(k*.9+i);ps.push(nor([0,1,2].map(j=>b[j]*Math.cos(g)+c[j]*Math.sin(g)+a[j]*w)))}linea(x,V,ps);x.lineWidth=lw*(i%3?.55:1.05);x.strokeStyle=i%3?'#b87a5e':'#9c5b42';x.stroke()}}
 if(p.k){const cs=fib(p.k,n.length*13+1);for(const[c,r]of cs){const a=.03+.1*r*r*(p.k>40?1:.8),q=pro(V,c);if(q[2]<-.05||(n=='pluto'&&dot(c,HE)>.8))continue;if(circulo(x,V,c,a)){x.fillStyle=p.s;x.fill();x.save();x.clip();x.fillStyle=p.c;x.beginPath();x.ellipse(q[0]+R*a*.28,q[1]+R*a*.34,R*a*.95,R*a*.95*Math.max(.25,q[2]),Math.atan2(q[1]-cy,q[0]-cx)+1.57,0,7);x.globalAlpha=.55;x.fill();x.restore();circulo(x,V,c,a);x.lineWidth=lw*.55;x.strokeStyle=INK;x.stroke()}}}
 if(n=='mars'){const o1=ll(-60,18);if(circulo(x,V,o1,.17)){x.fillStyle='#ee8554';x.fill();x.lineWidth=lw*.7;x.strokeStyle=INK;x.stroke();if(circulo(x,V,o1,.055)){x.fillStyle='#a63f25';x.fill();x.stroke()}}const ps=[];for(let i=0;i<=20;i++)ps.push(ll(-35+i*3.4,-8+4*Math.sin(i*.8)));linea(x,V,ps);x.lineWidth=lw*2.6;x.strokeStyle=INK;x.stroke();x.lineWidth=lw*1.5;x.strokeStyle='#8c3019';x.stroke();if(mancha(x,V,[0,0,1],.26,4)){x.fillStyle='#fbf3ea';x.fill();x.lineWidth=lw*.6;x.strokeStyle=INK;x.stroke()}}
 x.restore();x.restore()}
/** luz de dibujo por encima de los paises + contorno */
export function luz(x,V,n,o={}){const{cx,cy,R}=V,lw=clamp(R*.021,4,11);x.save();x.beginPath();x.arc(cx,cy,R,0,7);x.save();x.clip();const L=(dx,dy,k,c)=>{const P=new Path2D();P.rect(cx-2*R,cy-2*R,4*R,4*R);P.arc(cx-dx*R,cy-dy*R,R*k,0,7);x.fillStyle=c;x.fill(P,'evenodd')};L(.12,.14,1.0,'rgba(28,14,70,.20)');L(.25,.28,1.06,'rgba(28,14,70,.22)');
 x.strokeStyle='rgba(255,255,255,.5)';x.lineWidth=R*.022;x.lineCap='round';x.beginPath();x.arc(cx,cy,R*.945,3.5,4.15);x.stroke();x.beginPath();x.arc(cx,cy,R*.945,4.24,4.33);x.stroke();x.restore();x.beginPath();x.arc(cx,cy,R,0,7);x.lineWidth=lw;x.strokeStyle=INK;x.stroke();x.restore()}
// ---------- silueta de pais con bandera, contorno y cara
const SP={},SC={};
function camino(k){if(SP[k])return SP[k];const s=SIL[k];let d='';const b=[1e9,1e9,-1e9,-1e9];for(const r of s.r){for(let i=0;i<r.length;i+=2){d+=(i?'L':'M')+r[i]+' '+(-r[i+1]);b[0]=Math.min(b[0],r[i]);b[2]=Math.max(b[2],r[i]);b[1]=Math.min(b[1],-r[i+1]);b[3]=Math.max(b[3],-r[i+1])}d+='Z'}return SP[k]={p:new Path2D(d),b,L:Math.max(b[2]-b[0],b[3]-b[1]),cx:(b[0]+b[2])/2,cy:(b[1]+b[3])/2}}
function dibSil(x,k,S,lw){const c=camino(k),F=FL[k],s=S/c.L;x.save();x.scale(s,s);x.translate(-c.cx,-c.cy);x.save();x.clip(c.p,'evenodd');const w=c.b[2]-c.b[0],h=c.b[3]-c.b[1],q=Math.max(w/4,h/3);x.drawImage(F.cv,c.cx-2*q,c.cy-1.5*q,4*q,3*q);x.lineWidth=lw*3.4/s;x.strokeStyle='rgba(24,8,50,.20)';x.stroke(c.p);x.restore();x.lineWidth=lw*1.5/s;x.lineJoin='round';x.strokeStyle=INK;x.stroke(c.p);x.restore();return s}
/** px = lado mayor en pantalla. Devuelve {x,y,r} de la cara en coordenadas locales */
export function silueta(x,k,px,esc){const c=camino(k),s=px/c.L,K=Math.max(16,px*esc);const n=K>420?0:K>150?420:150;if(!n)dibSil(x,k,px,clamp(px*.012,3,7));else{const key=k+n;const cv=SC[key]??=(()=>{const P=26,cv=createCanvas(n+2*P,n+2*P),q=cv.getContext('2d');q.translate(n/2+P,n/2+P);dibSil(q,k,n,n>200?5:4.5);cv.P=P;return cv})();const z=px/n,t=(n+2*cv.P)*z;x.drawImage(cv,-t/2,-t/2,t,t)}const f=SIL[k].c;return{x:(f[0]-c.cx)*s,y:(-f[1]-c.cy)*s,r:f[2]*s}}
export const pielDe=k=>FL[k]?.piel||'#555';export const FLAGS=FL;
