// NUCLEO: lienzo virtual 1920x1080 (se escala a 2560x1440). Todo determinista en t.
import {createCanvas,loadImage,GlobalFonts,Path2D} from '@napi-rs/canvas';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const D=path.dirname(fileURLToPath(import.meta.url))+'/';for(const[f,n]of[['MB700','M7'],['MB900','M9'],['LIL','LIL']])GlobalFonts.registerFromPath(D+'fonts/'+f+'.ttf',n);
export {createCanvas,loadImage,Path2D};export const INK='#17121f',W=1920,H=1080;
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>clamp((t-a)/(b-a)),eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,back=x=>{const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const rnd=s=>{let a=Math.imul(s+1,2654435761)>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
// ---------- iconos (fluent-emoji) como pegatina con contorno negro
let IJ=null;const IC={};const ij=()=>IJ??=JSON.parse(fs.readFileSync(fs.existsSync(D+'iconos.json')?D+'iconos.json':'/home/claude/vis/m/node_modules/@iconify-json/fluent-emoji/icons.json'));
export const iconoBody=n=>{const k=n.toLowerCase().replace(/_/g,'-');return ij().icons[k]?k:null};
export async function cargaIcono(n){if(IC[n])return IC[n];const k=iconoBody(n);if(!k)throw Error('icono '+n);const b=ij().icons[k],S=560,im=await loadImage(Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${S}" height="${S}" viewBox="${b.left||0} ${b.top||0} ${b.width||ij().width||32} ${b.height||ij().height||32}">${b.body}</svg>`));
 const sil=createCanvas(S,S),q=sil.getContext('2d');q.drawImage(im,0,0,S,S);q.globalCompositeOperation='source-in';q.fillStyle=INK;q.fillRect(0,0,S,S);
 const P=24,cv=createCanvas(S+2*P,S+2*P),x=cv.getContext('2d');for(let i=0;i<24;i++){const a=i/24*6.2832;x.drawImage(sil,P+Math.cos(a)*15,P+Math.sin(a)*15)}x.drawImage(im,P,P,S,S);cv.k=(S+2*P)/S;return IC[n]=cv}
/** icon(x,nombre,cx,cy,alto,rot=0,flip=false,alpha=1) : hay que haberlo precargado con cargaIcono */
const MIP=new WeakMap();const mip=(c,px)=>{if(!(px>0))return c;let L=MIP.get(c);if(!L)MIP.set(c,L=[c]);let i=0;while(L[i].width>px*1.7&&L[i].width>40){if(!L[i+1]){const p=L[i],w=Math.max(8,Math.round(p.width/2)),q=createCanvas(w,w),y=q.getContext('2d');y.imageSmoothingEnabled=true;y.imageSmoothingQuality='high';y.drawImage(p,0,0,w,w);L[i+1]=q}i++}return L[i]};const esc_=x=>{const m=x.getTransform();return Math.hypot(m.a,m.b)};
export function icon(x,n,cx,cy,s,rot=0,flip=false,al=1){const c=IC[n];if(!c||!(s>.5))return;x.save();x.globalAlpha*=al;x.translate(cx,cy);x.rotate(rot);if(flip)x.scale(-1,1);const z=s*c.k;x.imageSmoothingQuality='high';x.drawImage(mip(c,z*esc_(x)),-z/2,-z/2,z,z);x.restore()}
// ---------- texto
export function txt(x,s,px,py,size,{font='M9',fill='#fff',stroke=INK,sw=.2,align='center',rot=0,al=1,sombra=true}={}){x.save();x.globalAlpha*=al;x.translate(px,py);x.rotate(rot);x.font=`${size}px ${font}`;x.textAlign=align;x.textBaseline='middle';x.lineJoin='round';if(sw){if(sombra){x.lineWidth=size*sw;x.strokeStyle='rgba(10,6,20,.4)';x.strokeText(s,0,size*.07)}x.lineWidth=size*sw;x.strokeStyle=stroke;x.strokeText(s,0,0)}x.fillStyle=fill;x.fillText(s,0,0);x.restore()}
export const YEL='#ffd42e';
export function rr(x,a,b,w,h,r,fill,stroke=INK,lw=9){x.beginPath();x.roundRect(a,b,w,h,r);if(fill){x.fillStyle=fill;x.fill()}if(stroke&&lw){x.lineWidth=lw;x.strokeStyle=stroke;x.stroke()}}
// ---------- mapa. mundo: X=lon, Y=-mercator(lat) en grados
export const my=l=>Math.log(Math.tan(Math.PI/4+l*Math.PI/360))*180/Math.PI;
const M=JSON.parse(fs.readFileSync(D+'mapa.json'));for(const c of M){let d='';for(const r of c.R){for(let i=0;i<r.length;i+=2)d+=(i?'L':'M')+r[i]+' '+r[i+1];d+='Z'}c.p=new Path2D(d);delete c.R;if(c.m){let e='';for(const r of c.m)for(let i=0;i<r.length;i+=2)e+=(i?'L':'M')+r[i]+' '+r[i+1];c.m=new Path2D(e)}}
export const PAIS=Object.fromEntries(M.map(c=>[c.c,c]));
export const HERO='in';const UX=80,UY=-my(23);// centro de India
/** posicion de USA para k (0=su sitio, 1=aparcado en Europa) */
/** k=0 en su sitio, 1=aparcada en Iberia con Portugal en el hueco de Banglades; e=escala por Mercator */
export const DEST={x:-21.2,y:-42.6,a:0,e:1.19};export const usT=k=>({x:lerp(UX,DEST.x,k),y:lerp(UY,DEST.y,k),a:DEST.a*k,e:lerp(1,DEST.e,k)});
/** punto (lon,lat) ORIGINAL de los 48 estados -> [X,Y] mundo con USA en k */
export function usP(lo,la,k=1){const T=usT(k),dx=lo-UX,dy=-my(la)-UY,c=Math.cos(T.a),s=Math.sin(T.a);return[T.x+(dx*c-dy*s)*T.e,T.y+(dx*s+dy*c)*T.e]}
export const LL=(lo,la)=>[lo,-my(la)];
/** proyecta punto mundo -> pantalla 1920x1080 con cam={x,y,z} (z=px por grado) */
export const pr=(cam,p)=>[960+(p[0]-cam.x)*cam.z,540+(p[1]-cam.y)*cam.z];
/** mapa(x,cam,{k:1 pos USA | null = no dibujar, us:{x,y,a}, col:{c:'#..'}, solo:[..], sea:'#', nieve:0..1, alfa:{c:.3}, off:{c:[dx,dy]}, oculta:['pt']}) */
export function mapa(x,cam,o={}){const{k=1,col={},sea='#5b83b8',nieve=0,oculta=[],off={}}=o;x.save();x.setTransform(...BASE(x));x.fillStyle=sea;x.fillRect(-60,-60,2040,1200);
 // olas suaves
 x.globalAlpha=.13;x.strokeStyle='#fff';x.lineWidth=3;const g=230;for(let i=-1;i<10;i++)for(let j=-1;j<6;j++){const a=((i*g+(j%2)*115-cam.x*cam.z*.999)%(g*10)+g*10)%(g*10)-g,b=((j*g-cam.y*cam.z)%(g*6)+g*6)%(g*6)-g/2;x.beginPath();x.arc(a,b-8,15,.5,2.64);x.stroke();x.beginPath();x.arc(a+27,b-8,15,.5,2.64);x.stroke()}x.globalAlpha=1;
 const L=x0=>{const v0=cam.x-(960+90)/cam.z,v1=cam.x+(960+90)/cam.z,w0=cam.y-(540+90)/cam.z,w1=cam.y+(540+90)/cam.z;const dib=(c,X=0,Y=0)=>{if(c.b[2]+X+x0<v0||c.b[0]+X+x0>v1||c.b[3]+Y<w0||c.b[1]+Y>w1)return;x.save();x.translate(960,540);x.scale(cam.z,cam.z);x.translate(-cam.x+x0+X,-cam.y+Y);x.fillStyle=mez(col[c.c]||c.col,'#f4faff',nieve*.82);x.fill(c.p,'evenodd');x.lineWidth=clamp(2.2+cam.z*.05,2.2,6)/cam.z;x.strokeStyle=INK;x.lineJoin='round';x.stroke(c.p);x.restore()};
  for(const c of M){if(c.c==HERO||oculta.includes(c.c))continue;const f=off[c.c];dib(c,...(f||[0,0]))}
  if(k!=null||o.us){const T=o.us||usT(k);x.save();x.translate(960,540);x.scale(cam.z,cam.z);x.translate(-cam.x+x0+T.x,-cam.y+T.y);x.rotate(T.a);const e=T.e||1;x.scale(e,e);x.translate(-UX,-UY);const u=PAIS[HERO];x.shadowColor='rgba(10,8,30,.55)';x.shadowBlur=26;x.shadowOffsetY=9;x.fillStyle=mez(col[HERO]||u.col,'#f4faff',nieve*.82);x.fill(u.p,'evenodd');x.shadowColor='transparent';if(cam.z>11&&u.m){x.lineWidth=clamp(1.4+cam.z*.022,1.6,4)/cam.z;x.strokeStyle='rgba(16,24,80,.42)';x.lineJoin='round';x.stroke(u.m)}x.lineWidth=clamp(3+cam.z*.06,3,7)/cam.z;x.strokeStyle=INK;x.lineJoin='round';x.stroke(u.p);x.restore()}};
 L(0);if(cam.x-960/cam.z<-180)L(-360);if(cam.x+960/cam.z>180)L(360);x.restore()}
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));const MZ={};export function mez(a,b,t){if(t<=0)return a;const k=a+b+t.toFixed(2);return MZ[k]??=(()=>{const p=hx(a),q=hx(b);return`rgb(${p.map((v,i)=>Math.round(lerp(v,q[i],t))).join(',')})`})()}
let _B=[1,0,0,1,0,0];export const setBase=b=>{_B=b};const BASE=()=>_B;
// ---------- bolas
const FC={};export async function cargaBola(c){if(FC[c])return FC[c];const R=560,p=6,S=2*R+2*p+150,cv=createCanvas(S,S),x=cv.getContext('2d');let f;
 if(c=='ak'){f=createCanvas(800,800);const q=f.getContext('2d');q.fillStyle='#0f3c8c';q.fillRect(0,0,800,800);q.fillStyle='#ffc61e';const st=(a,b,r)=>{q.beginPath();for(let i=0;i<10;i++){const g=-Math.PI/2+i*Math.PI/5,z=i%2?r*.42:r;q.lineTo(a+Math.cos(g)*z,b+Math.sin(g)*z)}q.fill()};for(const[a,b,r]of[[150,330,42],[265,235,42],[355,290,42],[430,400,42],[415,540,42],[600,560,42],[640,430,42],[640,150,70]])st(a,b,r)}
 else if(c=='us'){f=createCanvas(1200,1200);const q=f.getContext('2d');for(let i=0;i<11;i++){q.fillStyle=i%2?'#fff':'#c8203a';q.fillRect(0,i*1200/11,1200,1200/11+1)}q.fillStyle='#2a3c86';q.fillRect(0,0,590,1200/11*5);q.fillStyle='#fff';const st=(a,b,r)=>{q.beginPath();for(let i=0;i<10;i++){const g=-Math.PI/2+i*Math.PI/5,z=i%2?r*.42:r;q.lineTo(a+Math.cos(g)*z,b+Math.sin(g)*z)}q.fill()};for(let j=0;j<6;j++)for(let i=0;i<(j%2?5:6);i++)st(95+i*88+(j%2?44:0),72+j*82,30)}
 else{let s=fs.readFileSync((fs.existsSync(D+"banderas")?D+"banderas/":D+"node_modules/flag-icons/flags/1x1/")+c+".svg",'utf8').replace('<svg ','<svg width="1200" height="1200" ');f=await loadImage(Buffer.from(s))}
 // bandera curvada como una esfera (se calcula una vez por bola)
 {const w=Math.round(R*2.2),h=Math.round(R*2.1),t=createCanvas(w,h),q=t.getContext('2d');q.drawImage(f,0,0,w,h);const A=q.getImageData(0,0,w,h),B=q.createImageData(w,h),d=A.data,o=B.data;for(let j=0;j<h;j++)for(let i=0;i<w;i++){const u=i/w*2-1,v=j/h*2-1,r2=u*u+v*v,k=.87+.13*Math.min(1.35,r2),X=clamp((u*k+1)/2*w,0,w-1.01),Y=clamp((v*k+1)/2*h,0,h-1.01),xi=X|0,yi=Y|0,fx=X-xi,fy=Y-yi,p0=(yi*w+xi)*4,p1=p0+w*4,z=(j*w+i)*4;for(let c=0;c<4;c++)o[z+c]=(d[p0+c]*(1-fx)+d[p0+4+c]*fx)*(1-fy)+(d[p1+c]*(1-fx)+d[p1+4+c]*fx)*fy}q.putImageData(B,0,0);f=t}
 x.translate(S/2,S/2);x.save();forma(x,R);x.clip();x.fillStyle='#fff';x.fillRect(-R*1.2,-R*1.2,2.4*R,2.4*R);x.drawImage(f,-R*1.1,-R*1.05,R*2.2,R*2.1);const caja=()=>x.fillRect(-R*1.2,-R*1.2,2.4*R,2.4*R);
 // luz calida que satura el color (sin manchas blancas)
 let g=x.createRadialGradient(-R*.4,-R*.5,0,-R*.3,-R*.35,R*1.25);g.addColorStop(0,'rgba(255,226,170,.55)');g.addColorStop(.55,'rgba(255,226,170,.16)');g.addColorStop(1,'rgba(255,226,170,0)');x.globalCompositeOperation='soft-light';x.fillStyle=g;caja();
 // sombra de dibujos en dos tonos, borde suave
 x.globalCompositeOperation='multiply';const luna=(dx,dy,k,c)=>{x.save();x.translate(dx*R,dy*R);{const P=new Path2D(),a=R*1.06*k,b=R*.95*k;for(let i=0;i<=72;i++){const g=i/72*6.28318,c=Math.cos(g),s=Math.sin(g);P.lineTo(Math.sign(c)*Math.pow(Math.abs(c),.85)*a,Math.sign(s)*Math.pow(Math.abs(s),.85)*b)}P.closePath();P.rect(-2*R,-2*R,4*R,4*R);x.fillStyle=c;x.fill(P,'evenodd')}x.restore()};
 for(let i=0;i<7;i++)luna(-.085-i*.006,-.125-i*.008,.985,'rgba(96,72,150,.085)');for(let i=0;i<4;i++)luna(-.03,-.045-i*.006,.975,'rgba(70,44,120,.07)');
 // oclusion bajo el gorro
 g=x.createLinearGradient(0,-R*.97,0,-R*.52);g.addColorStop(0,'rgba(64,40,104,.5)');g.addColorStop(.55,'rgba(64,40,104,.2)');g.addColorStop(1,'rgba(64,40,104,0)');x.fillStyle=g;caja();
 // luz rebotada fina en el borde inferior
 x.globalCompositeOperation='source-over';x.lineCap='round';for(const[l,c]of[[.06,'rgba(190,170,255,.13)'],[.035,'rgba(205,190,255,.15)'],[.018,'rgba(215,200,255,.14)']]){x.beginPath();for(let i=6;i<=27;i++){const g=i/72*6.28318,c=Math.cos(g),s=Math.sin(g);x.lineTo(Math.sign(c)*Math.pow(Math.abs(c),.85)*R*1.0,Math.pow(Math.abs(s),.85)*R*.888)}x.lineWidth=l*R;x.strokeStyle=c;x.stroke()}
 // contorno: algo mas grueso abajo a la derecha
 x.fillStyle=INK;{const P=new Path2D();for(let i=0;i<=72;i++){const g=i/72*6.28318,c=Math.cos(g),s=Math.sin(g);P.lineTo(Math.sign(c)*Math.pow(Math.abs(c),.85)*R*1.036-R*.009,Math.sign(s)*Math.pow(Math.abs(s),.85)*R*.926-R*.013)}P.closePath();P.rect(-2*R,-2*R,4*R,4*R);x.fill(P,'evenodd')}x.restore();
 forma(x,R);x.lineWidth=R*.072;x.lineJoin='round';x.strokeStyle=INK;x.stroke();cv.R=R;cv.S=S;return FC[c]=cv}
export function forma(x,R){const a=R*1.06,b=R*.95,n=2.35;x.beginPath();for(let i=0;i<=72;i++){const g=i/72*6.28318,c=Math.cos(g),s=Math.sin(g);x.lineTo(Math.sign(c)*Math.pow(Math.abs(c),2/n)*a,Math.sign(s)*Math.pow(Math.abs(s),2/n)*b)}x.closePath()}
/** ojos(x,R,modo,blink 0..1,t) centrados en la bola */
export function ojos(x,R,e,bl=0,t=0){if(e=='none')return;const ex=.235*R,ey=.02*R,lw=.042*R;x.save();x.lineJoin=x.lineCap='round';x.lineWidth=lw;x.strokeStyle=INK;x.fillStyle='#fff';if(bl>.6&&!['sleep','squint','squash'].includes(e))e='sleep';
 for(const q of[-1,1]){x.save();x.translate(q*ex,ey);x.beginPath();
  if(e=='big'){x.ellipse(0,0,.165*R,.185*R,0,0,7)}else if(e=='dot'){x.ellipse(0,0,.085*R,.092*R,0,0,7)}
  else if(e=='flat'||e=='melt'){x.roundRect(-.17*R,-.055*R,.34*R,.125*R,.03*R)}
  else if(e=='happy'){x.moveTo(-.18*R,.07*R);x.bezierCurveTo(-.17*R,-.2*R,.17*R,-.2*R,.18*R,.07*R);x.quadraticCurveTo(0,-.03*R,-.18*R,.07*R);x.closePath()}
  else if(e=='angry'){x.moveTo(-.19*R*q*-1*-1,-.02*R);x.moveTo(q*.19*R,-.13*R);x.lineTo(-q*.17*R,.0*R);x.bezierCurveTo(-q*.14*R,.15*R,q*.16*R,.16*R,q*.19*R,-.13*R);x.closePath()}
  else if(e=='smug'){x.moveTo(-.18*R,-.03*R);x.lineTo(.18*R,-.03*R);x.bezierCurveTo(.17*R,.14*R,-.17*R,.14*R,-.18*R,-.03*R);x.closePath()}
  else if(e=='sad'||e=='cry'){x.moveTo(-q*.17*R,-.13*R);x.lineTo(q*.19*R,.01*R);x.bezierCurveTo(q*.15*R,.17*R,-q*.15*R,.17*R,-q*.17*R,-.13*R);x.closePath()}
  else if(e=='sleep'){x.moveTo(-.17*R,0);x.quadraticCurveTo(0,.12*R,.17*R,0);x.lineWidth=.11*R;x.strokeStyle='#fff';x.stroke();x.lineWidth=.052*R;x.strokeStyle=INK;x.stroke();x.restore();continue}
  else{/*squint, squash*/x.moveTo(-q*.0*R-q*-.14*R,-.11*R);x.lineTo(-q*.12*R,0);x.lineTo(q*.14*R,.11*R);x.lineWidth=.12*R;x.strokeStyle='#fff';x.stroke();x.lineWidth=.055*R;x.strokeStyle=INK;x.stroke();x.restore();continue}
  x.fill();if(e=='cry'){x.save();x.clip();x.fillStyle='#8fd4ff';x.fillRect(-R,.03*R+Math.sin(t*5)*.01*R,2*R,R);x.restore()}x.stroke();x.restore()}
 if(e=='cry')for(const q of[-1,1])for(let i=0;i<2;i++){const z=((t*1.3+i*.5+(q>0?.25:0))%1);x.save();x.globalAlpha*=1-z*z;x.translate(q*(ex+.1*R),ey+.16*R+z*.6*R);x.beginPath();x.moveTo(0,-.12*R);x.quadraticCurveTo(.1*R,.03*R,0,.07*R);x.quadraticCurveTo(-.1*R,.03*R,0,-.12*R);x.fillStyle='#7fd0ff';x.fill();x.lineWidth=.03*R;x.stroke();x.restore()}
 x.restore()}
let PC=null;export const setCara=f=>{PC=f};export const PIEL={in:'#e8903a',pk:'#1f7a4a',bd:'#1f8a5a',np:'#c8324e',lk:'#c98a2a',za:'#2f9a6a',ad:'#3a5cc0',eg:'#c8394a',us:'#d23a50',pt:'#1f9a55',es:'#f0b41e',fr:'#4a5fb8',gb:'#44549e',de:'#4a4654',it:'#3fae6e',ma:'#c8394a',ca:'#e04a55',mx:'#3a9a66',ie:'#3fae6e',gr:'#4f86d8',nl:'#d0455a',au:'#33489a',lu:'#57b8e0',ak:'#2c55a8',li:'#6fb9a0',ch:'#d8404a',tr:'#d8404a',fi:'#8fb0e0'};let HAT=null;export const setHats=h=>{HAT=h};
/** bola(x,{c,x,y,r,e='flat',hat=undefined(la suya)|'-'|nombre,rot,sx,sy,bl,t,al,frio}) */
export function bola(x,o){const c=FC[o.c];if(!c)return;const{r,e='flat',rot=0,sx=1,sy=1,bl=0,t=0,al=1}=o;x.save();x.globalAlpha*=al;x.translate(o.x,o.y);
 x.save();x.globalAlpha*=.28;x.fillStyle='#0a0618';x.beginPath();x.ellipse(r*.06,r*.93,r*.95*Math.abs(sx),r*.16,0,0,7);x.fill();x.restore();
 if(o.cen){x.rotate(rot);x.scale(sx,sy)}else{x.translate(0,r*.95);x.rotate(rot);x.scale(sx,sy);x.translate(0,-r*.95)}const k=r/c.R;{const m=x.getTransform(),e=Math.max(Math.hypot(m.a,m.b),Math.hypot(m.c,m.d));x.imageSmoothingQuality='high';x.drawImage(mip(c,c.S*k*e),-c.S/2*k,-c.S/2*k,c.S*k,c.S*k)}
 if(e=='melt'){x.save();x.globalAlpha*=.55;x.fillStyle='#ff6a3c';forma(x,r*.97);x.globalCompositeOperation='source-atop';x.globalAlpha=.25;x.fill();x.restore()}
 if(o.frio){x.save();forma(x,r*.98);x.clip();x.fillStyle='rgba(150,215,255,.32)';x.fillRect(-r*1.2,-r*1.2,r*2.4,r*2.4);x.restore()}
 if(o.cara&&PC)PC(x,r,o.cara,{piel:PIEL[o.c]});else ojos(x,r,e,bl,t);if(HAT&&o.hat!='-')HAT(x,o.hat,o.c,r,t);x.restore()}
/** mapa plano vertical 1080x1920 centrado en cam.{x,y}; se repite en horizontal */
export function mapaV(x,cam,sea='#3f8fd8'){const g=x.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#58a8ea');g.addColorStop(1,sea);x.fillStyle=g;x.fillRect(-80,-80,1240,2080);x.save();x.globalAlpha=.16;x.strokeStyle='#fff';x.lineWidth=4;const G=150;for(let i=-1;i<10;i++)for(let j=-1;j<15;j++){const a=(((i*G+(j%2)*75-cam.x*cam.z)%(G*9))+G*9)%(G*9)-G,b=(((j*G-cam.y*cam.z)%(G*14))+G*14)%(G*14)-G/2;x.beginPath();x.arc(a,b,14,.5,2.64);x.stroke()}x.restore();
 const w=540/cam.z+4,h=960/cam.z+4;for(const x0 of[-360,0,360,720])for(const c of M){if(c.b[2]-c.b[0]>300&&0)continue;if(c.b[2]+x0<cam.x-w||c.b[0]+x0>cam.x+w||c.b[3]<cam.y-h||c.b[1]>cam.y+h)continue;x.save();x.translate(540,960);x.scale(cam.z,cam.z);x.translate(x0-cam.x,-cam.y);x.fillStyle=c.col;x.fill(c.p,'evenodd');x.lineWidth=5/cam.z;x.strokeStyle=INK;x.lineJoin='round';x.stroke(c.p);x.restore()}}
