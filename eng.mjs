// Motor Curioso: canvas 2D (Skia) 1920x1080@60
import {createCanvas,loadImage,GlobalFonts,Path2D} from '@napi-rs/canvas';
import fs from 'fs';
export const W=1920,H=1080,FPS=60,ROOT=new URL('.',import.meta.url).pathname;
GlobalFonts.registerFromPath(ROOT+'assets/lilita.ttf','Lil');GlobalFonts.registerFromPath(ROOT+'assets/baloo-2-latin-700-normal.ttf','Bal');
export const SC=process.env.K2?4/3:+(process.env.SC||1);export const cv=createCanvas(W*SC,H*SC);export const c=cv.getContext('2d');c.imageSmoothingQuality='high';
export {createCanvas,loadImage,Path2D};
export const J=f=>JSON.parse(fs.readFileSync(ROOT+f));
export const INK='#15202e',YEL='#ffc928',ORA='#ff8a1e',RED='#e8323c',CRE='#fff6dc',WHI='#ffffff',GRE='#39b54a',BLU='#2f7fd6';
const ISO=J('data/iso.json');export const iso=k=>ISO[k]?ISO[k][0]:k;export const A3=Object.fromEntries(Object.entries(ISO).filter(([k])=>k!='-99').map(([k,v])=>[v[0],k]));
// ---- mates
export const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,mix=(a,b,u)=>a+(b-a)*u,ss=(x,a=0,b=1)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},sm=(x,a=0,b=1)=>{x=cl((x-a)/(b-a));return x*x*x*(x*(6*x-15)+10)};
export const eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const s=1.9;return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
export const pop=(u,d=1e9,i=.32,o=.2)=>u<0||u>d?0:Math.min(back(u/i),1.2)*(d-u<o?ss((d-u)/o):1);
export const hs=n=>{let s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
export const S2=Math.sin,TAU=Math.PI*2;
export const wob=(t,s,f=1)=>S2(t*f*1.7+s)*.6+S2(t*f*2.9+s*2.3)*.4;
// ---- imagenes
const IM={};export const img=k=>IM[k];
export async function carga(o){for(const[k,f]of Object.entries(o))if(!IM[k])IM[k]=await loadImage(ROOT+f)}
const FL=J('assets/fluent.json'),CI=J('assets/circle.json');
export async function icono(n,sz=384){const k='i_'+n;if(IM[k])return;const b=FL.icons[n]||FL.icons[FL.aliases?.[n]?.parent];if(!b)throw new Error('sin icono '+n);
 const s=b.width||FL.width||32,h=b.height||FL.height||32;const im=await loadImage(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${sz}" height="${sz}" viewBox="0 0 ${s} ${h}">${b.body}</svg>`));const k2=createCanvas(sz,sz);k2.getContext('2d').drawImage(im,0,0,sz,sz);IM[k]=k2}
export async function bola(n){const k='b_'+n;if(IM[k])return;const b=CI.icons[n]||CI.icons[CI.aliases?.[n]?.parent];if(!b)throw new Error('sin bandera '+n);const sz=600;
 const im=await loadImage(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${sz}" height="${sz}" viewBox="0 0 512 512">${b.body}</svg>`));const k2=createCanvas(sz,sz);k2.getContext('2d').drawImage(im,0,0,sz,sz);IM[k]=k2}
export async function band(n){const k='f_'+n;if(IM[k])return;let s=fs.readFileSync(ROOT+`assets/flags/${n}.svg`,'utf8').replace(/<svg /,'<svg width="1024" height="768" preserveAspectRatio="none" ');const im=await loadImage(Buffer.from(s));const k2=createCanvas(1024,768);k2.getContext('2d').drawImage(im,0,0,1024,768);IM[k]=k2}
export const pon=(k,v)=>{IM[k]=v};
// ---- dibujo base
export const G=(fn)=>{c.save();fn();c.restore()};
export function rr(x,y,w,h,r){c.beginPath();c.roundRect(x,y,w,h,r)}
export function caja(x,y,w,h,{r=22,f=CRE,s=INK,lw=6,sh=8}={}){if(sh){c.fillStyle='rgba(10,18,30,.35)';rr(x+sh*.5,y+sh,w,h,r);c.fill()}rr(x,y,w,h,r);c.fillStyle=f;c.fill();if(lw){c.lineWidth=lw;c.strokeStyle=s;c.stroke()}}
export function txt(s,x,y,z,{f=WHI,o=INK,lw=.2,al='center',rot=0,k=1,a=1,g=null,base='middle'}={}){if(k<=.01||a<=0)return;c.save();c.globalAlpha*=a;c.translate(x,y);if(rot)c.rotate(rot);if(k!=1)c.scale(k,k);c.font=`${z}px Lil`;c.textAlign=al;c.textBaseline=base;c.lineJoin='round';
 if(lw){c.strokeStyle=o;c.lineWidth=z*lw;c.strokeText(s,0,z*.045);c.strokeText(s,0,0)}
 if(g){const q=c.createLinearGradient(0,-z*.5,0,z*.5);q.addColorStop(0,g[0]);q.addColorStop(1,g[1]);c.fillStyle=q}else c.fillStyle=f;c.fillText(s,0,0);c.restore()}
export const GO=['#ffe14d','#ff9a1a'],WG=['#ffffff','#e4ecf5'];
export const an=(s,z)=>{c.font=`${z}px Lil`;return c.measureText(s).width};
export function ic(n,x,y,z,{rot=0,k=1,a=1,fx=1,sy=1,sh=false}={}){const m=IM['i_'+n];if(!m)throw new Error('icono no cargado '+n);if(k<=.01||a<=0)return;c.save();c.globalAlpha*=a;c.translate(x,y);if(sh){c.save();c.globalAlpha*=.28;c.fillStyle='#061018';c.beginPath();c.ellipse(0,z*.46,z*.4*k,z*.1*k,0,0,TAU);c.fill();c.restore()}if(rot)c.rotate(rot);c.scale(k*fx,k*sy);c.drawImage(m,-z/2,-z/2,z,z);c.restore()}
// ---- movimientos propios de cada personaje
const EST={'in':'baile',pk:'bote',mm:'calma',np:'saltito',cn:'balanceo',bt:'calma',gb:'balanceo',de:'calma',nl:'bote',fr:'giro',it:'baile',pt:'balanceo',ru:'calma',py:'bote',br:'baile',ar:'balanceo',uy:'calma',bo:'saltito',cl:'temblor',pe:'giro',ec:'saltito',co:'baile',ve:'bote',mx:'balanceo',gt:'giro',sv:'temblor',hn:'calma',ni:'balanceo',cr:'calma',pa:'baile',us:'bote',es:'balanceo',jp:'calma',he:'temblor'};
export function mov(id,t,h=1){const s=(id.charCodeAt(0)*7+id.charCodeAt(1)*13)%17,e=EST[id]||['bote','baile','balanceo','calma','saltito','giro'][s%6],T=t+s*.37;let x=0,y=0,r=0,q=1;
 if(e=='bote'){const b=Math.abs(S2(T*4.1));y=-b*.13;q=1+(.5-b)*.09}else if(e=='baile'){x=S2(T*3.3)*.08;r=S2(T*3.3)*.13;y=-Math.abs(S2(T*6.6))*.04}else if(e=='balanceo'){r=S2(T*1.9)*.16;x=S2(T*1.9)*.05}else if(e=='calma'){y=S2(T*1.5)*.035;q=1+S2(T*1.5)*.02;r=S2(T*.8)*.04}
 else if(e=='saltito'){const p=(T*1.15)%1;const b=p<.42?S2(p/.42*Math.PI):0;y=-b*.24;q=p<.42?1.05:1-.1*Math.exp(-(p-.42)*14)}else if(e=='temblor'){x=S2(T*23)*.012;r=S2(T*2.4)*.07+S2(T*19)*.01;y=S2(T*3.1)*.03}else if(e=='giro'){r=S2(T*2.6)*.2;y=-Math.max(0,S2(T*5.2))*.07}
 return{x:x*h,y:y*h,r:r*h,q:1+(q-1)*h}}
// ---- cara
function ojos(r,t,id,{m='normal',look=[0,0]}){const s=hs(id.charCodeAt(0)+id.charCodeAt(1)*3)*7,pb=(t+s)%3.7,bl=pb<.14?Math.abs(pb-.07)/.07:1;const ex=r*.36,ey=-r*.16,ew=r*(m=='miedo'||m=='sorpresa'?.34:.3),eh=r*(m=='miedo'||m=='sorpresa'?.4:.35);
 let op=bl;if(m=='dormido')op=.06+.05*S2(t*1.4);if(m=='sueno')op=Math.min(bl,.38+.12*S2(t*1.1));
 const lx=look[0]+S2(t*.9+s)*.15,ly=look[1]+S2(t*.7+s*2)*.12;
 for(const d of[-1,1]){c.save();c.translate(d*ex,ey);
  if(m=='feliz'||m=='risa'){c.lineWidth=r*.09;c.strokeStyle=INK;c.lineCap='round';if((t+s)%2.4<1.5||m=='risa'){c.beginPath();c.arc(0,eh*.25,ew*.75,Math.PI*1.1,Math.PI*1.9);c.lineWidth=r*.17;c.strokeStyle='#fff';c.stroke();c.lineWidth=r*.09;c.strokeStyle=INK;c.stroke();c.restore();continue}}
  c.beginPath();c.ellipse(0,0,ew,Math.max(eh*op,r*.03),0,0,TAU);c.fillStyle='#fff';c.fill();c.lineWidth=r*.055;c.strokeStyle=INK;c.stroke();
  if(op>.2){c.save();c.clip();const pr=r*(m=='miedo'?.1:.155);c.fillStyle=INK;c.beginPath();c.arc(cl(lx,-1,1)*ew*.45,cl(ly,-1,1)*eh*.42,pr,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(cl(lx,-1,1)*ew*.45-pr*.35,cl(ly,-1,1)*eh*.42-pr*.4,pr*.36,0,TAU);c.fill();c.restore()}
  if(m=='enojo'||m=='duda'||m=='triste'||m=='orgullo'||m=='sueno'||m=='miedo'){c.lineWidth=r*.1;c.lineCap='round';c.strokeStyle=INK;const q=m=='enojo'?.26:m=='triste'||m=='miedo'?-.24:m=='duda'?(d>0?-.3:.08):.05;const yy=-eh-r*(m=='duda'&&d>0?.17:.09);c.beginPath();c.moveTo(-d*ew*.95,yy+q*ew*1.1+(m=='enojo'?r*.06:0));c.lineTo(d*ew*.95,yy-q*ew*1.1);c.stroke()}
  c.restore()}
 }
function boca(r,t,id,{m='normal',talk=0}){c.save();c.translate(0,r*.38);c.lineWidth=r*.065;c.strokeStyle=INK;c.lineCap='round';c.lineJoin='round';
 if(talk>0){const o=.22+.78*Math.abs(S2(t*17+S2(t*7)*1.3)),w=r*(.25+.07*S2(t*11)),h=r*.27*o*talk+r*.04;c.beginPath();if(m=='feliz'||m=='orgullo'||m=='risa'){c.moveTo(-w,-h*.4);c.quadraticCurveTo(0,-h*.1,w,-h*.4);c.quadraticCurveTo(w*.8,h*1.3,0,h*1.35);c.quadraticCurveTo(-w*.8,h*1.3,-w,-h*.4)}else c.ellipse(0,0,w*.86,h,0,0,TAU);c.fillStyle='#5b1420';c.fill();c.save();c.clip();c.fillStyle='#f06a7a';c.beginPath();c.ellipse(0,h*1.05,w*.62,h*.6,0,0,TAU);c.fill();c.restore();c.stroke()}
 else{c.beginPath();if(m=='feliz'||m=='orgullo'||m=='risa'){c.arc(0,-r*.1,r*.24,.15*Math.PI,.85*Math.PI)}else if(m=='triste'||m=='miedo'){c.arc(0,r*.2,r*.2,1.2*Math.PI,1.8*Math.PI)}else if(m=='sorpresa'){c.ellipse(0,0,r*.09,r*.12,0,0,TAU);c.fillStyle='#5b1420';c.fill()}else if(m=='dormido'){c.ellipse(0,0,r*.07,r*(.05+.03*S2(t*1.4)),0,0,TAU);c.fillStyle='#5b1420';c.fill()}else if(m=='enojo'){c.moveTo(-r*.17,r*.04);c.lineTo(r*.17,-r*.02)}else c.arc(0,-r*.18,r*.24,.28*Math.PI,.72*Math.PI);c.stroke()}
 c.restore()}

// ---- cara nueva (de base.mjs)
const RZ_=640,BA={};function esfera(tex,kx,ky=.48){const tw=tex.width,th=tex.height,src=tex.getContext('2d').getImageData(0,0,tw,th).data,o=createCanvas(RZ_,RZ_),q=o.getContext('2d'),I=q.createImageData(RZ_,RZ_),d=I.data,R=RZ_/2;
 for(let j=0;j<RZ_;j++)for(let i=0;i<RZ_;i++){const u=(i+.5-R)/R,v=(j+.5-R)/R,r2=u*u+v*v;if(r2>=1)continue;const z=Math.sqrt(1-r2),lo=Math.atan2(u,z)/(Math.PI/2),la=Math.asin(v)/(Math.PI/2);let fx=cl((.5+lo*kx)*tw-.5,0,tw-1.01),fy=cl((.5+la*ky)*th-.5,0,th-1.01);const x0=fx|0,y0=fy|0,ax=fx-x0,ay=fy-y0,p=(y0*tw+x0)*4,p2=p+tw*4;
  const n=Math.max(0,-.45*u-.62*v+.64*z);let s=.56+.5*ss(n,.02,.8);const rim=ss(r2,.7,1)*Math.max(0,.6*u+.6*v),e=(j*RZ_+i)*4;
  // grano de pintura: pinceladas suaves
  const gr=(S2(i*.021+S2(j*.013)*2.2)*S2(j*.027+S2(i*.017)*1.7)*.5+hs(((i>>1)*131+(j>>1)*733)%9973)-.5)*9;
  for(let k=0;k<3;k++){const a=(src[p+k]*(1-ax)+src[p+4+k]*ax)*(1-ay)+(src[p2+k]*(1-ax)+src[p2+4+k]*ax)*ay;d[e+k]=mix(a,[236,214,180][k],.05)*s+rim*[84,62,96][k]+gr}d[e+3]=255*cl((1-Math.sqrt(r2))*R)}
 q.putImageData(I,0,0);const g=q.createRadialGradient(R*.62,R*.46,2,R*.62,R*.46,R*.55);g.addColorStop(0,'rgba(255,250,235,.5)');g.addColorStop(1,'rgba(255,250,235,0)');q.globalCompositeOperation='source-atop';q.fillStyle=g;q.fillRect(0,0,RZ_,RZ_);return o}
const M={n:[.08,.08,0,0,0,0,.02,.02,1,1,.35,0,0],f:[.04,.04,0,0,.24,-.12,-.1,-.1,1.05,1.02,1,0,0],r:[.3,.3,0,0,.4,-.2,-.1,-.1,1,1,1,.5,1],e:[.26,.26,.42,.42,.08,.16,.5,.5,.85,1,-.55,0,0],d:[.4,.12,.08,-.05,.1,-.05,.2,-.35,.9,1,-.1,0,0],t:[.28,.28,-.4,-.4,0,-.05,-.5,-.5,1.12,1.02,-.7,0,0],m:[-.05,-.05,-.12,-.12,0,-.22,-.45,-.45,.6,1.12,-.6,.12,0],s:[-.1,-.1,0,0,0,-.3,-.1,-.1,.72,1.16,-.05,.35,0],o:[.3,.3,0,0,.12,-.08,.02,-.2,1,1,.75,0,0],z:[.62,.62,0,0,0,.02,0,0,1,1,.3,0,0],c:[1,1,0,0,0,-.05,-.1,-.1,1,1,.8,0,0]};
const caraM=(a,b,u)=>{const A=M[a]||M.n,B=M[b]||M.n;return A.map((v,i)=>mix(v,B[i],u))};
function ojo(r,d,q,look,bl,lid){const w=r*.262*q[9],h=r*.325*q[9],x=d*r*.285,y=-r*.12,li=d<0?q[0]:q[1],an=(d<0?q[2]:q[3])*-d;c.save();c.translate(x,y);
 if(q[12]>.5){c.lineWidth=r*.19;c.lineCap='round';c.strokeStyle='#fff';c.beginPath();c.arc(0,h*.35,w*.78,Math.PI*1.08,Math.PI*1.92);c.stroke();c.lineWidth=r*.085;c.strokeStyle=INK;c.stroke();c.restore();return}
 c.beginPath();c.ellipse(0,0,w,h,0,0,TAU);const gg=c.createLinearGradient(0,-h,0,h);gg.addColorStop(0,'#e4d8cf');gg.addColorStop(.35,'#ffffff');c.fillStyle=gg;c.fill();c.save();c.clip();
 const px=cl(look[0],-1,1)*w*.42,py=cl(look[1],-1,1)*h*.4,pr_=r*.13*q[8];c.fillStyle=INK;c.beginPath();c.arc(px,py,pr_,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(px-pr_*.35,py-pr_*.4,pr_*.36,0,TAU);c.fill();c.beginPath();c.arc(px+pr_*.4,py+pr_*.42,pr_*.15,0,TAU);c.fill();
 const L=Math.max(li,1-bl),yy=-h+2*h*L;c.fillStyle=lid;c.save();c.rotate(an*(1-L));c.fillRect(-w*2,-h*2.4,w*4,h*1.4+(yy+h));c.strokeStyle=INK;c.lineWidth=r*.04;c.beginPath();c.moveTo(-w*2,yy);c.lineTo(w*2,yy);c.stroke();c.restore();
 if(q[4]>.02){c.fillStyle=lid;c.beginPath();c.ellipse(0,h*(1.75-q[4]*1.25),w*1.5,h*.85,0,0,TAU);c.fill();c.strokeStyle=INK;c.lineWidth=r*.03;c.stroke()}
 c.restore();c.beginPath();c.ellipse(0,0,w,h,0,0,TAU);c.lineWidth=r*.045;c.strokeStyle=INK;c.stroke();c.restore()}
function ceja(r,d,q,cw){const a=(d<0?q[6]:q[7])*d,y=-r*.12-r*.325*q[9]-r*.12+q[5]*r*.5;c.save();c.translate(d*r*.3,y);c.rotate(-a);c.lineWidth=r*.09;c.lineCap='round';c.strokeStyle=cw;c.beginPath();c.moveTo(-r*.18,r*.02);c.quadraticCurveTo(0,-r*.07,r*.18,r*.02);c.stroke();c.restore()}
function bocaN(r,q,talk,t,mast){const op=cl(Math.max(q[11]*.7,talk*(.82+.18*S2(t*31)),mast?.35+.3*Math.abs(S2(t*9)):0)),s=q[10],w=r*mix(.2,.26+.045*S2(t*13),op)*(q[8]<.75&&op>.2?.8:1),cy=-s*r*.1,bo=op*r*.33;c.save();c.translate(0,r*.44);c.lineCap='round';c.lineJoin='round';
 if(mast){c.fillStyle='rgba(255,170,150,.0)'}
 if(op<.07){c.beginPath();c.moveTo(-w,cy);c.quadraticCurveTo(0,-cy*1.7,w,cy);c.lineWidth=r*.055;c.strokeStyle=INK;c.stroke()}
 else{const pa=()=>{c.beginPath();c.moveTo(-w,cy);const yT=-cy*.6-bo*.12,yB=Math.max(yT,cy*.4)+r*.05+bo*1.25;c.quadraticCurveTo(0,yT,w,cy);c.bezierCurveTo(w*1.05,cy+(yB-cy)*.75,w*.5,yB,0,yB);c.bezierCurveTo(-w*.5,yB,-w*1.05,cy+(yB-cy)*.75,-w,cy);c.closePath()};pa();c.fillStyle='#5a1420';c.fill();c.save();c.clip();if(op>.25){c.fillStyle='#fffaf0';c.fillRect(-w,-r*.2+Math.min(cy,0),w*2,r*.2+bo*.1+Math.max(0,-cy*.4))}c.fillStyle='#ea6a74';c.beginPath();c.ellipse(0,bo*1.15,w*.7,bo*.55,0,0,TAU);c.fill();c.restore();pa();c.lineWidth=r*.05;c.strokeStyle=INK;c.stroke()}c.restore()}
const LID={};export const lid=(k,v)=>{LID[k]=v};const EQ={normal:'n',feliz:'f',risa:'r',enojo:'e',duda:'d',triste:'t',miedo:'m',sorpresa:'s',orgullo:'o',dormido:'z',sueno:'z'};
export async function esferaDe(k){if(BA[k])return;await band(k);BA[k]=esfera(IM['f_'+k],{br:.44}[k]||.42)}
export function cara(x,y,r,t,id,o={}){const m=EQ[o.m]||o.m||'n',m0=EQ[o.m0]||o.m0||m,q=caraM(m0,m,o.u==null?1:ss(o.u));const n=id.charCodeAt(0)*7+id.charCodeAt(1)*13,s=hs(n)*7,pb=(t+s)%(2.8+hs(n+3)*2),bl=pb<.15?Math.abs(pb-.075)/.075:1,lk=o.look||[0,0],L=[lk[0]+S2(t*.8+s)*.12,lk[1]+S2(t*.6+s*2)*.09];
 c.save();c.translate(x,y);if(o.rot)c.rotate(o.rot);for(const d of[-1,1])ojo(r,d,q,L,bl,o.lid||LID[id]||'#c9a27a');if(q[12]<.5)for(const d of[-1,1])ceja(r,d,q,INK);if(!o.sinboca)bocaN(r,q,o.talk||0,t,0);
 if(m=='t'){const e=(t*.55+s)%1;c.fillStyle='#9fdcff';c.strokeStyle=INK;c.lineWidth=r*.025;c.save();c.globalAlpha*=S2(e*Math.PI);c.beginPath();c.ellipse(-r*.36,r*.2+e*r*.45,r*.06,r*.09,0,0,TAU);c.fill();c.stroke();c.restore()}
 if(m=='m'){const e=(t*.75)%1;c.save();c.globalAlpha*=S2(e*Math.PI);c.fillStyle='#b5e6ff';c.strokeStyle=INK;c.lineWidth=r*.025;c.beginPath();c.ellipse(r*.68,-r*.36+e*r*.35,r*.06,r*.1,0,0,TAU);c.fill();c.stroke();c.restore()}c.restore()}

// ---- countryball con guantes
export function ball(id,x,y,r,t,o={}){const{k=1,m='normal',talk=0,acc=null,gor=null,mano=null,mano2=null,h=1,rot=0,sombra=1,lados=1,flag=id}=o;if(k<=.01)return;const v=mov(id,t,h*(talk?1.35:1));c.save();c.translate(x,y);c.scale(k,k);
 if(sombra){c.save();c.globalAlpha*=.3;c.fillStyle='#04101c';c.beginPath();c.ellipse(v.x*r*.6,r*1.02,r*(.82+v.y*.9),r*.15,0,0,TAU);c.fill();c.restore()}
 c.translate(v.x*r,v.y*r);c.translate(0,r);c.scale(2-v.q,v.q);c.translate(0,-r);
 const hv=(d)=>{const a=talk?S2(t*9+d*1.4)*.35:S2(t*2.2+d)*.13;return[d*r*(1.16+.05*S2(t*3+d)),r*(.22-a-(m=='miedo'||m=='sorpresa'?.55:0)-(o.arriba?.75:0))]};
 if(lados)for(const d of[-1,1]){const[a,b]=hv(d);c.beginPath();c.arc(a,b,r*.19,0,TAU);c.fillStyle='#fff';c.fill();c.lineWidth=r*.055;c.strokeStyle=INK;c.stroke()}
 c.rotate(v.r+rot);c.save();c.beginPath();c.arc(0,0,r,0,TAU);c.clip();if(BA[flag])c.drawImage(BA[flag],-r,-r,2*r,2*r);else c.drawImage(IM['b_'+flag],-r,-r,2*r,2*r);
 if(!BA[flag]){let g=c.createRadialGradient(-r*.35,-r*.45,r*.1,0,0,r*1.12);g.addColorStop(0,'rgba(255,255,255,.34)');g.addColorStop(.45,'rgba(255,255,255,0)');g.addColorStop(.78,'rgba(8,18,40,.08)');g.addColorStop(1,'rgba(8,18,40,.5)');c.fillStyle=g;c.fillRect(-r,-r,2*r,2*r);}c.restore();
 c.beginPath();c.arc(0,0,r,0,TAU);c.lineWidth=r*.075;c.strokeStyle=INK;c.stroke();
 cara(0,0,r,t,id,o);
 if(0){for(let i=0;i<2;i++){const u=(t*1.3+i*.5)%1;c.fillStyle='#9fdcff';c.strokeStyle=INK;c.lineWidth=r*.03;c.beginPath();c.ellipse((i?1:-1)*r*.8,-r*.6+u*r*.8,r*.07,r*.11,0,0,TAU);c.globalAlpha*=1;c.fill();c.stroke()}}
 if(gor)ic(gor[0],(gor[2]||0)*r,-r*(gor[3]??1.05),r*(gor[1]||1.1),{rot:gor[4]||0});if(acc)ic(acc[0],(acc[2]||0)*r,(acc[3]||0)*r,r*(acc[1]||1));
 c.restore();
 if(mano||mano2){c.save();c.translate(x,y);c.scale(k,k);c.translate(v.x*r,v.y*r);if(mano){const[a,b]=hv(1);ic(mano[0],a+r*.12,b-r*.15,r*(mano[1]||.9),{rot:(mano[2]||0)+S2(t*3)*.08})}if(mano2){const[a,b]=hv(-1);ic(mano2[0],a-r*.12,b-r*.15,r*(mano2[1]||.9),{rot:(mano2[2]||0)-S2(t*2.7)*.08})}c.restore()}
 if(m=='dormido'){for(let i=0;i<3;i++){const u=(t*.45+i/3)%1;txt('Z',x+r*(.7+u*.8)*k,y-r*(.7+u*1.2)*k,r*(.25+.35*u),{rot:.2,a:S2(u*Math.PI)})}}}
// ---- bocadillo
const wrap=(s,z,mw)=>{const w=s.split(' '),o=[];let l='';for(const x of w){const n=l?l+' '+x:x;if(an(n,z)>mw&&l){o.push(l);l=x}else l=n}o.push(l);return o};
export function bocad(s,x,y,{k=1,z=46,mw=560,vis=1e9,lado=0,col=INK,f='#fff',grito=false}={}){if(k<=.01)return;const L=wrap(s,z,mw),w=Math.max(...L.map(l=>an(l,z)))+64,h=L.length*z*1.12+42;let bx=x-w/2+lado*w*.32,by=y-h-54;const px=x,py=y;bx=cl(bx,30,(bocad.dr||W-30)-w);if(by<(bocad.top||60))by=bocad.top||60;if(bocad.hud&&by<230&&bx<545)bx=545;
 c.save();c.translate(px,py);c.scale(k,k);c.translate(-px,-py);const tx=cl(px,bx+60,bx+w-60);
 const forma=()=>{c.beginPath();if(grito){const n=26,cx=bx+w/2,cy=by+h/2;for(let i=0;i<n*2;i++){const a=i/(n*2)*TAU,q=i%2?1:1.16+hs(i)*.1;const X=cx+Math.cos(a)*w*.6*q,Y=cy+S2(a)*h*.62*q;i?c.lineTo(X,Y):c.moveTo(X,Y)}c.closePath()}else c.roundRect(bx,by,w,h,34)};
 const cola=()=>{c.beginPath();c.moveTo(tx-26,by+h-6);c.quadraticCurveTo(tx-10,by+h+20,px,py-4);c.quadraticCurveTo(tx+14,by+h+14,tx+24,by+h-6)};
 c.fillStyle='rgba(8,16,30,.3)';c.save();c.translate(5,10);forma();c.fill();c.restore();c.lineJoin='round';c.strokeStyle=INK;c.lineWidth=12;forma();c.stroke();if(py>by+h){cola();c.stroke()}c.fillStyle=f;forma();c.fill();if(py>by+h){cola();c.fill()}
 c.font=`${z}px Lil`;c.textAlign='left';c.textBaseline='middle';let n=0;L.forEach((l,i)=>{let X=bx+w/2-an(l,z)/2;for(const p of l.split(' ')){const u=vis-n++;if(u>0){c.fillStyle=col;const q=cl(u*2);c.save();c.globalAlpha*=q;c.fillText(p,X,by+21+z*.6+i*z*1.12+(1-q)*10);c.restore()}X+=an(p+' ',z)}});c.restore()}
// ---- camara: muelle criticamente amortiguado sobre objetivos -> sin tirones
export function pista(ks,N,rig=3.6){ // ks: [t,x,y,w]
 ks=[...ks].sort((a,b)=>a[0]-b[0]);const o=new Float64Array(N*3);let i=0,x=ks[0][1],y=ks[0][2],z=Math.log(ks[0][3]),vx=0,vy=0,vz=0,dt=1/FPS;
 // doble filtro: objetivo suavizado (evita arranques secos) y muelle
 let ax=x,ay=y,az=z;
 for(let f=0;f<N;f++){const t=f*dt;while(i+1<ks.length&&ks[i+1][0]<=t){i++;if(ks[i][4]=='corte'){x=ax=ks[i][1];y=ay=ks[i][2];z=az=Math.log(ks[i][3]);vx=vy=vz=0}}
  const k=ks[i],q=1-Math.exp(-dt*7);ax+=(k[1]-ax)*q;ay+=(k[2]-ay)*q;az+=(Math.log(k[3])-az)*q;const w=k[5]||rig;
  vx+=(w*w*(ax-x)-2*w*vx)*dt;vy+=(w*w*(ay-y)-2*w*vy)*dt;vz+=(w*w*(az-z)-2*w*vz)*dt;x+=vx*dt;y+=vy*dt;z+=vz*dt;
  const W_=Math.exp(z);o[f*3]=x+W_*.006*S2(t*.42);o[f*3+1]=y+W_*.004*S2(t*.55+1);o[f*3+2]=W_*(1+.012*S2(t*.33))}
 return o}
// ---- mapa
export class Mapa{constructor(n){const g=J(`data/geo_${n}.json`);this.g=g.c;this.O=g.O;this.A=g.A;this.n=n;this.P={};this.cam=[0,0,5000];this.capas=[]}
 async carga(l){for(const k of l){await carga({['m_'+k]:`assets/map_${k}.jpg`});this.capas.push({k,b:J(`data/rel_${k}.json`),im:IM['m_'+k]})}}
 path(k){if(!this.P[k]){const p=new Path2D();for(const pol of this.g[k].p)for(const h of pol){h.forEach(([x,y],i)=>i?p.lineTo(x,y):p.moveTo(x,y));p.closePath()}this.P[k]=p}return this.P[k]}
 km(lo,la){const R=6371.0088,f0=this.A*Math.PI/180,l=(lo-this.O)*Math.PI/180,p=la*Math.PI/180,d=1+Math.sin(f0)*Math.sin(p)+Math.cos(f0)*Math.cos(p)*Math.cos(l),k=Math.sqrt(2/d)*R;return[k*Math.cos(p)*Math.sin(l),-k*(Math.cos(f0)*Math.sin(p)-Math.sin(f0)*Math.cos(p)*Math.cos(l))]}
 get S(){return W/this.cam[2]}
 px([x,y]){const s=this.S;return[(x-this.cam[0])*s+W/2,(y-this.cam[1])*s+H/2]}
 pl(lo,la){return this.px(this.km(lo,la))}
 en(fn){const s=this.S;c.save();c.translate(W/2,H/2);c.scale(s,s);c.translate(-this.cam[0],-this.cam[1]);fn(s);c.restore()}
 fondo(t){c.fillStyle='#2c6892';c.fillRect(0,0,W,H);const s=this.S;for(const q of this.capas){const[X,Y,w,h]=q.b,K=q.im.width/w;const a=1;if(a<=0)continue;const[x0,y0]=this.px([X,Y]),x1=x0+w*s,y1=y0+h*s;if(x1<0||y1<0||x0>W||y0>H)continue;
   // recorte de origen: solo lo visible
   const sx=Math.max(0,-x0/s*K),sy=Math.max(0,-y0/s*K),sw=Math.min(q.im.width-sx,(W-Math.max(0,x0))/s*K+2),sh=Math.min(q.im.height-sy,(H-Math.max(0,y0))/s*K+2);
   if(a<1)c.globalAlpha=a;c.drawImage(q.im,sx,sy,sw,sh,x0+sx/K*s,y0+sy/K*s,sw/K*s,sh/K*s);c.globalAlpha=1}
  // olas
  this.olas(t)}
 olas(t){const s=this.S,st=Math.pow(2,Math.round(Math.log2(260/s)));c.save();c.strokeStyle='rgba(255,255,255,.34)';c.lineCap='round';const x0=this.cam[0]-W/2/s,y0=this.cam[1]-H/2/s;for(let i=Math.floor(x0/st);i*st<x0+W/s+st;i++)for(let j=Math.floor(y0/st);j*st<y0+H/s+st;j++){const h=hs(i*17.3+j*91.7);if(h<.45)continue;const X=(i+hs(i+j*3.1))*st,Y=(j+hs(j+i*5.7))*st;if(this.tierra(X,Y))continue;const[a,b]=this.px([X,Y]),u=(t*.22+h*5)%1,e=S2(u*Math.PI);c.globalAlpha=e*.75;c.lineWidth=3;const l=17+h*12;c.beginPath();c.moveTo(a-l+u*22,b);c.quadraticCurveTo(a-l/2+u*22,b-7,a+u*22,b);c.quadraticCurveTo(a+l/2+u*22,b-7,a+l+u*22,b);c.stroke()}c.restore()}
 tierra(x,y){if(!this.T){const n=1500,q=createCanvas(n,n),z=q.getContext('2d');z.scale(.1,.1);z.translate(7500,7500);z.fillStyle='#fff';z.strokeStyle='#fff';z.lineWidth=55;for(const k in this.g){const p=this.path(k);z.fill(p);z.stroke(p)}const d=z.getImageData(0,0,n,n).data;this.T=new Uint8Array(n*n);for(let i=0;i<n*n;i++)this.T[i]=d[i*4+3]>60}const i=Math.floor((x+7500)*.1),j=Math.floor((y+7500)*.1);return i<0||j<0||i>=1500||j>=1500||this.T[j*1500+i]}
 ojos(t,{fuera=[],mood={},look=null,min=26,max=92,solo=null}={}){const s=this.S;for(const k in this.g){const i=iso(k);if(fuera.includes(i)||(solo&&!solo.includes(i)))continue;const q=this.g[k],r=Math.min(q.r*s*.5,max);if(r<min*.62)continue;const[x,y]=this.px(q.c);if(x<-r||y<-r||x>W+r||y>H+r)continue;const v=mov(i,t),a=ss(r,min*.62,min);let l=[0,0];if(look){const d=Math.hypot(look[0]-x,look[1]-y)||1;l=[(look[0]-x)/d,(look[1]-y)/d]}c.save();c.globalAlpha*=a;cara(x+v.x*r,y+v.y*r*1.3,r,t,i,{m:mood[i]||'normal',look:l,rot:v.r*.7});c.restore()}}
}
