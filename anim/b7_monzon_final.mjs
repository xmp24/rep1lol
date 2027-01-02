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
  const q=seg(im,0,.9);par(lerp(900,1120,eo(q)),lerp(560,330,sin(min(1,q*1.1)*PI*.6))+q*q*300,-.3+im*7*(1-q*.5));
  // monte de agua con bamboleo
  const h=195+Math.exp(-im*5)*cos(im*20)*-120+(1-eo(seg(im,0,.16)))*420,w=Math.exp(-im*3)*sin(im*22)*40,bor=X=>{const z=(X-560-w*.5)/400,c=Math.exp(-(z*z*z*z)*1.4);return lerp(835,h,c)+sin(X/60+T*5)*9+sin(X/23-T*7)*4};const f=x=>{x.moveTo(-120,1150);for(let X=-120;X<=2040;X+=14)x.lineTo(X,bor(X));x.lineTo(2040,1150);x.closePath()};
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
const bailelluvia={cam:()=>({x:960,y:540,z:1.02}),mueve(V,C){const q=V.in;if(q){q.y-=abs(sin(C.T*7.4))*50}if(V.gb)V.gb.hat=undefined},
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
function muro(x,y,T){S(x,caja(-80,y,2080,420,10),'#b9866a',{lw:11,sh:0,den:x=>{const r=rnd(6),h=62;for(let j=0;j<6;j++)for(let i=-1;i<17;i++){const X=-80+i*128+(j%2)*64,c=r();x.fillStyle=mez('#c98f6c','#8d5f52',c*.7);x.beginPath();x.roundRect(X+5,y+28+j*h,118,h-9,10);x.fill();x.fillStyle='rgba(255,255,255,.16)';x.fillRect(X+14,y+34+j*h,86,7)}}});S(x,x=>{x.moveTo(-80,y+34);x.lineTo(-80,y-22);for(let X=-80;X<2000;X+=40){x.quadraticCurveTo(X+10,y-46-10*sin(T*3+X),X+20,y-22);x.quadraticCurveTo(X+30,y-38,X+40,y-22)}x.lineTo(2000,y+34);for(let X=2000;X>-80;X-=80)x.quadraticCurveTo(X-40,y+62,X-80,y+30);x.closePath()},'#5fb548',{lw:9,sh:12,hl:8})}
const FUGA=[[455,700,.0,.34],[1480,690,.3,.62],[350,600,.55,.86]];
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
  if(sep){const q=eo(seg(t,0,.3)),X=lerp(2050,1180,q)-t*25,Y=y-70+sin(T*4)*10;const fl=(a,b)=>{for(let i=0;i<8;i++){const g0=lerp(a,b,i/8),g1=lerp(a,b,(i+1)/8);x.beginPath();x.ellipse(0,62,128,32,0,g0,g1);x.lineWidth=44;x.strokeStyle=i%2?'#fff':'#ff8a2e';x.lineCap='butt';x.stroke()}};en(x,X,Y,x=>{x.beginPath();x.ellipse(0,62,128,32,0,0,TAU);x.lineWidth=62;x.strokeStyle=INK;x.stroke();fl(PI,TAU);C.bola(x,{c:'in',x:0,y:-26,r:104,e:'laugh',hab:C.hab('in')||abs(sin(T*12))*.6,rot:sin(T*5)*.07});x.beginPath();x.ellipse(0,62,128,32,0,0,PI);x.lineWidth=62;x.strokeStyle=INK;x.stroke();fl(0,PI)},{rot:sin(T*3)*.08});for(const s of[-1,1])salpica(x,X+s*140,y+8,(T*2.2+s*.2)%1,60,6,s+3)}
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
  S(x,f,mez('#d98a3a','#f2cf5a',g),{lw:12,sh:22,hl:13,den:x=>{const r=rnd(5);for(let i=2;i<N_-1;i+=2){const[p,q,h]=P[i];x.save();x.translate(p,q);x.rotate(h+.7);x.fillStyle=mez('#ffe6b0','#ffec9a',g);x.beginPath();x.ellipse(0,0,14,W*.66,0,0,TAU);x.fill();x.restore()}if(g>.1)for(let i=0;i<44;i++){const z=P[1+floor(r()*(N_-1))],o=(r()*2-1)*W*.8,s=(5+12*r())*g;x.fillStyle='rgba(150,96,20,.62)';x.beginPath();x.ellipse(z[0]+cos(z[2]+PI/2)*o+r()*30,z[1]+sin(z[2]+PI/2)*o,s,s*.8,0,0,TAU);x.fill()}}});
  if(g>.25)for(const[i,s]of[[4,1],[7,-1],[10,1],[12,-1]]){const[p,q,h]=P[i],X0=p+cos(h+PI/2)*W*s,Y0=q+sin(h+PI/2)*W*s,k=.35+ap*1.6;chorro(x,[X0,Y0],[X0+(X0>=p?1:-1)*(80+70*k),y+10],70*k,8+12*ap,T)}
  for(let i=0;i<6;i++){const q=(T*1.7+i/6)%1,z=P[3+i*2>N_?N_:3+i*2];en(x,z[0]+(i%2?40:-50),lerp(z[1]+W*.6,y,q*q),x=>S(x,x=>{x.moveTo(0,-22);x.quadraticCurveTo(15,0,0,12);x.quadraticCurveTo(-15,0,0,-22);x.closePath()},'#8fd4ff',{lw:5,sh:0}))}
  agua(x,y,T,{amp:14,al:.88});cosas(x,y+8,T,[[1060,botella,1,1],[240,patito,.9,2]]);gotitas(x,T,14,[30,1890,y+20,y+80],30)},
 fs(x,C){delante(x,C,1)}};
export default {nubes,monzon,paraguas,cubo,bailelluvia,dique,tejados,sopa,esponja};
