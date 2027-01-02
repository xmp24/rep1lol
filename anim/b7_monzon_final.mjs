// B7: monzon, adios, tirones, diwali, falta Gran Bretaña, final
import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
import * as N from '../nucleo.mjs';import {pintaCara,actua} from '../cara.mjs';import {hat} from '../gorros.mjs';
const{INK,clamp,lerp,seg,eo,eio,back,rnd,txt,rr,LL,usP,PAIS,mez,pr,createCanvas}=N;
const D=path.dirname(fileURLToPath(import.meta.url))+'/../',TAU=Math.PI*2,{sin,cos,abs,floor,max,min,PI}=Math;
// ================= utiles de dibujo
/** pieza con contorno grueso, sombra interior abajo-derecha y brillo arriba-izquierda */
function S(x,f,fill,{lw=9,sh=14,sa=.2,hl=0,den=null,st=INK}={}){x.lineJoin=x.lineCap='round';x.beginPath();f(x);x.fillStyle=fill;x.fill();
 if(sh||hl||den){x.save();x.beginPath();f(x);x.clip();if(den)den(x);if(sh){x.beginPath();x.rect(-4000,-4000,8000,8000);x.translate(-sh,-sh);f(x);x.fillStyle=`rgba(25,8,50,${sa})`;x.fill('evenodd');x.translate(sh,sh)}if(hl){x.beginPath();x.rect(-4000,-4000,8000,8000);x.translate(hl,hl);f(x);x.fillStyle='rgba(255,255,255,.34)';x.fill('evenodd')}x.restore()}
 if(lw){x.beginPath();f(x);x.lineWidth=lw;x.strokeStyle=st;x.stroke()}}
const L=(x,P,lw,c=INK,cl)=>{x.lineJoin=x.lineCap='round';x.beginPath();P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));if(cl)x.closePath();x.lineWidth=lw;x.strokeStyle=c;x.stroke()};
const L2=(x,P,lw,c,b=8)=>{L(x,P,lw+b*2);L(x,P,lw,c)};
const circ=(a,b,r)=>x=>{x.moveTo(a+r,b);x.arc(a,b,r,0,TAU)},el=(a,b,r,s,g=0)=>x=>{x.moveTo(a+r*cos(g),b+r*sin(g));x.ellipse(a,b,r,s,g,0,TAU)},caja=(a,b,w,h,r=12)=>x=>x.roundRect(a,b,w,h,r),poli=P=>x=>{P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath()};
const en=(x,X,Y,f,{rot=0,k=1,sx=1,sy=1,al=1}={})=>{x.save();x.globalAlpha*=al;x.translate(X,Y);x.rotate(rot);x.scale(k*sx,k*sy);f(x);x.restore()};
const suelo=(x,X,Y,w,a=.26)=>{x.save();x.globalAlpha*=a;x.fillStyle='#0a0618';x.beginPath();x.ellipse(X,Y,w,w*.13,0,0,TAU);x.fill();x.restore()};
const estrella=(a,b,r,k=.44,n=5,g=0)=>x=>{for(let i=0;i<n*2;i++){const z=i%2?r*k:r,w=-PI/2+g+i*PI/n;i?x.lineTo(a+cos(w)*z,b+sin(w)*z):x.moveTo(a+cos(w)*z,b+sin(w)*z)}x.closePath()};
const pop=(t,a,d=.3)=>back(seg(t,a,a+d));
/** de mundo a pantalla fija: dibuja alineado con C.scr() dentro de f0/f1 */
const pan=(x,C)=>{x.translate(C.cm.x,C.cm.y);x.scale(1/C.cm.z,1/C.cm.z);x.translate(-960,-540)};
/** camara de mapa clavada al mundo: el punto de mapa P queda en (wx,wy) del mundo con z px/grado */
const rig=(C,P,wx,wy,z)=>({x:P[0]+(C.cm.x-wx)/z,y:P[1]+(C.cm.y-wy)/z,z:z*C.cm.z});
const QUIETO=()=>({x:960,y:540,z:1});
function puf(x,X,Y,q,R,n=9,c='#fff',sd=1){if(q<=0||q>=1)return;const r=rnd(sd*37+5);for(let i=0;i<n;i++){const a=i/n*TAU+r()*.5,l=R*eo(q)*(.65+.45*r()),s=R*(.2+.14*r())*(1-q*q);S(x,circ(X+cos(a)*l,Y+sin(a)*l*.62,s),c,{lw:6,sh:s*.3,sa:.12})}}
function salpica(x,X,Y,q,R,n=11,sd=3){if(q<=0||q>=1)return;const r=rnd(sd*91);x.save();x.globalAlpha*=1-q*.6;L(x,Array.from({length:25},(_,i)=>[X+cos(i/24*TAU)*R*(.3+q*.9),Y+sin(i/24*TAU)*R*(.3+q*.9)*.26]),7*(1-q)+2,'#fff');x.restore();for(let i=0;i<n;i++){const a=-PI*(.12+.76*(i+.5*r())/n),v=R*(1.1+.8*r()),px=X+cos(a)*v*q*1.05,py=Y+sin(a)*v*q*1.9+R*1.9*q*q,s=R*(.085+.07*r())*(1-q*.6);S(x,x=>{x.moveTo(px,py-s*1.5);x.quadraticCurveTo(px+s*1.2,py,px,py+s);x.quadraticCurveTo(px-s*1.2,py,px,py-s*1.5);x.closePath()},i%3?'#9fdcff':'#fff',{lw:min(5,s*.42),sh:0})}}
function vaho(x,X,Y,t,R,dir=1,n=3,a0=.9){for(let i=0;i<n;i++){const q=(t*.85+i/n)%1,s=R*(.25+.75*q);x.save();x.globalAlpha*=a0*sin(q*PI);x.fillStyle='#fff';for(const[a,b,z]of[[0,0,1],[.8,-.25,.75],[-.75,.15,.65]]){x.beginPath();x.arc(X+dir*R*2.6*q+a*s,Y-R*1.1*q*q+b*s,s*z,0,TAU);x.fill()}x.restore()}}
/** vapor que sube serpenteando */
function vapor(x,X,Y,t,h,w=12,n=3,sep=46,c='#fff'){for(let i=0;i<n;i++){const o=(i-(n-1)/2)*sep,q=(t*.75+i*.37)%1,P=[];for(let j=0;j<=14;j++){const u=j/14;P.push([X+o+sin(u*6.5-t*5+i*2)*(7+15*u),Y-h*(u*.62+q*.38)])}x.save();x.globalAlpha*=sin(q*PI)*.9;L(x,P,w+9,'rgba(23,18,31,.35)');L(x,P,w,c);x.restore()}}
let RAW=null;const CF={};const centro=c=>{if(CF[c])return CF[c];RAW??=JSON.parse(fs.readFileSync(D+'mapa.json'));const M=RAW.filter(z=>z.c==c).sort((a,b)=>b.R.flat().length-a.R.flat().length)[0],Rs=M.R,a=r=>{let s=0;for(let i=0;i<r.length;i+=2){const j=(i+2)%r.length;s+=r[i]*r[j+1]-r[j]*r[i+1]}return abs(s/2)};const r=[...Rs].sort((p,q)=>a(q)-a(p))[0];let b=[1e9,1e9,-1e9,-1e9],A=0,X=0,Y=0;for(let i=0;i<r.length;i+=2){const j=(i+2)%r.length,w=r[i]*r[j+1]-r[j]*r[i+1];A+=w;X+=(r[i]+r[j])*w;Y+=(r[i+1]+r[j+1])*w;b=[min(b[0],r[i]),min(b[1],r[i+1]),max(b[2],r[i]),max(b[3],r[i+1])]}let d='';for(const q of Rs){for(let i=0;i<q.length;i+=2)d+=(i?'L':'M')+q[i]+' '+q[i+1];d+='Z'}return CF[c]={x:X/3/A,y:Y/3/A,b,p:new N.Path2D(d),col:M.col}};
// ================= comunes de este archivo
/** coloca una bola viva en (X,Y centro) con radio r sin perder su movimiento */
const lugar=(C,q,X,Y,r)=>{if(!q)return;const b=C.e.p[q.c],y0=(C.e.bg[0]=='m'?844-(250-b.r)*.42:850)-b.r*.95;q.x=X+(q.x-b.x);q.y=Y+(q.y-y0)*r/b.r;q.r=r};
const pal=(C,re,def)=>{const w=C.p.T.w.find(w=>re.test(w[0]));return w?w[1]-C.p.t0:def*C.d};
const grad=(x,a,b,c,d,...s)=>{const g=x.createLinearGradient(a,b,c,d);s.forEach(([p,k])=>g.addColorStop(p,k));return g};
const luz=(x,a,b,r,c,al=1)=>{const g=x.createRadialGradient(a,b,0,a,b,r);g.addColorStop(0,`rgba(${c},${al})`);g.addColorStop(1,`rgba(${c},0)`);x.fillStyle=g;x.fillRect(a-r,b-r,2*r,2*r)};
/** nube: lista de circulos fundidos en una silueta con contorno, panza oscura y luz arriba */
function nub(x,P,c,{lw=9,osc='rgba(20,16,60,.26)',luzc='rgba(255,255,255,.22)'}={}){const f=(k,dx,dy)=>{x.beginPath();for(const[a,b,r]of P){const R=r*k;if(R>0){x.moveTo(a+r*dx+R,b+r*dy);x.arc(a+r*dx,b+r*dy,R,0,TAU)}}};x.fillStyle=INK;x.beginPath();for(const[a,b,r]of P){x.moveTo(a+r+lw,b);x.arc(a,b,r+lw,0,TAU)}x.fill();x.fillStyle=mez(c,'#17123a',.3);f(1,0,0);x.fill();x.fillStyle=c;f(.86,-.06,-.12);x.fill();x.fillStyle=mez(c,'#ffffff',.2);f(.5,-.22,-.34);x.fill()}
/** banco de nubes de lado a lado con panza a la altura y */
function banco(x,y,T,c,sd,dx=0,R=120,v=22,a=-260,b=2180){const r=rnd(sd),P=[],n=Math.ceil((b-a)/(R*.95));for(let i=0;i<n;i++){const s=R*(.75+.5*r()),q=r()*6,X=a+i*R*.95+sin(T*.7+q)*v+dx;P.push([X,y-s*.95+sin(T*1.3+q)*9,s]);P.push([X+R*.4,y-s*1.9,s*1.15])}nub(x,P,c);x.fillStyle=mez(c,'#17123a',.12);x.fillRect(a+dx,-400,b-a,max(0,y-R*1.7+400))}
/** lluvia fuerte en trazos (un solo path por capa). evita:[[x,y,r]] zonas sin gotas (caras) */
function lluv(x,T,{n=170,v=2600,inc=.16,len=95,lw=5,c='rgba(205,232,255,.72)',sd=1,evita=[],y0=-120,y1=1130}={}){const r=rnd(sd*53+7),H=y1-y0+len;x.beginPath();for(let i=0;i<n;i++){const a=r()*2400-100,b=r(),k=.7+.6*r(),l=len*k,y=y0-len+((b*H+T*v*k)%H),X=a-(y-y0)*inc,Xb=X-l*inc,yb=y+l;let no=false;for(const[p,q,s]of evita){const u=(X+Xb)/2-p,w=(y+yb)/2-q;if(u*u+w*w<(s+l*.5)*(s+l*.5)){no=true;break}}if(no)continue;x.moveTo(X,y);x.lineTo(Xb,yb)}x.lineCap='round';x.lineWidth=lw;x.strokeStyle=c;x.stroke()}
/** coronas de salpicadura donde caen gotas: zona [x0,x1,y0,y1] */
function gotitas(x,T,n,[x0,x1,y0,y1],s=26,sd=4){for(let i=0;i<n;i++){const per=.34+.12*((i*7)%5)/5,z=T/per+i*.37,k=floor(z),q=z-k,r=rnd(k*31+i*977+sd),X=lerp(x0,x1,r()),Y=lerp(y0,y1,r());x.globalAlpha=1-q;x.lineWidth=5*(1-q)+1;x.strokeStyle='#eaf7ff';x.beginPath();x.ellipse(X,Y,s*(.3+q),s*(.3+q)*.3,0,0,TAU);x.stroke();x.fillStyle='#eaf7ff';x.beginPath();for(const d of[-1,0,1]){const a=X+d*s*q*.9,b=Y-sin(q*PI)*s*(d?.8:1.25);x.moveTo(a+5,b);x.arc(a,b,5*(1-q*.5),0,TAU)}x.fill()}x.globalAlpha=1}
/** caras en pantalla para no taparlas */
const caras=(C,mas=[])=>{const a=Object.keys(C.e.p).filter(k=>C.vis[k]).map(k=>C.pos(k)).concat(mas).filter(q=>q&&!q.oculta);return a.map(q=>[960+(q.x-C.cm.x)*C.cm.z,540+(q.y+q.r*.05-C.cm.y)*C.cm.z,q.r*.84*C.cm.z])};
const oscu=(x,al,c='14,20,62')=>{x.fillStyle=`rgba(${c},${al})`;x.fillRect(-200,-200,2320,1480)};
function rayo(x,X,Y,h,sd,q){if(q<=0||q>=1)return;const r=rnd(sd),A=[],B=[];let a=X;for(let i=0;i<=5;i++){const w=34*(1-i/5.4),y=Y+h*i/5*min(1,q*5);A.push([a-w,y]);B.unshift([a+w,y-10]);a+=(i%2?-1:1)*(40+r()*50)}x.save();x.globalAlpha*=q<.7?1:(1-q)/.3;luz(x,X,Y+h*.3,h*1.1,'255,246,170',.55);S(x,poli([...A,...B]),'#ffe74a',{lw:9,sh:8,hl:6});x.restore()}
const destello=(x,t,a,al=.7)=>{const q=t-a;if(q<0||q>.28)return;x.fillStyle=`rgba(235,240,255,${al*(1-q/.28)*(q<.05||q>.09?1:.3)})`;x.fillRect(-200,-200,2320,1480)};
/** masa de agua con olas hasta abajo */
function agua(x,y,T,{al=.82,c='#3f8fd8',a=-150,b=2070,amp=14,esp=1,fondo=1150,lam=150}={}){const f=x=>{x.moveTo(a,fondo);for(let X=a;X<=b;X+=20)x.lineTo(X,y+sin(X/lam*2+T*3.1)*amp+sin(X/lam*5-T*4.3)*amp*.35);x.lineTo(b,fondo);x.closePath()};x.save();x.globalAlpha*=al;x.beginPath();f(x);x.fillStyle=grad(x,0,y-20,0,y+320,[0,mez(c,'#ffffff',.25)],[.25,c],[1,mez(c,'#17123a',.35)]);x.fill();x.restore();
 const on=(d,w,k)=>{x.beginPath();for(let X=a;X<=b;X+=20){const Y=y+d+sin(X/lam*2+T*3.1)*amp+sin(X/lam*5-T*4.3)*amp*.35;X==a?x.moveTo(X,Y):x.lineTo(X,Y)}x.lineWidth=w;x.strokeStyle=k;x.lineJoin='round';x.stroke()};on(0,9,INK);if(esp)on(11,9,'rgba(255,255,255,.9)');
 x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=6;x.lineCap='round';const r=rnd(77);x.beginPath();for(let i=0;i<16;i++){const X=a+((r()*(b-a)+T*40*(.5+r()))%(b-a)),Y=y+50+r()*190,l=30+r()*50;x.moveTo(X,Y);x.quadraticCurveTo(X+l/2,Y-9,X+l,Y)}x.stroke()}
function pez(x,c='#ff9a3c',t=0){const k=sin(t*16)*.3;S(x,x=>{x.moveTo(-34,0);x.lineTo(-74,-30+k*20);x.lineTo(-64,0);x.lineTo(-74,30+k*20);x.closePath()},c,{lw:8,sh:0});S(x,el(0,0,46,28),c,{lw:8,sh:9,hl:6});S(x,circ(22,-6,10),'#fff',{lw:5,sh:0});x.fillStyle=INK;x.beginPath();x.arc(25,-6,5,0,TAU);x.fill();L(x,[[-6,-14],[-12,0],[-6,14]],5)}
function patito(x,t){S(x,x=>{x.moveTo(-60,-6);x.quadraticCurveTo(-58,-34,-34,-24);x.lineTo(20,-24);x.quadraticCurveTo(62,-22,52,12);x.quadraticCurveTo(40,38,-8,38);x.quadraticCurveTo(-56,36,-60,-6);x.closePath()},'#ffd42e',{lw:8,sh:10,hl:6});S(x,circ(30,-48,30),'#ffd42e',{lw:8,sh:8,hl:6});S(x,el(64,-42,18,9),'#ff8a2e',{lw:6,sh:0});x.fillStyle=INK;x.beginPath();x.arc(38,-54,5.5,0,TAU);x.fill();S(x,x=>{x.moveTo(-30,0);x.quadraticCurveTo(0,-14,14,6);x.quadraticCurveTo(-6,24,-30,0);x.closePath()},'#f4b81e',{lw:5,sh:0})}
/** chorro de agua de A a B en arco, con grosor w */
function chorro(x,A,B,alto,w,T,c='#7cc8ff',k=1){const P=[];for(let i=0;i<=16;i++){const u=i/16*k;P.push([lerp(A[0],B[0],u),lerp(A[1],B[1],u)-sin(u*PI)*alto+sin(T*30+i)*2])}L2(x,P,w,c,7);x.save();x.setLineDash([26,30]);x.lineDashOffset=-T*520;L(x,P,w*.3,'#fff');x.restore();if(k>=1)for(let i=0;i<4;i++)salpica(x,B[0],B[1],(T*3.2+i/4)%1,w*2.1,5,i+2)}
/** sombrilla abierta: origen = mango */
const PARC=['#3b55b8','#f5f0e4','#d8344a','#f5f0e4','#3b55b8','#f5f0e4'];
function paragua(x,T,{w=300,h=150,mango=560,inv=0}={}){const s=inv?-1:1,top=-mango;L2(x,[[0,0],[0,top+6]],12,'#8a5a3a',7);x.beginPath();x.arc(-22,0,22,0,PI);x.lineWidth=27;x.strokeStyle=INK;x.stroke();x.lineWidth=12;x.strokeStyle='#8a5a3a';x.stroke();
 const n=6,bx=i=>-w+2*w*i/n,ci=x=>{x.moveTo(-w,top+h*s);x.bezierCurveTo(-w*.9,top-h*.35*s,w*.9,top-h*.35*s,w,top+h*s);for(let i=n-1;i>=0;i--)x.quadraticCurveTo((bx(i)+bx(i+1))/2,top+h*s-34*s,bx(i),top+h*s);x.closePath()};
 S(x,ci,'#f5f0e4',{lw:10,sh:16,hl:10,den:x=>{for(let i=0;i<n;i++){x.fillStyle=PARC[i];x.beginPath();x.moveTo(0,top-h*.1*s);x.quadraticCurveTo(bx(i)*.75,top+h*.1*s,bx(i),top+h*1.1*s);x.lineTo(bx(i+1),top+h*1.1*s);x.quadraticCurveTo(bx(i+1)*.75,top+h*.1*s,0,top-h*.1*s);x.fill()}for(let i=1;i<n;i++){x.beginPath();x.moveTo(0,top-h*.1*s);x.quadraticCurveTo(bx(i)*.75,top+h*.1*s,bx(i),top+h*1.1*s);x.lineWidth=5;x.strokeStyle='rgba(23,18,31,.55)';x.stroke()}}});L2(x,[[0,top-h*.06*s],[0,top-h*.06*s-34*s]],9,'#ffd42e',6)}
/** ambiente de tormenta detras de las bolas */
function ambiente(x,C,{k=1,y=120,os=.34,dx=0,n=230}={}){oscu(x,os);if(n)lluv(x,C.T,{n:floor(n*k),lw:5,c:'rgba(196,226,255,.62)',sd:3});if(n)lluv(x,C.T,{n:floor(n*.35*k),lw:9,len:135,v:3100,c:'rgba(226,243,255,.72)',sd:5});banco(x,y+46,C.T,'#56608e',11,dx*1.3,135);banco(x,y,C.T+3,'#747eab',23,dx,112)}
const delante=(x,C,k=1,mas)=>lluv(x,C.T,{n:floor(95*k),lw:8,len:120,v:3300,c:'rgba(236,248,255,.8)',sd:9,evita:caras(C,mas)});

// ================= monzon
const nubes={f0(x,C){const{t,d,T,arg}=C;x.save();pan(x,C);const e=(1-eo(seg(C.ts,0,.95)))*2300;oscu(x,.42*eo(seg(C.ts,0,1)));const f1=arg?[.16,.5,.78].map(k=>k*d):[];if(arg)f1.forEach((a,i)=>destello(x,t,a,.6));if(arg)lluv(x,T,{n:floor(110*seg(t,d*.45,d)),lw:5,sd:3});banco(x,190,T,'#56608e',11,e*1.2,135);if(arg)f1.forEach((a,i)=>rayo(x,[330,1560,520][i],150,[330,390,300][i],i+4,seg(t,a,a+.42)));banco(x,128,T+3,'#747eab',23,e,112);
 // hojas que arrastra el viento
 const r=rnd(8);for(let i=0;i<11;i++){const a=r()*2300,b=260+r()*540,v=900+r()*700,X=2050-((a+T*v)%2300),Y=b+sin(T*5+i*2)*40;en(x,X,Y,x=>S(x,x=>{x.moveTo(-26,0);x.quadraticCurveTo(0,-22,28,0);x.quadraticCurveTo(0,20,-26,0);x.closePath()},['#7fbf4a','#f0b02e','#e8703a'][i%3],{lw:6,sh:5}),{rot:T*7+i})}
 if(arg){const W='RUMBLE',k=pop(t,.06,.25);for(let i=0;i<6;i++)txt(x,W[i],1290+i*92+sin(T*61+i*2)*6,330+i*12+cos(T*53+i*3)*7,110*k,{fill:'#ffd42e',rot:-.1+.05*i+sin(T*40+i)*.05})}
 x.restore()},
 f1(x,C){if(C.arg)return;const{t,T,d}=C;const k=pop(t,.02,.28),s=sin(T*4)*.035;en(x,452,560,x=>{const W=330,H=340;S(x,caja(-W/2+16,-H/2+14,W,H,22),'#cfc8dc',{lw:9,sh:0});const hoja=(m,c,n)=>{S(x,caja(-W/2,-H/2,W,H,22),'#fffaf0',{lw:10,sh:14,den:x=>{x.fillStyle=c;x.fillRect(-W/2,-H/2,W,96)}});L(x,[[-W/2,-H/2+96],[W/2,-H/2+96]],7);txt(x,m,0,-H/2+52,66,{sw:.16});txt(x,n,0,58,170,{sw:0,fill:INK})};hoja('JUNE','#3b6fd8','1');const q=seg(t,.3,.95);if(q<1){x.save();x.translate(-q*q*900,-sin(q*2.2)*260);x.rotate(-q*2.4);x.scale(1,1-.25*sin(q*9));hoja('MAY','#f0852e','31');x.restore()}for(const a of[-90,0,90]){L2(x,[[a,-H/2-26],[a,-H/2+18]],10,'#c9cfe0',6)}},{k:max(.01,k),rot:s-.05})},
 fs(x,C){if(C.arg)delante(x,C,.5*seg(C.t,C.d*.5,C.d))}};
// el monzon: un cachorro gigante de nube con correa
function perro(x,hx,hy,R,C,{rot=0,cola=-1,feliz='laugh',seed=5}={}){const T=C.T,w=sin(T*9);
 // cuerpo: frente de nubes que llega hasta el borde izquierdo
 const r=rnd(3),P=[],Q=[];for(let i=0;i<16;i++){const u=i/15,s=R*(.62+.3*r()),o=r()*6;P.push([hx-R*.7-u*R*5.6,hy-R*(.1+.35*u)+sin(T*2+o)*R*.05-R*.25*sin(u*3)+(i%2)*R*.55,s])}for(let i=0;i<9;i++)Q.push([hx-R*1.2-i*R*.66,hy-R*(1+.12*i),R*(.7+.2*r())]);nub(x,Q,'#515b8c',{lw:11});
 // rabo
 const a=-.9+sin(T*17)*.5,tx=hx-R*2.5,ty=hy-R*1.35;nub(x,Array.from({length:5},(_,i)=>[tx+cos(a-1+i*.12)*i*R*.3,ty+sin(a-1+i*.12)*i*R*.3,R*(.3-.03*i)]),'#8993c0',{lw:10});nub(x,P,'#6c76a6',{lw:11});
 // patas
 for(const[i,o]of[[0,0],[1,PI]]){const p=sin(T*13+o);nub(x,[[hx-R*(.75+i*1.5)+p*R*.3,hy+R*(.98-max(0,p)*.2),R*.34],[hx-R*(.6+i*1.5)+p*R*.3,hy+R*(1.12-max(0,p)*.2),R*.28]],'#8993c0',{lw:10})}
 x.save();x.translate(hx,hy);x.rotate(rot);
 const or=(s)=>nub(x,[[s*R*.92,-R*.5,R*.3],[s*R*1.12,-R*.2+w*R*.07,R*.3],[s*R*1.2,R*.12+w*R*.13,R*.25]],'#4d5684',{lw:10});
 const H=[[0,0,R*.9]];for(let i=0;i<11;i++){const g=i/11*TAU+.2;H.push([cos(g)*R*.68,sin(g)*R*.6-R*.05,R*(.4+.05*sin(T*3+i*2))])}nub(x,H,'#a3add6',{lw:12});or(-1);or(1);
 pintaCara(x,R*1.02,actua([feliz],C.t,C.d,T,0,[.3,.35],seed),{piel:'#8d97c4'});
 // hocico y lengua
 S(x,el(0,R*.27,R*.16,R*.11),'#2d2850',{lw:8,sh:0,hl:6});const l=R*(.42+.06*sin(T*14));S(x,x=>{x.moveTo(R*.04,R*.62);x.lineTo(R*.3,R*.58);x.quadraticCurveTo(R*.4,R*.62+l,R*.2,R*.66+l);x.quadraticCurveTo(0,R*.64+l,R*.04,R*.62);x.closePath()},'#ff7f98',{lw:9,sh:9,hl:7});
 x.restore();
 // collar
 x.save();x.translate(hx,hy);x.rotate(rot*.5);const co=x=>{x.beginPath();x.moveTo(-R*.95,R*.62);x.quadraticCurveTo(-R*.25,R*1.35,R*.72,R*.82)};x.lineCap='round';co(x);x.lineWidth=R*.2+18;x.strokeStyle=INK;x.stroke();co(x);x.lineWidth=R*.2;x.strokeStyle='#e8343f';x.stroke();en(x,-R*.05,R*1.28,x=>S(x,x=>{x.moveTo(0,-R*.2);x.quadraticCurveTo(R*.22,R*.06,0,R*.18);x.quadraticCurveTo(-R*.22,R*.06,0,-R*.2);x.closePath()},'#ffd42e',{lw:8,sh:8,hl:6}),{rot:sin(T*11)*.3});x.restore();return[hx-R*.05,hy+R*1.08]}
const monzon={bolas:['in'],cam:QUIETO,mueve(V,C){const q=V.nl;if(!q)return;if(C.arg=='1'){lugar(C,q,1610,650-abs(sin(C.T*9))*14,150);q.rot+=-.18}else lugar(C,q,1560,680,145);q.mira=[-.9,-.7]},
 f0(x,C){const{t,d,T}=C,u1=C.arg=='1';x.save();pan(x,C);oscu(x,u1?.5:lerp(.34,.44,eo(seg(t,0,.6))));lluv(x,T,{n:u1?330:150,lw:6,sd:3,inc:u1?.5:.25});lluv(x,T,{n:u1?130:50,lw:11,len:160,v:3300,c:'rgba(226,243,255,.75)',sd:5,inc:u1?.5:.25});
 banco(x,120,T,'#454e7e',31,u1?0:(eo(seg(t,0,.7))-1)*2400,140);
 [u1?.05:.45,u1?.42:.9,.8].forEach((k,i)=>{destello(x,t,k*d,.55);rayo(x,[1330,1760,1180][i],90,[360,300,420][i],i+2,seg(t,k*d,k*d+.4))});
 if(!u1){const e=eo(seg(t,0,.5)),hx=lerp(-700,790+30*t,e),hy=350-abs(sin(T*6.5))*38;const c=perro(x,hx,hy,235,C,{rot:sin(T*6.5)*.06});const ix=lerp(-300,1130+t*25,eo(seg(t,0,.42))),iy=720-abs(sin(T*7))*26;
  x.beginPath();x.moveTo(c[0],c[1]);x.quadraticCurveTo((c[0]+ix)/2,max(c[1],iy)+70,ix-80,iy+40);x.lineCap='round';x.lineWidth=26;x.strokeStyle=INK;x.stroke();x.lineWidth=12;x.strokeStyle='#ffb52e';x.stroke();C.bola(x,{c:'in',x:ix,y:iy,r:125,e:'happy',rot:sin(T*7)*.08,mira:[.4,0]})}
 else{const sh=seg(t,.1,.25)*(1-.3*seg(t,d*.8,d)),z=sin(T*27)*.2*sh,hx=lerp(790,760,eo(seg(t,0,.2)))+sin(T*27)*26*sh,hy=390-sin(seg(t,0,.25)*PI)*70;const c=perro(x,hx,hy,300,C,{rot:z,feliz:'laugh'});
  // agua que suelta al sacudirse, en todas direcciones
  for(let i=0;i<46;i++){const r=rnd(i*17+3),z=t*1.9+r(),q=z%1,g=r()*TAU,D0=300+q*1250*(.6+.6*r()),s=(16+20*r())*(1-q*.4);if(z<1&&t<.1)continue;const X=hx+cos(g)*D0,Y=hy+sin(g)*D0*.72+q*q*170;if(abs(X-1610)<150&&abs(Y-650)<150)continue;en(x,X,Y,x=>S(x,x=>{x.moveTo(-s*1.9,0);x.quadraticCurveTo(0,-s*1.1,s*.9,0);x.quadraticCurveTo(0,s*1.1,-s*1.9,0);x.closePath()},i%3?'#8fd4ff':'#fff',{lw:6,sh:0}),{rot:g})}
  const ix=1150+sin(T*8)*40,iy=250+cos(T*9)*46;x.beginPath();x.moveTo(c[0],c[1]);x.quadraticCurveTo(c[0]+330,c[1]-60,ix-70,iy+70);x.lineCap='round';x.lineWidth=26;x.strokeStyle=INK;x.stroke();x.lineWidth=12;x.strokeStyle='#ffb52e';x.stroke();C.bola(x,{c:'in',x:ix,y:iy,r:118,e:'laugh',rot:.35+sin(T*8)*.25})}
 x.restore()},
 f1(x,C){const u1=C.arg=='1';if(u1){const y=lerp(1010,800,eo(seg(C.t,.1,.7)));agua(x,y,C.T,{amp:22,al:.86});for(let i=0;i<6;i++)salpica(x,200+i*300,y+10,(C.T*2.1+i*.37)%1,70,7,i+4)}},
 fs(x,C){delante(x,C,C.arg=='1'?1.5:.7,C.arg=='1'?[{x:760,y:390,r:330},{x:1150,y:250,r:130}]:[{x:800,y:340,r:260},{x:1140,y:710,r:140}])}};
const PAR={x:800,y:742};
const paraguas={cam:({k})=>k=='c'?{x:990,y:540,z:1.03}:{x:960,y:540,z:1.03},
 mueve(V,C){if(C.p.k=='c'&&V.gb)V.gb.mira=[.6,-.2]},
 f0(x,C){x.save();pan(x,C);ambiente(x,C,{k:C.p.k=='c'?.35:.75,y:70,os:.22});if(C.p.k=='c'){const k=eio(seg(C.t,.05,C.d));x.fillStyle=`rgba(8,10,40,${.5*k})`;x.beginPath();x.ellipse(560,850,lerp(120,460,k),lerp(20,60,k),0,0,TAU);x.fill()}x.restore();gotitas(x,C.T,16,[60,1860,845,900])},
 f1(x,C){const{t,d,T}=C,c=C.p.k=='c',k=c?1:pop(t,.02,.3),g=-.27+sin(T*2.2)*.025;
  // panza de mar que va a caer
  if(c){const q=eio(seg(t,0,d)),h=lerp(-40,150,q)+sin(T*16)*6*q;S(x,x=>{x.moveTo(-60,-80);x.bezierCurveTo(200,-60,300,h,560,h+8*sin(T*9));x.bezierCurveTo(820,h,930,-60,1180,-80);x.closePath()},'#3f8fd8',{lw:11,sh:0,den:x=>{x.fillStyle='rgba(255,255,255,.28)';x.beginPath();x.ellipse(470,h-80,210,22,0,0,TAU);x.fill()}});if(q>.3)en(x,560+sin(T*3)*90,h-62,x=>pez(x,'#ff9a3c',T),{k:.8,sx:cos(T*3)>0?1:-1});for(let i=0;i<5;i++){const z=(T*1.6+i*.2)%1,y=h+z*z*420;if(y<220)en(x,420+i*70,y,x=>S(x,circ(0,0,13),'#7cc8ff',{lw:6,sh:0}))}}
  en(x,PAR.x,PAR.y,x=>paragua(x,T,{w:330,h:138,mango:c?560:590}),{rot:g,k:max(.01,k)});
  // rebotes en la tela
  if(!c)for(let i=0;i<9;i++){const per=.3,z=T/per+i*.31,q=z%1,a=(floor(z)*.37+i*.137)%1,X=360+a*560,Y=150+((a-.5)*2)**2*80+a*70;salpica(x,X,Y-20,q,36,4,i+1)}
  if(c){const a=pal(C,/three/i,.1),b=pal(C,/two/i,.55);for(const[n,s]of[['3',a],['2',b]]){const q=t-s,fin=n=='3'?b-s:9;if(q>0&&q<fin)txt(x,n,960,430,330*pop(q,0,.2)*(1+.05*sin(T*20)),{fill:n=='3'?'#ffd42e':'#ff6a3c',sw:.16,rot:sin(T*7)*.08})}}},
 fs(x,C){delante(x,C,C.p.k=='c'?.3:.7)}};
const cubo={cam:()=>({x:960,y:540,z:1.02}),mueve(V,C){const q=V.gb,t=C.t;if(!q)return;const im=t-.17;if(im>0){q.hat='-';const s=Math.exp(-im*7)*.45;q.sy*=1-s;q.sx*=1+s*.7;q.y+=sin(C.T*2.4)*8-26*seg(im,.15,.6);q.rot+=sin(C.T*2.1)*.09}},
 f0(x,C){x.save();pan(x,C);ambiente(x,C,{k:.8,y:70,os:.22});x.restore();gotitas(x,C.T,16,[60,1860,845,900])},
 f1(x,C){const{t,T,d}=C,im=t-.17;const par=(X,Y,g)=>en(x,X,Y,x=>paragua(x,T,{w:300,h:120,mango:430,inv:1}),{rot:g});
  if(im<0){en(x,PAR.x,PAR.y,x=>paragua(x,T,{w:330,h:138,mango:560}),{rot:-.27});const q=t/.17,Y=lerp(-500,330,q*q);S(x,x=>{x.moveTo(140,Y-700);x.lineTo(980,Y-700);x.bezierCurveTo(1010,Y-100,900,Y+120,560,Y+150);x.bezierCurveTo(220,Y+120,110,Y-100,140,Y-700);x.closePath()},'#3f8fd8',{lw:12,sh:30,hl:18});en(x,420,Y-40,x=>pez(x,'#ff9a3c',T),{k:1.2,rot:1.2});en(x,720,Y-120,x=>pez(x,'#ff5f8a',T),{k:.9,rot:1.5});return}
  const q=seg(im,0,.9);if(q<1)par(lerp(760,-260,q),560-sin(q*PI*.7)*330,-.3-im*7);
  // monte de agua con bamboleo
  const h=222+Math.exp(-im*5)*cos(im*20)*-120+(1-eo(seg(im,0,.16)))*420,w=Math.exp(-im*3)*sin(im*22)*40,bor=X=>{const z=(X-560-w*.5)/400,c=Math.exp(-(z*z*z*z)*1.4);return lerp(835,h,c)+sin(X/60+T*5)*9+sin(X/23-T*7)*4};const f=x=>{x.moveTo(-120,1150);for(let X=-120;X<=2040;X+=14)x.lineTo(X,bor(X));x.lineTo(2040,1150);x.closePath()};
  x.save();x.globalAlpha*=.58;x.beginPath();f(x);x.fillStyle=grad(x,0,h,0,1000,[0,'#9fe0ff'],[.3,'#4fa6ea'],[1,'#235fb0']);x.fill();x.restore();x.beginPath();for(let X=-120;X<=2040;X+=14)X>-120?x.lineTo(X,bor(X)):x.moveTo(X,bor(X));x.lineJoin='round';x.lineWidth=11;x.strokeStyle=INK;x.stroke();x.beginPath();for(let X=-120;X<=2040;X+=14)X>-120?x.lineTo(X,bor(X)+13):x.moveTo(X,bor(X)+13);x.lineWidth=10;x.strokeStyle='#fff';x.stroke();
  L(x,[[262,430],[246,520],[244,600]],16,'rgba(255,255,255,.6)');
  // dentro: peces y burbujas de la boca
  const g=T*2.3;for(const[o,c,k]of[[0,'#ff9a3c',1],[PI,'#ff5f8a',.72]]){const a=g+o,X=560+cos(a)*300,Y=o?775+sin(a*2)*15:395+sin(a*2)*25;en(x,X,Y,x=>pez(x,c,T),{k,sx:-sin(a)>0?1:-1})}
  for(let i=0;i<9;i++){const z=(T*1.1+i/9)%1,X=560+(i%2?1:-1)*(20+z*60)+sin(T*6+i)*14,Y=lerp(720,h+30,z);if(z<.25&&i%2)continue;if(Y>470&&Y<690&&abs(X-560)<150&&i%3)continue;S(x,circ(X,Y,8+z*16),'rgba(225,246,255,.6)',{lw:5,sh:0});}
  // chistera flotando
  en(x,560+w+sin(T*2)*40,bor(560)+150,x=>hat(x,'gb','gb',185,T),{rot:sin(T*3)*.16});en(x,745+w,bor(745)-16,x=>patito(x,T),{k:.8,rot:sin(T*4)*.15});
  for(const[X,s]of[[180,1],[940,2],[560,3]])salpica(x,X,X==560?h+40:820,seg(im,0,.55),X==560?230:260,16,s)},
 fs(x,C){delante(x,C,.7)}};
function rana(x,T,o=0){const b=abs(sin(T*7.4+o)),c='#5cc04a';for(const s of[-1,1])S(x,el(s*58,-16,38,24,s*-.5),c,{lw:8,sh:8});S(x,el(0,-46,70,54),c,{lw:9,sh:13,hl:8,den:x=>{x.fillStyle='#d8f0a0';x.beginPath();x.ellipse(0,-14,48,40,0,0,TAU);x.fill()}});for(const s of[-1,1]){S(x,circ(s*34,-98,25),c,{lw:8,sh:0});S(x,circ(s*34,-98,15),'#fff',{lw:5,sh:0});x.fillStyle=INK;x.beginPath();x.arc(s*34+2,-97,7,0,TAU);x.fill();L(x,[[s*40,-4],[s*48,6+b*3]],9)}x.beginPath();x.moveTo(-32,-58);x.quadraticCurveTo(0,-34,32,-58);x.lineWidth=7;x.strokeStyle=INK;x.stroke()}
const bailelluvia={cam:()=>({x:960,y:540,z:1.02}),mueve(V,C){const q=V.in;if(q){lugar(C,q,1330,575,168);q.y-=abs(sin(C.T*7.4))*40}if(V.gb)V.gb.hat=undefined},
 f0(x,C){const{t,T}=C;x.save();pan(x,C);ambiente(x,C,{k:1,y:70,os:.16});x.restore();gotitas(x,T,26,[40,1880,840,905]);
  // surtidores a ritmo
  for(const[X,o]of[[985,0],[1675,PI]]){const k=.55+.45*sin(T*7.4+o);for(const s of[-1,1])chorro(x,[X,850],[X+s*95,850],300*k+60,15,T)}
  // aro de agua, mitad de atras
  aro(x,C,PI,TAU)},
 f1(x,C){const{t,T}=C;aro(x,C,0,PI);for(const[X,o]of[[1000,0],[1690,0]])en(x,X,872-abs(sin(T*7.4+o))*64,x=>rana(x,T),{k:1.05,rot:sin(T*3.7)*.2,sy:.88+.2*abs(sin(T*7.4))});
  // gb empapado: pez en la chistera, goteo, paraguas roto
  const g=C.pos('gb');en(x,g.x+10,g.y-g.r*1.78,x=>pez(x,'#ff9a3c',T*1.4),{k:1.15,rot:sin(T*13)*.25});for(let i=0;i<8;i++){const q=(T*1.5+i*.29)%1,X=g.x+(i%2?1:-1)*(205+8*(i%3)),Y=lerp(560,845,q*q);S(x,x=>{x.moveTo(X,Y-20);x.quadraticCurveTo(X+13,Y,X,Y+9);x.quadraticCurveTo(X-13,Y,X,Y-20);x.closePath()},'#8fd4ff',{lw:5,sh:0})}
  en(x,205,845,x=>paragua(x,T,{w:150,h:85,mango:330,inv:1}),{rot:-.25+sin(T*3)*.04});suelo(x,g.x,852,280,.3);
  for(let i=0;i<4;i++){const q=(T*.7+i/4)%1;x.save();x.globalAlpha*=sin(q*PI);en(x,[1090,1560,1180,1480][i]+sin(T*4+i)*24,520-q*330,x=>{for(const[w,c]of[[20,INK],[9,['#ffd42e','#ff5fa2'][i%2]]]){L(x,[[14,0],[14,-66],[50,-54]],w,c);x.beginPath();x.ellipse(0,0,w==20?22:17,w==20?17:12,-.3,0,TAU);x.fillStyle=c;x.fill()}},{rot:sin(T*5+i)*.2,k:1.2});x.restore()}},
 fs(x,C){delante(x,C,.9)}};
function aro(x,C,a,b){const T=C.T,X=1330;for(const[dy,rx,o]of[[790,330,0],[845,390,1.3]]){const P=[];for(let i=0;i<=26;i++){const g=lerp(a,b,i/26);P.push([X+cos(g)*rx,dy-40*abs(sin(T*7.4))+sin(g)*rx*.17+sin(g*6-T*16+o)*9])}L2(x,P,17,'#7cc8ff',7);x.save();x.setLineDash([50,46]);x.lineDashOffset=T*900;L(x,P,7,'#fff');x.restore()}}
// ================= dique
function zueco(x){S(x,x=>{x.moveTo(-95,-34);x.quadraticCurveTo(-98,40,-60,44);x.lineTo(70,44);x.quadraticCurveTo(128,40,120,-6);x.quadraticCurveTo(116,-36,92,-30);x.quadraticCurveTo(60,-4,20,-40);x.quadraticCurveTo(-40,-58,-95,-34);x.closePath()},'#f2b440',{lw:9,sh:13,hl:8});S(x,el(-44,-34,42,13,.05),'#8a5420',{lw:7,sh:0});S(x,estrella(66,14,17,.5,6),'#e8404a',{lw:5,sh:0})}
function muro(x,y,T){S(x,caja(-80,y,2080,620,10),'#b9866a',{lw:11,sh:0,den:x=>{const r=rnd(6),h=62;for(let j=0;j<9;j++)for(let i=-1;i<17;i++){const X=-80+i*128+(j%2)*64,c=r();x.fillStyle=mez('#c98f6c','#8d5f52',c*.7);x.beginPath();x.roundRect(X+5,y+28+j*h,118,h-9,10);x.fill();x.fillStyle='rgba(255,255,255,.16)';x.fillRect(X+14,y+34+j*h,86,7)}}});S(x,x=>{x.moveTo(-80,y+34);x.lineTo(-80,y-22);for(let X=-80;X<2000;X+=40){x.quadraticCurveTo(X+10,y-46-10*sin(T*3+X),X+20,y-22);x.quadraticCurveTo(X+30,y-38,X+40,y-22)}x.lineTo(2000,y+34);for(let X=2000;X>-80;X-=80)x.quadraticCurveTo(X-40,y+62,X-80,y+30);x.closePath()},'#5fb548',{lw:9,sh:12,hl:8})}
const FUGA=[[455,700,.0,.34],[1480,690,.3,.62],[240,765,.55,.86]];
const dique={cam:({arg})=>({x:960,y:540,z:1.01}),mueve(V,C){const q=V.nl;if(!q)return;const u1=C.arg=='1';lugar(C,q,960,u1?610:600-seg(C.t,.4,1.2)*24,u1?215:200);if(!u1){q.mira=[0,-1];q.sy*=.93+.03*sin(C.T*40)}},
 f0(x,C){const{t,d,T}=C,u1=C.arg=='1';x.save();pan(x,C);ambiente(x,C,{k:u1?.45:1.3,y:u1?70:105,os:.3});x.restore();agua(x,500+sin(T*2)*16,T,{amp:30,al:1,fondo:900,lam:190});for(let i=0;i<5;i++)salpica(x,[170,520,1330,1660,1850][i],575,(T*1.1+i*.23)%1,80,8,i+2);muro(x,585,T);
  for(const[X,Y,a,b]of FUGA){const ta=u1?a*d:-1,tb=b*d;if(u1&&t<ta)continue;const s=X<960?1:-1;if(u1&&t<tb){S(x,circ(X,Y,28),'#4a2c38',{lw:8,sh:0});chorro(x,[X,Y],[X+s*-120,862],150*(.7+.3*sin(T*12)),22,T,'#7cc8ff',seg(t,ta,ta+.12))}else{const q=u1?seg(t,tb,tb+.2):1,p=back(q);if(u1)S(x,circ(X,Y,28),'#4a2c38',{lw:8,sh:0});en(x,X+s*lerp(330,0,eo(q)),Y-sin(q*PI)*90,x=>zueco(x),{rot:s*lerp(5,-.25,eo(q))+(u1?0:sin(T*50)*.05),sx:s*-1,k:.9});if(u1&&t>tb+.12){const z=seg(t,tb+.14,tb+.5);puf(x,X,Y,z,90,8,'#fff',X)}}}
  if(!u1){for(const[X,w,o]of[[960,210,0],[330,130,.1],[1600,150,.18],[1240,60,.3],[640,54,.35]]){const q=seg(t,o,o+.22),y=lerp(-60,X==960?330:860,q*q);const f=x=>{x.moveTo(X-w*.42,60);for(let i=0;i<=8;i++)x.lineTo(X-w*.5+sin(i*1.7+T*17)*8,lerp(60,y,i/8));for(let i=8;i>=0;i--)x.lineTo(X+w*.5+sin(i*1.9-T*19)*8,lerp(60,y,i/8));x.closePath()};if(y>70){S(x,f,'#5db4f2',{lw:10,sh:16,hl:12});x.save();x.setLineDash([90,70]);x.lineDashOffset=-T*1700;for(const e of[-.22,.12,.3])L(x,[[X+e*w,70],[X+e*w,y-14]],9,'rgba(255,255,255,.75)');x.restore()}}x.save();pan(x,C);banco(x,105,T+3,'#747eab',23,0,112);x.restore()}},
 f1(x,C){const{t,d,T}=C,u1=C.arg=='1';if(u1){gotitas(x,T,12,[100,1820,860,900]);return}
  // el chorro se abre sobre la cabeza
  if(t>.2){const q=C.pos('nl'),Y=q.y-q.r*1.52;for(const s of[-1,1]){const P=[[q.x+s*20,Y-10],[q.x+s*150,Y-24],[q.x+s*265,Y+60],[q.x+s*318,Y+230],[q.x+s*330,830]];x.beginPath();x.moveTo(...P[0]);x.quadraticCurveTo(q.x+s*300,Y-50,q.x+s*318,Y+210);x.lineTo(q.x+s*325,850);x.lineCap='round';x.lineWidth=58;x.strokeStyle=INK;x.stroke();x.lineWidth=40;x.strokeStyle='#5db4f2';x.stroke();x.save();x.setLineDash([60,50]);x.lineDashOffset=-T*1300;x.lineWidth=10;x.strokeStyle='#fff';x.stroke();x.restore()}salpica(x,q.x,Y+10,(T*2.6)%1,110,9,3);salpica(x,q.x,Y+10,(T*2.6+.5)%1,110,9,5)}
  const y=lerp(905,792,eo(seg(t,.25,1.3)));agua(x,y,T,{amp:12,al:.8});for(const[X,o]of[[250,0],[1500,1.5],[1740,3]])en(x,X+sin(T*1.4+o)*40,y+4+sin(T*3+o)*10,x=>X==1740?patito(x,T):zueco(x),{rot:sin(T*3+o)*.14,k:.85});for(const X of[330,1600,635,1285])salpica(x,X,y+6,(T*2.3+X*.01)%1,90,8,X)},
 fs(x,C){delante(x,C,C.arg=='1'?.35:1.1)}};
// ================= tejados
const CASA={de:['#f6e8cf','#b5533a'],it:['#f2b36a','#d8653a'],fr:['#efe3cf','#5c7396'],es:['#fffaf0','#e08a4a'],gb:['#b5533f','#57506a'],ad:['#cfc8dc','#57506a']};
function casa(x,c,X,Y,r,T,bw=1.22){const[m,t]=CASA[c],w=r*bw,h=r*.86;S(x,caja(X-w*.86,Y+h-10,w*1.72,700,6),m,{lw:10,sh:20,den:x=>{if(c=='de'){for(const q of[-1,0,1]){L(x,[[X+q*w*.55,Y+h],[X+q*w*.55,Y+h+500]],15,'#7a4630')}L(x,[[X-w,Y+h+60],[X+w,Y+h+60]],14,'#7a4630')}if(c=='gb'){x.fillStyle='rgba(255,220,190,.25)';for(let j=0;j<6;j++)for(let i=0;i<8;i++)x.fillRect(X-w+i*64+(j%2)*32,Y+h+j*28,56,7)}}});
 for(const q of[-.42,.42]){S(x,caja(X+q*w-r*.19,Y+h+14,r*.38,r*.5,c=='es'||c=='it'?r*.19:8),'#ffe28a',{lw:8,sh:0});L(x,[[X+q*w,Y+h+14],[X+q*w,Y+h+14+r*.5]],6)}
 S(x,poli([[X-r*.5,Y],[X+r*.5,Y],[X+w*1.02,Y+h],[X-w*1.02,Y+h]]),t,{lw:11,sh:20,hl:10,den:x=>{x.lineWidth=5;x.strokeStyle='rgba(23,18,31,.35)';for(let j=1;j<4;j++)for(let i=-7;i<8;i++){const a=X+i*r*.24+(j%2)*r*.12,b=Y+j*h/4;x.beginPath();x.arc(a,b-4,r*.12,.2,PI-.2);x.stroke()}}});
 if(c=='gb'||c=='de'||c=='fr'){const s=c=='fr'?-1:1;S(x,caja(X+s*w*.74-r*.13,Y+h*.12,r*.26,h*.62,6),c=='fr'?'#efe3cf':'#a8503a',{lw:8,sh:7});S(x,caja(X+s*w*.74-r*.18,Y+h*.06,r*.36,r*.1,5),'#6a4a58',{lw:7,sh:0})}}
const TEJ={de:[960,600,162],it:[520,635,140],fr:[1400,635,140],es:[150,655,128],gb:[1770,655,128]};
const cosas=(x,y,T,L)=>{for(const[X,f,k,o]of L)en(x,X+sin(T*1.1+o)*26,y+6+sin(T*3+o)*9,f,{k,rot:sin(T*2.4+o)*.16})};
function olla(x){S(x,x=>{x.moveTo(-74,-40);x.lineTo(74,-40);x.lineTo(64,44);x.quadraticCurveTo(0,62,-64,44);x.closePath()},'#d8404a',{lw:9,sh:13,hl:8});for(const s of[-1,1])L2(x,[[s*76,-18],[s*98,-18]],9,'#d8404a',6);S(x,el(0,-40,78,15),'#8fd4ff',{lw:8,sh:0})}
function botella(x){en(x,0,0,x=>{S(x,x=>{x.moveTo(-70,-24);x.lineTo(20,-24);x.quadraticCurveTo(38,-22,44,-10);x.lineTo(92,-10);x.lineTo(92,10);x.lineTo(44,10);x.quadraticCurveTo(38,24,20,26);x.lineTo(-70,26);x.quadraticCurveTo(-84,0,-70,-24);x.closePath()},'#3f8a56',{lw:8,sh:10,hl:7});S(x,caja(-52,-22,50,46,4),'#fff3d8',{lw:5,sh:0})},{rot:-.5})}
function silla(x,s=1,lazo=0){const o='#e8b23a',t='#c8324e';for(const X of[-62,62])L2(x,[[X*.95,20],[X*1.1,118],[X*1.02,150]],14,o,7);S(x,x=>{x.moveTo(-72,16);x.quadraticCurveTo(-100,-130,-58,-176);x.quadraticCurveTo(0,-226,58,-176);x.quadraticCurveTo(100,-130,72,16);x.closePath()},o,{lw:10,sh:12,hl:9});S(x,x=>{x.moveTo(-50,0);x.quadraticCurveTo(-72,-120,-38,-154);x.quadraticCurveTo(0,-184,38,-154);x.quadraticCurveTo(72,-120,50,0);x.closePath()},t,{lw:7,sh:10,hl:7});x.fillStyle='#ffd98a';for(const[a,b]of[[0,-118],[-26,-84],[26,-84],[0,-50]]){x.beginPath();x.arc(a,b,6,0,TAU);x.fill()}S(x,circ(0,-206,17),o,{lw:7,sh:0,hl:5});for(const q of[-1,1])L2(x,[[q*84,-62],[q*106,-50],[q*100,6]],13,o,7);S(x,caja(-98,-6,196,46,22),t,{lw:10,sh:10,hl:8});S(x,caja(-94,32,188,24,10),o,{lw:8,sh:6});if(lazo){for(const q of[-1,1])S(x,x=>{x.moveTo(0,-92);x.bezierCurveTo(q*40,-160,q*110,-140,q*84,-92);x.bezierCurveTo(q*104,-50,q*40,-40,0,-92);x.closePath()},'#4fc3e8',{lw:8,sh:8,hl:6});S(x,circ(0,-92,17),'#4fc3e8',{lw:7,sh:0})}}
const tejados={bolas:['in'],cam:QUIETO,mueve(V,C){for(const k in TEJ)if(V[k])lugar(C,V[k],TEJ[k][0],TEJ[k][1]-(150-TEJ[k][2])*0,TEJ[k][2])},
 f0(x,C){const{T,ts}=C;x.save();pan(x,C);ambiente(x,C,{k:1.25,y:84,os:.3});x.restore();for(const k of['es','gb','it','fr','de']){const[X,Y,r]=TEJ[k];casa(x,k,X,Y+r*.9,r,T)}},
 f1(x,C){const{t,T,ts}=C,sep=C.p.l.sp=='in',y=876-62*eo(seg(ts,0,3.2))+sin(T*1.7)*5;agua(x,y,T,{amp:14,al:.86});cosas(x,y,T,sep?[[335,patito,.85,0],[745,olla,.8,2]]:[[335,patito,.85,0],[745,olla,.8,2],[1180,botella,1,1],[1590,x=>silla(x),.5,3]]);
  if(sep){const q=eo(seg(t,0,.3)),X=lerp(2050,1172,q)-t*12,Y=y-46+sin(T*4)*10;const fl=(a,b)=>{for(let i=0;i<8;i++){const g0=lerp(a,b,i/8),g1=lerp(a,b,(i+1)/8);x.beginPath();x.ellipse(0,62,128,32,0,g0,g1);x.lineWidth=44;x.strokeStyle=i%2?'#fff':'#ff8a2e';x.lineCap='butt';x.stroke()}};en(x,X,Y,x=>{x.beginPath();x.ellipse(0,62,128,32,0,0,TAU);x.lineWidth=62;x.strokeStyle=INK;x.stroke();fl(PI,TAU);C.bola(x,{c:'in',x:0,y:-4,r:82,e:'laugh',hab:C.hab('in')||abs(sin(T*12))*.6,rot:sin(T*5)*.07});x.beginPath();x.ellipse(0,62,128,32,0,0,PI);x.lineWidth=62;x.strokeStyle=INK;x.stroke();fl(0,PI)},{rot:sin(T*3)*.08});for(const s of[-1,1])salpica(x,X+s*140,y+8,(T*2.2+s*.2)%1,60,6,s+3)}
  gotitas(x,T,22,[30,1890,y+20,y+90],30)},
 fs(x,C){delante(x,C,1.05,C.p.l.sp=='in'?[{x:1180,y:720,r:120}]:[])}};
const solo=(V,k)=>{for(const q in V)if(q!=k)V[q].oculta=true};
const fondoTej=(x,C)=>{x.save();pan(x,C);ambiente(x,C,{k:1.1,y:84,os:.3});x.restore()};
const sopa={cam:()=>({x:960,y:540,z:1}),mueve(V,C){solo(V,'it');lugar(C,V.it,560,525,212);if(V.it)V.it.mira=[.9,.5]},f0(x,C){fondoTej(x,C);casa(x,'it',560,525+190,212,C.T,1.5)},
 f1(x,C){const{t,d,T}=C,y=868+sin(T*1.7)*5,X=1290,r=rnd(2);agua(x,y,T,{amp:14,al:.86});
  const by=y-120+sin(T*3)*12,k=pop(t,0,.28);en(x,X,by,x=>{const n=min(1,.35+t/d);
   // caldo y pasta
   S(x,x=>{x.moveTo(-330,-40);x.bezierCurveTo(-310,150,-160,180,0,180);x.bezierCurveTo(160,180,310,150,330,-40);x.closePath()},'#fff6ea',{lw:12,sh:26,hl:14,den:x=>{x.fillStyle='#3a9a66';x.fillRect(-340,12,680,24);x.fillStyle='#e0455a';x.fillRect(-340,46,680,16)}});S(x,el(0,-42,332,74),'#fffaf0',{lw:12,sh:0});S(x,el(0,-38,294,58),'#e8743a',{lw:8,sh:0});
   x.save();x.beginPath();x.ellipse(0,-38,290,55,0,0,TAU);x.clip();x.fillStyle=`rgba(120,200,255,${.55*n})`;x.fillRect(-300,-110,600,140);for(let i=0;i<15;i++){const a=r()*520-260,b=-70+r()*70,P=[];for(let j=0;j<=12;j++)P.push([a+j*13-70+sin(T*2.2+i)*16,b+sin(j*1.1+i+T*3)*13]);L2(x,P,10,'#ffd978',4)}x.restore();
   for(const[a,b,o]of[[-120,-50,0],[60,-34,2],[165,-56,4]])en(x,a+sin(T*1.6+o)*22,b-10+sin(T*4+o)*9,x=>S(x,circ(0,0,36),'#9a4a30',{lw:8,sh:10,hl:7}));
   // espagueti que se escapa por el borde
   for(let i=0;i<3;i++){const P=[],a=-300+i*26;for(let j=0;j<=9;j++)P.push([a-j*4+sin(j*.9+T*4+i)*9,-30+j*16]);L2(x,P,10,'#ffd978',5)}
   const q=(T*.8)%1;if(q<.8){const u=q/.8;en(x,-40+u*190,-50-sin(u*PI)*190,x=>pez(x,'#4fc3e8',T),{rot:-1+u*2.1,k:.95})}salpica(x,-40,-46,seg(q,0,.3),80,8,2);salpica(x,150,-46,seg(q,.76,1),80,8,3);
   en(x,235,-90,x=>{L2(x,[[0,0],[60,-170]],14,'#c9cfe0',7);for(const s of[-1,0,1])L2(x,[[s*14,0],[s*14-8,40]],6,'#c9cfe0',5)},{rot:sin(T*3)*.1})},{k:max(.01,k),rot:sin(T*2.4)*.06});
  for(let i=0;i<7;i++)salpica(x,X-230+((i*131+floor(T*3+i*.3)*97)%460),by-52,(T*3+i*.3)%1,44,4,i);agua(x,y+34,T+2,{amp:14,al:.9})},
 fs(x,C){delante(x,C,1)}};
const esponja={cam:()=>({x:960,y:540,z:1}),mueve(V,C){solo(V,'fr');lugar(C,V.fr,1340,525,212);if(V.fr)V.fr.mira=[-.9,.2]},f0(x,C){fondoTej(x,C);casa(x,'fr',1340,525+190,212,C.T,1.5)},
 f1(x,C){const{t,d,T}=C,y=868+sin(T*1.7)*5;
  // baguette que se hincha, se dobla y chorrea
  const g=eio(seg(t,0,d*.55)),ap=max(0,sin(T*8))*.5*g,W=lerp(58,118,g)*(1-.28*ap),dob=lerp(.05,1.15,eio(seg(t,d*.15,d*.95)))+sin(T*5)*.06,B=[640,845],N_=14,P=[];let a=-PI/2,X=B[0],Y=B[1];const Ln=640*(1+.1*ap);for(let i=0;i<=N_;i++){P.push([X,Y,a]);const u=i/N_;a-=dob*u*.26;X+=cos(a)*Ln/N_;Y+=sin(a)*Ln/N_}
  const f=x=>{const A=[],Z=[];P.forEach(([p,q,h],i)=>{const u=i/N_,w=W*Math.pow(max(.02,1-Math.pow(abs(u*2-1),5)),.5)*(1+.05*sin(i*1.9+T*9));A.push([p+cos(h+PI/2)*w,q+sin(h+PI/2)*w]);Z.unshift([p-cos(h+PI/2)*w,q-sin(h+PI/2)*w])});[...A,...Z].forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath()};
  if(g>.25)for(const[i,s]of[[4,1],[7,-1],[10,1],[12,-1]]){const[p,q,h]=P[i],X0=p+cos(h+PI/2)*W*s,Y0=q+sin(h+PI/2)*W*s,k=.35+ap*1.6;chorro(x,[X0,Y0],[X0+(X0>=p?1:-1)*(80+70*k),y+10],70*k,8+12*ap,T)}
  S(x,f,mez('#d98a3a','#f2cf5a',g),{lw:12,sh:22,hl:13,den:x=>{const r=rnd(5);for(let i=2;i<N_-1;i+=2){const[p,q,h]=P[i];x.save();x.translate(p,q);x.rotate(h+.7);x.fillStyle=mez('#ffe6b0','#ffec9a',g);x.beginPath();x.ellipse(0,0,14,W*.66,0,0,TAU);x.fill();x.restore()}if(g>.1)for(let i=0;i<44;i++){const z=P[1+floor(r()*(N_-1))],o=(r()*2-1)*W*.8,s=(5+12*r())*g;x.fillStyle='rgba(150,96,20,.62)';x.beginPath();x.ellipse(z[0]+cos(z[2]+PI/2)*o+r()*30,z[1]+sin(z[2]+PI/2)*o,s,s*.8,0,0,TAU);x.fill()}}});
  for(let i=0;i<6;i++){const q=(T*1.7+i/6)%1,z=P[3+i*2>N_?N_:3+i*2];en(x,z[0]+(i%2?40:-50),lerp(z[1]+W*.6,y,q*q),x=>S(x,x=>{x.moveTo(0,-22);x.quadraticCurveTo(15,0,0,12);x.quadraticCurveTo(-15,0,0,-22);x.closePath()},'#8fd4ff',{lw:5,sh:0}))}
  agua(x,y,T,{amp:14,al:.88});cosas(x,y+8,T,[[1060,botella,1,1],[240,patito,.9,2]]);gotitas(x,T,14,[30,1890,y+20,y+80],30)},
 fs(x,C){delante(x,C,1)}};
// ================= despedida: fiambreras
const COMI={pasta(x,w,h,T){for(let i=0;i<7;i++){const P=[];for(let j=0;j<=10;j++)P.push([-w*.44+j*w*.088,h*(.28-.09*i)+sin(j*1.3+i*2)*h*.07]);L2(x,P,7,'#ffd978',3)}S(x,circ(-w*.12,-h*.1,h*.17),'#9a4a30',{lw:5,sh:5});S(x,circ(w*.2,-h*.02,h*.17),'#9a4a30',{lw:5,sh:5})},
lasa(x,w,h){for(let i=0;i<5;i++){x.fillStyle=['#e8b04a','#d8402e','#fff0c0','#d8402e','#f2c45a'][i];x.beginPath();x.roundRect(-w*.4,h*(.3-.15*i),w*.8,h*.17,5);x.fill();x.lineWidth=4;x.strokeStyle=INK;x.stroke()}},
samo(x,w,h){for(const a of[-.27,0,.27])S(x,x=>{x.moveTo(a*w,-h*.34);x.quadraticCurveTo(a*w+w*.1,0,a*w+w*.16,h*.36);x.lineTo(a*w-w*.16,h*.36);x.quadraticCurveTo(a*w-w*.1,0,a*w,-h*.34);x.closePath()},'#e8a83e',{lw:6,sh:7,hl:5})},
curry(x,w,h,T){S(x,el(-w*.2,h*.2,w*.24,h*.32),'#fffaf0',{lw:5,sh:6});S(x,caja(0,-h*.02,w*.42,h*.38,12),'#f08a2e',{lw:5,sh:6});for(const[a,b]of[[.1,.08],[.24,.16],[.32,.04]]){x.fillStyle='#4f9a3a';x.beginPath();x.arc(a*w,b*h,6,0,TAU);x.fill()}},
laddu(x,w,h){for(const[a,b]of[[-.26,.18],[0,.18],[.26,.18],[-.13,-.12],[.13,-.12]])S(x,circ(a*w,b*h,h*.19),'#ffae2e',{lw:5,sh:6,hl:4})}};const CK=['samo','pasta','curry','lasa','laddu'],CT=['#3fae6e','#e8404a','#3f8fe0','#ffb52e','#b45fd8'];
/** fiambrera con comida; centro (0,0) */
function tupper(x,w,h,i,T){S(x,x=>{x.moveTo(-w/2,-h*.4);x.lineTo(w/2,-h*.4);x.lineTo(w*.45,h*.42);x.quadraticCurveTo(w*.44,h*.5,w*.38,h*.5);x.lineTo(-w*.38,h*.5);x.quadraticCurveTo(-w*.44,h*.5,-w*.45,h*.42);x.closePath()},'#d8eef8',{lw:9,sh:0,den:x=>{COMI[CK[i%5]](x,w*.94,h,T);x.fillStyle='rgba(255,255,255,.38)';x.beginPath();x.moveTo(-w*.4,-h*.4);x.lineTo(-w*.28,-h*.4);x.lineTo(-w*.32,h*.5);x.lineTo(-w*.41,h*.5);x.fill()}});S(x,caja(-w*.55,-h*.58,w*1.1,h*.24,h*.09),CT[i%5],{lw:9,sh:7,hl:6});S(x,caja(-w*.1,-h*.66,w*.2,h*.12,6),CT[i%5],{lw:6,sh:0})}
const ADI={es:[150,126],fr:[418,126],in:[960,178],de:[1502,126],it:[1770,126]},TH=92,TW=205;
const colAdi=(V,C)=>{for(const k in ADI)if(V[k])lugar(C,V[k],ADI[k][0],846-ADI[k][1]*.95-(k=='in'?8:28),ADI[k][1])};
const torre=(l,j,T,n)=>{const X=l?690:1230,w=sin(T*3.1+(l?0:1.6))*.022*j;return[X+w*TH*j*2.2,850-TH*.5-j*TH*.96,w*1.6]};
const tuppers={cam:QUIETO,mueve(V,C){colAdi(V,C);if(C.arg=='1'&&V.in){V.in.mira=[sin(C.t*5),-.3]}if(C.arg=='2')for(const k of['es','fr','de','it'])if(V[k]&&C.t>C.d*.5)V[k].seq=['cry','love']},
 f1(x,C){const{t,d,T,arg}=C;if(arg=='1'){for(let i=0;i<14;i++){const l=i%2,j=i>>1,a=.02+i*min(.13,d*.055),q=seg(t,a,a+.34);if(q<=0)continue;const[X,Y,g]=torre(l,j,T),o=ADI[['it','de','fr','es'][(i*3)%4]],e=eio(q),la=t-a-.34,sq=la>0?Math.exp(-la*9)*cos(la*28)*.22:0;en(x,lerp(o[0],X,e),lerp(620,Y,e)-sin(q*PI)*260,x=>tupper(x,TW,TH*.86,i,T),{rot:g+(1-e)*5*(l?1:-1),sx:1+sq,sy:1-sq});if(la>0)puf(x,X,Y+TH*.5,seg(la,0,.3),70,6,'#fff',i)}}
  else{const D=['es','it','fr','de'];for(let i=0;i<14;i++){const l=i%2,j=i>>1,[X,Y,g]=torre(l,j,T);
   // las de arriba salen volando hacia los amigos
   const s=j>=5?(6-j)*2+l:-1,a=.1+s*min(.3,d*.13),q=s<0?0:seg(t,a,a+.42);if(q<=0){en(x,X,Y,x=>tupper(x,TW,TH*.86,i,T),{rot:g});continue}const k=l?['es','fr'][6-j]:['it','de'][6-j],o=ADI[k],n=0,X2=o[0]+(n?10:-4),Y2=876-n*62,e=eio(q),la=t-a-.42,sq=la>0?Math.exp(-la*9)*cos(la*28)*.22:0;if(n)continue;en(x,lerp(X,X2,e),lerp(Y,Y2,e)-sin(q*PI)*230,x=>tupper(x,TW,TH*.86,i,T),{rot:(1-e)*-6*(l?1:-1)+sin(T*3+i)*.03,sx:1+sq,sy:1-sq,k:lerp(1,.86,e)});if(la>0)puf(x,X2,Y2+30,seg(la,0,.3),80,7,'#fff',i)}
   // corazones
   for(let i=0;i<6;i++){const q=(T*.7+i/6)%1,o=ADI[D[i%4]];if(t<.7)continue;x.save();x.globalAlpha*=sin(q*PI);en(x,o[0]+70+sin(T*3+i)*22,560-q*260,x=>S(x,x=>{x.moveTo(0,26);x.bezierCurveTo(-52,-8,-30,-46,0,-18);x.bezierCurveTo(30,-46,52,-8,0,26);x.closePath()},'#ff5f8a',{lw:7,sh:6,hl:5}));x.restore()}}
  // vapor de las torres
  if(arg=='2')for(const X of[690,1230])vapor(x,X,540,T,120,9,3,42)}};
const sillaadios={cam:()=>({x:960,y:540,z:1}),mueve(V,C){const{t}=C;for(const k of['es','de','it'])if(V[k])V[k].oculta=true;if(V.fr){lugar(C,V.fr,430,650,205);V.fr.rot+=.1*sin(seg(t,.1,.45)*PI)*2;V.fr.x+=sin(seg(t,.1,.4)*PI)*70}if(V.in)lugar(C,V.in,1470,645,205)},
 f1(x,C){const{t,d,T}=C,q=eo(seg(t,.12,.75)),X=lerp(700,945,q),la=t-.75,sq=la>0?Math.exp(-la*7)*cos(la*22)*.1:-.08*(1-q);suelo(x,X,868,170,.3);
  for(let i=0;i<4;i++)puf(x,X-120-i*26,862,(seg(t,.12,.95)*1.3+i*.12)%1*(t<1?1:0),54,6,'#efe2c8',i+2);
  en(x,X,868,x=>{x.translate(0,-214);x.scale(1.42,1.42);silla(x,1,1)},{rot:-.12*(1-q)+sin(T*2.6)*.025,sx:1+sq,sy:1-sq});
  // etiqueta
  const k=pop(t,min(.9,d*.45),.28);if(k>.01){L2(x,[[X+96,565],[X+150,500]],6,'#f5ead2',5);en(x,X+178,452,x=>{S(x,x=>{x.moveTo(-96,0);x.lineTo(-62,-50);x.lineTo(120,-50);x.lineTo(120,50);x.lineTo(-62,50);x.closePath()},'#fff6dc',{lw:9,sh:10,hl:6});S(x,circ(-64,0,10),INK,{lw:0,sh:0});txt(x,'KEEP IT',32,4,40,{sw:0,fill:'#c8324e'})},{k,rot:-.1+sin(T*4.2)*.1})}
  // brillos dorados
  for(let i=0;i<5;i++){const z=(T*1.1+i*.2)%1,r=rnd(i*9+floor(T*1.1+i*.2));S(x,estrella(X-150+r()*300,500+r()*300,26*sin(z*PI),.28,4),'#fff3b0',{lw:5,sh:0})}}};
// ================= sacar a Portugal
const HX=1400,HR=196,FILA=[['es',630,114],['fr',432,110],['de',236,114],['it',46,110]];
const tiron=T=>{const z=(T*1.75)%1;return z<.62?eo(z/.62):1-eio((z-.62)/.38)};
function agujero(x,del,T){const c='#f0913a',Y=806,W=212;if(!del){S(x,el(HX,Y-4,356,74),c,{lw:11,sh:0,hl:9});S(x,el(HX,Y,W,46),'#3c1c2c',{lw:11,sh:0});return}
 // labio delantero de la tierra de India: aprieta la barriga
 S(x,x=>{x.moveTo(HX-356,Y);x.quadraticCurveTo(HX-290,Y-26,HX-W,Y-4);x.bezierCurveTo(HX-W*.8,Y+46,HX-W*.35,Y+54,HX,Y+54);x.bezierCurveTo(HX+W*.35,Y+54,HX+W*.8,Y+46,HX+W,Y-4);x.quadraticCurveTo(HX+290,Y-26,HX+356,Y);x.bezierCurveTo(HX+350,Y+70,HX+170,Y+106,HX,Y+106);x.bezierCurveTo(HX-170,Y+106,HX-350,Y+70,HX-356,Y);x.closePath()},c,{lw:11,sh:18,hl:10});for(const[a,b,s]of[[-270,18,1],[-120,62,-1],[100,66,1],[262,22,-1]])L(x,[[HX+a,Y+b-12],[HX+a+s*17,Y+b+5],[HX+a-s*4,Y+b+22]],7,'rgba(90,40,10,.75)')}
function cuerda(x,x0,x1,y,T,flo=0,w=18){const P=[];for(let i=0;i<=18;i++){const u=i/18;P.push([lerp(x0,x1,u),y+sin(u*PI)*flo+sin(u*40+T*60)*(flo?0:2.5)])}L2(x,P,w,'#e0b878',8);x.save();x.setLineDash([5,22]);L(x,P,w*.8,'rgba(110,64,20,.8)');x.restore()}
const nudo=(x,X,Y,T)=>{for(const s of[-1,1])S(x,x=>x.ellipse(X+s*26,Y-16,30,17,s*-.5,0,TAU),'#e0b878',{lw:8,sh:5});S(x,circ(X,Y,19),'#e0b878',{lw:8,sh:5})};
function equipo(x,C,dx,sep=1){const T=C.T,z=tiron(T);for(const[c,X,r]of FILA){const i=c.charCodeAt(0),q=tiron(T-.03*(i%3));C.bola(x,{c,x:X+dx-q*34*sep,y:846-r*.95-(i%3)*3,r,e:q>.5?'squint':'angry',rot:-.1-.2*q,sx:1+.04*q,sy:1-.04*q,mira:[1,0]});puf(x,X+dx+r*.7-q*20,852,(T*1.75+.3)%1,50,5,'#efe2c8',i)}}
const inTira=(C,z)=>({X:905-z*40,rot:-.1-.2*z});
const tira={bolas:['es','fr','de','it','lu'],cam:QUIETO,mueve(V,C){const z=tiron(C.T);if(V.pt){lugar(C,V.pt,HX-z*16,672,188);V.pt.rot=-.03-.15*z;V.pt.sx=1+.14*z;V.pt.sy=1-.05*z;V.pt.mira=[-.8,0]}if(V.in){const q=inTira(C,z);lugar(C,V.in,q.X,846-170*.95,170);V.in.rot=q.rot;V.in.mira=[.9,0]}},
 f0(x,C){agujero(x,0,C.T);equipo(x,C,0);const z=tiron(C.T);C.bola(x,{c:'lu',x:-8-z*8,y:822,r:30,e:'squint'})},
 f1(x,C){const{T,t}=C,z=tiron(T),px=HX-z*16;cuerda(x,-60,px-165,796,T,(1-z)*12);L2(x,[[px-176,786],[px-90,806],[px+90,806],[px+176,784]],16,'#e0b878',7);agujero(x,1,T);nudo(x,px-170,792,T);
  // esfuerzo: piedrecitas, rayas de tension
  for(let i=0;i<8;i++){const q=(T*1.75+i*.06)%1,s=i%2?1:-1,X=HX+s*(210+i*14)+s*q*90,Y=840-sin(q*PI)*(90+i*12);if(q<.9)S(x,circ(X,Y,11+i%3*4),'#c9743a',{lw:6,sh:5})}
  if(z>.5)for(const s of[-1,0,1])en(x,px+s*125,300-abs(s)*-50,x=>L2(x,[[0,0],[s*26,-54]],11,'#ffd42e',6));puf(x,960,852,(T*1.75+.3)%1,80,6,'#efe2c8',9)}};
const lux={bolas:['es','fr','de','it','lu'],cam:({k})=>({x:960,y:540,z:1}),mueve(V){for(const k in V)V[k].oculta=true},
 f0(x,C){const T=C.T,z=tiron(T);for(const[c,X,r]of[['de',1690,215],['it',1210,215]]){const q=tiron(T-.05);C.bola(x,{c,x:X-q*40,y:846-r*.95,r,e:q>.5?'squint':'angry',rot:-.1-.18*q,mira:[1,0]});puf(x,X+r*.7,852,(T*1.75+.3)%1,80,6,'#efe2c8',X)}},
 f1(x,C){const{T,t,d}=C,z=tiron(T),hab=max(C.p.l.sp=='lu'?Math.max(0,sin(T*19))*.9:0,0);cuerda(x,880-z*30,2050,800,T,0,26);nudo(x,880-z*30,798,T);
  // hilito de Luxemburgo: patina sin parar
  const X=520-sin(T*12)*9-z*22,r=138,Y=850-r*.95-abs(sin(T*12))*16,hilo=[];for(let i=0;i<=12;i++){const u=i/12;hilo.push([lerp(X+r*.9,862-z*30,u),lerp(Y+r*.55,800,u)+sin(u*PI)*(1-z)*26+sin(T*44+u*9)*4])}L2(x,hilo,7,'#ff5fa2',5);
  C.bola(x,{c:'lu',x:X,y:Y,r,seq:['squint','laugh'],rot:-.34-.1*sin(T*12),hab,mira:[.9,0]});
  for(let i=0;i<5;i++)puf(x,X+90+i*12,852,(T*3.1+i*.2)%1,58,5,'#efe2c8',i+1);for(let i=0;i<5;i++){const q=(T*2+i*.2)%1;en(x,X-60-q*150,Y-110-sin(q*PI)*80+i*14,x=>S(x,x=>{x.moveTo(0,-22);x.quadraticCurveTo(15,0,0,12);x.quadraticCurveTo(-15,0,0,-22);x.closePath()},'#8fd4ff',{lw:5,sh:0}),{rot:-1})}
  for(let i=0;i<4;i++)L2(x,[[X-190-i*14,Y-70+i*50],[X-270-40*sin(T*20+i)-i*14,Y-70+i*50]],9,'#fff',5)}};
function coco(x,k=1){S(x,x=>{x.moveTo(-120,0);x.bezierCurveTo(-120,150,120,150,120,0);x.closePath()},'#8a5430',{lw:11,sh:20,hl:10,den:x=>{const r=rnd(4);for(let i=0;i<26;i++){const a=r()*230-115,b=r()*110;L(x,[[a,b],[a+14-r()*28,b+16]],4,'rgba(50,24,10,.5)')}}});S(x,el(0,0,120,34),'#fffaf0',{lw:10,sh:0});S(x,el(0,2,90,22),'#ffe79a',{lw:6,sh:0})}
const aceite={cam:()=>({x:1120,y:545,z:1.16}),mueve(V,C){if(V.in){lugar(C,V.in,760,655,190);V.in.rot+=.1*eio(seg(C.t,.1,.5));V.in.mira=[.8,0]}if(V.pt){lugar(C,V.pt,HX,672-10*seg(C.t,C.d*.5,C.d)*abs(sin(C.T*9)),185);V.pt.rot+=sin(C.T*7)*.1*seg(C.t,C.d*.45,C.d*.7);V.pt.mira=[-.7,.3]}},
 f0(x,C){agujero(x,0,C.T)},
 f1(x,C){const{t,d,T}=C,k=pop(t,.02,.25),g=eio(seg(t,d*.22,d*.42))*1.15,X=1085+sin(T*3)*6,Y=440+sin(T*4)*8;agujero(x,1,T);
  const on=seg(t,d*.36,d*.5);
  if(on>0){const x0=X+62,y0=Y+94,y1=lerp(y0,812,on),W=20+sin(T*20)*2,P=[];for(let i=0;i<=10;i++){const u=i/10;P.push([x0+34*(1-(1-u)**2)+sin(u*9-T*16)*4,lerp(y0,y1,u)])}
   // charco brillante que rodea el hueco
   const e=eo(seg(t,d*.48,d)),YY=806,pt=u=>{const g=lerp(PI*1.02,-.02,u);return[HX+cos(g)*214,YY+sin(g)*50]};if(e>0){const A=[],B=[];for(let i=0;i<=20;i++){const u=i/20*e,q=pt(u),w=30*(.55+.45*sin(u*17+1)**2);A.push([q[0],q[1]-9]);B.unshift([q[0]*1+(q[0]-HX)*.06,q[1]+w])}S(x,poli([...A,...B]),'#ffd95a',{lw:8,sh:0,hl:7});for(const u of[.22,.45,.68,.88])if(u<e){const q=pt(u),l=min(1,(e-u)*3)*(34+16*sin(u*40))+sin(T*3+u*9)*4;S(x,x=>{x.moveTo(q[0]-15,q[1]+14);x.lineTo(q[0]-12,q[1]+20+l);x.arc(q[0],q[1]+20+l,12,PI,0,true);x.lineTo(q[0]+15,q[1]+14);x.closePath()},'#ffd95a',{lw:7,sh:0,hl:5})}}
   L2(x,P,W*2,'#ffd95a',9);L(x,P.map(([a,b])=>[a-9,b]),8,'rgba(255,255,255,.85)');if(on>=1)salpica2(x,x0+34,812,T)}
  en(x,X,Y,x=>coco(x),{rot:g,k:max(.01,k)});
  for(let i=0;i<5;i++){const z=(T*1.3+i*.2)%1,r=rnd(i*7+floor(T*1.3+i*.2));if(t>d*.5)S(x,estrella(HX-300+r()*600,790+r()*110,28*sin(z*PI),.25,4),'#fff',{lw:5,sh:0})}}};
function salpica2(x,X,Y,T){for(let i=0;i<5;i++){const q=(T*2.6+i*.2)%1,s=i%2?1:-1;S(x,circ(X+s*q*(40+i*9),Y-sin(q*PI)*(50+i*8),11*(1-q*.5)),'#ffd95a',{lw:5,sh:0})}}
const vuelo=(t,d)=>{const q=seg(t,.1,max(.9,d*.98));return{q,x:lerp(HX,1010,q),y:672-eo(min(1,q*1.5))*455+sin(q*14)*12*q,k:1+.12*sin(q*PI)}};
const pop_={bolas:['es','fr','de','it','lu'],cam:QUIETO,mueve(V,C){const{t,d,T}=C;if(V.pt){const f=vuelo(t,d);lugar(C,V.pt,f.x,f.y,150*f.k+35*(1-seg(t,.1,.3)));if(t<.1){V.pt.sy=.72;V.pt.sx=1.2}else{V.pt.sy=1+.2*(1-seg(t,.1,.35));V.pt.rot=-t*9}}if(V.in){const q=seg(t,.12,.45);lugar(C,V.in,1010-90*eo(q)+40,846-165*.95-sin(q*PI)*60,165);V.in.rot=-.35*eo(q)+sin(T*6)*.05;V.in.mira=[-.3,-1]}},
 f0(x,C){const{t,d,T}=C;agujero(x,0,T);
  // los demas caen de culo como fichas
  FILA.forEach(([c,X,r],i)=>{const q=seg(t,.14+i*.07,.5+i*.07),b=sin(q*PI);C.bola(x,{c,x:X-70*eo(q)+40,y:846-r*.95-b*90,r,seq:['squint','shock','laugh'],rot:-.9*b-.16*q+sin(T*7+i)*.05,mira:[.3,-1]});puf(x,X-20,852,seg(t,.48+i*.07,.85+i*.07),80,7,'#efe2c8',i)});
  const f=vuelo(t,d);if(t>.1){const P=[];for(let i=0;i<=16;i++){const g=vuelo(max(.1,t-.55+.55*i/16),d);P.push([g.x,g.y])}for(let i=0;i<16;i++){const u=i/16;L(x,[P[i],P[i+1]],30+130*u,`rgba(255,224,110,${.55*u})`)}}},
 f1(x,C){const{t,d,T}=C;agujero(x,1,T);const im=t-.1;
  // cuerda suelta que latiguea
  if(im>0){const P=[];for(let i=0;i<=20;i++){const u=i/20;P.push([lerp(-40,1230,u),830+sin(u*9-T*14)*34*u*Math.exp(-im*1.2)+10*sin(u*5)])}L2(x,P,17,'#e0b878',8)}
  if(im>0){ // surtidor de aceite + estallido
   const r=rnd(12);for(let i=0;i<22;i++){const g=-PI/2+(r()-.5)*1.7,v=900+r()*900,X=HX+cos(g)*v*im,Y=830+sin(g)*v*im+1500*im*im,s=12+r()*18;if(Y<960)S(x,circ(X,Y,s),i%3?'#ffd95a':'#fff3b0',{lw:6,sh:5})}
   const q=seg(im,.04,.18),k=back(q)*(1+.04*sin(T*30));if(im<.95)en(x,1655,470,x=>{S(x,estrella(0,0,230,.66,12,T*.2),'#ffd42e',{lw:13,sh:20,hl:12});S(x,estrella(0,0,178,.7,12,-T*.2),'#fff6dc',{lw:0,sh:0});txt(x,'POP!',0,6,150,{fill:'#ff4a3c',sw:.17})},{k:max(.01,k),rot:-.1+sin(T*16)*.03});
   for(let i=0;i<8;i++)puf(x,HX-260+i*74,846,seg(im,0,.5),90,5,'#efe2c8',i+20)}}};
// ================= diwali
function diya(x,T,i,k){S(x,x=>{x.moveTo(-56,-12);x.quadraticCurveTo(-44,32,0,32);x.quadraticCurveTo(44,32,62,-18);x.quadraticCurveTo(30,-4,0,-4);x.quadraticCurveTo(-34,-4,-56,-12);x.closePath()},'#d8683a',{lw:8,sh:10,hl:7});for(const a of[-26,0,26]){x.fillStyle='#ffe08a';x.beginPath();x.arc(a,13,5,0,TAU);x.fill()}if(k<=0)return;const f=1+.12*sin(T*17+i*2)+.07*sin(T*29+i),b=sin(T*9+i*1.7)*7;luz(x,20,-48,150*k,'255,190,80',.55);S(x,x=>{x.moveTo(20,-4);x.bezierCurveTo(-16,-28,8+b,-58*f,20+b*1.5,-96*f);x.bezierCurveTo(34+b,-60*f,54,-30,20,-4);x.closePath()},'#ff9a2e',{lw:7,sh:0});S(x,x=>{x.moveTo(20,-8);x.bezierCurveTo(4,-24,14+b*.6,-40,20+b,-60*f);x.bezierCurveTo(28+b*.6,-40,38,-24,20,-8);x.closePath()},'#fff2a8',{lw:0,sh:0})}
const DY=[150,690,1230,1770,290,600,1325,1640];
const lamparas={cam:()=>({x:960,y:540,z:1.0}),f0(x,C){const{T,ts}=C;
  // guirnaldas de flores y farolillos colgando
  for(const[n,y0,h,o]of[[3,-16,120,0]])for(let j=0;j<n;j++){const a=j*640,b=a+640;for(let i=0;i<=17;i++){const u=i/17,X=lerp(a,b,u),Y=y0+sin(u*PI)*h+sin(T*1.8+u*4+j)*6;S(x,estrella(X,Y,25,.72,8,T*.3+i),i%3?'#ff9a2e':'#ffd42e',{lw:6,sh:4});x.fillStyle='#d8582a';x.beginPath();x.arc(X,Y,7,0,TAU);x.fill()}}
  [[0,300],[640,235],[1280,235],[1920,300]].forEach(([X0,Y0],i)=>{const X=clamp(X0,110,1810),k=pop(ts,.1+i*.1,.3),s=sin(T*2+i)*.1;L(x,[[X,-20],[X+s*-60,Y0-110]],6);luz(x,X,Y0,210,'255,170,80',.5*k);en(x,X,Y0-110,x=>{x.translate(0,80);S(x,x=>{x.moveTo(-30,-76);x.lineTo(30,-76);x.quadraticCurveTo(92,0,30,76);x.lineTo(-30,76);x.quadraticCurveTo(-92,0,-30,-76);x.closePath()},['#ff5f8a','#ffb52e','#3fc0b0','#b46fe8'][i],{lw:9,sh:12,hl:8,den:x=>{for(const q of[-22,0,22]){x.beginPath();x.ellipse(0,0,abs(q)*1.6,76,0,0,TAU);x.lineWidth=5;x.strokeStyle='rgba(255,255,255,.45)';x.stroke()}}});for(const q of[-16,0,16])L2(x,[[q,78],[q+sin(T*5+q)*6,116]],5,'#ffd42e',4)},{rot:s,k:max(.01,k)})});
  // dibujo de colores en el suelo
  x.save();x.translate(960,872);x.scale(1,.2);for(const[r,c,n]of[[330,'#ff5f8a',16],[262,'#ffd42e',16],[190,'#3fc0b0',12],[120,'#fff',8]])S(x,estrella(0,0,r*pop(ts,0,.35),.82,n,T*.12*(n%3?1:-1)),c,{lw:10,sh:0});x.restore()},
 f1(x,C){const{T,ts}=C;DY.forEach((X,i)=>{const k=pop(ts,.06+i*.09,.25);const fr=i<4;en(x,X,fr?884:866,x=>diya(x,T,i,seg(ts,.06+i*.09,.3+i*.09)),{k:(fr?1:.72)*max(.6,k)})});
  for(let i=0;i<12;i++){const r=rnd(i+40),z=(T*.35+r())%1;x.save();x.globalAlpha*=sin(z*PI);luz(x,r()*1920+sin(T+i)*30,870-z*700,22,'255,226,130',1);x.restore()}}};
const fuegos={f0(x,C){const{T,t}=C;const A=[[375,235,'#ff5f8a'],[1530,235,'#ffd42e'],[960,330,'#5fe0d0'],[1800,560,'#b48aff'],[130,560,'#ffb04a'],[1000,250,'#8fe06a']];A.forEach(([X,Y,c],i)=>{const z=t/1.05-i*.13,q=z%1,n=floor(z);if(z<0)return;const X2=X+(rnd(i+n*9)()-.5)*90;if(q<.16){const u=q/.16;L2(x,[[X2,lerp(900,Y,u)+70],[X2,lerp(900,Y,u)]],9,'#fff3b0',5);return}const u=(q-.16)/.84,e=eo(u),R=(i==2||i==5?420:235)*e;x.save();x.globalAlpha*=1-u*u*u;luz(x,X2,Y,R*1.3+20,c=='#ffd42e'?'255,212,46':'255,150,190',.5*(1-u));for(let k=0;k<14;k++){const g=k/14*TAU+i,co=(k%2)?c:'#fff';for(const[f0,f1,w]of[[.55,1,1]]){const P=[[X2+cos(g)*R*f0,Y+sin(g)*R*f0+u*u*50*f0],[X2+cos(g)*R*f1,Y+sin(g)*R*f1+u*u*70]];L2(x,P,15*(1-u*.5),co,5)}S(x,circ(X2+cos(g+.22)*R*.5,Y+sin(g+.22)*R*.5+u*u*40,13*(1-u*.4)),c,{lw:5,sh:0})}x.restore()})},
 f1(x,C){const{T}=C;for(const[k,s]of[['in',1],['pk',-1],['bd',1]]){const q=C.pos(k);if(!q)continue;const X=q.x+s*q.r*1.22,Y=q.y+10;L2(x,[[X,Y+120],[X+s*12,Y-20]],8,'#c9cfe0',5);en(x,X+s*13,Y-34,x=>{luz(x,0,0,130,'255,230,140',.7);const r=rnd(floor(T*24)*7+s);for(let i=0;i<13;i++){const g=r()*TAU,l=30+r()*55;L(x,[[cos(g)*12,sin(g)*12],[cos(g)*l,sin(g)*l]],6,i%2?'#fff':'#ffd42e')}S(x,estrella(0,0,26,.45,6,T*9),'#fff6c8',{lw:5,sh:0})})}}};
// ================= Europa sin India
const llovizna={cam:()=>({x:960,y:540,z:1}),f0(x,C){const{T,ts}=C;x.save();pan(x,C);oscu(x,.26,'40,50,80');lluv(x,T,{n:80,v:1150,len:46,lw:4,inc:.06,c:'rgba(214,232,250,.6)',sd:6});x.restore();gotitas(x,T,12,[40,1880,850,905],20)},
 f1(x,C){const{T,t}=C;['de','fr','it','es'].forEach((k,i)=>{const q=C.pos(k);if(!q||!C.vis[k])return;const X=q.x+sin(T*.9+i)*26,Y=150+sin(T*1.6+i*2)*10,s=pop(C.ts,i*.07,.3),c=[];for(const[a,b,r]of[[-108,14,48],[-52,-22,64],[14,-34,74],[78,-10,58],[120,18,42],[0,20,60],[-56,22,50],[60,24,48]])c.push([X+a*s,Y+b*s,r*s+sin(T*2+a)*2]);
   for(let j=0;j<7;j++){const z=(T*1.25+j/7+i*.13)%1,a=X-90+j*30,y=Y+56+z*260;const top=q.y-q.r*1.25;if(y<top)S(x,x=>{x.moveTo(a,y-17);x.quadraticCurveTo(a+11,y,a,y+9);x.quadraticCurveTo(a-11,y,a,y-17);x.closePath()},'#8fd4ff',{lw:5,sh:0})}nub(x,c,'#9aa4c4',{lw:9});const g=actua(['sad'],t,2,T,0,[0,.6],i*5+2);x.save();x.translate(X,Y-2);pintaCara(x,84*s+.1,g,{piel:'#7f89ac'});x.restore()});
  // barquito de papel y flor que se quedo de la boda
  const X=-80+((T*130)%2100),Y=890+sin(T*4)*5;en(x,X,Y,x=>{S(x,poli([[-70,0],[70,0],[44,36],[-44,36]]),'#fffaf0',{lw:8,sh:9});S(x,poli([[0,-62],[34,0],[-34,0]]),'#fff',{lw:8,sh:9});S(x,estrella(6,-72,20,.7,8,T),'#ff9a2e',{lw:5,sh:4})},{rot:sin(T*4)*.1})}};
// siluetas de paises en coordenadas de pantalla
const pais=(x,C,c,f)=>{const z=C.cam.z;x.save();x.translate(960,540);x.scale(z,z);x.translate(-C.cam.x,-C.cam.y);f(centro(c).p,z);x.restore()};
let GS=null;/** contorno simplificado de la isla grande, para que el punteado se lea */
const gbSimple=()=>GS??=(()=>{centro('gb');const R=RAW.filter(z=>z.c=='gb').flatMap(z=>z.R).sort((a,b)=>b.length-a.length)[0],P=[];for(let i=0;i<R.length;i+=2){const q=P.at(-1);if(!q||Math.hypot(R[i]-q[0],R[i+1]-q[1])>.85)P.push([R[i],R[i+1]])}const p=new N.Path2D();P.forEach((a,i)=>{const b=P[(i+1)%P.length],m=[(a[0]+b[0])/2,(a[1]+b[1])/2];i?p.quadraticCurveTo(a[0],a[1],m[0],m[1]):p.moveTo(m[0],m[1])});p.closePath();return p})();
const GBC=()=>LL(-1.9,53.2);
const CUENTA=[[-3.6,40],[-8.3,39.6],[2.2,46.8],[10.3,51],[12.4,43],[8.2,46.8],[19.3,52.2],[14.6,47.5],[15.5,49.8],[25,45.9],[9.3,56],[-8,53.2]];
const cuenta2={cam:QUIETO,mapa(C){const h=C.arg=='hueco',k=eio(seg(C.t,0,.5));return{cam:h?{x:lerp(4,3.5,k),y:lerp(-54,-66.5,k),z:lerp(22,40,k)}:{x:4,y:-54,z:22},k:0,oculta:['gb']}},
 mueve(V,C){if(C.arg=='hueco'){for(const k in V)if(k!='es')V[k].oculta=true;if(V.es){lugar(C,V.es,330,655,190);V.es.mira=[.8,-.4]}return}const P={de:[150,108],fr:[405,108],it:[1535,108],es:[1785,108]};for(const k in P)if(V[k]){lugar(C,V[k],P[k][0],728,P[k][1]);V[k].mira=[P[k][0]<960?.7:-.7,-.7]}},
 f0(x,C){const{t,d,T}=C,h=C.arg=='hueco';x.save();pan(x,C);const gp=C.scr(GBC()),on=h?1:seg(t,d*.58,d*.66),par=.5+.5*sin(T*11);
  // hueco de Gran Bretaña
  if(on>0){luz(x,gp[0],gp[1],h?520:330,'255,232,120',.5*on*(.7+.3*par));pais(x,C,'gb',(p,z)=>{p=gbSimple();x.globalAlpha*=on;x.fillStyle=`rgba(225,236,255,${.2+.2*par})`;x.fill(p);x.lineJoin=x.lineCap='round';x.setLineDash([26/z,24/z]);x.lineDashOffset=-T*46/z;x.lineWidth=19/z;x.strokeStyle=INK;x.stroke(p);x.lineWidth=9/z;x.strokeStyle='#fff';x.stroke(p)})}
  if(!h){CUENTA.forEach((c,i)=>{const a=.02+i*min(.075,d*.045),q=t-a;if(q<0)return;const p=C.scr(LL(...c)),k=back(seg(q,0,.18)),s=i%2?4:-4;en(x,p[0],p[1]+(q<.3?-sin(seg(q,0,.3)*PI)*26:0),x=>{S(x,circ(0,0,35),'#3fae5a',{lw:8,sh:8,hl:6});txt(x,String(i+1),0,2,42,{sw:.14})},{k:max(.01,k),rot:s*.03+sin(T*4+i)*.06})})}
  if(on>0){const k=h?1:pop(t,d*.58,.25),s=h?290:200;txt(x,'?',gp[0]+(h?10:6),gp[1]+(h?30:20)+sin(T*7)*10,s*max(.01,k)*(1+.05*sin(T*14)),{fill:'#ffd42e',sw:.14,rot:sin(T*5)*.12})}
  if(h){ // boya con cartel y gaviota
   const b=eo(seg(t,.12,.5)),X=1030,Y=lerp(1200,455,b)+sin(T*2.6)*12;en(x,X,Y,x=>{x.save();x.globalAlpha*=.4;x.strokeStyle='#fff';x.lineWidth=8;for(const r of[150,205]){x.beginPath();x.ellipse(0,118,r+sin(T*3)*10,r*.17,0,0,TAU);x.stroke()}x.restore();L2(x,[[0,110],[0,-40]],16,'#8a5a3a',7);S(x,x=>{x.moveTo(-82,60);x.lineTo(82,60);x.lineTo(104,126);x.quadraticCurveTo(0,160,-104,126);x.closePath()},'#e8404a',{lw:10,sh:16,hl:9,den:x=>{x.fillStyle='#fff';x.fillRect(-120,84,240,22)}});S(x,caja(-205,-176,410,150,18),'#fff6dc',{lw:11,sh:14,hl:8});txt(x,'BACK',0,-128,58,{sw:0,fill:INK});txt(x,'SOON',0,-72,58,{sw:0,fill:'#c8324e'});
    en(x,-120,-178,x=>{for(const s of[-9,9])L(x,[[s,0],[s,-20]],6,'#ff9a2e');S(x,x=>{x.moveTo(-58,-40);x.quadraticCurveTo(-30,-16,4,-18);x.quadraticCurveTo(44,-20,42,-64);x.quadraticCurveTo(8,-60,-58,-40);x.closePath()},'#fff',{lw:8,sh:8});S(x,circ(36,-78,24),'#fff',{lw:8,sh:5});S(x,poli([[56,-84],[88,-74],[56,-68]]),'#ffb52e',{lw:6,sh:0});x.fillStyle=INK;x.beginPath();x.arc(42,-83,5,0,TAU);x.fill();S(x,x=>{x.moveTo(-34,-38);x.quadraticCurveTo(0,-52,22,-36);x.quadraticCurveTo(-6,-20,-34,-38);x.closePath()},'#c3cadd',{lw:6,sh:0})},{rot:sin(T*6)*.1,sx:sin(T*1.9)>0?1:-1})},{rot:sin(T*2.1)*.08,k:.84})}
  x.restore()}};
// ================= fin: hamaca y polizon
function palmera(x,X,Y,h,inc,T,o=0){const P=[];for(let i=0;i<=10;i++){const u=i/10;P.push([X+inc*u*u,Y-h*u])}for(const[w,c]of[[62,INK],[44,'#b98250']])for(let i=0;i<10;i++)L(x,[P[i],P[i+1]],w*(1-.035*i),c);for(let i=1;i<10;i++)L(x,[[P[i][0]-16,P[i][1]+4],[P[i][0]+16,P[i][1]-2]],6,'rgba(70,36,14,.6)');const t=P.at(-1);for(const[g,l]of[[-2.9,210],[-2.3,190],[-.85,190],[-.2,210],[-1.57,150]]){const a=g+sin(T*1.7+o+g)*.07;en(x,t[0],t[1],x=>S(x,x=>{x.moveTo(0,-16);x.quadraticCurveTo(l*.5,-62,l,26);x.lineTo(l*.8,16);x.lineTo(l*.74,38);x.lineTo(l*.56,8);x.lineTo(l*.48,30);x.lineTo(l*.3,2);x.lineTo(l*.22,24);x.lineTo(0,14);x.closePath()},'#4fb04a',{lw:9,sh:12,hl:8}),{rot:cos(a)<0?PI-a:a,sx:cos(a)<0?-1:1})}for(const[a,b]of[[-20,18],[22,22]])S(x,circ(t[0]+a,t[1]+b,21),'#8a5430',{lw:7,sh:6,hl:5})}
const tela=(x,X,Y,w,cae,T,vuelta=0)=>{const A=[X-w,Y],B=[X+w,Y];for(const s of[-1,1])for(const k of[0,26,52])L2(x,[[X+s*w*1.0,Y],[X+s*w*.74,Y+cae*.5*(vuelta?-.2:1)+k*(vuelta?-.3:1)]],5,'#f5ead2',4);const f=x=>{x.moveTo(X-w*.78,Y+cae*.42);x.bezierCurveTo(X-w*.5,Y+cae*1.1,X+w*.5,Y+cae*1.1,X+w*.78,Y+cae*.42);x.bezierCurveTo(X+w*.6,Y+cae*1.62,X-w*.6,Y+cae*1.62,X-w*.78,Y+cae*.42);x.closePath()};S(x,f,'#ff6a4a',{lw:10,sh:15,hl:10,den:x=>{for(let i=-5;i<=5;i++){x.fillStyle=i%2?'#ffd42e':'#3fc0b0';x.fillRect(X+i*w*.17-14,Y-100,28,500)}}})};
const hamaca={cam:()=>({x:700,y:556,z:1.06}),mueve(V,C){const q=V.in,T=C.T;if(!q)return;lugar(C,q,700+sin(T*1.9)*26,585+abs(sin(T*1.9))*-8,190);q.rot=sin(T*1.9)*.13-.1},
 f0(x,C){const T=C.T;palmera(x,255,880,640,-50,T);palmera(x,1150,880,660,60,T,2);},
 f1(x,C){const{T,t,d}=C,s=sin(T*1.9);en(x,700,420,x=>{x.translate(-700,-420);tela(x,700+s*20,520,452,175,T)},{rot:s*.02});
  // coco con pajita, mariposa y zetas
  en(x,1010,842,x=>{S(x,circ(0,0,54),'#5fb548',{lw:9,sh:13,hl:8});S(x,el(0,-40,34,12),'#fffaf0',{lw:7,sh:0});L2(x,[[6,-42],[26,-118],[56,-128]],9,'#ff5fa2',5);en(x,-30,-58,x=>{S(x,x=>{x.arc(0,0,42,PI,0);x.closePath()},'#ffd42e',{lw:7,sh:6})},{rot:-.3})},{k:pop(t,.05,.3)||.01});
  if(t>d*.4)for(let i=0;i<3;i++){const q=(T*.55+i/3)%1;txt(x,'Z',905+q*110+sin(T*3+i)*14,440-q*210,44+q*56,{al:sin(q*PI),fill:'#bfe4ff',rot:sin(T*2+i)*.2})}
  const a=T*1.3,X=430+sin(a)*90,Y=330+sin(a*2.3)*50;en(x,X,Y,x=>{for(const q of[-1,1])en(x,0,0,x=>{S(x,el(q*26,-14,26,20,q*.5),'#ff8ac0',{lw:6,sh:6});S(x,el(q*20,14,18,14,-q*.4),'#ffd42e',{lw:6,sh:0})},{sx:.35+.65*abs(sin(T*16))});L(x,[[0,-20],[0,20]],9)},{rot:.3*sin(a)})}};
const PEG=[[-62,-40,'#ffd42e'],[38,-70,'#ff5f8a'],[62,36,'#5fe08a'],[-30,48,'#8fd4ff']];
function maletaD(x,ab,T){ // origen abajo-centro; ab 0..1 abierta
 const tapa=x=>{S(x,caja(-150,-236,300,206,26),'#a8623a',{lw:11,sh:20,hl:11,den:x=>{x.fillStyle='#7a4028';x.fillRect(-150,-236,300,0)}});for(const s of[-1,1])S(x,caja(s*92-19,-236,38,206,4),'#7a4028',{lw:7,sh:0});PEG.forEach(([a,b,c],i)=>{const X=a*.82,Y=b-132;i%2?S(x,circ(X,Y,26),c,{lw:6,sh:5}):S(x,caja(X-30,Y-20,60,40,7),c,{lw:6,sh:5});if(i==1)S(x,estrella(X,Y,15),'#fff',{lw:0,sh:0});if(i==0)L(x,[[X-16,Y+6],[X-4,Y-8],[X+6,Y+6],[X+16,Y-4]],5);if(i==2)S(x,circ(X,Y,8),'#fff',{lw:4,sh:0});if(i==3)L(x,[[X-10,Y],[X,Y+10],[X+12,Y-10]],6,'#fff')})};
 for(const s of[-1,1])S(x,circ(s*100,-14,17),'#3a3350',{lw:8,sh:0});x.beginPath();x.moveTo(-46,-238);x.quadraticCurveTo(-46,-296,0,-296);x.quadraticCurveTo(46,-296,46,-238);x.lineWidth=32;x.strokeStyle=INK;x.stroke();x.lineWidth=15;x.strokeStyle='#7a4028';x.stroke();tapa(x);for(const s of[-1,1])S(x,caja(s*56-15,-246,30,30,6),'#ffd42e',{lw:6,sh:4})}
const cuchara=x=>{S(x,caja(-7,-8,14,92,7),'#d5dbea',{lw:7,sh:0});S(x,el(0,-34,25,35),'#e6ebf6',{lw:7,sh:8,hl:6})};
const my23=N.my(23);
const maleta={cam:({k})=>k=='c'?{x:1290,y:535,z:1.18}:{x:960,y:540,z:1},
 mapa(C){if(C.arg=='te')return null;const q=seg(C.t,.05,.42),im=C.t-.42,b=im>0?Math.exp(-im*6)*sin(im*24)*-1.3:0;return{cam:{x:77.5,y:-22.5,z:17.5},k:0,off:{gb:[lerp(36,71.6,q*q*(3-2*q)*.4+q*q*.6)+b,50.5+sin(C.T*2.3)*.25]},us:{x:80-(im>0?b*.8:0),y:-my23,a:im>0?-b*.03:0,e:1}}},
 mueve(V,C){if(C.arg=='te'){if(V.in){lugar(C,V.in,640,700,150);V.in.mira=[.9,0]}if(V.gb){lugar(C,V.gb,1230,640,212);V.gb.rot+=.07*sin(C.T*2.1);V.gb.mira=[.55,.25]}}else{if(V.in){lugar(C,V.in,285,655,178);V.in.mira=[.9,-.2]}if(V.gb){const b=C.e.p.gb;V.gb.r=170;V.gb.x+=1450-b.x;V.gb.y+=30;V.gb.mira=[-.8,-.1]}}},
 f0(x,C){const{T,t}=C;if(C.arg=='te')return;x.save();pan(x,C);const p=C.scr([68.5,-16.5]),im=t-.42;
  // estela y golpe de aparcar
  if(im<0)for(let i=0;i<3;i++)L2(x,[[p[0]-620+t*900-i*40,p[1]-130+i*90],[p[0]-460+t*900-i*40,p[1]-130+i*90]],9,'#fff',5);else{for(let i=0;i<3;i++)salpica(x,p[0]-60+i*70,p[1]+150,seg(im,i*.05,.55+i*.05),80,8,i+3);for(let i=0;i<9;i++){const g=-1.9+i*.28,q=seg(im,0,.35);if(q<1)L2(x,[[p[0]+95+cos(g)*(60+80*eo(q)),p[1]-120+sin(g)*(60+80*eo(q))],[p[0]+95+cos(g)*(100+110*eo(q)),p[1]-120+sin(g)*(100+110*eo(q))]],11*(1-q)+1,'#ffd42e',5)}}
  x.restore()},
 f1(x,C){const{t,d,T}=C;if(C.arg!='te'){const q=seg(t,.18,.5),im=t-.5,sq=im>0?Math.exp(-im*8)*cos(im*26)*.2:-.06*sin(q*PI),X=1758,Y=lerp(-200,872,q*q);suelo(x,X,874,150*q,.3);en(x,X,Y,x=>maletaD(x,0,T),{rot:(1-q)*.8+sin(T*5)*.02,sx:.9*(1+sq),sy:.9*(1-sq)});if(im>0){puf(x,X-110,868,seg(im,0,.4),100,8,'#efe2c8',2);puf(x,X+110,868,seg(im,0,.4),100,8,'#efe2c8',3)}return}
  // te: maleta detras y taza que se acerca a la boca
  const s=seg(t,d*.45,d*.58);suelo(x,1660,874,170,.3);en(x,1660,872,x=>maletaD(x,s,T),{rot:sin(T*40)*.03*(t>d*.3&&t<d*.5?1:0)});
  // cucharas que se escapan
  for(let i=0;i<7;i++){const a=d*.42+i*.07,z=t-a;if(z<0)continue;const r=rnd(i+3),vx=(r()-.35)*-420,vy=-(620+r()*330),X0=1620+r()*80,la=(-2*vy)/2300*1.0+.16,zz=min(z,la),X=X0+vx*zz,Y=650+vy*zz+1150*zz*zz*1.15;en(x,X,min(872,Y),cuchara,{rot:z<la?z*13*(i%2?1:-1):1.45+i*.12,k:1.05})}
  const b=C.pos('gb'),so=eio(seg(t,.08,.35))*(1-eio(seg(t,d*.38,d*.5)))+eio(seg(t,d*.7,d*.85)),X=lerp(b.x-330,b.x-205,so),Y=lerp(700,742,so)+sin(T*3)*6;
  en(x,b.x-335,842,x=>{S(x,el(0,0,112,24),'#fffaf0',{lw:9,sh:9,hl:6});S(x,el(0,-4,62,11),'#e3dcef',{lw:5,sh:0})});
  en(x,X,Y,x=>{for(const[w,c]of[[36,INK],[18,'#fffaf0']]){x.beginPath();x.arc(-84,-6,30,1.3,5);x.lineWidth=w;x.strokeStyle=c;x.stroke()}S(x,x=>{x.moveTo(-84,-58);x.lineTo(84,-58);x.bezierCurveTo(82,24,52,62,0,62);x.bezierCurveTo(-52,62,-82,24,-84,-58);x.closePath()},'#fffaf0',{lw:10,sh:16,hl:9,den:x=>{x.fillStyle='#3b6fd8';x.fillRect(-100,-26,200,12);for(let i=-3;i<4;i++){x.beginPath();x.arc(i*26,8,7,0,TAU);x.fillStyle='#ff7f98';x.fill()}}});S(x,el(0,-58,84,17),'#fffaf0',{lw:9,sh:0});S(x,el(0,-56,66,11),'#c27a3a',{lw:5,sh:0})},{rot:so*.38});vapor(x,X-20,Y-80,T,150,11,3,40)}};
// ================= pregunta final
// pais, tamaño cara (grados), ancla opcional, lado de la mano, desfase
const FI=[['us',17,[-98,40],-1],['x076',16,null,1],['in',13.5,[79,22],1],['au',17,[134,-25],-1],['ru',15,[95,55],1],['cn',16,[103,35],1],['ca',15,[-107,57],-1],['za',11,null,-1],['mx',10,null,-1],['eg',10.5,null,-1],['x032',10,[-65,-35],1]];
const FE=['love','happy','laugh','smug','think','shock','happy','laugh','love','scared','happy'];
const ORD=[2,1,3,0,5,7,8,4,6,10,9];
const final={cam:QUIETO,mapa(C){return{cam:{x:18,y:-33,z:6.15*(1+.03*C.u)},k:0,sea:'#4a8ed0',oculta:FI.map(f=>f[0]).filter(c=>c!='in')}},mueve(V){for(const k in V)V[k].oculta=true},
 f0(x,C){const{T,t}=C,z=C.cam.z;x.save();pan(x,C);
  // foco que salta de pais en pais
  const paso=floor(t/.2),sel=ORD[paso%ORD.length],fq=(t/.2)%1;
  const L0=FI.map((f,i)=>({f,i,A:centro(f[0])})).sort((a,b)=>(a.i==sel)-(b.i==sel));
  for(const{f,i,A}of L0){const[c,R,anc,m]=f,P=anc?LL(...anc):[A.x,A.y],p=C.scr(P),on=i==sel,a=.02+ORD.indexOf(i)*.05,k=pop(t,a,.28),ho=on?sin(fq*PI):0,am=on?1:.35,X=p[0]+sin(T*46+i*2)*(on?5:1.6),Y=p[1]-ho*34-abs(sin(T*6.2+i*1.3))*9,esc=1+.1*ho+.05*sin(seg(t,a,a+.3)*PI),g=sin(T*(on?22:4)+i)*(on?.05:.025);
   const col=on?mez(A.col,'#ffffff',.18):A.col;
   x.save();x.translate(p[0],p[1]);x.scale(z*esc,z*esc);x.translate(-P[0]+2/z*3,-P[1]+(12+40*ho)/z);x.fillStyle='rgba(10,8,30,.32)';x.fill(A.p,'evenodd');x.restore();
   x.save();x.translate(X,Y);x.rotate(g);x.scale(z*esc,z*esc);x.translate(-P[0],-P[1]);x.fillStyle=col;x.fill(A.p,'evenodd');x.lineJoin='round';if(on){x.lineWidth=17/z;x.strokeStyle='#ffd42e';x.stroke(A.p)}x.lineWidth=(on?8:6)/z;x.strokeStyle=INK;x.stroke(A.p);x.restore();
   // brazo de goma del color del pais, detras del cuerpo
   const r=R*z,q=k,mx=X+m*r*.85,wv=sin(T*(on?19:9)+i)*(on?.38:.2),al=r*(.95+.35*ho)*q;if(q>.02){en(x,mx,Y+r*.3,x=>{const B=[[0,0],[m*r*.12,-al*.55],[m*r*.05,-al]];for(const[w,cc]of[[r*.3+14,INK],[r*.3,col]]){x.beginPath();x.moveTo(...B[0]);x.quadraticCurveTo(B[1][0]*2,B[1][1],...B[2]);x.lineCap='round';x.lineWidth=w;x.strokeStyle=cc;x.stroke()}S(x,x=>{x.moveTo(m*r*.05+r*.34,-al-r*.1);x.arc(m*r*.05,-al-r*.1,r*.34,0,TAU)},col,{lw:7,sh:r*.09,hl:r*.05});S(x,circ(m*r*.05-m*r*.3,-al+r*.02,r*.14),col,{lw:6,sh:0})},{rot:wv+m*.22})}
   x.save();x.translate(X,Y);x.rotate(g);x.scale(esc,esc);pintaCara(x,r,actua([on?(i%2?'love':'shock'):FE[i]],t,2,T,on?.7:0,on?[0,-.3]:[sin(T*2+i)*.6,0],i*7+3),{piel:mez(A.col,'#17121f',.12)});x.restore();
   if(on)for(let j=0;j<7;j++){const h=j/7*TAU+T*2,d0=r*(1.5+.5*fq);S(x,estrella(X+cos(h)*d0*1.3,Y+sin(h)*d0*.9,30*(1-fq)+6,.45),'#ffd42e',{lw:6,sh:0})}}
  x.restore()},
 fs(x,C){const t=C.ts,T=C.T;x.fillStyle=grad(x,0,0,0,270,[0,'rgba(14,22,70,.7)'],[.6,'rgba(14,22,70,.35)'],[1,'rgba(14,22,70,0)']);x.fillRect(0,0,1920,270);const W=['WHO','SHOULD','MOVE','NEXT?'];x.font='170px M9';const sp=46,ws=W.map(w=>x.measureText(w).width),to=ws.reduce((a,b)=>a+b,0)+sp*3,k=min(1,1760/to);let X=960-to*k/2;W.forEach((w,i)=>{const q=pop(t,.05+i*.12,.26),cx=X+ws[i]*k/2;X+=(ws[i]+sp)*k;if(q>.01)txt(x,w,cx,128+(i==3?sin(T*6)*6:0),170*k*q*(i==3?1+.03*sin(T*12):1),{fill:i>1?'#ffd42e':'#fff',sw:.2,rot:(1-q)*.3})})}};
export default {nubes,monzon,paraguas,cubo,bailelluvia,dique,tejados,sopa,esponja,tuppers,sillaadios,tira,lux,aceite,pop:pop_,lamparas,fuegos,llovizna,cuenta2,hamaca,maleta,final};
