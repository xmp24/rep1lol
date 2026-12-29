// Núcleo: lienzo 1920x1080 lógico (SC escala), fondo con relieve 2.5D por píxel, bolas de país
import {createCanvas,loadImage,GlobalFonts,Path2D} from '@napi-rs/canvas';import fs from 'fs';
export const W=1920,H=1080,FPS=60,ROOT=new URL('.',import.meta.url).pathname,SC=+(process.env.SC||1);
export const PW=Math.round(W*SC),PH=Math.round(H*SC);
GlobalFonts.registerFromPath(ROOT+'assets/lilita.ttf','Lil');GlobalFonts.registerFromPath(ROOT+'assets/baloo-2-latin-700-normal.ttf','Bal');
export const cv=createCanvas(PW,PH);let _c=cv.getContext('2d');_c.imageSmoothingQuality='high';
export const c=new Proxy({},{get:(o,k)=>{const v=_c[k];return typeof v=='function'?v.bind(_c):v},set:(o,k,v)=>{_c[k]=v;return true}});
export const enLienzo=(k,fn)=>{const p=_c;_c=k.getContext('2d');_c.imageSmoothingQuality='high';try{fn()}finally{_c=p}};
export {createCanvas,loadImage,Path2D};
export const INK='#2a1712',CRE='#fff4dc',ORO='#ffc53d',ROJ='#e0413a',TAU=Math.PI*2,S2=Math.sin;
export const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,mix=(a,b,u)=>a+(b-a)*u,ss=(x,a=0,b=1)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const eo=x=>1-Math.pow(1-cl(x),3),back=x=>{x=cl(x);const s=1.7;return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
export const pop=(u,d=1e9,i=.32,o=.2)=>u<0||u>d?0:Math.min(back(u/i),1.15)*(d-u<o?ss((d-u)/o):1);
export const hs=n=>{let s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
export const J=f=>JSON.parse(fs.readFileSync(ROOT+f));
const IM={};export const img=k=>IM[k],pon=(k,v)=>{IM[k]=v};
const FL=J(fs.existsSync(ROOT+'data/iconos.json')?'data/iconos.json':'node_modules/@iconify-json/fluent-emoji/icons.json');
export async function icono(n,sz=512){const k='i_'+n;if(IM[k])return;const b=FL.icons[n]||FL.icons[FL.aliases?.[n]?.parent];if(!b)throw new Error('sin icono '+n);const s=b.width||FL.width||32,h=b.height||FL.height||32;
 const im=await loadImage(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${sz}" height="${sz}" viewBox="0 0 ${s} ${h}">${n=="maple-leaf"?b.body.replace(/#([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})([0-9A-Fa-f]{2})\b/g,(m,r,g,l)=>`rgb(${Math.min(255,parseInt(r,16)*1.05|0)},${parseInt(g,16)*.7+70|0},${parseInt(l,16)*.12|0})`):b.body}</svg>`)),k2=createCanvas(sz,sz);k2.getContext('2d').drawImage(im,0,0,sz,sz);IM[k]=k2}
export function ic(n,x,y,z,{rot=0,k=1,a=1,fx=1}={}){const m=IM['i_'+n];if(!m)throw new Error('icono no cargado '+n);if(k<=.01||a<=.01)return;c.save();c.globalAlpha*=a;c.translate(x,y);if(rot)c.rotate(rot);c.scale(k*fx,k);c.drawImage(m,-z/2,-z/2,z,z);c.restore()}
export const ancho=(s,z,f='Bal')=>{c.font=`${z}px ${f}`;return c.measureText(s).width};
export function TX(s,x,y,z,{f='Lil',col='#fff',o=INK,lw=.17,al='center',a=1,k=1,rot=0,g=null,sh=1}={}){if(a<=0||k<=.01)return;c.save();c.globalAlpha*=a;c.translate(x,y);if(rot)c.rotate(rot);if(k!=1)c.scale(k,k);c.font=`${z}px ${f}`;c.textAlign=al;c.textBaseline='middle';c.lineJoin='round';
 if(lw){c.strokeStyle=o;c.lineWidth=z*lw;if(sh)c.strokeText(s,0,z*.05);c.strokeText(s,0,0)}if(g){const q=c.createLinearGradient(0,-z*.5,0,z*.45);g.forEach((v,i)=>q.addColorStop(i/(g.length-1),v));c.fillStyle=q}else c.fillStyle=col;c.fillText(s,0,0);c.restore()}
export const GO=['#fff3b8','#ffd046','#f7921e'];
// ---- fondos
export const BG={};
export async function cargaBg(k){if(BG[k])return;let f=ROOT+`bg/${k}.jpg`;if(!fs.existsSync(f))f=ROOT+`../bg/raw/${k}.png`;const im=await loadImage(f),w=im.width,h=im.height,q=createCanvas(w,h),z=q.getContext('2d');z.drawImage(im,0,0);const T=new Uint8Array(z.getImageData(0,0,w,h).data.buffer);
 const w2=w>>2,h2=h>>2,q2=createCanvas(w2,h2),z2=q2.getContext('2d');z2.imageSmoothingQuality='high';z2.drawImage(q,0,0,w2,h2);const q3=createCanvas(w2,h2),z3=q3.getContext('2d');z3.filter='blur(2.2px)';z3.drawImage(q2,0,0);const B=new Uint8Array(z3.getImageData(0,0,w2,h2).data.buffer);
 const p=await loadImage(ROOT+`prof/${k}.png`),pw=320,ph=180,q4=createCanvas(pw,ph),z4=q4.getContext('2d');z4.filter='blur(2px)';z4.drawImage(p,0,0,pw,ph);const d=z4.getImageData(0,0,pw,ph).data,D=new Float32Array(pw*ph);for(let i=0;i<pw*ph;i++)D[i]=d[i*4]/255;
 // evita bordes del desenfoque
 let s=0,n=0;for(let i=130;i<190;i++)for(let j=136;j<150;j++){s+=D[j*pw+i];n++}BG[k]={T,w,h,B,w2,h2,D,df:s/n,im}}
const prof=(b,X,Y)=>{let x=cl(X/W,0.004,.996)*319,y=cl(Y/H,.004,.996)*179;const i=x|0,j=y|0,a=x-i,e=y-j,D=b.D,p=j*320+i,p1=i<319?1:0,p2=j<179?320:0;return (D[p]*(1-a)+D[p+p1]*a)*(1-e)+(D[p+p2]*(1-a)+D[p+p2+p1]*a)*e};
export const REL={v:1};const PF=d=>1+(cl(.3+.7*d,.25,1.12)-1)*REL.v;
export const cam={x:960,y:540,s:1.06};
// punto del cuadro (coord. fondo) -> pantalla
export function pr(k,X,Y){const b=BG[k],p=PF(prof(b,X,Y)/b.df),sb=1+(cam.s-1)*p;return[(X-960-(cam.x-960)*p)*sb+960,(Y-540-(cam.y-540)*p)*sb+540,sb]}
let OUT=null;
export function fondo(k,t,{amb=[],des=0,osc=0}={}){const b=BG[k],G=16;if(!OUT)OUT=_c.createImageData(PW,PH);const d=OUT.data,O32=new Uint32Array(d.buffer,d.byteOffset,PW*PH),gw=Math.ceil(PW/G)+1,gh=Math.ceil(PH/G)+1,U=new Float32Array(gw*gh),V=new Float32Array(gw*gh),F=new Float32Array(gw*gh);
 const fw=(b.w-1)/W,fh=(b.h-1)/H,cx=cam.x-960,cy=cam.y-540,s=cam.s;
 for(let j=0;j<gh;j++)for(let i=0;i<gw;i++){const X=i*G/SC-960,Y=j*G/SC-540;let u=X/s+960+cx,v=Y/s+540+cy,dd=0;for(let q=0;q<3;q++){dd=prof(b,u,v)/b.df;const p=PF(dd),sb=1+(s-1)*p;u=X/sb+960+cx*p;v=Y/sb+540+cy*p}
  for(const m of amb){const ex=(u-m.x)/m.rx,ey=(v-m.y)/m.ry,r=ex*ex+ey*ey;if(r>=1)continue;const q=(1-r)*(1-r)*(m.cual?1:Math.min(1,(1-r)*3));if(m.t=='agua'){u+=q*m.a*S2(v*.09+t*1.7+S2(u*.012+t*.6)*1.5);v+=q*m.a*.45*S2(u*.021+t*1.3+v*.05)}else if(m.t=='hoja'){const w=S2(t*1.15+u*.006)+.5*S2(t*2.3+v*.011+u*.01);u+=q*m.a*w;v+=q*m.a*.3*S2(t*1.7+u*.013)}else if(m.t=='tela'){v+=q*m.a*S2(u*.02-t*2.4);u+=q*m.a*.3*S2(t*1.9+u*.01)}else if(m.t=='calor'){u+=q*m.a*S2(v*.16-t*7)*S2(v*.05+t*2)}}
  const o=j*gw+i;U[o]=cl(u*fw,0,b.w-1.01);V[o]=cl(v*fh,0,b.h-1.01);F[o]=cl(des*1.25*ss(1.02-dd,.12,.7))}
 const T=b.T,w=b.w,B=b.B,w2=b.w2,k4=.25,mx2=b.w2-1.01,my2=b.h2-1.01;
 for(let gj=0;gj<gh-1;gj++){const y0=gj*G,y1=Math.min(PH,y0+G);for(let gi=0;gi<gw-1;gi++){const o=gj*gw+gi,x0=gi*G,x1=Math.min(PW,x0+G);const u00=U[o],u10=U[o+1],u01=U[o+gw],u11=U[o+gw+1],v00=V[o],v10=V[o+1],v01=V[o+gw],v11=V[o+gw+1],f0=F[o],f1=F[o+1],f2=F[o+gw],f3=F[o+gw+1],hayF=f0+f1+f2+f3>.02;
  for(let y=y0;y<y1;y++){const b1=(y-y0)/G;let u=u00+(u01-u00)*b1,v=v00+(v01-v00)*b1;const ue=u10+(u11-u10)*b1,ve=v10+(v11-v10)*b1,du=(ue-u)/G,dv=(ve-v)/G;let f=f0+(f2-f0)*b1;const df=((f1+(f3-f1)*b1)-f)/G;let q=y*PW+x0;
   for(let x=x0;x<x1;x++,u+=du,v+=dv,f+=df,q++){const i=u|0,j=v|0,a=((u-i)*256)|0,e=((v-j)*256)|0,p=(j*w+i)<<2,p2=p+(w<<2),w00=(256-a)*(256-e),w10=a*(256-e),w01=(256-a)*e,w11=a*e;let R=(T[p]*w00+T[p+4]*w10+T[p2]*w01+T[p2+4]*w11)>>>16,Gg=(T[p+1]*w00+T[p+5]*w10+T[p2+1]*w01+T[p2+5]*w11)>>>16,Bb=(T[p+2]*w00+T[p+6]*w10+T[p2+2]*w01+T[p2+6]*w11)>>>16;
    if(hayF&&f>.01){let uu=u*k4-.375,vv=v*k4-.375;if(uu<0)uu=0;if(vv<0)vv=0;if(uu>mx2)uu=mx2;if(vv>my2)vv=my2;const i=uu|0,j=vv|0,a=((uu-i)*256)|0,e=((vv-j)*256)|0,p=(j*w2+i)<<2,p2=p+(w2<<2),w00=(256-a)*(256-e),w10=a*(256-e),w01=(256-a)*e,w11=a*e;const g=(f*256)|0,h=256-g;R=(R*h+((B[p]*w00+B[p+4]*w10+B[p2]*w01+B[p2+4]*w11)>>>16)*g)>>8;Gg=(Gg*h+((B[p+1]*w00+B[p+5]*w10+B[p2+1]*w01+B[p2+5]*w11)>>>16)*g)>>8;Bb=(Bb*h+((B[p+2]*w00+B[p+6]*w10+B[p2+2]*w01+B[p2+6]*w11)>>>16)*g)>>8}
    O32[q]=0xff000000|(Bb<<16)|(Gg<<8)|R}}}}
 _c.putImageData(OUT,0,0);if(osc>0){c.fillStyle=`rgba(8,10,40,${osc})`;c.fillRect(0,0,W,H)}}
// ---- luces y partículas
let GLO=null;function gl(){if(GLO)return GLO;GLO=createCanvas(256,256);const q=GLO.getContext('2d'),g=q.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.45)');g.addColorStop(.6,'rgba(255,255,255,.1)');g.addColorStop(1,'rgba(255,255,255,0)');q.fillStyle=g;q.fillRect(0,0,256,256);return GLO}
const TIN={};export function brilloL(x,y,r,col='#ffcf7a',a=1){if(a<=.004||r<1)return;let s=TIN[col];if(!s){s=TIN[col]=createCanvas(256,256);const q=s.getContext('2d');q.drawImage(gl(),0,0);q.globalCompositeOperation='source-in';q.fillStyle=col;q.fillRect(0,0,256,256)}c.save();c.globalCompositeOperation='lighter';c.globalAlpha*=a;c.drawImage(s,x-r,y-r,2*r,2*r);c.restore()}
export function humo(x,y,r,a,col='#fff'){if(a<=.004)return;let s=TIN['h'+col];if(!s){s=TIN['h'+col]=createCanvas(128,128);const q=s.getContext('2d'),g=q.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,col);g.addColorStop(1,(col.length==4?'#'+[...col.slice(1)].map(q=>q+q).join(''):col)+'00');q.fillStyle=g;q.fillRect(0,0,128,128)}c.save();c.globalAlpha*=a;c.drawImage(s,x-r,y-r,2*r,2*r);c.restore()}
export function vapor(x,y,z,t,n=7,a=.2){for(let i=0;i<n;i++){const u=(t*.23+i/n+hs(i)*.3)%1;humo(x+S2(u*6+i*2+t*.6)*z*.22*(.3+u),y-u*z*1.5,z*(.16+.42*u),a*S2(u*Math.PI)*(1-u*.4))}}
export function estre(x,y,z,col='#fff',rot=0){if(z<=.5)return;c.save();c.translate(x,y);if(rot)c.rotate(rot);c.fillStyle=col;c.beginPath();for(let i=0;i<8;i++){const a=i/8*TAU,q=i%2?z*.18:z;i?c.lineTo(Math.cos(a)*q,S2(a)*q):c.moveTo(q,0)}c.closePath();c.fill();c.restore()}
// ---- personajes
export const P={us:{l:'#b3252f',e:[.42]},mx:{l:'#0f7a4b'},br:{l:'#0f8a3c',e:[.44]},gb:{l:'#1b2f6e'},fr:{l:'#22409b'},de:{l:'#2b2322'},it:{l:'#1f9a55'},eg:{l:'#b3202a'},in:{l:'#ef8a2c'},id:{l:'#d42a35'},jp:{l:'#c9ced8'}};
const RZ=840,BA={};export const BOLA=k=>BA[k];
function esfera(tex,kx,ky=.48){const tw=tex.width,th=tex.height,src=tex.getContext('2d').getImageData(0,0,tw,th).data,o=createCanvas(RZ,RZ),q=o.getContext('2d'),I=q.createImageData(RZ,RZ),d=I.data,R=RZ/2;
 for(let j=0;j<RZ;j++)for(let i=0;i<RZ;i++){const u=(i+.5-R)/R,v=(j+.5-R)/R,r2=u*u+v*v;if(r2>=1)continue;const z=Math.sqrt(1-r2),lo=Math.atan2(u,z)/(Math.PI/2),la=Math.asin(v)/(Math.PI/2);let fx=cl((.5+lo*kx)*tw-.5,0,tw-1.01),fy=cl((.5+la*ky)*th-.5,0,th-1.01);const x0=fx|0,y0=fy|0,ax=fx-x0,ay=fy-y0,p=(y0*tw+x0)*4,p2=p+tw*4;
  const n=Math.max(0,-.45*u-.62*v+.64*z);let s=.56+.5*ss(n,.02,.8);const rim=ss(r2,.7,1)*Math.max(0,.6*u+.6*v),e=(j*RZ+i)*4;
  // grano de pintura: pinceladas suaves
  const gr=(S2(i*.021+S2(j*.013)*2.2)*S2(j*.027+S2(i*.017)*1.7)*.5+hs(((i>>1)*131+(j>>1)*733)%9973)-.5)*9;
  for(let k=0;k<3;k++){const a=(src[p+k]*(1-ax)+src[p+4+k]*ax)*(1-ay)+(src[p2+k]*(1-ax)+src[p2+4+k]*ax)*ay;d[e+k]=mix(a,[236,214,180][k],.05)*s+rim*[84,62,96][k]+gr}d[e+3]=255*cl((1-Math.sqrt(r2))*R)}
 q.putImageData(I,0,0);const g=q.createRadialGradient(R*.62,R*.46,2,R*.62,R*.46,R*.55);g.addColorStop(0,'rgba(255,250,235,.5)');g.addColorStop(1,'rgba(255,250,235,0)');q.globalCompositeOperation='source-atop';q.fillStyle=g;q.fillRect(0,0,RZ,RZ);return o}
const EMB={mx:{f:q=>['#006847','#fff','#ce1126'].forEach((v,i)=>{q.fillStyle=v;q.fillRect(i*1024/3,0,1024/3+1,768)}),b:[345,180,680,590],p:[0,-.75,.38]},eg:{f:q=>['#ce1126','#fff','#000001'].forEach((v,i)=>{q.fillStyle=v;q.fillRect(0,i*256,1024,257)}),b:[390,262,634,506],p:[0,.72,.3]}};
export async function cargaBola(k){if(BA[k])return;const s=fs.readFileSync(ROOT+`flags/${k}.svg`,'utf8').replace(/<svg /,'<svg width="1024" height="768" preserveAspectRatio="none" ');const im=await loadImage(Buffer.from(s));let t=createCanvas(1024,768);t.getContext('2d').drawImage(im,0,0,1024,768);pon('f_'+k,t);const E=EMB[k];let em=null;
 if(E){const o=createCanvas(1024,768),oq=o.getContext('2d');E.f(oq);const A=t.getContext('2d').getImageData(0,0,1024,768),B=oq.getImageData(0,0,1024,768),n=createCanvas(1024,768),nq=n.getContext('2d'),I=nq.createImageData(1024,768);let x0=1e4,y0=1e4,x1=0,y1=0;for(let y=E.b[1];y<E.b[3];y++)for(let x=E.b[0];x<E.b[2];x++){const e=(y*1024+x)*4,d=Math.abs(A.data[e]-B.data[e])+Math.abs(A.data[e+1]-B.data[e+1])+Math.abs(A.data[e+2]-B.data[e+2]),al=cl((d-24)/50);if(al>0){for(let j=0;j<3;j++)I.data[e+j]=A.data[e+j];I.data[e+3]=255*al;if(al>.6){x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}}}nq.putImageData(I,0,0);em=[n,x0,y0,x1-x0+1,y1-y0+1];t=o}
 BA[k]=esfera(t,P[k].e?.[0]??.4);if(em){const q=BA[k].getContext('2d'),R=RZ/2,h=E.p[2]*R,w=h*em[3]/em[4];q.imageSmoothingQuality='high';q.drawImage(em[0],em[1],em[2],em[3],em[4],R+E.p[0]*R-w/2,R+E.p[1]*R-h/2,w,h)}}
const M={n:[.08,.08,0,0,0,0,.02,.02,1,1,.35,0,0],f:[.04,.04,0,0,.24,-.12,-.1,-.1,1.05,1.02,1,0,0],r:[.3,.3,0,0,.4,-.2,-.1,-.1,1,1,1,.5,1],e:[.26,.26,.42,.42,.08,.16,.5,.5,.85,1,-.55,0,0],d:[.4,.12,.08,-.05,.1,-.05,.2,-.35,.9,1,-.1,0,0],t:[.28,.28,-.4,-.4,0,-.05,-.5,-.5,1.12,1.02,-.7,0,0],m:[-.05,-.05,-.12,-.12,0,-.22,-.45,-.45,.6,1.12,-.6,.12,0],s:[-.1,-.1,0,0,0,-.3,-.1,-.1,.72,1.16,-.05,.35,0],o:[.3,.3,0,0,.12,-.08,.02,-.2,1,1,.75,0,0],z:[.62,.62,0,0,0,.02,0,0,1,1,.3,0,0],c:[1,1,0,0,0,-.05,-.1,-.1,1,1,.8,0,0]};
export const cara=(a,b,u)=>{const A=M[a]||M.n,B=M[b]||M.n;return A.map((v,i)=>mix(v,B[i],u))};
function ojo(r,d,q,look,bl,lid){const w=r*.262*q[9],h=r*.325*q[9],x=d*r*.285,y=-r*.12,li=d<0?q[0]:q[1],an=(d<0?q[2]:q[3])*-d;c.save();c.translate(x,y);
 if(q[12]>.5){c.lineWidth=r*.19;c.lineCap='round';c.strokeStyle='#fff';c.beginPath();c.arc(0,h*.35,w*.78,Math.PI*1.08,Math.PI*1.92);c.stroke();c.lineWidth=r*.085;c.strokeStyle=INK;c.stroke();c.restore();return}
 c.beginPath();c.ellipse(0,0,w,h,0,0,TAU);const gg=c.createLinearGradient(0,-h,0,h);gg.addColorStop(0,'#e4d8cf');gg.addColorStop(.35,'#ffffff');c.fillStyle=gg;c.fill();c.save();c.clip();
 const px=cl(look[0],-1,1)*w*.42,py=cl(look[1],-1,1)*h*.4,pr_=r*.13*q[8];c.fillStyle=INK;c.beginPath();c.arc(px,py,pr_,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(px-pr_*.35,py-pr_*.4,pr_*.36,0,TAU);c.fill();c.beginPath();c.arc(px+pr_*.4,py+pr_*.42,pr_*.15,0,TAU);c.fill();
 const L=Math.max(li,1-bl),yy=-h+2*h*L;c.fillStyle=lid;c.save();c.rotate(an*(1-L));c.fillRect(-w*2,-h*2.4,w*4,h*1.4+(yy+h));c.strokeStyle=INK;c.lineWidth=r*.04;c.beginPath();c.moveTo(-w*2,yy);c.lineTo(w*2,yy);c.stroke();c.restore();
 if(q[4]>.02){c.fillStyle=lid;c.beginPath();c.ellipse(0,h*(1.75-q[4]*1.25),w*1.5,h*.85,0,0,TAU);c.fill();c.strokeStyle=INK;c.lineWidth=r*.03;c.stroke()}
 c.restore();c.beginPath();c.ellipse(0,0,w,h,0,0,TAU);c.lineWidth=r*.045;c.strokeStyle=INK;c.stroke();c.restore()}
function ceja(r,d,q,cw){const a=(d<0?q[6]:q[7])*d,y=-r*.12-r*.325*q[9]-r*.12+q[5]*r*.5;c.save();c.translate(d*r*.3,y);c.rotate(-a);c.lineWidth=r*.09;c.lineCap='round';c.strokeStyle=cw;c.beginPath();c.moveTo(-r*.18,r*.02);c.quadraticCurveTo(0,-r*.07,r*.18,r*.02);c.stroke();c.restore()}
function boca(r,q,talk,t,mast){const op=cl(Math.max(q[11]*.7,talk*(.82+.18*S2(t*31)),mast?.35+.3*Math.abs(S2(t*9)):0)),s=q[10],w=r*mix(.2,.26+.045*S2(t*13),op)*(q[8]<.75&&op>.2?.8:1),cy=-s*r*.1,bo=op*r*.33;c.save();c.translate(0,r*.44);c.lineCap='round';c.lineJoin='round';
 if(mast){c.fillStyle='rgba(255,170,150,.0)'}
 if(op<.07){c.beginPath();c.moveTo(-w,cy);c.quadraticCurveTo(0,-cy*1.7,w,cy);c.lineWidth=r*.055;c.strokeStyle=INK;c.stroke()}
 else{const pa=()=>{c.beginPath();c.moveTo(-w,cy);const yT=-cy*.6-bo*.12,yB=Math.max(yT,cy*.4)+r*.05+bo*1.25;c.quadraticCurveTo(0,yT,w,cy);c.bezierCurveTo(w*1.05,cy+(yB-cy)*.75,w*.5,yB,0,yB);c.bezierCurveTo(-w*.5,yB,-w*1.05,cy+(yB-cy)*.75,-w,cy);c.closePath()};pa();c.fillStyle='#5a1420';c.fill();c.save();c.clip();if(op>.25){c.fillStyle='#fffaf0';c.fillRect(-w,-r*.2+Math.min(cy,0),w*2,r*.2+bo*.1+Math.max(0,-cy*.4))}c.fillStyle='#ea6a74';c.beginPath();c.ellipse(0,bo*1.15,w*.7,bo*.55,0,0,TAU);c.fill();c.restore();pa();c.lineWidth=r*.05;c.strokeStyle=INK;c.stroke()}c.restore()}
const FZ={us:.3,mx:1.1,br:2.3,gb:3.7,fr:4.9,de:5.2,it:6.1,eg:7.7,in:8.4,id:9.3,jp:10.6};
export function mov(id,t){const T=t+FZ[id]*1.7;let x=0,y=0,r=0,q=1;switch(id){case'us':r=S2(T*1.8)*.07;y=-Math.abs(S2(T*1.8))*.04;break;case'br':x=S2(T*4)*.07;r=S2(T*4+.7)*.1;y=-Math.abs(S2(T*4))*.05;break;case'mx':r=S2(T*2.2)*.1;y=-Math.abs(S2(T*2.2))*.045;break;case'gb':y=S2(T*1.1)*.015;r=S2(T*.7)*.03;break;case'fr':r=-.05+S2(T*1.05)*.09;x=S2(T*1.05)*.05;break;case'de':{const k=Math.floor(T*1.1),u=ss((T*1.1-k)*5);r=mix(k%2?-.05:.05,k%2?.05:-.05,u);break}case'it':x=S2(T*3)*.06;r=S2(T*3)*.13;y=-Math.abs(S2(T*6))*.03;break;case'eg':y=S2(T*.8)*.02;q=1+S2(T*.8)*.018;r=S2(T*.5)*.025;break;case'in':r=S2(T*2.7)*.12;x=S2(T*2.7+1)*.03;break;case'id':{const b=Math.abs(S2(T*2.6));y=-b*.08;q=1+(.5-b)*.06;r=S2(T*1.3)*.05;break}case'jp':y=S2(T*1.2)*.02;q=1+S2(T*1.2)*.015}return{x,y,r,q}}
export function guante(x,y,r,rot=0){c.save();c.translate(x,y);c.rotate(rot);c.beginPath();c.arc(0,0,r,0,TAU);const g=c.createRadialGradient(-r*.3,-r*.4,r*.1,0,0,r*1.1);g.addColorStop(0,'#fff');g.addColorStop(1,'#dccfc6');c.fillStyle=g;c.fill();c.lineWidth=r*.24;c.strokeStyle=INK;c.stroke();c.beginPath();c.moveTo(-r*.25,-r*.05);c.lineTo(-r*.25,r*.45);c.moveTo(r*.2,-r*.05);c.lineTo(r*.2,r*.45);c.lineWidth=r*.12;c.lineCap='round';c.stroke();c.restore()}
// o: m0,m1,u,talk,look,mano,mano2:[fn|icono,tam,rot], gorro:fn, k,rot,arriba,sombra,a,tinte:[color,fuerza],luz:color,mast,saluda,ap(lastar)
export function bola(id,x,y,r,t,o={}){const{m0='n',m1='n',u=1,talk=0,look=[0,0],k=1,rot=0,arriba=0,sombra=1,a=1,sinm=0,calma=1,tinte=null,luz=null,mast=0,ap=0}=o;if(k<=.01||a<=.01)return;const v=mov(id,t),q=cara(m0,m1,ss(u));c.save();c.globalAlpha*=a;c.translate(x,y);c.scale(k,k);
 const mx=v.x*r*calma,my=(v.y*calma-talk*.04)*r,sq=(1+(v.q-1)*calma+talk*.025)*(1-ap),ro=v.r*calma+rot;
 if(sombra){c.save();const alt=o.alto||0;c.globalAlpha*=sombra*(1-.6*cl(alt/200));c.translate(mx*.7,r*.98+alt);c.scale(1,.2);const g=c.createRadialGradient(0,0,r*.2,0,0,r*1.15);g.addColorStop(0,'rgba(20,8,20,.62)');g.addColorStop(.6,'rgba(20,8,20,.38)');g.addColorStop(1,'rgba(20,8,20,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,r*1.15,0,TAU);c.fill();c.restore()}
 c.translate(mx,my);c.translate(0,r);c.scale(2-sq,sq);c.translate(0,-r);
 const up=arriba+(m1=='m'||m1=='s'?.4*ss(u):0),hv=d=>{const w=talk>.05?S2(t*8+d*1.3)*.28:S2(t*2+d*1.7)*.07,an=.12-w*.9-up;return[d*r*1.0*Math.cos(an),r*1.0*S2(an)]};
 c.save();c.rotate(ro);if(o.atras)o.atras(r,t);c.drawImage(BA[id],-r,-r,2*r,2*r);
 if(tinte){c.save();c.beginPath();c.arc(0,0,r,0,TAU);c.clip();c.globalCompositeOperation='multiply';c.globalAlpha*=tinte[1];c.fillStyle=tinte[0];c.fillRect(-r,-r,2*r,2*r);c.restore()}
 if(luz){c.save();c.beginPath();c.arc(0,0,r,0,TAU);c.clip();c.globalCompositeOperation='lighter';const g=c.createRadialGradient(-r*.25*(o.lado||1),-r*.2,r*.75,-r*.12*(o.lado||1),-r*.1,r*1.12);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,luz);c.fillStyle=g;c.fillRect(-r,-r,2*r,2*r);c.restore()}
 c.beginPath();c.arc(0,0,r*.985,0,TAU);c.lineWidth=r*.055;c.strokeStyle=INK;c.stroke();
 const s=FZ[id]*3.1,pb=(t+s)%(2.6+hs(FZ[id])*2),bl=pb<.15?Math.abs(pb-.075)/.075:1,lk=[look[0]+S2(t*.8+s)*.1,look[1]+S2(t*.6+s*2)*.08];
 for(const d of[-1,1])ojo(r,d,q,lk,bl,P[id].l);if(q[12]<.5)for(const d of[-1,1])ceja(r,d,q,id=='de'?'#2a1712':INK);boca(r,q,talk,t,mast);
 if(m1=='t'&&u>.6){const e=(t*.55+s)%1;c.fillStyle='#9fdcff';c.strokeStyle=INK;c.lineWidth=r*.02;c.beginPath();c.ellipse(-r*.36,r*.2+e*r*.45,r*.05,r*.08,0,0,TAU);c.save();c.globalAlpha*=S2(e*Math.PI);c.fill();c.stroke();c.restore()}
 if(m1=='m'&&u>.5){const e=(t*.75)%1;c.save();c.globalAlpha*=S2(Math.min(1,e*1.2)*Math.PI);c.fillStyle='#b5e6ff';c.strokeStyle=INK;c.lineWidth=r*.025;c.beginPath();c.ellipse(r*.68,-r*.36+e*r*.35,r*.055,r*.09,0,0,TAU);c.fill();c.stroke();c.restore()}
 if(m1=='f'||m1=='r'){c.save();c.globalAlpha*=.35*ss(u);for(const d of[-1,1]){const g=c.createRadialGradient(d*r*.58,r*.24,0,d*r*.58,r*.24,r*.17);g.addColorStop(0,'#ff6d6d');g.addColorStop(1,'rgba(255,109,109,0)');c.fillStyle=g;c.fillRect(d*r*.58-r*.2,r*.04,r*.4,r*.4)}c.restore()}
 if(o.gorro)o.gorro(r,t);c.restore();
 if(!sinm){if(!o.mano2){const[p,z]=hv(-1);guante(p,z,r*.17,.35)}if(!o.mano){const[p,z]=hv(1);guante(p,z,r*.17,-.35)}}
 for(const[m,d]of[[o.mano,1],[o.mano2,-1]])if(m){const[p,z]=hv(d),w=S2(t*3+d)*.06;if(typeof m[0]=='function'){c.save();c.translate(p,z);c.rotate((m[2]||0)+w);m[0](r,t);c.restore()}else ic(m[0],p+d*r*.1,z-r*.14,r*(m[1]||.8),{rot:(m[2]||0)+w,fx:m[3]||1});guante(p,z,r*.16,-d*.3)}
 c.restore()}
// ---- cámara: muelle amortiguado
export function pista(ks,N){ks=[...ks].sort((a,b)=>a[0]-b[0]);const o=new Float64Array(N*3);let i=0,x=ks[0][1],y=ks[0][2],z=Math.log(ks[0][3]),vx=0,vy=0,vz=0,dt=1/FPS,ax=x,ay=y,az=z,w=3.4,tc=0;
 for(let f=0;f<N;f++){const t=f*dt;while(i+1<ks.length&&ks[i+1][0]<=t+1e-6){i++;w=ks[i][5]||3.4;if(ks[i][4]){tc=t;x=ax=ks[i][1];y=ay=ks[i][2];z=az=Math.log(ks[i][3]);vx=vy=vz=0}}const k=ks[i],q=1-Math.exp(-dt*7);ax+=(k[1]-ax)*q;ay+=(k[2]-ay)*q;az+=(Math.log(k[3])-az)*q;vx+=(w*w*(ax-x)-2*w*vx)*dt;vy+=(w*w*(ay-y)-2*w*vy)*dt;vz+=(w*w*(az-z)-2*w*vz)*dt;x+=vx*dt;y+=vy*dt;z+=vz*dt;
  let S=Math.exp(z)*(1+.016*(1-Math.exp(-(t-tc)*.5)))*(1+.006*S2(t*.5)),X=x+7*S2(t*.42),Y=y+4*S2(t*.55+1);S=Math.max(S,1.055);const mx=960-960/S-1,my=540-540/S-1;o[f*3]=cl(X,960-mx,960+mx);o[f*3+1]=cl(Y,540-my,540+my);o[f*3+2]=S}return o}
