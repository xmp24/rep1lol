// Personajes: esfera con bandera real, bola de espejos que la tapa, cara con parametros continuos
import * as E from './eng.mjs';
export const {c,cl,mix,ss,sm,eo,back,pop,hs,S2,TAU,ic,createCanvas,loadImage,pon,img,W,H,ROOT}=E;
E.default;import {GlobalFonts} from '@napi-rs/canvas';import fs from 'fs';
GlobalFonts.registerFromPath(ROOT+'assets/lime.ttf','Lime');GlobalFonts.registerFromPath(ROOT+'assets/josef.ttf','Jos');
export const INK='#0a0f2c',ORO='#f0b93f',ORO2='#ffe39a',CHA='#fbeccb',NOC='#141b47',NOC2='#23307a',ROS='#ef6b95',TUR='#33c2b8',VIN='#7a1f4d',BLA='#ffffff';
// id -> numero, color de bola, parpado
export const P={es:{n:12,l:'#c8102e',nom:'ESPAÑA'},it:{n:13,c:[44,'#e9b13a'],l:'#1f9a55',nom:'ITALIA'},co:{n:4,c:[140,'#3fae5a'],l:'#e8bf12',nom:'COLOMBIA'},ec:{n:7,c:[22,'#ee7b2b'],l:'#e8bf12',nom:'ECUADOR'},dk:{n:2,c:[352,'#d8303c'],l:'#b3122a',nom:'DINAMARCA'},jp:{n:5,c:[335,'#ee6fa6'],l:'#c9ced8',nom:'JAPÓN'},pe:{n:9,c:[54,'#efd136'],l:'#c4162a',nom:'PERÚ'},br:{n:11,c:[186,'#2db7c4'],l:'#0f8a3c',nom:'BRASIL'},cl:{n:3,c:[285,'#a04fc4'],l:'#1c4fa8',nom:'CHILE'},ar:{n:1,c:[212,'#3f86e0'],l:'#5fa9dc',nom:'ARGENTINA'},mx:{n:6,c:[96,'#93c83c'],l:'#0c7a4e',nom:'MÉXICO'},ve:{n:8,c:[255,'#6a5be0'],l:'#e8bf12',nom:'VENEZUELA'},x:{n:10,c:[225,'#b9c3d6'],l:'#b98f4a',nom:'2026'},bb:{n:0,l:'#f3d27a',nom:'2027'}};
export const NUM=['','UNO','DOS','TRES','CUATRO','CINCO','SEIS','SIETE','OCHO','NUEVE','DIEZ','ONCE','DOCE','TRECE'];
export const IDS=Object.keys(P).filter(k=>k!='bb');
// ---- texturas
const RZ=420;
function esfera(tex,kx,ky=.48){const tw=tex.width,th=tex.height,src=tex.getContext('2d').getImageData(0,0,tw,th).data,o=createCanvas(RZ,RZ),q=o.getContext('2d'),I=q.createImageData(RZ,RZ),d=I.data,R=RZ/2;
 for(let j=0;j<RZ;j++)for(let i=0;i<RZ;i++){const u=(i+.5-R)/R,v=(j+.5-R)/R,r2=u*u+v*v;if(r2>=1.0)continue;const z=Math.sqrt(1-r2),lo=Math.atan2(u,z)/(Math.PI/2),la=Math.asin(v)/(Math.PI/2);
  let fx=(.5+lo*kx)*tw-.5,fy=(.5+la*ky)*th-.5;fx=cl(fx,0,tw-1.01);fy=cl(fy,0,th-1.01);const x0=fx|0,y0=fy|0,ax=fx-x0,ay=fy-y0,p=(y0*tw+x0)*4,p2=p+tw*4;
  const n=Math.max(0,-.42*u-.6*v+.68*z);let s=.62+.44*ss(n,.05,.75)+.1*ss(n,.8,1);const rim=ss(r2,.72,1)*Math.max(0,.6*u+.55*v);const e=(j*RZ+i)*4;
  for(let k=0;k<3;k++){const a=(src[p+k]*(1-ax)+src[p+4+k]*ax)*(1-ay)+(src[p2+k]*(1-ax)+src[p2+4+k]*ax)*ay;d[e+k]=a*s+rim*[70,90,170][k]}
  d[e+3]=255*cl((1-Math.sqrt(r2))*R)}
 q.putImageData(I,0,0);const g=q.createRadialGradient(R*.62,R*.5,2,R*.62,R*.5,R*.42);g.addColorStop(0,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');q.globalCompositeOperation='source-atop';q.fillStyle=g;q.fillRect(0,0,RZ,RZ);return o}
const hsl=(h,s,l)=>{const f=n=>{const k=(n+h/30)%12,a=s*Math.min(l,1-l);return 255*(l-a*Math.max(-1,Math.min(k-3,9-k,1)))};return[f(0),f(8),f(4)]};
const FA=8;function espejos(h,sat,k0){const R=RZ/2,out=[];const geo=new Float32Array(RZ*RZ*5);
 for(let j=0;j<RZ;j++)for(let i=0;i<RZ;i++){const u=(i+.5-R)/R,v=(j+.5-R)/R,r2=u*u+v*v,e=(j*RZ+i)*5;if(r2>=1){geo[e]=-1;continue}const z=Math.sqrt(1-r2),la=Math.asin(v),B=12,b=Math.floor((la/Math.PI+.5)*B),lac=((b+.5)/B-.5)*Math.PI,n=Math.max(6,Math.round(26*Math.cos(lac))),lo=Math.atan2(u,z),q=(lo/TAU+.5)*n+(b%2)*.5,t=Math.floor(q),loc=((t+.5-(b%2)*.5)/n-.5)*TAU;
  const fb=(la/Math.PI+.5)*B-b,fq=q-t,wq=Math.cos(la)*TAU/n*R*Math.max(.2,Math.cos(lo)),wb=Math.PI/B*R;const bo=Math.min(Math.min(fq,1-fq)*wq,Math.min(fb,1-fb)*wb);
  geo[e]=bo;geo[e+1]=Math.sin(loc)*Math.cos(lac);geo[e+2]=Math.sin(lac);geo[e+3]=Math.cos(loc)*Math.cos(lac);geo[e+4]=hs(b*31.7+t*7.3+h)}
 for(let f=0;f<FA;f++){const a=f/FA*TAU,lx=-.45+.5*Math.cos(a),ly=-.62+.22*Math.sin(a),lz=.65,o=createCanvas(RZ,RZ),q=o.getContext('2d'),I=q.createImageData(RZ,RZ),d=I.data;
  for(let p=0;p<RZ*RZ;p++){const e=p*5;if(geo[e]<0)continue;const n=geo[e+1]*lx+geo[e+2]*ly+geo[e+3]*lz,H1=geo[e+4],tw=.5+.5*Math.sin(a+H1*TAU);let l=.2+.36*cl(n)+.13*H1+(H1>.72?.3*tw*tw:0)+ss(n,.86,1)*.25;const hh=(h+(H1-.5)*34+360)%360;const C=hsl(hh,sat*(1-.35*ss(l,.6,.95)),cl(l,0,.96));const b=ss(geo[e],.6,2.6);const x=(p%RZ+.5-R)/R,y=((p/RZ|0)+.5-R)/R,rr=Math.sqrt(x*x+y*y);for(let k=0;k<3;k++)d[p*4+k]=C[k]*(.28+.72*b);d[p*4+3]=255*cl((1-rr)*R)}
  q.putImageData(I,0,0);out.push(o)}return out}
const BA={},CU={};
export async function cargaPer(ids,cub){for(const k of ids){if(BA[k])continue;let t;if(k=='x'||k=='bb'){t=createCanvas(1024,768);const q=t.getContext('2d');const g=q.createLinearGradient(0,0,0,768);if(k=='x'){g.addColorStop(0,'#f1d79a');g.addColorStop(1,'#c08f45')}else{g.addColorStop(0,'#fffdf4');g.addColorStop(1,'#ffe6a6')}q.fillStyle=g;q.fillRect(0,0,1024,768);q.strokeStyle=k=='x'?'rgba(110,66,20,.45)':'rgba(240,185,63,.5)';q.lineWidth=5;for(let i=0;i<=12;i++){q.beginPath();q.moveTo(i*1024/12,0);q.lineTo(i*1024/12,768);q.stroke()}for(let i=0;i<=9;i++){q.beginPath();q.moveTo(0,i*768/9);q.lineTo(1024,i*768/9);q.stroke()}
   if(k=='x'){q.strokeStyle='rgba(180,40,40,.55)';q.lineWidth=7;for(let i=0;i<12;i++)for(let j=0;j<9;j++)if(hs(i*7+j*3)>.25){const x=(i+.5)*1024/12,y=(j+.5)*768/9;q.beginPath();q.moveTo(x-18,y-16);q.lineTo(x+18,y+16);q.moveTo(x+18,y-16);q.lineTo(x-18,y+16);q.stroke()}}
   }
  else{const s=fs.readFileSync(ROOT+`assets/flags/${k}.svg`,'utf8').replace(/<svg /,'<svg width="1024" height="768" preserveAspectRatio="none" ');const im=await loadImage(Buffer.from(s));t=createCanvas(1024,768);t.getContext('2d').drawImage(im,0,0,1024,768)}
  BA[k]=esfera(t,{cl:.47,es:.42,br:.44,ar:.4,co:.4,ec:.4}[k]||.4)}
 for(const k of cub)if(!CU[k]&&P[k].c)CU[k]=espejos(P[k].c[0],k=='x'?.16:.78)}
// ---- estados de cara
//      lidI lidD angI angD bajo cejaY cejI cejD pup  ancho sonr abre arco
const M={n:[.10,.10,0,0,0,0,.02,.02,1,1,.35,0,0],f:[.05,.05,0,0,.28,-.12,-.1,-.1,1.05,1.02,1,.0,0],r:[.3,.3,0,0,.4,-.2,-.1,-.1,1,1,1,.5,1],e:[.28,.28,.42,.42,.08,.16,.5,.5,.85,1,-.55,0,0],d:[.42,.12,.08,-.05,.1,-.05,.2,-.35,.9,1,-.1,0,0],t:[.3,.3,-.4,-.4,0,-.05,-.5,-.5,1.1,1,-.7,0,0],m:[-.05,-.05,-.12,-.12,0,-.22,-.45,-.45,.6,1.12,-.6,.12,0],s:[-.1,-.1,0,0,0,-.3,-.1,-.1,.7,1.16,-.05,.35,0],o:[.38,.38,0,0,.12,-.06,.05,-.2,1,1,.75,0,0],z:[.9,.9,0,0,0,.05,0,0,1,1,.1,0,0]};
export const cara=(a,b,u)=>{const A=M[a]||M.n,B=M[b]||M.n;return A.map((v,i)=>mix(v,B[i],u))};
function ojo(r,d,q,look,bl,lid,t){const w=r*.265*q[9],h=r*.325*q[9],x=d*r*.285,y=-r*.13,li=d<0?q[0]:q[1],an=(d<0?q[2]:q[3])*-d;c.save();c.translate(x,y);
 if(q[12]>.5){c.lineWidth=r*.2;c.lineCap='round';c.strokeStyle='#fff';c.beginPath();c.arc(0,h*.35,w*.78,Math.PI*1.08,Math.PI*1.92);c.stroke();c.lineWidth=r*.1;c.strokeStyle=INK;c.stroke();c.restore();return}
 c.beginPath();c.ellipse(0,0,w,h,0,0,TAU);c.fillStyle='#fff';c.fill();c.save();c.clip();
 const px=cl(look[0],-1,1)*w*.42,py=cl(look[1],-1,1)*h*.4,pr=r*.125*q[8];c.fillStyle=INK;c.beginPath();c.arc(px,py,pr,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(px-pr*.35,py-pr*.4,pr*.36,0,TAU);c.fill();
 const L=Math.max(li,1-bl),yy=-h+2*h*L;c.fillStyle=lid;c.save();c.rotate(an*(1-L));c.fillRect(-w*2,-h*2.4,w*4,h*1.4+(yy+h));c.fillStyle='rgba(8,12,40,.28)';c.fillRect(-w*2,yy-r*.05,w*4,r*.05);c.strokeStyle=INK;c.lineWidth=r*.05;c.beginPath();c.moveTo(-w*2,yy);c.lineTo(w*2,yy);c.stroke();c.restore();
 if(q[4]>.02){c.fillStyle=lid;c.beginPath();c.ellipse(0,h*(1.75-q[4]*1.25),w*1.5,h*.85,0,0,TAU);c.fill();c.strokeStyle=INK;c.lineWidth=r*.04;c.stroke()}
 c.restore();c.beginPath();c.ellipse(0,0,w,h,0,0,TAU);c.lineWidth=r*.055;c.strokeStyle=INK;c.stroke();c.restore()}
function ceja(r,d,q){const a=(d<0?q[6]:q[7])*d,y=-r*.13-r*.325*q[9]-r*.12+q[5]*r*.5;c.save();c.translate(d*r*.3,y);c.rotate(-a);c.lineWidth=r*.1;c.lineCap='round';c.strokeStyle=INK;c.beginPath();c.moveTo(-r*.19,r*.02);c.quadraticCurveTo(0,-r*.07,r*.19,r*.02);c.stroke();c.restore()}
function boca(r,q,talk,t,cub){const op=cl(Math.max(q[11]*.7,talk*(.85+.15*S2(t*31)))),s=q[10],w=r*mix(.21,.27+.05*S2(t*13),op)*(q[8]<.75&&op>.2?.8:1),y0=r*.43,cy=-s*r*.1,bo=op*r*.34;c.save();c.translate(0,y0);c.lineCap='round';c.lineJoin='round';
 if(cub){const pa=()=>{c.beginPath();c.ellipse(0,0,w*1.05,r*.075+bo*.62,0,0,TAU)};pa();c.lineWidth=r*.13;c.strokeStyle=INK;c.stroke();c.lineWidth=r*.07;c.strokeStyle=ORO;c.stroke();c.fillStyle='#160a24';c.fill();if(op>.15){c.save();c.clip();c.fillStyle='#e85d78';c.beginPath();c.ellipse(0,bo*.6+r*.04,w*.7,bo*.42,0,0,TAU);c.fill();c.restore()}c.restore();return}
 if(op<.07){c.beginPath();c.moveTo(-w,cy);c.quadraticCurveTo(0,-cy*1.7,w,cy);c.lineWidth=r*.065;c.strokeStyle=INK;c.stroke();if(s>.5){for(const d of[-1,1]){c.beginPath();c.moveTo(d*w-d*r*.03,cy-r*.05);c.lineTo(d*w+d*r*.04,cy+r*.01);c.stroke()}}}
 else{const pa=()=>{c.beginPath();c.moveTo(-w,cy);const yT=-cy*.6-bo*.12,yB=Math.max(yT,cy*.4)+r*.05+bo*1.25;c.quadraticCurveTo(0,yT,w,cy);c.bezierCurveTo(w*1.05,cy+(yB-cy)*.75,w*.5,yB,0,yB);c.bezierCurveTo(-w*.5,yB,-w*1.05,cy+(yB-cy)*.75,-w,cy);c.closePath();};pa();c.fillStyle='#4a0d1c';c.fill();c.save();c.clip();if(op>.25){c.fillStyle='#fff';c.fillRect(-w,-r*.2+Math.min(cy,0),w*2,r*.2+bo*.1+Math.max(0,-cy*.4))}c.fillStyle='#ef6377';c.beginPath();c.ellipse(0,bo*1.15,w*.7,bo*.55,0,0,TAU);c.fill();c.restore();pa();c.lineWidth=r*.06;c.strokeStyle=INK;c.stroke()}
 c.restore()}
// ---- forma propia de moverse
export function mov(id,t){const T=t+hs(P[id].n*3.3)*9;let x=0,y=0,r=0,q=1;switch(id){case'es':r=S2(T*1.7)*.07;y=-Math.abs(S2(T*1.7))*.03;break;case'it':x=S2(T*2.9)*.07;r=S2(T*2.9)*.12;y=-Math.abs(S2(T*5.8))*.035;break;case'co':{const b=Math.abs(S2(T*3.1));y=-b*.1;q=1+(.5-b)*.08;break}case'ec':{const p=(T*.95)%1,b=p<.38?S2(p/.38*Math.PI):0;y=-b*.19;q=p<.38?1.05:1-.1*Math.exp(-(p-.38)*13);break}case'dk':{const k=Math.floor(T*1.1),u=ss((T*1.1-k)*5);r=mix(k%2?-.08:.08,k%2?.08:-.08,u);break}case'jp':y=S2(T*1.1)*.03;q=1+S2(T*1.1)*.02;break;case'pe':x=S2(T*2.1)*.05;r=S2(T*1.3)*.13;break;case'br':x=S2(T*4.2)*.07;r=S2(T*4.2+.7)*.1;y=-Math.abs(S2(T*4.2))*.06;break;case'cl':r=S2(T*.9)*.15;y=S2(T*1.8)*.02;break;case'ar':r=.06+S2(T*2.3)*.09;x=S2(T*1.15)*.06;y=-Math.max(0,S2(T*4.6))*.03;break;case'mx':r=S2(T*2.2)*.11;y=-Math.abs(S2(T*2.2))*.05;break;case've':x=S2(T*3.6)*.06;y=-Math.abs(S2(T*3.6))*.07;q=1+S2(T*7.2)*.025;break;case'x':y=.03+S2(T*1.4)*.025;r=S2(T*.8)*.05+S2(T*21)*.006;x=S2(T*21)*.006;q=.985;break;case'bb':{const b=Math.abs(S2(T*5));y=-b*.28;q=1+(.5-b)*.14;r=S2(T*2.5)*.15}}return{x,y,r,q}}
export function guante(x,y,r,rot=0){c.save();c.translate(x,y);c.rotate(rot);c.beginPath();c.arc(0,0,r,0,TAU);c.fillStyle='#fff';c.fill();c.lineWidth=r*.28;c.strokeStyle=INK;c.stroke();c.beginPath();c.moveTo(-r*.25,-r*.1);c.lineTo(-r*.25,r*.45);c.moveTo(r*.2,-r*.1);c.lineTo(r*.2,r*.45);c.lineWidth=r*.14;c.lineCap='round';c.stroke();c.restore()}
// o: m0,m1,u,talk,look,cub,mano:[fn|icono,tam,rot],mano2,gorro:fn,k,rot,arriba,sombra,enc(orvado),a
export function per(id,x,y,r,t,o={}){const{m0='n',m1='n',u=1,talk=0,look=[0,0],cub=false,k=1,rot=0,arriba=0,sombra=1,enc=0,a=1,sinm=0,calma=1}=o;if(k<=.01||a<=.01)return;const v=mov(id,t),q=cara(m0,m1,ss(u)),n=P[id].n;c.save();c.globalAlpha*=a;c.translate(x,y);c.scale(k,k);
 const mx=v.x*r*calma,my=(v.y*calma-talk*.045)*r,sq=1+(v.q-1)*calma+talk*.03,ro=v.r*calma+rot;
 if(sombra){c.save();c.globalAlpha*=.34*sombra;c.fillStyle='#04071c';c.beginPath();c.ellipse(mx*.7,r*1.0,r*(.86+v.y*.8),r*.15,0,0,TAU);c.fill();c.restore()}
 c.translate(mx,my);c.translate(0,r);c.scale(2-sq,sq*(1-enc*.08));c.translate(0,-r);
 const hv=d=>{const w=talk>.05?S2(t*8+d*1.3)*.3:S2(t*2+d*1.7)*.08,up=arriba+(m1=='m'||m1=='s'?.45*ss(u):0);return[d*r*(1.1+.04*S2(t*2.6+d)),r*(.38-w-up*.95)]};
 if(!sinm&&!o.mano2){const[p,s]=hv(-1);guante(p,s,r*.17,.3)}if(!sinm&&!o.mano){const[p,s]=hv(1);guante(p,s,r*.17,-.3)}
 c.save();c.rotate(ro);
 if(cub){const f=((t*.55+n*.31)%1+1)%1*FA,i=f|0;c.drawImage(CU[id][i],-r,-r,2*r,2*r);c.save();c.globalAlpha*=f-i;c.drawImage(CU[id][(i+1)%FA],-r,-r,2*r,2*r);c.restore();
  for(let j=0;j<4;j++){const z=hs(n*7+j*3.1),e=(t*.7+z*5)%1.9;if(e<.5){const g=z*TAU*3,rr=r*(.35+.5*hs(j+n)),b=S2(e/.5*Math.PI);brillo(Math.cos(g)*rr,S2(g)*rr,r*.2*b)}}}
 else c.drawImage(BA[id],-r,-r,2*r,2*r);
 c.beginPath();c.arc(0,0,r,0,TAU);c.lineWidth=r*.072;c.strokeStyle=INK;c.stroke();
 if(cub){ // antifaz de la bola: dos ventanas con marco dorado, enganche y medalla
  for(const d of[-1,1]){c.beginPath();c.ellipse(d*r*.285,-r*.13,r*.265*q[9]+r*.07,r*.325*q[9]+r*.07,0,0,TAU);c.fillStyle='#1c1036';c.fill();c.lineWidth=r*.1;c.strokeStyle=INK;c.stroke();c.lineWidth=r*.055;c.strokeStyle=ORO;c.stroke()}
  c.fillStyle=ORO;c.strokeStyle=INK;c.lineWidth=r*.05;c.beginPath();c.arc(0,-r*1.22,r*.1,0,TAU);c.stroke();c.lineWidth=r*.05;c.strokeStyle=ORO;c.stroke();c.strokeStyle=INK;c.beginPath();c.roundRect(-r*.2,-r*1.14,r*.4,r*.2,r*.05);c.fill();c.stroke()}
 const s=hs(n*5.1)*7,pb=(t+s)%(2.7+hs(n)*2),bl=pb<.15?Math.abs(pb-.075)/.075:1,lk=[look[0]+S2(t*.8+s)*.12+(Math.floor(t*.7+s)%5==0?.25:0),look[1]+S2(t*.6+s*2)*.1];
 for(const d of[-1,1])ojo(r,d,q,lk,bl,cub?P[id].c[1]:P[id].l,t);if(q[12]<.5||!cub)for(const d of[-1,1])ceja(r,d,q);
 boca(r,q,talk,t,cub);
 if(cub){c.save();c.translate(0,-r*.77);c.beginPath();for(let i=0;i<24;i++){const g=i/24*TAU,R=r*(i%2?.25:.285);i?c.lineTo(Math.cos(g)*R,S2(g)*R):c.moveTo(Math.cos(g)*R,S2(g)*R)}c.closePath();c.fillStyle=ORO;c.fill();c.lineWidth=r*.045;c.strokeStyle=INK;c.stroke();c.beginPath();c.arc(0,0,r*.2,0,TAU);c.fillStyle='#fff8e0';c.fill();c.fillStyle=INK;c.font=`${r*(n>9?.29:.35)}px Lime`;c.textAlign='center';c.textBaseline='middle';c.fillText(String(n),0,r*.025);c.restore()}
 if((id=='x'||id=='bb')&&!cub){const vj=id=='x';c.save();c.beginPath();c.arc(0,0,r,0,TAU);c.clip();c.beginPath();c.moveTo(-r,-r*.52);c.quadraticCurveTo(0,-r*.74,r,-r*.52);c.lineTo(r,-r*.84);c.quadraticCurveTo(0,-r*1.06,-r,-r*.84);c.closePath();c.fillStyle=vj?'#7a1f4d':'#33c2b8';c.fill();c.lineWidth=r*.045;c.strokeStyle=INK;c.stroke();c.restore();c.fillStyle='#ffe9ae';c.font=`${r*.3}px Lime`;c.textAlign='center';c.textBaseline='middle';[...(vj?'2026':'2027')].forEach((d,i)=>{const a=(i-1.5)*.2;c.save();c.translate(S2(a)*r*1.05,-r*.765+(1-Math.cos(a))*r*.45);c.rotate(a*.7);c.strokeStyle=INK;c.lineWidth=r*.07;c.lineJoin='round';c.strokeText(d,0,0);c.fillText(d,0,0);c.restore()})}
 if(id=='x'&&!cub){c.fillStyle='#fffdf5';c.strokeStyle=INK;c.lineWidth=r*.05;for(const d of[-1,1]){c.beginPath();c.moveTo(0,r*.3);c.quadraticCurveTo(d*r*.18,r*.2,d*r*.42,r*.4);c.quadraticCurveTo(d*r*.2,r*.42,0,r*.36);c.closePath();c.fill();c.stroke()}}
 if(m1=='t'&&u>.6&&!cub){const e=(t*.55+s)%1;c.fillStyle='#8fd3ff';c.strokeStyle=INK;c.lineWidth=r*.025;c.beginPath();c.ellipse(-r*.36,r*.2+e*r*.5,r*.055,r*.085,0,0,TAU);c.globalAlpha*=S2(e*Math.PI);c.fill();c.stroke();c.globalAlpha=1}
 if(o.gorro)o.gorro(r,t);c.restore();
 if((m1=='m')&&u>.5)for(let i=0;i<2;i++){const e=(t*1.2+i*.5)%1;c.save();c.globalAlpha*=1-e;c.fillStyle='#a9e1ff';c.strokeStyle=INK;c.lineWidth=r*.03;c.beginPath();c.ellipse((i?1:-1)*r*(.85+e*.2),-r*.55+e*r*.5,r*.06,r*.1,0,0,TAU);c.fill();c.stroke();c.restore()}
 for(const[m,d]of[[o.mano,1],[o.mano2,-1]])if(m){const[p,s2]=hv(d);const w=S2(t*3+d)*.07;if(typeof m[0]=='function'){c.save();c.translate(p,s2);c.rotate((m[2]||0)+w);m[0](r,t);c.restore()}else ic(m[0],p+d*r*.1,s2-r*.12,r*(m[1]||.8),{rot:(m[2]||0)+w,fx:d});guante(p,s2,r*.17,-d*.3)}
 c.restore()}
export function brillo(x,y,z,col='#fff'){if(z<=.5)return;c.save();c.translate(x,y);c.fillStyle=col;c.beginPath();for(let i=0;i<8;i++){const a=i/8*TAU,q=i%2?z*.16:z;i?c.lineTo(Math.cos(a)*q,S2(a)*q):c.moveTo(q,0)}c.closePath();c.fill();c.restore()}
// ---- la bola se rompe: u = segundos desde el golpe
export function rota(id,x,y,r,u){if(u<0||u>2.2)return;const col=P[id].c?.[0]??44,sat=id=='x'?16:78;if(u<.3){const e=u/.3;c.save();c.globalAlpha=1-e;c.lineWidth=r*.3*(1-e)+2;c.strokeStyle='#fff';c.beginPath();c.arc(x,y,r*(1+e*1.5),0,TAU);c.stroke();c.lineWidth*=.5;c.strokeStyle=ORO;c.beginPath();c.arc(x,y,r*(1+e*2.1),0,TAU);c.stroke();c.restore()}
 if(u<.14){c.save();c.globalAlpha=1-u/.14;c.fillStyle='#fff';c.beginPath();c.arc(x,y,r*1.25,0,TAU);c.fill();c.restore()}
 for(let i=0;i<64;i++){const h1=hs(i*3.7+P[id].n),h2=hs(i*9.1+2),h3=hs(i*5.3+7),a=h1*TAU,sp=r*(3+h2*7),px=x+Math.cos(a)*(r*.5+sp*(1-Math.exp(-u*2.2))/2.2),py=y+S2(a)*(r*.5+sp*.8*(1-Math.exp(-u*2.2))/2.2)-r*1.8*u+r*4.6*u*u,z=r*(.09+.12*h3),e=cl((2.1-u)/.6);if(e<=0)continue;c.save();c.globalAlpha*=e;c.translate(px,py);c.rotate(u*(h2-.5)*22+a);c.scale(1,.25+.75*Math.abs(Math.cos(u*(6+h3*9)+a)));const f=.5+.5*S2(u*(14+h1*10)+a);c.fillStyle=i%5==0?ORO:`hsl(${col+(h3-.5)*30} ${sat}% ${45+f*45}%)`;c.beginPath();c.moveTo(-z,-z);c.lineTo(z,-z*.8);c.lineTo(z*.8,z);c.lineTo(-z*.9,z*.7);c.closePath();c.fill();c.lineWidth=2.4;c.strokeStyle=INK;c.stroke();c.restore();if(i%7==0)brillo(px+z,py-z,z*1.6*f*e)}}
export const TX=(s,x,y,z,{f='Lime',col=ORO,o=INK,lw=.16,al='center',a=1,k=1,rot=0,g=null}={})=>{if(a<=0||k<=.01)return;c.save();c.globalAlpha*=a;c.translate(x,y);if(rot)c.rotate(rot);if(k!=1)c.scale(k,k);c.font=`${z}px ${f}`;c.textAlign=al;c.textBaseline='middle';c.lineJoin='round';if(lw){c.strokeStyle=o;c.lineWidth=z*lw;c.strokeText(s,0,0)}if(g){const q=c.createLinearGradient(0,-z*.5,0,z*.4);g.forEach((v,i)=>q.addColorStop(i/(g.length-1),v));c.fillStyle=q}else c.fillStyle=col;c.fillText(s,0,0);c.restore()};
export const ancho=(s,z,f='Jos')=>{c.font=`${z}px ${f}`;return c.measureText(s).width};
export const CAM={x:960,y:540,s:1};
// capa con paralaje p (1 = plano de los personajes)
export function par(p,fn){c.save();const m=c.getTransform();c.translate((CAM.x-960)*(1-p),(CAM.y-540)*(1-p));fn();c.restore()}
export function rot(x,y,s,z){const w=ancho(s,z,'Lime')+70;c.save();c.translate(x,y);c.beginPath();c.moveTo(-w/2,-z*.72);c.lineTo(w/2,-z*.72);c.lineTo(w/2+26,0);c.lineTo(w/2,z*.72);c.lineTo(-w/2,z*.72);c.lineTo(-w/2-26,0);c.closePath();c.fillStyle=VIN;c.fill();c.lineWidth=9;c.strokeStyle=INK;c.lineJoin='round';c.stroke();c.lineWidth=4;c.strokeStyle=ORO;c.stroke();TX(s,0,3,z,{col:ORO2,lw:.1});c.restore()}
