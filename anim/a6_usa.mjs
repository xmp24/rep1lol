// ACTO 10 (EE. UU. enseña lo suyo) y DESPEDIDA. Todo dibujado a mano, determinista en t.
import * as N from '../nucleo.mjs';const{INK,clamp,lerp,seg,eo,eio,back,rnd,txt}=N;
const TAU=6.28318,sin=Math.sin,cos=Math.cos,PI=Math.PI,abs=Math.abs,max=Math.max,min=Math.min;
// ---------- utilidades de dibujo
const SH='rgba(24,8,52,.24)',LT='rgba(255,255,255,.42)';
/** forma f con relleno, interior recortado (o.in), sombra interior desplazada (o.sd) y contorno */
function S(x,fill,f,o={}){const{lw=8,sd,st=INK}=o;x.lineJoin=x.lineCap='round';x.beginPath();f(x);if(fill){x.fillStyle=fill;x.fill()}
 if(o.in||sd){x.save();x.beginPath();f(x);x.clip();if(o.in)o.in(x);if(sd){x.fillStyle=o.sc||SH;x.beginPath();x.rect(-4000,-4000,8000,8000);x.translate(sd[0],sd[1]);f(x);x.fill('evenodd')}x.restore()}
 if(lw){x.beginPath();f(x);x.lineWidth=lw;x.strokeStyle=st;x.stroke()}}
const L=(x,col,lw,f)=>{x.beginPath();f(x);x.lineJoin=x.lineCap='round';x.lineWidth=lw;x.strokeStyle=col;x.stroke()};
const R=(a,b,w,h,r=0)=>x=>x.roundRect(a,b,w,h,r),Ci=(a,b,r)=>x=>{x.moveTo(a+r,b);x.arc(a,b,r,0,TAU)},El=(a,b,r,s,g=0)=>x=>x.ellipse(a,b,r,s,g,0,TAU);
const Po=P=>x=>{P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath()};
const Es=(a,b,r,k=.45,g=0,n=5)=>x=>{for(let i=0;i<n*2;i++){const z=i%2?r*k:r,w=-PI/2+g+i*PI/n;x[i?'lineTo':'moveTo'](a+cos(w)*z,b+sin(w)*z)}x.closePath()};
const Co=(a,b,r)=>x=>{x.moveTo(a,b+r*.9);x.bezierCurveTo(a-r*1.5,b-r*.1,a-r*.8,b-r*1.15,a,b-r*.35);x.bezierCurveTo(a+r*.8,b-r*1.15,a+r*1.5,b-r*.1,a,b+r*.9);x.closePath()};
const en=(x,a,b,k,rot,f,ky)=>{if(abs(k)<.01)return;x.save();x.translate(a,b);if(rot)x.rotate(rot);x.scale(k,ky??k);f(x);x.restore()};
const pop=(t,a=0,d=.28)=>t<=a?0:back(seg(t,a,a+d)),fade=(t,a,b)=>seg(t,a,b);
const brillo=(x,a,b,r,g=0,col='#fff',lw=0)=>S(x,col,Es(a,b,r,.2,g,4),{lw});
const halo=(x,a,b,r,c0,c1='rgba(255,255,255,0)')=>{const g=x.createRadialGradient(a,b,0,a,b,r);g.addColorStop(0,c0);g.addColorStop(1,c1);x.fillStyle=g;x.fillRect(a-r,b-r,2*r,2*r)};
const grad=(x,a,b,c,d,...s)=>{const g=x.createLinearGradient(a,b,c,d);s.forEach((q,i)=>g.addColorStop(Array.isArray(q)?q[0]:i/(s.length-1),Array.isArray(q)?q[1]:q));return g};
const sombra=(x,a,b,w,h=w*.16,al=.28)=>{x.save();x.globalAlpha*=al;x.fillStyle='#0a0618';x.beginPath();x.ellipse(a,b,w,h,0,0,TAU);x.fill();x.restore()};
const AL=(x,a,f)=>{if(a<=.01)return;x.save();x.globalAlpha*=clamp(a);f(x);x.restore()};
/** nubecillas de polvo que nacen en (a,b) al instante t0 */
function polvo(x,a,b,t,w=200,n=10,col='#f3e6d2',s=1,d=.7){if(t<0||t>d)return;const r=rnd(Math.round(a)+n),u=t/d;for(let i=0;i<n;i++){const q=i/(n-1)*2-1,v=.6+r()*.6,z=(26+r()*26)*s*(1-u*u)*min(1,t*14);if(z<9*s)continue;S(x,col,Ci(a+q*w*(.45+.75*eo(u)*v),b-r()*16-(1-abs(q)*.6)*eo(u)*60*s*v,z),{lw:6*s,sd:[-z*.3,-z*.3]})}}
const lineas=(x,a,b,r0,r1,n,al,g=0,col='#fff',lw=7)=>AL(x,al,()=>{for(let i=0;i<n;i++){const w=g+i/n*TAU;L(x,col,lw,x=>{x.moveTo(a+cos(w)*r0,b+sin(w)*r0);x.lineTo(a+cos(w)*r1,b+sin(w)*r1)})}});
const corazon=(x,a,b,r,rot=0,col='#ff5d7c')=>r>8&&en(x,a,b,1,rot,x=>{S(x,col,Co(0,0,r),{lw:max(4,r*.2),sd:[-r*.16,-r*.12]});L(x,LT,r*.16,x=>{x.moveTo(-r*.55,-r*.25);x.quadraticCurveTo(-r*.5,-r*.5,-r*.3,-r*.5)})});
/** instante (en segundos del plano) en que se dice la palabra */
const pal=(C,re,def=0)=>{const w=C.p.T.w.find(w=>re.test(w[0]));return w?w[1]-C.p.t0:def};
const copo=(x,a,b,r,g,col='#fff',lw=5)=>L(x,col,lw,x=>{for(let i=0;i<6;i++){const w=g+i*PI/3,c=cos(w),s=sin(w);x.moveTo(a,b);x.lineTo(a+c*r,b+s*r);for(const q of[-.5,.5]){x.moveTo(a+c*r*.58,b+s*r*.58);x.lineTo(a+c*r*.58+cos(w+q)*r*.34,b+s*r*.58+sin(w+q)*r*.34)}}});
const esconde=(V,...k)=>k.forEach(k=>{if(V[k])V[k].oculta=true}),Pon=(V,k,o)=>{if(V[k])Object.assign(V[k],o)};

// ================= VASO GIGANTE "SMALL"
// origen en la base; H alto. atras: interior, liquido, hielo, pajita. frente: carton
const VB=.235,VA=.33;
function vasoAtras(x,H,t,o={}){const a=H*VA,y=-H,e=a*.2,niv=o.niv??.02;S(x,'#8e1526',El(0,y,a,e),{lw:9});x.save();x.beginPath();x.ellipse(0,y,a,e,0,0,TAU);x.clip();const g=grad(x,-a,0,a,0,'#7a3a1c','#b4622c','#6a2c16');x.fillStyle=g;x.beginPath();x.ellipse(0,y+H*niv,a*.96,e*.92,0,0,TAU);x.fill();x.restore();
 if(!o.sinPaja)en(x,a*.42,y+10,1,.16+sin(t*3)*.02+(o.meneo||0),x=>{const w=H*.062,h=H*.34,p=x=>{x.moveTo(-w/2,0);x.lineTo(-w/2,-h);x.quadraticCurveTo(-w/2,-h-w*1.5,w,-h-w*1.6);x.lineTo(H*.2,-h-w*2.3);x.lineTo(H*.2+w*.3,-h-w*1.35);x.lineTo(w*1.1,-h-w*.6);x.quadraticCurveTo(w/2,-h-w*.5,w/2,-h);x.lineTo(w/2,0);x.closePath()};
  S(x,'#fff',p,{lw:9,sd:[-w*.28,0],in:x=>{x.fillStyle='#e6304a';for(let i=-1;i<9;i++){x.beginPath();const Y=-i*w*1.5;x.moveTo(-w,Y);x.lineTo(H*.3,Y-w*1.6);x.lineTo(H*.3,Y-w*2.3);x.lineTo(-w,Y-w*.7);x.fill()}}})});
 const r=rnd(4);for(let i=0;i<(o.hielo??6);i++){const X=(-.68+i*.25)*a,b=sin(t*2.6+i*1.9)*H*.012,s=H*(.085+r()*.03);en(x,X,y+b-(i%2?s*.1:-s*.16),1,sin(t*1.7+i*2)*.14+(i-2)*.16,x=>{S(x,'rgba(196,236,255,.94)',R(-s/2,-s/2,s,s,s*.2),{lw:7,sd:[-s*.16,-s*.14],sc:'rgba(70,150,220,.35)'});L(x,'#fff',s*.1,x=>{x.moveTo(-s*.28,s*.02);x.lineTo(-s*.28,-s*.26);x.lineTo(-s*.02,-s*.26)})})}}
function vasoFrente(x,H,t,o={}){const a=H*VA,b=H*VB,e=a*.2,f=x=>{x.moveTo(-a,-H);x.bezierCurveTo(-a*.95,-H+e*1.3,a*.95,-H+e*1.3,a,-H);x.lineTo(b,-e*.35);x.bezierCurveTo(b*.9,e*.5,-b*.9,e*.5,-b,-e*.35);x.closePath()};
 const w=q=>lerp(b,a,q),cur=(q,c)=>{x.lineTo(c*w(q),-H*q)};
 S(x,'#e6304a',f,{lw:10,in:x=>{// banda blanca ondulada + rayas
   x.fillStyle='#c41f3a';for(let i=-4;i<=4;i+=2){x.beginPath();x.moveTo((i-.5)/4.5*b,0);x.lineTo((i+.5)/4.5*b,20);x.lineTo((i+.5)/4.5*a,-H);x.lineTo((i-.5)/4.5*a,-H);x.fill()}
   const s=grad(x,-a,0,a,0,'rgba(255,255,255,.28)',[.3,'rgba(255,255,255,0)'],[.62,'rgba(40,0,40,0)'],'rgba(40,0,40,.36)');
   const ba=(y0,y1)=>x=>{x.moveTo(-a*1.1,-H*y1);x.quadraticCurveTo(0,-H*y1+e*1.5,a*1.1,-H*y1);x.lineTo(a*1.1,-H*y0);x.quadraticCurveTo(0,-H*y0+e*1.5,-a*1.1,-H*y0);x.closePath()};S(x,'#ffd23a',ba(.3,.735),{lw:6});S(x,'#fffaf0',ba(.335,.7),{lw:6});x.fillStyle=s;x.fillRect(-a,-H*1.1,2*a,H*1.2);
   AL(x,.5,()=>{x.fillStyle='#fff';x.beginPath();x.moveTo(-a*.84,-H*.9);x.lineTo(-a*.72,-H*.88);x.lineTo(-b*.72,-H*.1);x.lineTo(-b*.86,-H*.12);x.fill()})}});
 // SMALL curvado
 const T='SMALL',z=H*.146,an=[.68,.95,.72,.62,.62],tot=an.reduce((a,b)=>a+b);let c=-tot/2;for(let i=0;i<5;i++){const X=(c+an[i]/2)*z*.93;c+=an[i];const q=X/a;txt(x,T[i],X,-H*.5+e*.62*(1-q*q)*1.1,z,{fill:INK,sw:0,rot:-q*.2})}
 // borde enrollado
 L(x,INK,H*.045+10,x=>x.ellipse(0,-H,a,e,0,0,PI));L(x,'#fff',H*.045-4,x=>x.ellipse(0,-H,a,e,0,0,PI));L(x,'rgba(40,20,80,.16)',H*.016,x=>x.ellipse(0,-H+H*.012,a,e,0,.1,PI-.1));
 const r=rnd(9);for(let i=0;i<9;i++){const q=.1+r()*.75,X=(r()*1.7-.85)*w(q),s=5+r()*6,d=(t*.05*(1+r())+r())%1*.1;AL(x,.85,()=>S(x,'#cdefff',El(X,-H*(q-d),s,s*1.35),{lw:3}))}}
const VX=540,VH=560;
const vaso={cam:q=>q.arg=='cubo'?{x:960,y:540,z:1}:q.arg=='rellena'?{x:800,y:492,z:1.1}:null,
 mueve(V,C){const re=C.arg=='rellena',t=C.ts,g=.34,q=re?1:eo(seg(t,g-.14,g+.16)),sal=re?0:abs(sin(clamp((t-g)/.42)*PI))*120*(t>g)+abs(sin(clamp((t-g-.42)/.28)*PI))*34*(t>g+.42);
  for(const[k,d,f]of[['fr',-52,1],['gb',318,.9],['us',345,.55],['it',225,.7],['de',115,.6]])if(V[k]){V[k].x+=d*q;V[k].y-=sal*f;V[k].rot+=(t>g&&!re?sin((t-g)*16)*Math.exp(-(t-g)*3)*.12:0);V[k].mira=k=='us'?[-.6,-.1]:[clamp((VX-V[k].x)/300,-1,1),-.5]}
  if(re)esconde(V,'fr')},
 f0(x,C){if(C.arg!='cubo')return;const t=C.ts,u=seg(t,.02,.34);sombra(x,VX,852,lerp(60,190,u),lerp(10,30,u),.1+.3*u)},
 f1(x,C){const t=C.ts,re=C.arg=='rellena';if(re){const ta=C.ta;
   // chorro
   const ch=seg(ta,.05,.2),yT=-60,yB=850-VH+6,wv=i=>sin(ta*16-i*1.4)*6;const corre=x=>{const yb=lerp(yT,yB+6,ch);x.moveTo(VX-120-34,yT);for(let i=0;i<=8;i++)x.lineTo(VX-120-32+wv(i),lerp(yT,yb,i/8));for(let i=8;i>=0;i--)x.lineTo(VX-120+32+wv(i+2),lerp(yT,yb,i/8));x.closePath()};
   sombra(x,VX,852,200,30);en(x,VX,850,1,0,x=>vasoAtras(x,VH,t,{niv:-.005,hielo:0,meneo:sin(ta*4)*.05}));
   S(x,'#a9521f',corre,{lw:9,in:x=>{for(let i=0;i<9;i++){const y=((ta*1500+i*130)%1100)-80;L(x,'rgba(255,214,150,.75)',9,x=>{x.moveTo(VX-120-14+(i%3)*14,y);x.lineTo(VX-120-14+(i%3)*14,y+60)})}}});
   // Francia flota
   const fx=VX+38+sin(ta*1.7)*26,fy=850-VH-92+sin(ta*3.4)*12,en0=seg(ta,0,.3),ro=sin(ta*2.3)*.16;
   en(x,fx,fy+62,1,ro*.6,x=>{x.beginPath();x.ellipse(0,0,138,40,0,PI,TAU);x.lineWidth=52;x.strokeStyle=INK;x.stroke();x.lineWidth=36;x.strokeStyle='#ffd23a';x.stroke()});
   C.bola(x,{c:'fr',x:fx,y:fy-lerp(130,0,eo(en0)),r:104,rot:ro,seq:ta<1.2?['shock','happy']:['happy','love'],hat:undefined,tt:ta,dd:C.d});
   en(x,fx,fy+62,1,ro*.6,x=>{x.beginPath();x.ellipse(0,0,138,42,0,0,PI);x.lineWidth=56;x.strokeStyle=INK;x.stroke();x.lineWidth=40;x.strokeStyle='#ffd23a';x.stroke();x.setLineDash([46,52]);x.lineCap='butt';x.strokeStyle='#ff5d7c';x.lineDashOffset=-20;x.stroke();x.setLineDash([]);L(x,'rgba(255,255,255,.7)',7,x=>x.ellipse(0,-10,138,42,0,.5,2.2))});
   // espuma + cascadas que desbordan
   const a=VH*VA;
   en(x,VX,850,1,0,x=>{x.save();vasoFrente(x,VH,t);x.restore()});
   for(const[q,w,l,d]of[[-1,26,400,.25],[-.52,44,104,.7],[-.08,36,78,1.1],[.4,46,112,.5],[1,28,470,.4]]){const h=l*eo(seg(ta,d,d+1)),y0=850-VH+VA*VH*.2*Math.sqrt(1-q*q);if(h>4)en(x,VX+q*a,y0-4,1,q*.098,x=>S(x,'#a9521f',x=>{x.moveTo(-w/2-10,-6);x.quadraticCurveTo(-w/2,6,-w/2,24);x.lineTo(-w/2+sin(ta*8)*3,h);x.arc(0,h,w/2+3,PI,0,true);x.lineTo(w/2,24);x.quadraticCurveTo(w/2,6,w/2+10,-6);x.quadraticCurveTo(0,10,-w/2-10,-6)},{lw:8,in:x=>L(x,'rgba(255,214,150,.8)',8,x=>{const y=(ta*420)%90;for(let i=-1;i<5;i++){x.moveTo(-w*.18,y+i*90);x.lineTo(-w*.18,y+i*90+34)}})}))}
   // espuma del borde
   for(let i=0;i<9;i++){const g=PI*(i+.5)/9,s=25+8*sin(i*2.3+ta*7);S(x,'#fff1d8',Ci(VX+cos(g)*a*.94,850-VH+sin(g)*a*.2-4+sin(ta*6+i)*3,s),{lw:6,sd:[-5,-5]})}
   // charco y gotas
   const ch2=eo(seg(ta,.9,2.4));if(ch2>.01){S(x,'#a9521f',x=>x.ellipse(VX,862,260+150*ch2,26*ch2+4,0,0,TAU),{lw:8,in:x=>{x.fillStyle='rgba(255,214,150,.55)';x.beginPath();x.ellipse(VX-90,856,130*ch2,7,0,0,TAU);x.fill()}});en(x,VX,850,1,0,x=>{x.save();x.beginPath();x.rect(-VH,-VH*.14,VH*2,VH*.2);x.clip();vasoFrente(x,VH,t);x.restore()})}
   for(let i=0;i<10;i++){const q=(ta*1.5+i*.173)%1,g=-PI/2+(i-4.5)*.24,r=rnd(i)();if(ta<.25)break;const X=VX-120+cos(g)*260*q*(.6+r),Y=850-VH-10+sin(g)*240*q+420*q*q;S(x,'#c66a2c',El(X,Y,11*(1-q*.5),15*(1-q*.5),g),{lw:5})}
   return}
  // ---- cubo: cae
  const g=.34,u=seg(t,.02,g),y=lerp(-760,0,u*u),d=t-g,sq=d>0?-.26*Math.exp(-d*7)*cos(d*19):.1*u,rot=d>0?sin(d*13)*.05*Math.exp(-d*3.5):-.05*(1-u);
  if(u<1&&u>.1)AL(x,.75,()=>{for(let i=0;i<6;i++)L(x,'#fff',9,x=>{const X=VX-150+i*60;x.moveTo(X,y+850-VH-60-i%3*40);x.lineTo(X,y+850-VH-230-i%2*120)})});
  en(x,VX,850+y,1-sq*.6,rot,x=>{vasoAtras(x,VH,t,{meneo:d>0?sin(d*17)*.22*Math.exp(-d*3):0});vasoFrente(x,VH,t)},1+sq);
  if(d>0){polvo(x,VX,856,d,330,11,'#f3e6d2',1.5);lineas(x,VX,840,250+d*700,330+d*900,14,1-d*3,.2);// hielo y salpicadura
   for(let i=0;i<9;i++){const r=rnd(i+30),vx=(r()-.5)*760,vy=-620-r()*420,X=VX+vx*d,Y=850-VH+vy*d+1500*d*d;if(Y<900)i%3?S(x,'#b4622c',El(X,Y,13,17,vx*.002),{lw:5}):en(x,X,Y,1,d*9+i,x=>{S(x,'#c4ecff',R(-24,-24,48,48,10),{lw:6,sd:[-7,-6]})})}
   // grieta
   L(x,'rgba(23,18,31,.8)',8,x=>{for(const[q,l]of[[-1,1],[1,.9],[-.5,.55],[.6,.6]]){x.moveTo(VX+q*150,862);x.lineTo(VX+q*(150+70*l),872);x.lineTo(VX+q*(150+100*l),860);x.lineTo(VX+q*(150+190*l*eo(seg(d,0,.12))),878)}})}}};

// ================= ECO: pasillos infinitos
function estante(x,t){// pasillo en perspectiva hacia (960,470)
 const V=[960,452],P=(s,y,z)=>[V[0]+s*(1180)/z,V[1]+y/z];x.fillStyle=grad(x,0,-100,0,460,'#cfe3f2','#f2f7fb');x.fillRect(-400,-300,2720,800);x.fillStyle=grad(x,0,452,0,1080,'#f3efe6','#c9c3d8');x.fillRect(-400,452,2720,1000);
 // techo: luces
 for(let i=9;i>=1;i--){const z=.55+i*.62,a=P(-.34,-560,z),b=P(.34,-560,z),c=P(.34,-560,z+.26),d=P(-.34,-560,z+.26);S(x,'#fff',Po([a,b,c,d]),{lw:max(2,7/z)});}
 // baldosas
 x.save();x.globalAlpha=.3;for(let i=-9;i<=9;i++)L(x,'#8f88a8',4,x=>{x.moveTo(V[0]+i*12,V[1]+8);x.lineTo(V[0]+i*420,1200)});for(let i=0;i<16;i++){const z=.5*Math.pow(1.24,i),y=V[1]+640/z;L(x,'#8f88a8',max(1.5,5/z),x=>{x.moveTo(-400,y);x.lineTo(2320,y)})}x.restore();
 // brillo de suelo
 halo(x,960,640,420,'rgba(255,255,255,.75)');
 const col=['#e6304a','#2f8de0','#ffc62e','#2fb26a','#ff8a2e','#8a5fd6','#ff6fa0','#26b8b8'];
 for(const s of[-1,1])for(let k=13;k>=0;k--){const z0=.62+k*.5,z1=z0+.5,X0=P(s*.62,0,z0)[0],X1=P(s*.62,0,z1)[0],yt0=P(0,-470,z0)[1],yt1=P(0,-470,z1)[1],yb0=P(0,620,z0)[1],yb1=P(0,620,z1)[1],r=rnd(k*2+(s>0)+50),lw=max(2,8/z0);
  S(x,'#56688a',Po([[X0,yt0],[X1,yt1],[X1,yb1],[X0,yb0]]),{lw});
  for(let j=0;j<5;j++){const a=j/5,b=(j+1)/5,A=(u,v)=>{const z=lerp(z0,z1,u);return[P(s*.62,0,z)[0],V[1]+lerp(-470,620,v)/z]},n=5;x.fillStyle='#3a4866';x.beginPath();Po([A(0,a+.02),A(1,a+.02),A(1,b-.03),A(0,b-.03)])(x);x.fill();
   for(let m=0;m<n;m++){const h=.05+r()*.06,c=col[Math.floor(r()*8)],u0=m/n+.02,u1=(m+1)/n-.02;S(x,c,Po([A(u0,a+h),A(u1,a+h),A(u1,b-.03),A(u0,b-.03)]),{lw:max(1,4.5/z0)});if(z0<2.4){x.fillStyle='rgba(255,255,255,.75)';x.beginPath();Po([A(u0+.03,a+h+.045),A(u1-.03,a+h+.045),A(u1-.03,a+h+.085),A(u0+.03,a+h+.085)])(x);x.fill()}}
   S(x,'#f4f6fb',Po([A(0,b-.03),A(1,b-.03),A(1,b),A(0,b)]),{lw:max(1,4/z0)})}}
 // niebla al fondo
 halo(x,960,452,230,'rgba(244,249,255,.95)');
 // carteles colgantes
 for(const[z,n]of[[3.6,'94'],[2.2,'58'],[1.42,'31'],[.98,'7']]){const[X,Y]=P(0,-400,z),w=520/z,h=118/z,b=sin(t*2.2+z)*.025;en(x,X,Y-h,1,b,x=>{L(x,INK,8/z,x=>{x.moveTo(-w*.36,0);x.lineTo(-w*.36,-170/z);x.moveTo(w*.36,0);x.lineTo(w*.36,-170/z)});S(x,'#1f63c9',R(-w/2,0,w,h,20/z),{lw:10/z,sd:[0,-12/z]});txt(x,'AISLE '+n,0,h*.53,74/z,{sw:0})})}}
const eco={cam:()=>({x:960,y:540,z:1}),mueve(V){for(const k in V)V[k].oculta=true},f0(x,C){const t=C.ts;const k=1+.06*C.u;x.translate(960,452);x.scale(k,k);x.translate(-960,-452);estante(x,t);
  const wh=C.p.T.w.find(w=>/hello/i.test(w[0])),t1=min(wh?wh[2]-C.p.t0:.6,C.d*.42),zo=eio(seg(t,t1+.1,t1+.65)),rE=lerp(235,132,zo),ex=960+sin(t*2.4)*10,ey=622;// ondas
  const S0=[pal(C,/Hello/,.1),.72];for(const[j,s]of S0.entries())for(let i=0;i<4;i++){const q=(t-s-i*.13)/.95;if(q<=0||q>=1)continue;const r=60+720*eo(q);AL(x,(1-q)*.95,()=>{for(const w of[[INK,15*(1-q)+5],['#fff',9*(1-q)+2]])L(x,w[0],w[1],x=>{x.ellipse(ex,ey-10,r,r*.62,0,-.62,.62);x.moveTo(ex+cos(PI-.62)*r,ey-10+sin(PI-.62)*r*.62);x.ellipse(ex,ey-10,r,r*.62,0,PI-.62,PI+.62)})})}
  for(const[a,z,X,Y,g]of[[.2,104,620,330,-.12],[.42,78,1330,300,.1],[.62,58,1500,520,.16],[.8,42,455,560,-.1],[.98,30,1250,690,.05]]){const q=pop(t,a,.2),f=1-seg(t,a+.6,a+1);if(q)AL(x,f*.96,()=>txt(x,'HELLO?',X+(X-960)*.1*(t-a),Y,z*q,{rot:g,fill:'#fff'}))}
  sombra(x,ex,lerp(862,720,zo),rE*1.1,rE*.18,.35);C.bola(x,{c:'es',x:ex,y:lerp(640,ey,zo)-abs(sin(t*7))*9*(C.hab('es')>0),r:rE,seq:['shock','scared'],hab:C.hab('es'),mira:[sin(t*5)*.9,-.2],rot:sin(t*5)*.09})}};

// ================= MAPA DEL SUPER
const mapatienda={cam:()=>({x:1290,y:570,z:1.5}),mueve(V,C){esconde(V,'us','fr','es','it');const d=V.de;d.x=1655;d.rot-=.03;d.mira=[-.95,lerp(.25,-.25,eio(seg(C.ta,.9,1.3)))]},
 f1(x,C){const t=C.ta,X=1030,Y=585,W=640,H=470,n=4,pw=W/n;// se despliega en acordeon
  en(x,X,Y+sin(t*2.6)*6,pop(t,0,.3),-.03+sin(t*2)*.014,x=>{
   const ab=i=>clamp(back(seg(t,.12+i*.09,.34+i*.09)),0.02,1.04);let px=W/2;const pan=[];for(let i=0;i<n;i++){const w=pw*ab(i);pan.push([px-w,w]);px-=w}
   for(let i=n-1;i>=0;i--){const[a,w]=pan[i],b=i%2?14:-14,c=-b;x.save();const f=Po([[a,-H/2+c],[a+w,-H/2+b],[a+w,H/2+b],[a,H/2+c]]);S(x,'#fff6dc',f,{lw:9});x.beginPath();f(x);x.clip();x.transform(w/pw,(b-c)/pw,0,1,a,c);x.translate(-(W/2-(i+1)*pw),0);if(w<2){x.restore();continue}
    // ojo: contenido en coordenadas del mapa completo, recortado al panel
    x.translate(0,(i%2?-1:1)*0);plano(x,W,H,t);x.fillStyle=i%2?'rgba(120,80,30,.13)':'rgba(255,255,255,.12)';x.fillRect(-W,-H,2*W,2*H);x.restore()}});
  for(let i=0;i<3;i++){const q=pop(t,1+i*.1,.2)*(1-seg(t,1.7,2));if(q)brillo(x,[720,1330,1010][i],[380,420,300][i],34*q,t*2)}}};
function plano(x,W,H,t){const col=['#ff9d8a','#ffd36b','#9fdc8e','#8fcdf2','#c7a8ee','#ffb0cf'];x.save();
 // pasillos
 for(let j=0;j<3;j++)for(let i=0;i<9;i++){const X=-W/2+34+i*66,Y=-H/2+92+j*122;if(j==0&&i>6)continue;S(x,col[(i*2+j)%6],R(X,Y,36,92,7),{lw:4,sd:[-6,0]});x.fillStyle='rgba(23,18,31,.35)';for(let k=0;k<4;k++)x.fillRect(X+8,Y+14+k*19,20,5)}
 txt(x,'STORE MAP',-W/2+170,-H/2+52,40,{fill:'#c4203c',sw:0});
 // ruta
 const u=seg(t,.45,1.35),P=[[-235,200],[-235,86],[29,86],[29,-36],[161,-36],[240,-36],[240,-96]];let tot=0;const l=P.map((p,i)=>i?(tot+=Math.hypot(p[0]-P[i-1][0],p[1]-P[i-1][1])):0);x.beginPath();let cx=P[0][0],cy=P[0][1];x.moveTo(cx,cy);for(let i=1;i<P.length;i++){const s=l[i]-l[i-1];if(!s)continue;const q=clamp((u*tot-l[i-1])/s);if(q<=0)break;cx=lerp(P[i-1][0],P[i][0],q);cy=lerp(P[i-1][1],P[i][1],q);x.lineTo(cx,cy)}x.setLineDash([16,13]);x.lineDashOffset=-t*40;x.lineWidth=9;x.strokeStyle='#e6304a';x.lineCap='round';x.stroke();x.setLineDash([]);
 // tu estas aqui
 const b=abs(sin(t*6))*9;en(x,-235,200-b,1,0,x=>{S(x,'#e6304a',x=>{x.moveTo(0,10);x.bezierCurveTo(-34,-26,-30,-62,0,-62);x.bezierCurveTo(30,-62,34,-26,0,10);x.closePath()},{lw:6,sd:[-6,-3]});S(x,'#fff',Ci(0,-34,10),{lw:4})});
 // AISLE 94
 const on=sin(t*13)>-.15,k=1+.07*sin(t*13);en(x,240,-156,k*.8,0.02,x=>{if(on)halo(x,0,0,170,'rgba(255,220,40,.9)','rgba(255,220,40,0)');S(x,on?'#ffd42e':'#fff',R(-98,-44,196,88,20),{lw:8,sd:[0,-8]});txt(x,'AISLE',0,-19,30,{fill:INK,sw:0});txt(x,'94',0,17,48,{fill:'#e6304a',sw:0})});x.restore()}

// ================= CARRITO
function carro(x,t,giro,o={}){// origen entre ruedas, suelo y=0. delante: cesta
 const rej=(f,c='#dfe7f2')=>S(x,'rgba(190,206,228,.42)',f,{lw:9,in:x=>{for(const[col,w]of[[INK,8],[c,4]]){for(let i=-9;i<10;i++)L(x,col,w,x=>{x.moveTo(i*32,-300);x.lineTo(i*29,-60)});for(let j=0;j<5;j++)L(x,col,w,x=>{x.moveTo(-260,-235+j*34);x.lineTo(260,-235+j*34)})}}});
 const cesta=Po([[-178,-238],[196,-214],[160,-92],[-138,-92]]);rej(cesta);S(x,null,cesta,{lw:17});L(x,'#e9eef7',8,x=>{x.moveTo(-178,-238);x.lineTo(196,-214);x.lineTo(160,-92);x.lineTo(-138,-92);x.closePath()});
 // bastidor
 for(const[c,w]of[[INK,20],['#cfd8e6',9]])L(x,c,w,x=>{x.moveTo(-138,-92);x.lineTo(-164,-44);x.lineTo(168,-44);x.moveTo(-178,-238);x.lineTo(-236,-262)});
 S(x,'#e6304a',R(-262,-280,54,28,14),{lw:8});S(x,'#ffd42e',R(-52,-196,110,62,10),{lw:7,sd:[0,-7]});en(x,3,-164,o.s||1,0,x=>txt(x,'OLÉ!',0,0,38,{fill:'#c4203c',sw:0}),1);
 for(const X of[-140,142])en(x,X,-22,1,giro,x=>{S(x,'#3a3547',Ci(0,0,25),{lw:8});S(x,'#dfe5ef',Ci(0,0,10),{lw:5});L(x,'#8c86a0',4,x=>{x.moveTo(-18,0);x.lineTo(18,0)})})}
const cosas=[(x)=>{S(x,'#fff',Po([[-26,46],[-26,-20],[0,-48],[26,-20],[26,46]]),{lw:7,sd:[-8,0],in:x=>{x.fillStyle='#4aa8f0';x.fillRect(-40,2,80,24)}})},x=>{S(x,'#ff9a2e',R(-34,-46,68,92,7),{lw:7,sd:[-9,0],in:x=>{x.fillStyle='#fff';x.beginPath();x.arc(0,8,20,0,7);x.fill()}})},x=>{S(x,'#e9b25c',El(0,0,70,19),{lw:7,sd:[-4,-7]});L(x,'#a86a28',5,x=>{for(let i=-2;i<3;i++){x.moveTo(i*22-6,-9);x.lineTo(i*22+6,7)}})},x=>{S(x,'#58b94e',Ci(0,0,34),{lw:7,sd:[-9,-8],in:x=>{L(x,'#2e7d34',7,x=>{for(let i=-2;i<3;i++){x.moveTo(i*15,-40);x.quadraticCurveTo(i*22,0,i*15,40)}})}})}];
const carrito={cam:()=>({x:960,y:540,z:1}),
 pos(t,d){const a=.72,b=1.34,c=d*.64,X=t<a?lerp(2350,330,1-Math.pow(1-t/a,1.7)):t<c?330+sin((t-a)*8)*16*Math.exp(-(t-a)*3):lerp(330,2450,Math.pow(seg(t,c,d),1.9));const g=eio(seg(t,a*.86,b)),face=-cos(PI*g);return{X,face,a,b,c}},
 mueve(V,C){esconde(V,'es');const{X}=this.pos(C.ta,C.d);for(const k in V)if(k!='es'){V[k].mira=[clamp((X-V[k].x)/260,-1,1),.15];const q=clamp(1-abs(X-V[k].x)/260);V[k].y-=q*70;V[k].rot+=q*.1;V[k].x+=(k=='it'?60:k=='us'?30:20)*eo(seg(C.ta,.5,.9));}},
 f1(x,C){const t=C.ta,{X,face,a,b,c}=this.pos(t,C.d),Y=896,v=t<a?-1:t>c?1:0,sk=seg(t,a*.8,b),der=sin(clamp((t-a*.75)/(b-a*.75))*PI);
  // estela
  if(v){const V=v<0?1:-1;for(let i=0;i<9;i++){const y=Y-330+i*40,l=260+((i*97)%200);AL(x,.85-i*.03,()=>L(x,['#fff','#ffd42e','#ff6a4a'][i%3],12-i%3*2,x=>{x.moveTo(X+V*(190+i%2*50),y);x.lineTo(X+V*(190+l),y+6)}))}for(let i=1;i<4;i++)AL(x,.2/i,()=>C.bola(x,{c:'es',x:X+V*i*95,y:Y-300,r:132,e:'laugh',hat:'-'}))}
  // marcas de derrape y humo
  if(t>a*.7){const q=seg(t,a*.7,a*1.1),f=1-seg(t,c+.3,C.d);AL(x,.75*f,()=>{for(const d of[0,20])L(x,'#3a3145',12,x=>{x.moveTo(X>340?330+560:890,Y-4+d);x.quadraticCurveTo(600,Y+6+d,lerp(890,250,q),Y-2+d)})})}
  for(let i=0;i<11;i++){const s=a*.72+i*.055,q=(t-s)/.62;if(q<=0||q>=1)continue;const r=rnd(i+3),z=(44+r()*44)*(.5+q)*(1-q*q);if(z>6)S(x,'#fff',Ci(lerp(820,330,i/11)+r()*50-q*50,Y-14-q*90*r(),z),{lw:6,sd:[-8,-8]})}
  const boteo=abs(sin(t*23))*(v?9:3);
  // cosas que saltan
  for(let i=0;i<7;i++){const s=i<4?a*.95:c,d=t-s-i%4*.05;if(d<0||d>1)continue;const dir=i<4?-1:-1,X0=330,r=rnd(i+8);const px=X0+(i<4?-60-r()*-420*1:(-1)*(100+r()*200))*d*1.2,py=Y-240-(640+r()*260)*d+1500*d*d;if(py<Y)en(x,px,py,1,d*8*dir+i,cosas[i%4])}
  en(x,X,Y-boteo,1,0,x=>{x.rotate(der*-.22+(v>0?-.07*seg(t,c,c+.2):v<0?.03:0));
   sombra(x,0,6+boteo,230,20,.3);const k=face,ka=max(.35,abs(k));const s=k<0?-1:1;
   x.save();x.scale(s*ka,1);en(x,60,-252,1,.5,cosas[2]);en(x,120,-246,1,.2,cosas[1]);en(x,-120,-262,.9,-.2,cosas[0]);x.restore();
   C.bola(x,{c:'es',x:-10*s,y:-306-abs(sin(t*9))*10,r:140,rot:-s*.1+sin(t*9)*.05,seq:['laugh'],hab:C.hab('es'),mira:[s*.7,0]});
   x.save();x.scale(s*ka,1);carro(x,t,X*.035,{s});x.restore()});
  if(t>a*.8&&t<b)for(let i=0;i<8;i++){const q=((t*3.3+i*.13)%1),g=PI+.15+i*.1;if(q<.5)S(x,'#ffd42e',Es(X+150+cos(g+PI)*190*q,Y-10-sin(i+1)*90*q*abs(sin(i*3)),24*(1-q),.3,q*4,4),{lw:4})}}};

// ================= RECIBO
function tira(x,t,w,y0,y1,o){// tira vertical de papel que baja; off desplaza el texto impreso
 const on=y=>sin(y*.012-t*3.1)*o.am,N=16,I=[],D=[];for(let i=0;i<=N;i++){const y=lerp(y0,y1,i/N);I.push([-w/2+on(y),y]);D.push([w/2+on(y),y])}S(x,'#fffdf6',Po([...I,...D.reverse()]),{lw:8,sd:[-18,0],sc:'rgba(60,50,110,.14)',in:x=>{const r=rnd(5);for(let i=0;i<44;i++){const y=((i*40+(o.off||0))%1760)-100,a=.3+r()*.35,b=r();if(y<y0-10||y>y1)continue;if(o.hueco&&y>o.hueco[0]&&y<o.hueco[1])continue;x.fillStyle='rgba(45,40,70,.55)';x.fillRect(-w*.42+on(y),y,w*a,11);x.fillRect(w*.24+on(y),y,w*.17,11);if(b>.8){x.fillStyle='rgba(45,40,70,.2)';x.fillRect(-w*.42+on(y),y+20,w*.84,4)}}}})}
const recibo={cam:q=>q.k=='c'?{x:610,y:560,z:1.55}:{x:745,y:545,z:1.27},
 mueve(V,C){if(C.p.k=='c'){esconde(V,'es','us','gb','it');V.de.x=300;V.de.mira=[.95,-.15];V.de.rot+=.05}else{const q=eo(seg(C.ta,.1,.5));Pon(V,'de',{x:V.de.x-22*q,mira:[.8,-.7]});for(const[k,d]of[['es',78],['us',52],['gb',40],['it',20]])if(V[k])V[k].x+=d*q;V.es.mira=[-.8,-.7];V.gb.mira=[-.3,.8];V.it.mira=[-.3,.8]}},
 precio(x,C,X,Y,t0,z){const t=C.ta,ch=t>t0,a=pop(t,.18,.25),q=ch?pop(t,t0,.3):0;en(x,X,Y,a,-.03+(ch?sin((t-t0)*26)*.07*Math.exp(-(t-t0)*5):0),x=>{if(q)lineas(x,0,0,z*1.9,z*(2.1+q*.5),16,1-seg(t,t0,t0+.5),.1,'#ffd42e',10);S(x,ch?'#ff4a5e':'#ffe15c',R(-z*1.9,-z*.72,z*3.8,z*1.44,z*.3),{lw:10,sd:[0,-z*.12]});if(ch){txt(x,'$5.43',0,z*.04,z*1.1*(.7+.3*q),{fill:'#fff',sw:.16})}else txt(x,'$4.99',0,z*.04,z*1.1,{fill:INK,sw:0})})},
 f0(x,C){if(C.p.k=='c')return;const t=C.ta,u=eo(seg(t,0,.34)),X=436;en(x,X,0,1,0,x=>tira(x,t,250,-80,lerp(-60,905,u),{am:9,off:t*700,hueco:[170,380]}))},
 f1(x,C){const t=C.ta;if(C.p.k=='c'){const X=800;en(x,X,0,1,.02,x=>tira(x,t,370,120,1000,{am:11,off:t*240,hueco:[380,760]}));txt(x,'TAX',X,418,76,{fill:INK,sw:0});
   // tragaperras: cifras que no paran
   en(x,X+sin(t*3)*4,545,pop(t,.08,.25),-.02+sin(t*19)*.008,x=>{S(x,'#2a2147',R(-160,-78,320,156,26),{lw:10});for(let i=0;i<3;i++){const X=-100+i*100;S(x,'#fff',R(X-43,-58,86,116,12),{lw:6,in:x=>{const v=6+i*2.3,q=(t*v)%1,n=Math.floor(t*v);for(const j of[0,1]){const c='?7%3$9?8'[(n*3+i*2+j*3)%8];txt(x,c,X,(j?-116:0)+q*116,86,{fill:c=='?'?'#e6304a':INK,sw:0})}const g=grad(x,0,-58,0,58,'rgba(30,20,60,.42)',[.3,'rgba(30,20,60,0)'],[.7,'rgba(30,20,60,0)'],'rgba(30,20,60,.42)');x.fillStyle=g;x.fillRect(X-50,-60,100,120)}})}});
   for(let i=0;i<4;i++){const q=(t*.8+i*.27)%1;txt(x,'?',560+i*150*.9+sin(i*9)*30,390-q*120,80*sin(q*PI),{fill:'#ffd42e',rot:sin(t*3+i)*.3})}
   return}
  // suelo: la tira corre hacia la derecha y se enrolla
  const u=eio(seg(t,.28,1.5)),x0=436,x1=lerp(436,1700,u),y=905;if(t>.28){const ond=X=>sin(X*.011-t*4)*7;S(x,'#fffdf6',x=>{x.moveTo(x0-125,y-52);for(let i=0;i<=20;i++){const X=lerp(x0+110,x1,i/20);x.lineTo(X,y-34+ond(X))}for(let i=20;i>=0;i--){const X=lerp(x0-60,x1,i/20);x.lineTo(X,y+22+ond(X+60))}x.quadraticCurveTo(x0-125,y+10,x0-125,y-52)},{lw:8,in:x=>{x.fillStyle='rgba(45,40,70,.45)';for(let i=0;i<40;i++){const X=x0+40+i*44;if(X<x1-30)x.fillRect(X,y-14+ond(X)-((i*7)%3)*5,11,20+(i*5)%3*5)}x.fillStyle='rgba(60,50,110,.14)';x.fillRect(x0-200,y+4,2200,40)}});
   const r=lerp(70,46,u);sombra(x,x1,y+26,r*1.2,12);en(x,x1,y-r*.62,1,x1*.02,x=>{S(x,'#fffdf6',Ci(0,0,r),{lw:9,sd:[-9,-9]});L(x,'rgba(45,40,70,.75)',6,x=>{for(let i=0;i<34;i++){const a=i*.42,q=r*.84*(1-i/36);x[i?'lineTo':'moveTo'](cos(a)*q,sin(a)*q)}})})}
  this.precio(x,C,436,275,.95,112*.62)}};

// ================= PROPINA
const PB=[['20%','#37c26b'],['25%','#ffb020'],['30%','#ff4a5e']];
function boton(x,i,w,h,t,o={}){const[s,c]=PB[i];S(x,c,R(-w/2,-h/2,w,h,h*.34),{lw:max(5,h*.09),sd:[0,-h*.12]});L(x,LT,h*.07,x=>{x.moveTo(-w*.36,-h*.3);x.lineTo(w*.1,-h*.3)});
 if(o.cara){const e=h*.17;for(const q of[-1,1]){S(x,'#fff',El(q*w*.17,-h*.12,e,e*1.15),{lw:h*.045});S(x,INK,Ci(q*w*.17+(o.mx||0)*e*.4,-h*.1,e*.48),{lw:0});L(x,INK,h*.065,x=>{x.moveTo(q*w*.3,-h*.42);x.lineTo(q*w*.07,-h*.27)})}txt(x,s,0,h*.25,h*.4,{sw:.16})}else txt(x,s,0,h*.03,h*.56,{sw:.16})}
function tableta(x,t,giro,o){// giro 0..1: de espaldas a de frente
 const c=-cos(PI*giro),fr=c>0,W=400,H=320,k=max(.03,abs(c));
 S(x,'#8f97ab',R(-24,120,48,o.pie,8),{lw:9,sd:[-14,0]});S(x,'#aeb6c8',x=>{x.ellipse(0,120+o.pie,110,24,0,0,TAU)},{lw:9,sd:[0,-9]});
 x.save();x.scale(k,1);if(abs(c)<.98)S(x,'#20232f',R(-W/2+(fr?-1:1)*16/k*(1-k),-H/2,W,H,30),{lw:9});
 S(x,fr?'#2a2d3c':'#e4e8f1',R(-W/2,-H/2,W,H,32),{lw:10,sd:fr?0:[-16,-12]});
 if(fr){S(x,'#f3f7ff',R(-W/2+22,-H/2+22,W-44,H-44,16),{lw:6});txt(x,'TIP?',0,-H/2+72,66,{fill:INK,sw:0});o.pant(x,W,H);x.save();x.beginPath();x.roundRect(-W/2+22,-H/2+22,W-44,H-44,16);x.clip();x.fillStyle='rgba(255,255,255,.35)';const q=((t*.7)%1.6)*W*1.6-W;x.beginPath();x.moveTo(q,-H);x.lineTo(q+50,-H);x.lineTo(q-90,H);x.lineTo(q-140,H);x.fill();x.restore()}
 else{S(x,'#ff5d7c',Co(0,0,34),{lw:7});}
 x.restore()}
const propina={cam:q=>q.k=='c'?{x:1240,y:560,z:1.52}:{x:960,y:540,z:1},
 mueve(V,C){const t=C.ta;if(C.p.k=='c'){esconde(V,'us','it','es','de');const g=V.gb;g.x=1530+sin(C.t*40)*3;g.rot+=.06+.04*eo(seg(C.t,.5,1));g.mira=[-.95,-.15];return}
  const q=eo(seg(t,0,.36)),s=seg(t,.6,1);for(const[k,d]of[['gb',118],['it',52],['us',-78],['es',-62],['de',-26]])if(V[k])V[k].x+=d*q;for(const k of['gb','it','es','de'])V[k].mira=[clamp((1235-V[k].x)/300,-1,1),-.4];V.gb.rot+=.13*eo(s);V.it.rot+=.07*eo(s);V.us.mira=[.9,-.1]},
 f1(x,C){const t=C.ta;if(C.p.k=='c'){const tt=C.t;en(x,1040,520,1.03,-.03+sin(tt*3)*.01,x=>tableta(x,t,1,{pie:150,pant(x){for(let i=0;i<3;i++){const X=-112+i*112,s=tt>.18+i*.16;S(x,s?'rgba(23,18,31,.12)':PB[i][1],R(X-48,-22,96,120,18),{lw:s?0:6});if(!s)txt(x,PB[i][0],X,38,38,{sw:.18})}}}));
    // los botones saltan de la pantalla y acosan
    for(let i=0;i<3;i++){const s=.18+i*.16,u=seg(tt,s,s+.42);if(!u)continue;const de=[925+i*112,560],a=[[1330,770],[1295,565],[1330,372]][i],e=eio(u),sal=sin(u*PI)*130,pu=1+.08*sin(tt*9+i*2)+.35*seg(tt,.9,C.d),X=lerp(de[0],a[0],e)+(u==1?sin(tt*6+i)*12+14*seg(tt,.9,C.d)*3:0),Y=lerp(de[1],a[1],e)-sal+(u==1?-abs(sin(tt*8+i*1.3))*16:0);en(x,X,Y,lerp(.55,.78,e)*pu,sin(tt*7+i)*.09,x=>boton(x,i,210,128,tt,{cara:1,mx:1}))}
    for(let i=0;i<3;i++){const q=(tt*1.6+i*.33)%1;S(x,'#8fd8ff',x=>{const X=1392+i*128,Y=560-sin(q*PI)*50-i%2*20;x.moveTo(X,Y-20);x.quadraticCurveTo(X+15,Y+6,X,Y+12);x.quadraticCurveTo(X-15,Y+6,X,Y-20)},{lw:5})}return}
  const g=eio(seg(t,.14,.52)),X=1232,Y=330,en0=pop(t,0,.3);
  if(t>.48)lineas(x,X,Y,300,300+90*eo(seg(t,.48,.8)),16,1-seg(t,.65,.9),.1,'#fff',10);
  en(x,X,850,en0,-sin(g*PI)*.06,x=>{x.translate(0,Y-850);tableta(x,t,g,{pie:380,pant(x){for(let i=0;i<3;i++){const k=pop(t,.5+i*.1,.2)*(1-seg(t,.95+i*.12,1.1+i*.12));en(x,-116+i*116,42,k*(1+.05*sin(t*8+i*2)),0,x=>{S(x,PB[i][1],R(-50,-60,100,120,20),{lw:7,sd:[0,-10]});txt(x,PB[i][0],0,2,40,{sw:.18})})}}})});
  // y crecen, crecen...
  for(let i=0;i<3;i++){const k=eo(seg(t,.95+i*.12,1.5+i*.12));if(!k)continue;const d=[[-330,-150],[0,-250],[330,-130]][i],b=sin(t*7+i*2);en(x,X-116+i*116+d[0]*k*.55,Y+42+d[1]*k+b*7,lerp(.5,1.12+.1*b,k),b*.05,x=>boton(x,i,230,138,t,{cara:1,mx:[-.2,0,.9][i]}))}}};

// ================= AUTOBUS ESCOLAR
function autobus(x,t,o){// origen: suelo bajo la rueda trasera-izquierda del chasis; largo 1440, alto 610. mira a la derecha
 const{giro=0,puerta=0,stop=0,caras=0}=o,Y0=-96;
 const cu=x=>{x.moveTo(8,Y0);x.lineTo(8,-500);x.quadraticCurveTo(8,-598,110,-598);x.lineTo(1030,-598);x.quadraticCurveTo(1100,-598,1112,-540);x.lineTo(1150,-318);x.lineTo(1372,-300);x.quadraticCurveTo(1432,-290,1436,-220);x.lineTo(1440,Y0);x.closePath()};
 // bajos
 S(x,'#3a3547',R(30,-118,1390,54,16),{lw:9});
 S(x,'#ffc21a',cu,{lw:12,in:x=>{x.fillStyle=grad(x,0,-600,0,-90,'#ffe06a',[.25,'#ffcb2c'],'#f0a012');x.fillRect(0,-620,1460,540);
   x.fillStyle='#fff6dd';x.beginPath();x.roundRect(40,-640,1060,74,20);x.fill();L(x,INK,6,x=>{x.moveTo(0,-566);x.lineTo(1120,-566)});
   for(const y of[-312,-236,-150]){x.fillStyle=INK;x.fillRect(0,y,1160,17);x.fillStyle='rgba(255,255,255,.25)';x.fillRect(0,y+3,1160,4)}
   // capo
   L(x,'rgba(23,18,31,.55)',7,x=>{x.moveTo(1152,-312);x.lineTo(1158,-96);x.moveTo(1180,-252);x.lineTo(1420,-238)});
   x.fillStyle='rgba(255,255,255,.45)';x.beginPath();x.roundRect(1176,-294,190,15,8);x.fill();for(let i=0;i<4;i++)L(x,INK,8,x=>{x.moveTo(1215+i*26,-214);x.lineTo(1215+i*26,-168)});
   for(const y of[-306,-230,-144])for(let i=0;i<30;i++){x.fillStyle='rgba(23,18,31,.35)';x.beginPath();x.arc(28+i*38,y-14,3,0,7);x.fill()}},sd:[-16,-14]});
 // rotulo
 S(x,'#fff6dd',R(250,-592,560,62,14),{lw:7});txt(x,'SCHOOL BUS',530,-559,54,{fill:INK,sw:0});
 // luces del techo
 const pa=sin(t*12)>0;for(const[a,c,on]of[[150,'#ff3b4a',pa],[214,'#ffb020',!pa],[862,'#ffb020',!pa],[926,'#ff3b4a',pa]]){if(stop>.4&&on)halo(x,a,-558,90,c,'rgba(255,60,60,0)');S(x,stop>.4&&on?'#fff0d8':c,Ci(a,-560,23),{lw:8,sd:[-6,-6]})}
 // ventanas
 for(let i=0;i<7;i++){const X=52+i*118,f=R(X,-512,100,166,16);S(x,'#8fd6f5',f,{lw:10,in:x=>{x.fillStyle=grad(x,0,-512,0,-346,'#5fb4e6','#c8f0ff');x.fillRect(X,-512,100,166);S(x,'#3c7a52',R(X+16,-398,70,80,16),{lw:6});x.fillStyle='rgba(255,255,255,.6)';x.beginPath();x.moveTo(X+16,-346);x.lineTo(X+66,-512);x.lineTo(X+88,-512);x.lineTo(X+38,-346);x.fill();x.fillStyle=INK;x.fillRect(X,-436,100,8)}})}
 // parabrisas y puerta
 const pb=x=>{x.moveTo(1032,-512);x.lineTo(1078,-512);x.quadraticCurveTo(1092,-510,1096,-488);x.lineTo(1122,-334);x.lineTo(1032,-334);x.closePath()};S(x,'#a9e4fa',pb,{lw:10,in:x=>{x.fillStyle='rgba(255,255,255,.65)';x.beginPath();x.moveTo(1040,-334);x.lineTo(1070,-512);x.lineTo(1084,-512);x.lineTo(1056,-334);x.fill()}});
 const D=[886,-512,126,416];S(x,'#221c36',R(...D,12),{lw:10,in:x=>{x.fillStyle='#4a4268';for(let i=0;i<3;i++)x.fillRect(886,-170+i*-46+46,126,12);halo(x,950,-380,120,'rgba(255,214,120,.75)','rgba(255,214,120,0)')}});
 for(const q of[0,1]){const w=63*(1-puerta*.78),X=q?886+126-w:886;S(x,'#ffc21a',R(X,-512,w,416,8),{lw:8});S(x,'#a9e4fa',R(X+w*.16,-494,w*.68,180,7),{lw:6});S(x,'#a9e4fa',R(X+w*.16,-298,w*.68,170,7),{lw:6})}
 // retrovisor
 L(x,INK,14,x=>{x.moveTo(1150,-330);x.quadraticCurveTo(1210,-400,1216,-410)});S(x,'#3a3547',R(1194,-462,44,78,14),{lw:8});
 // STOP que se despliega
 if(stop>0)en(x,830,-270,stop,sin(t*5)*.03,x=>{const P=[];for(let i=0;i<8;i++)P.push([cos(PI/8+i*PI/4)*66,sin(PI/8+i*PI/4)*66]);S(x,'#fff',Po(P),{lw:9});S(x,'#e0263a',Po(P.map(p=>[p[0]*.85,p[1]*.85])),{lw:0,sd:[-7,-7]});txt(x,'STOP',0,2,37,{sw:0})});
 // faro y parachoques
 S(x,'#fff7c8',El(1398,-214,22,30),{lw:8});halo(x,1420,-214,70,'rgba(255,250,190,.6)','rgba(255,250,190,0)');S(x,'#ff9a2e',R(1384,-172,34,18,7),{lw:6});S(x,'#3a3547',R(1330,-120,130,42,14),{lw:9,sd:[0,-10]});S(x,'#3a3547',R(-16,-122,74,42,14),{lw:9,sd:[0,-10]});
 // ruedas
 for(const X of[250,1230]){S(x,'#2a2438',x=>{x.arc(X,-84,112,PI,0);x.closePath()},{lw:10});en(x,X,-84,1,giro,x=>{S(x,'#3a3547',Ci(0,0,86),{lw:11});S(x,'#57506b',Ci(0,0,62),{lw:0});S(x,'#e9eef7',Ci(0,0,46),{lw:8,sd:[-9,-9]});for(let i=0;i<6;i++)S(x,'#8f97ab',Ci(cos(i*PI/3)*28,sin(i*PI/3)*28,7),{lw:4});S(x,'#ffc21a',Ci(0,0,13),{lw:6})})}}
const BX=170,BY=826,BK=1.1;
const bus={cam:()=>({x:960,y:540,z:1}),mueve(V,C){const t=C.ts;for(const k in V){if(k=='us'){if(C.arg=='fotos')V.us.mira=[sin(C.t*3.1)*.9,.1];continue}V[k].mira=[C.arg=='entra'&&t<.6?-.8:clamp((960-V[k].x)/800,-.6,.6),-.75];if(C.arg=='fotos'){const f=(k.charCodeAt(0)+k.charCodeAt(1)*3)%7;V[k].rot+=sin(C.t*(6+f*.5)+f)*.07;if(k=='es')V[k].y-=abs(sin(C.t*8.3))*40}else if(t>.62)V[k].y-=max(0,sin((t-.62-(k.charCodeAt(0)%5)*.05)*11))*46*Math.exp(-(t-.62)*2)}},
 f0(x,C){const t=C.ts,ll=C.arg!='entra',u=ll?1:1-Math.pow(1-seg(t,0,.72),2.4),X=lerp(-1750,BX,u),fr=t-.66,cab=ll?0:fr<0?-.012*(1-u):.030*Math.exp(-fr*5)*cos(fr*15);
  sombra(x,X+780,BY+2,830,30,.35);
  if(!ll&&u<.97)for(let i=0;i<7;i++)AL(x,.8*(1-u*.7),()=>L(x,i%2?'#ffd42e':'#fff',12,x=>{const y=BY-90-i*84;x.moveTo(X-40-i%3*70,y);x.lineTo(X-420-i%2*180,y)}));
  en(x,X+(fr>0&&!ll?sin(fr*30)*5*Math.exp(-fr*6):0),BY,BK,cab,x=>{x.translate(0,sin(t*26)*1.6);autobus(x,t,{giro:X*.011,puerta:ll?1:eo(seg(t,.95,1.2)),stop:ll?1:pop(t,1,.28)})});
  // siseo de los frenos
  if(!ll)for(let i=0;i<14;i++){const s=.6+i*.04,q=(t-s)/.7;if(q<=0||q>=1)continue;const r=rnd(i+2),w=i%2?X+250*BK:X+1230*BK,z=(34+r()*36)*(.35+q)*(1-q*q);if(z>5)S(x,'#fff',Ci(w+(r()-.35)*260*eo(q),BY-20-q*170*r(),z),{lw:7,sd:[-9,-9],sc:'rgba(110,130,190,.3)'})}
  if(!ll&&t>.6)for(const[a,b,s,g]of[[X+1480,300,.62,.2],[X+60,150,.72,-.2]]){const q=pop(t,s,.18)*(1-seg(t,s+.5,s+.75));if(q)txt(x,'PSSHH!',clamp(a,300,1560),b-40,74*q,{rot:g,fill:'#dff3ff'})}
  if(t>1)for(let i=0;i<7;i++){const q=(t*.7+i*.143)%1;brillo(x,X+120+i*225,BY-690+sin(i*5)*110,30*sin(q*PI),t,'#fff3b0')}},
 f1(x,C){if(C.arg!='fotos')return;const t=C.ta;let i=0;for(const k of['gb','es','de','it']){const b=C.pos(k),s=i*.07,q=pop(t,s,.25),f=[3.1,3.7,2.7,3.4][i],ph=(t*f+i*.37)%1,X=b.x+[60,-52,58,-60][i],Y=b.y-b.r*[2.0,1.42,2.04,1.42][i]-14+sin(t*9+i*2)*9,rot=[.1,-.12,-.1,.12][i]+sin(t*5+i)*.05;
   en(x,X,Y,q*1.12,rot,x=>{S(x,['#ff5d7c','#38b6ff','#37c26b','#ffb020'][i],R(-92,-58,184,116,22),{lw:9,sd:[-9,-9]});S(x,'#a5dcf7',R(-76,-44,152,88,10),{lw:6,in:x=>{x.fillStyle='#8fcf6a';x.fillRect(-90,20,180,40);x.translate(-64,30);x.scale(.088,.088);autobus(x,t,{puerta:1,stop:1})}});L(x,'#fff',4,x=>{for(const[a,c]of[[-1,-1],[1,-1],[1,1],[-1,1]]){x.moveTo(a*66,c*36-c*14);x.lineTo(a*66,c*36);x.lineTo(a*66-a*14,c*36)}});S(x,'#e0263a',Ci(60,-28,6),{lw:0})});
   // flash
   if(ph<.3&&t>.15){const a=1-ph/.3,fx=X+66,fy=Y-62;halo(x,fx,fy,210*(1.1-a*.3),`rgba(255,255,255,${a*.95})`);S(x,'#fff',Es(fx,fy,92*a+16,.3,t,8),{lw:a>.4?5:0})}
   // polaroids que salen volando
   {const q2=(t*1.05+i*.25)%1,px=X+(i%2?-1:1)*-60*q2*2,py=Y-40-190*q2+70*q2*q2;if(t>.2&&q2<.95&&Y)en(x,px,py,(.5+.35*q2)*(1-seg(q2,.8,.95)),(i%2?-1:1)*(.3+q2*2.2),x=>{S(x,'#fff',R(-48,-56,96,112,8),{lw:7});S(x,'#8fd0f2',R(-38,-46,76,68,4),{lw:4,in:x=>{x.translate(-34,16);x.scale(.045,.045);autobus(x,t,{})}})})}
   i++}
  for(let i=0;i<8;i++){const q=(t*.8+i*.19)%1,X=130+i*238+sin(t*3+i)*20;if(abs(X-960)<150)continue;corazon(x,X,520-q*330,26*sin(min(1,q*1.5)*PI/1.3)*(1-q*.4)+1,sin(t*4+i)*.3)}}};

// ================= VASO ROJO DE FIESTA
function rojo(x,h,t,o={}){// origen: centro. h alto
 const a=h*.40,b=h*.27,T=-h/2,B=h/2,e=a*.24,f=x=>{x.moveTo(-a,T);x.lineTo(-b,B-e*.3);x.bezierCurveTo(-b*.9,B+e*.45,b*.9,B+e*.45,b,B-e*.3);x.lineTo(a,T);x.bezierCurveTo(a*.9,T+e*1.3,-a*.9,T+e*1.3,-a,T);x.closePath()},lw=max(5,h*.036);
 S(x,'#fff4f0',El(0,T,a,e),{lw,in:x=>{x.fillStyle=grad(x,-a,0,a,0,'#d9c8cf','#fff');x.fillRect(-a,T-e,2*a,2*e);if(o.liq){x.fillStyle='#ff9a3c';x.beginPath();x.ellipse(0,T+e*.35+sin(t*6)*e*.06,a*.9,e*.72,sin(t*5)*.05,0,TAU);x.fill();x.fillStyle='#ffd08a';x.beginPath();x.ellipse(-a*.3,T+e*.15,a*.25,e*.16,0,0,TAU);x.fill()}}});
 S(x,'#e3202f',f,{lw,sd:[-h*.07,-h*.03],in:x=>{for(const v of[.2,.38,.6,.78]){const w=lerp(a,b,v),y=lerp(T,B,v);L(x,'rgba(110,0,20,.55)',h*.02,x=>x.ellipse(0,y,w,e*.95,0,0,PI));L(x,'rgba(255,170,170,.6)',h*.012,x=>x.ellipse(0,y+h*.018,w,e*.95,0,.2,PI-.5))}x.fillStyle='rgba(255,255,255,.42)';x.beginPath();x.moveTo(-a*.78,T+e);x.lineTo(-a*.56,T+e*1.2);x.lineTo(-b*.56,B);x.lineTo(-b*.8,B);x.fill()}});
 L(x,INK,h*.055+lw*1.2,x=>x.ellipse(0,T,a*1.02,e,0,-.05,PI+.05));L(x,'#fff',h*.055-lw*.3,x=>x.ellipse(0,T,a*1.02,e,0,-.05,PI+.05))}
const aureola=(x,X,Y,w,t)=>{for(const[c,l]of[[INK,26],['#ffd42e',14],['#fff6c0',5]])L(x,c,l,x=>x.ellipse(X,Y+sin(t*4)*4,w,w*.27,0,0,TAU))};
const rayos=(x,X,Y,r,t,n=12,c='rgba(255,236,140,.55)')=>{const g=x.createRadialGradient(X,Y,20,X,Y,r);g.addColorStop(0,c);g.addColorStop(1,'rgba(255,236,140,0)');x.fillStyle=g;for(let i=0;i<n;i++){const a=t*.5+i/n*TAU,d=TAU/n*.26;x.beginPath();x.moveTo(X,Y);x.lineTo(X+cos(a-d)*r,Y+sin(a-d)*r);x.lineTo(X+cos(a+d)*r,Y+sin(a+d)*r);x.fill()}};
const vasorojo={cam:q=>q.arg=='brindis'?{x:960,y:540,z:1}:q.arg=='da'?{x:1150,y:590,z:1.34}:{x:1260,y:590,z:1.5},
 mueve(V,C){const t=C.ta,a=C.arg;if(a=='brindis'){const g=.95;for(const k in V){V[k].mira=[clamp((960-V[k].x)/400,-1,1),-.85];const d=t-g;if(d>0)V[k].y-=abs(sin(d*8))*30*Math.exp(-d*1.8)}return}
  esconde(V,'es','gb','it');if(a=='da'){V.us.x=800;V.de.x=1500;V.us.rot+=sin(seg(t,.1,.7)*PI)*.13;V.us.mira=[.9,.1];V.de.mira=[-.8,.1];const d=t-.72;V.de.y-=d>0?abs(sin(d*9))*26:0;if(d>-.3)V.de.rot+=-.06}
  else if(a=='tiene'){V.us.oculta=true;V.de.x=1330;V.de.rot+=sin(C.ta*3.6)*.1;V.de.mira=[-.35,.9]}else{V.us.oculta=true;V.de.x=1490;V.de.mira=[-.95,-.25];V.de.x-=26*eo(seg(t,.5,1.2))}},
 f0(x,C){const t=C.ta,a=C.arg;if(a=='brindis'&&t>.95)rayos(x,960,215,700*eo(seg(t,.95,1.25)),C.T,16,'rgba(255,240,150,.75)');if(a==''){const X=1040,Y=570;rayos(x,X,Y,lerp(100,620,eo(seg(t,.05,.5))),C.T,12);halo(x,X,Y,330,'rgba(255,250,200,.95)','rgba(255,240,160,0)')}
  if(a=='tiene'){// haz de proyector + cinta de cine
   AL(x,.55,()=>{x.fillStyle=grad(x,700,200,1400,700,'rgba(255,250,210,.9)','rgba(255,250,210,.15)');x.beginPath();x.moveTo(560,120);x.lineTo(1120,880);x.lineTo(1640,800);x.lineTo(600,90);x.fill()});
   const q=eo(seg(t,0,.5)),P=i=>{const u=i/26;return[lerp(700,1960,u),470-210*sin(u*PI)*q+sin(u*9+t*2.4)*34]};const I=[],D=[];for(let i=0;i<=26;i++){const[a,b]=P(i);I.push([a,b-62]);D.push([a,b+62])}S(x,'#2a2438',Po([...I,...D.reverse()]),{lw:9});for(let i=0;i<30;i++){const s=(i-((t*2)%1))*26/28;if(s<0||s>25.4)continue;const[a,b]=P(s),[a2,b2]=P(s+.5),g=Math.atan2(b2-b,a2-a);en(x,a,b,1,g,x=>{x.fillStyle='#fff';x.fillRect(-9,-54,18,14);x.fillRect(-9,40,18,14)});if(i%2==0){const[c,d]=P(min(26,s+.9));en(x,c,d,1,g,x=>S(x,['#ffd36b','#ff8fa5','#8fd0f2'][((i+Math.floor(t*2))>>1)%3],R(-35,-32,70,64,8),{lw:5,in:x=>{x.translate(0,4);rojo(x,44,t)}}))}}}},
 f1(x,C){const t=C.ta,a=C.arg;
  if(a==''){const u=seg(t,0,.45),X=1040,Y=lerp(60,585,back(u))+sin(C.T*3)*12;AL(x,1,()=>{en(x,X,Y,1,sin(C.T*2)*.07,x=>rojo(x,270,C.T))});if(t>.35)aureola(x,X,Y-205,92*pop(t,.35,.25),C.T);for(let i=0;i<9;i++){const q=(t*.9+i*.111)%1,g=i*2.4;brillo(x,X+cos(g)*(170+60*q),Y+sin(g)*(170+50*q),34*sin(q*PI),C.T,'#fff')}return}
  if(a=='da'){const A=C.pos('us'),B=C.pos('de'),u=seg(t,.12,.72),e=eio(u),x0=A.x+A.r*.98,y0=770,x1=B.x-B.r*1.2,y1=770;let X=lerp(x0,x1,e),Y=lerp(y0,y1,e)-sin(u*PI)*260,ro=u*TAU,k=pop(t,0,.2);if(u==1){X+=sin(t*30)*2;ro=.06*sin(t*7)}if(u>.05&&u<1)for(let i=1;i<6;i++){const v=max(0,u-i*.045),w=eio(v);AL(x,.34-.05*i,()=>S(x,'#ffe27a',Ci(lerp(x0,x1,w),lerp(y0,y1,w)-sin(v*PI)*260,62-i*7),{lw:0}))}en(x,X,Y,k,ro,x=>rojo(x,175,t));const d=t-.72;if(d>0){lineas(x,X,Y,125,125+120*eo(seg(d,0,.3)),12,1-seg(d,.15,.45),0,'#ffd42e',9);for(let i=0;i<5;i++){const q=(d*1.1+i*.2)%1;corazon(x,x1-40+i*60+sin(i*4+t*4)*18,540-q*190,24*sin(q*PI)+1,sin(t*4+i)*.3)}}return}
  if(a=='tiene'){const b=C.pos('de');en(x,b.x-b.r*.86+sin(t*3.6)*12,b.y+b.r*.46,1,-.16+sin(t*3.6)*.12,x=>{rojo(x,156,t,{})});
   // lagrimas que llenan el vaso
   for(let i=0;i<5;i++){const q=(t*1.5+i*.2)%1,X=b.x-b.r*(.78+.1*(i%2)),Y=lerp(b.y+b.r*.1,b.y+b.r*.2,q);if(q>.7)for(const s of[-1,1])S(x,'#7fd0ff',Ci(X+s*40*(q-.5),b.y-b.r*.05-60*(q-.7)*(1-q)*9,7*(1-q)+3),{lw:4})}
   for(let i=0;i<7;i++){const q=(t*.75+i*.143)%1,g=-PI/2+(i-3)*.42;corazon(x,b.x+cos(g)*(190+120*q),b.y+sin(g)*(190+140*q)+20,30*sin(q*PI)+1,sin(t*3+i)*.3)}return}
  const g=.95,K=['fr','it','us','de','gb'];K.forEach((k,i)=>{const b=C.pos(k),s=i*.05,p=pop(t,s,.25),u=eio(seg(t,.45+abs(i-2)*.03,g)),x0=b.x+(i<2?1:i>2?-1:1.02)*b.r*1.02,y0=b.y+30,x1=960+(i-2)*104,y1=245+abs(i-2)*-16+(i==2?34:0);const d=t-g,re=d>0?Math.exp(-d*4)*sin(d*18)*16:0;const X=lerp(x0,x1,u)+(i-2)*re*.7+(d>.25?sin(t*4+i)*5:0),Y=lerp(y0,y1,u)-sin(u*PI)*60-abs(re)*.5,ro=lerp(0,(2-i)*.13,u)+re*.006*(i-2);en(x,X,Y,p*lerp(1,1.12,u),ro,x=>rojo(x,158,t+i,{liq:1}))});
  const d=t-g;if(d>0){lineas(x,960,190,140+d*500,210+d*900,18,1-d*2.6,.1,'#fff',12);for(let i=0;i<26;i++){const r=rnd(i+40),a=-PI/2+(r()-.5)*2.3,v=560+r()*620,X=960+(i%5-2)*90+cos(a)*v*d,Y=170+sin(a)*v*d+1250*d*d;if(Y<880&&d<1.5)S(x,i%4?'#ff9a3c':'#ffd08a',El(X,Y,9+r()*9,12+r()*10,a),{lw:5})}for(let i=0;i<5;i++){const q=(d*.9+i*.2)%1;brillo(x,760+i*100,150-q*40+i%2*50,44*sin(q*PI),t,'#ffe27a',0)}txt(x,'CLINK!',1290,120,92*pop(d,0,.16)*(1-seg(d,.75,1)),{rot:.12,fill:'#ffd42e'})}}};

// ================= VENTANILLA
function descap(x,t,giro){// descapotable: origen suelo centro, largo 1300
 const f=x=>{x.moveTo(-640,-70);x.bezierCurveTo(-660,-130,-640,-150,-560,-158);x.lineTo(-410,-166);x.lineTo(470,-166);x.bezierCurveTo(560,-172,640,-160,648,-100);x.lineTo(644,-50);x.lineTo(-632,-50);x.closePath()};
 S(x,'#26c0c4',f,{lw:11,sd:[0,-20],in:x=>{x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.roundRect(-600,-142,1200,11,6);x.fill();x.fillStyle='#fff7e6';x.beginPath();x.roundRect(-700,-102,1400,20,0);x.fill();L(x,INK,5,x=>{x.moveTo(-700,-102);x.lineTo(700,-102);x.moveTo(-700,-82);x.lineTo(700,-82)})}});
 L(x,INK,7,x=>{for(const X of[-210,240]){x.moveTo(X,-162);x.lineTo(X+8,-54)}});for(const X of[-130,320])S(x,'#e9eef7',R(X,-134,62,15,7),{lw:6});
 S(x,'#fff7c8',El(-622,-112,17,25),{lw:8});S(x,'#ff4a5e',R(620,-134,24,42,8),{lw:7});S(x,'#dfe5ef',R(-668,-66,90,26,12),{lw:8});S(x,'#dfe5ef',R(580,-66,90,26,12),{lw:8});
 for(const X of[-430,420])en(x,X,-50,1,giro,x=>{S(x,'#3a3547',Ci(0,0,62),{lw:10});S(x,'#fff',Ci(0,0,43),{lw:6});S(x,'#dfe5ef',Ci(0,0,30),{lw:6,sd:[-6,-6]});for(let i=0;i<5;i++)L(x,INK,5,x=>{x.moveTo(0,0);x.lineTo(cos(i*TAU/5)*26,sin(i*TAU/5)*26)})})}
const IT=[
 x=>{S(x,'#fff3dc',x=>{x.moveTo(-70,-70);for(let i=0;i<6;i++)x.lineTo(-70+(i+.5)*140/6,i%2?-70:-84);x.lineTo(70,-70);x.lineTo(62,84);x.lineTo(-62,84);x.closePath()},{lw:9,sd:[-18,0],in:x=>{x.fillStyle='#e6304a';x.fillRect(-90,-30,180,46)}});S(x,'#ffb020',x=>{x.moveTo(-44,-4);x.bezierCurveTo(-44,-50,44,-50,44,-4);x.closePath()},{lw:7});S(x,'#58b94e',R(-50,-5,100,11,5),{lw:5});S(x,'#8a4a2a',R(-44,6,88,16,7),{lw:6});S(x,'#ffb020',R(-44,22,88,20,9),{lw:6})},
 x=>{S(x,'#fff',Po([[-52,-52],[52,-52],[38,86],[-38,86]]),{lw:9,sd:[-14,0],in:x=>{x.fillStyle='#8a5a38';x.fillRect(-60,-14,120,58);S(x,'#ffe1b0',El(0,15,15,21,.5),{lw:5})}});S(x,'#57391f',R(-62,-78,124,30,11),{lw:9})},
 x=>{for(let i=2;i>=0;i--)en(x,i*7-7,-i*26+26,1,(i-1)*.08,x=>{S(x,'#6fce7a',R(-88,-44,176,88,12),{lw:8,sd:[-8,-8]});S(x,null,R(-72,-30,144,60,8),{lw:4,st:'#2f8a45'});S(x,'#d8f5d4',Ci(0,0,25),{lw:5});txt(x,'$',0,2,40,{fill:'#1f7a3a',sw:0});S(x,'#fff3dc',R(50,-44,20,88,0),{lw:5})})},
 x=>{S(x,'#ff9a2e',R(-48,-44,96,128,16),{lw:9,sd:[-14,0]});S(x,'#fff',R(-48,-10,96,62,4),{lw:6});S(x,'#e6304a',x=>{x.rect(-9,-1,18,44);x.rect(-22,12,44,18)},{lw:0});S(x,'#fff',R(-58,-80,116,40,10),{lw:9,sd:[0,-9]});L(x,'rgba(23,18,31,.4)',4,x=>{for(let i=-3;i<4;i++){x.moveTo(i*14,-72);x.lineTo(i*14,-48)}})}];
function arco(x,t){for(const[c,w]of[[INK,40],['#fff',24]])L(x,c,w,x=>{x.moveTo(-120,170);x.lineTo(-120,-20);x.arc(0,-20,120,PI,0);x.lineTo(120,170)});const r=rnd(6);for(let i=0;i<17;i++){const u=i/16;let a,b;if(u<.24){a=-120;b=lerp(160,-20,u/.24)}else if(u>.76){a=120;b=lerp(-20,160,(u-.76)/.24)}else{const g=PI+PI*(u-.24)/.52;a=cos(g)*120;b=-20+sin(g)*120}a+=r()*14-7;if(i%2)S(x,'#5fbf4c',El(a,b,26,13,i),{lw:6});else{const z=22+r()*6;S(x,['#ff8fb5','#ffffff','#ff5d7c'][i%3],x=>{for(let k=0;k<5;k++){const g=k*TAU/5+t*.5;x.moveTo(a+cos(g)*z*.55+z*.55,b+sin(g)*z*.55);x.arc(a+cos(g)*z*.55,b+sin(g)*z*.55,z*.55,0,TAU)}},{lw:6});S(x,'#ffd42e',Ci(a,b,z*.36),{lw:4})}}
 en(x,0,46,1+.05*sin(t*6),sin(t*5)*.1,x=>{for(const q of[-1,1]){L(x,INK,20,x=>{x.arc(q*24,0,30,0,TAU)});L(x,'#ffd42e',10,x=>{x.arc(q*24,0,30,0,TAU)})}S(x,'#9fe4ff',Po([[-42,-46],[-24,-30],[-6,-46],[-14,-58],[-34,-58]]),{lw:6})})}
const COCHE=[['us',322,200],['de',726,172],['fr',1076,168]];
const ventanilla={cam:q=>({x:960,y:540,z:1}),
 mueve(V,C){const ci=C.arg=='cinta',u=ci?1:eo(seg(C.ts,0,.5)),dx=-1500*(1-u),b=sin(C.ts*17)*2.5,d=C.ts-.5,fr=d>0&&!ci?Math.exp(-d*5)*sin(d*14)*.08:0;for(const[k,X,r]of COCHE)if(V[k]){V[k].x=X+dx;V[k].r=r;V[k].y=796-r*.95+b;V[k].rot+=fr;V[k].mira=k=='us'?[.8,.1]:[.95,-.1]}if(ci){esconde(V,'de','fr');V.us.mira=[.35,-.1]}},
 f0(x,C){// local
  const t=C.ts,X=1440,ci=C.arg=='cinta';S(x,'#f7e3c4',R(X,60,700,830,0),{lw:12,in:x=>{x.fillStyle='rgba(190,110,60,.28)';for(let j=0;j<22;j++)for(let i=0;i<8;i++){if((i*7+j*5)%4<2){x.beginPath();x.roundRect(X+16+i*92+(j%2)*46,76+j*38,80,28,5);x.fill()}}x.fillStyle='#b8323f';x.fillRect(X,780,700,120);x.fillStyle='rgba(40,10,40,.16)';x.fillRect(X,60,26,840)}});L(x,INK,8,x=>{x.moveTo(X,780);x.lineTo(2100,780)});S(x,'#e6304a',R(X-36,20,800,70,16),{lw:12,sd:[0,-16]});
  // hueco
  S(x,'#3a2a4a',R(X+70,300,370,330,18),{lw:16,st:INK,in:x=>{x.fillStyle=grad(x,0,300,0,630,'#ffdf8a','#ffb65a');x.fillRect(X,280,500,400);for(let i=0;i<3;i++){S(x,'#c98a4b',R(X+90+i*120,350,92,14,4),{lw:5});for(let k=0;k<3;k++)S(x,['#e6304a','#fff','#37c26b'][(i+k)%3],R(X+96+i*120+k*29,318,23,32,5),{lw:4})}x.fillStyle='rgba(255,255,255,.35)';x.beginPath();x.moveTo(X+90,640);x.lineTo(X+200,290);x.lineTo(X+250,290);x.lineTo(X+140,640);x.fill()}});
  const ab=ci?1:eo(seg(t,.55,.85));S(x,'rgba(190,232,250,.55)',R(X+70+ab*200,300,185,330,10),{lw:11});L(x,'#fff',8,x=>{x.moveTo(X+100+ab*200,420);x.lineTo(X+140+ab*200,340)});
  // toldo
  for(let i=0;i<7;i++)S(x,i%2?'#fff':'#e6304a',x=>{const w=66,a=X+24+i*w,s=sin(t*3+i*.7)*4;x.moveTo(a+8,178);x.lineTo(a+w+8-4,178);x.lineTo(a+w-6,280+s);x.arc(a+w/2-6,280+s,w/2,0,PI);x.closePath()},{lw:9,sd:[0,-12]});S(x,'#b8323f',R(X+16,158,490,28,10),{lw:9});
  // neon
  const on=(t*3)%1<.86;en(x,X+255,104,1,0,x=>{if(on)halo(x,0,0,230,'rgba(90,255,220,.35)','rgba(90,255,220,0)');S(x,'#2a2147',R(-190,-42,380,84,20),{lw:10});txt(x,'PICK UP',0,2,62,{fill:on?'#8dffe6':'#4d7a86',stroke:on?'#12a58a':'#2a2147',sw:.12,sombra:false})});
  S(x,'#dfe5ef',R(X+36,622,440,40,12),{lw:11,sd:[0,-12]});
  const dx=ci?0:-1500*(1-eo(seg(t,0,.5)));en(x,690+dx,896,1,0,x=>{S(x,'#8f2f4a',x=>{x.moveTo(-430,-150);x.lineTo(-430,-215);x.quadraticCurveTo(-425,-250,-390,-250);x.lineTo(540,-250);x.quadraticCurveTo(575,-250,575,-215);x.lineTo(575,-150);x.closePath()},{lw:10,sd:[0,-14]})})},
 f1(x,C){const t=C.ts,ta=C.ta,ci=C.arg=='cinta',u=ci?1:eo(seg(t,0,.5)),dx=-1500*(1-u),X=1440;
  const pila=[[690,665,-.15,1],[850,690,.12,1],[1010,668,-.1,1],[1150,700,.16,1]];
  if(ci){const w=[/^Food/,/Coffee/,/Money/,/Medicine/,/Wedding/].map((r,i)=>pal(C,r,.3+i*.4)-.14);// primero lo ya caido
   for(let i=0;i<5;i++){const s=w[i],q=seg(C.t,s,s+.42);if(!q)continue;const P=i<4?pila[i]:[930,470,0,1],x0=1690,y0=520,e=q,XX=lerp(x0,P[0],e),YY=lerp(y0,P[1],e*e)-sin(e*PI)*(i<4?230:200),d=C.t-s-.42,sq=d>0?1-.28*Math.exp(-d*9)*cos(d*22):1,k=lerp(.5,i<4?1.18:1.45,eo(q));
    if(q<1)for(let j=1;j<5;j++){const e2=max(0,e-j*.07);AL(x,.5-.1*j,()=>S(x,'#ffe27a',Ci(lerp(x0,P[0],e2),lerp(y0,P[1],e2*e2)-sin(e2*PI)*(i<4?230:200),50-j*7),{lw:0}))}
    const empuja=i<4&&C.t>w[4]+.38?1:0;en(x,XX,YY+(i<4?78:170)*k,k*(2-sq),i<4?P[2]+(1-q)*4:(1-q)*.5+(d>0?sin(d*15)*.06*Math.exp(-d*3):0),x=>{x.translate(0,i<4?-78:-170);i<4?IT[i](x,t):arco(x,t)},k*sq);
    if(d>0&&d<.35)lineas(x,P[0],P[1],110*k,110*k+80*eo(d/.35),12,1-d/.35,i,'#ffd42e',9)}
   if(C.t>w[4]+.4)for(let i=0;i<14;i++){const q=((C.t-w[4])*.9+i*.071)%1,r=rnd(i);en(x,930+(r()-.5)*560,200+q*470,1,q*9+i,x=>S(x,['#ff8fb5','#fff','#ffd42e'][i%3],El(0,0,14,8),{lw:5}))}}
  else{// bolsa que sale en un brazo extensible
   const q=eo(seg(t,.85,1.35)),BXx=lerp(1700,1404,q),by=560+sin(t*3)*6;if(t>.8){for(const[c,w]of[[INK,26],['#aeb6c8',13]])L(x,c,w,x=>{const n=6;for(let i=0;i<=n;i++)x[i?'lineTo':'moveTo'](lerp(1720,BXx+70,i/n),by+80+(i%2?-1:1)*26*(1.3-q*.5))});S(x,'#dfe5ef',R(BXx-96,by+78,190,26,10),{lw:9});const d=t-1.3;en(x,BXx,by+80,1.02,(d>0?sin(d*13)*.14*Math.exp(-d*3):-.08),x=>{x.translate(0,-84);IT[0](x,t)});for(let i=0;i<3;i++){const z=(t*.8+i*.33)%1;AL(x,sin(z*PI)*.9,()=>L(x,'#fff',10,x=>{const X=BXx-34+i*34,Y=by-60-z*90;x.moveTo(X,Y+44);x.bezierCurveTo(X-20,Y+24,X+20,Y+12,X,Y-10)}))}
    if(t>2)for(let i=0;i<6;i++){const z=((t-2)*.9+i*.16)%1;brillo(x,BXx+cos(i*1.05)*150,by+sin(i*1.05)*130,32*sin(z*PI),t,'#fff6b8')}}}
  en(x,690+dx,896+(t>.5?0:sin(t*40)*3),1,!ci&&t>.45?sin((t-.45)*14)*.012*Math.exp(-(t-.45)*4):0,x=>descap(x,t,dx*.016));if(!ci&&t>.4)polvo(x,1180,900,t-.4,160,7,'#fff',.8);if(!ci&&t<.5)for(let i=0;i<5;i++)L(x,'#fff',9,x=>{x.moveTo(40+dx-i%2*90,500+i*80);x.lineTo(40+dx-360,500+i*80)})}};

// ================= TORRE DE LAS VEGAS (a media escala)
const TX0=930,TB=852;
function torreV(x,t,k){// origen base centro, alto 640
 const W=v=>{const h=v;return 168*Math.pow(1-h,2.1)+13},on=i=>((t*6+i)%3)<1.6,neo=['#ff4fd8','#39e6ff','#ffe14a'];
 const lado=(x,a,b)=>{for(let i=0;i<=12;i++){const v=lerp(a,b,i/12);x[i?'lineTo':'moveTo'](-W(v),-v*600)}for(let i=12;i>=0;i--){const v=lerp(a,b,i/12);x.lineTo(W(v),-v*600)}x.closePath()};
 halo(x,0,-330,440,'rgba(255,80,220,.35)','rgba(255,80,220,0)');
 S(x,'#8a5fd6',x=>lado(x,0,1),{lw:11,sd:[-10,0],in:x=>{x.lineWidth=5;x.strokeStyle='#4a2f96';for(let j=0;j<22;j++){const v=j/22,u=(j+1)/22,a=W(v),b=W(u);x.beginPath();x.moveTo(-a,-v*600);x.lineTo(b,-u*600);x.moveTo(a,-v*600);x.lineTo(-b,-u*600);x.moveTo(-a,-v*600);x.lineTo(a,-v*600);x.stroke()}}});
 // arco y hueco central
 S(x,'#2c1d5e',x=>{x.moveTo(-96,2);x.bezierCurveTo(-92,-112,92,-112,96,2);x.closePath()},{lw:10});
 // tubos de neon
 for(const q of[-1,1]){const c=neo[Math.floor(t*4)%3];for(const[col,w]of[[c,20],['#fff',6]])AL(x,w>10?.75:1,()=>L(x,col,w,x=>{for(let i=0;i<=18;i++){const v=i/18*.97;x[i?'lineTo':'moveTo'](q*(W(v)+4),-v*600)}}))}
 {const c=neo[(Math.floor(t*4)+1)%3];AL(x,.8,()=>L(x,c,18,x=>{x.moveTo(-96,0);x.bezierCurveTo(-92,-112,92,-112,96,0)}));L(x,'#fff',5,x=>{x.moveTo(-96,0);x.bezierCurveTo(-92,-112,92,-112,96,0)})}
 // plantas con bombillas
 for(const[v,w,h,n]of[[.235,132,30,7],[.49,72,26,5],[.93,38,26,3]]){S(x,'#ffb020',R(-w,-v*600-h/2,2*w,h,9),{lw:9,sd:[0,-8]});for(let i=0;i<n;i++){const X=lerp(-w+16,w-16,n>1?i/(n-1):.5),o=on(i+v*10);if(o)halo(x,X,-v*600,34,'rgba(255,250,180,.95)','rgba(255,250,180,0)');S(x,o?'#fffbe0':'#c26a1c',Ci(X,-v*600,8),{lw:4})}}
 // estrella
 L(x,INK,12,x=>{x.moveTo(0,-600);x.lineTo(0,-640)});halo(x,0,-660,120,'rgba(255,225,74,.8)','rgba(255,225,74,0)');S(x,'#ffe14a',Es(0,-662,44,.46,sin(t*3)*.3),{lw:9,sd:[-6,-6]})}
const torrevegas={cam:()=>({x:960,y:540,z:1}),mueve(V,C){const q=eo(seg(C.ts,0,.3));V.us.x-=118*q;V.fr.x+=128*q;const t=C.ts;V.fr.mira=[-.95,t<.35?0:sin((t-.35)*5.4)*-.95];V.us.mira=[.8,-.3]},
 f0(x,C){const t=C.ts,u=seg(t,0,.3),d=t-.24,sq=d>0?1+.16*Math.exp(-d*7)*cos(d*20):1;
  sombra(x,TX0,856,300,30,.4);const esc=.98;
  // montaña rusa: via en rizo alrededor
  const V=v=>{// 0..1
   if(v<.3){const q=v/.3;return[lerp(560,760,q),lerp(430,720,eio(q)),0]}if(v<.72){const q=(v-.3)/.42,a=PI/2-q*TAU*1;return[TX0+cos(a+PI*0)*250*(1),500+sin(a)*205,q<.5?1:-1]}const q=(v-.72)/.28;return[lerp(TX0,1330,q),lerp(705,330,eio(q)),0]};
  const via=(a,b,pas)=>{for(const[c,w]of[[INK,24],['#ff4a6a',13]])L(x,c,w,x=>{for(let i=0;i<=40;i++){const p=V(lerp(a,b,i/40));x[i?'lineTo':'moveTo'](p[0],p[1])}})};
  const ap=eo(seg(t,.1,.45));AL(x,ap,()=>{for(const X of[690,1180]){const v=X<900?(X-560)/200*.3:.72+(X-TX0)/400*.28;L(x,INK,16,x=>{const p=V(v);x.moveTo(p[0],p[1]);x.lineTo(p[0],834)});L(x,'#fff',7,x=>{const p=V(v);x.moveTo(p[0],p[1]);x.lineTo(p[0],834)})}via(.3,.52)});
  const tren=del=>{for(let i=0;i<4;i++){const v=((t*.62+.12-i*.028)%1+1)%1;const p=V(v),p2=V(min(1,v+.008)),atr=v>.3&&v<.51;if(atr!=del)continue;const g=Math.atan2(p2[1]-p[1],p2[0]-p[0]);en(x,p[0],p[1],ap,g,x=>{S(x,['#ffd42e','#38b6ff','#37c26b','#ff8a2e'][i],R(-27,-40,54,34,10),{lw:7,sd:[0,-7]});S(x,'#fff',Ci(0,-48,10),{lw:5})})}};tren(true);
  en(x,TX0,TB-(1-u*u)*900,esc*(2-sq),d>0?sin(d*17)*.03*Math.exp(-d*4):0,x=>torreV(x,t),esc*sq);
  AL(x,ap,()=>{via(.505,1);via(0,.305)});tren(false);
  if(d>0)polvo(x,TX0,856,d,260,11,'#c9b6ff',1.2);
  // letrero
  const on=(t*4)%1<.8;en(x,1290,215,pop(t,.3,.25),.08+sin(t*3)*.02,x=>{S(x,'#3a1d6e',R(-135,-62,270,124,26),{lw:11});for(let i=0;i<18;i++){const P=i<7?[-118+i*39.3,-48]:i<9?[118,-48+(i-6)*32]:i<16?[118-(i-9)*39.3,48]:[-118,48-(i-15)*32];S(x,(i+Math.floor(t*9))%2?'#fff6b0':'#c2571c',Ci(P[0],P[1],6.5),{lw:3})}txt(x,'OOH LÀ!',0,2,50,{fill:on?'#ff8df0':'#a05aa8',stroke:'#5a0f6a',sw:.14,sombra:false})});
  // regla: la mitad
  const m=eo(seg(t,.35,.75));if(m){const X=TX0-205,h=640*esc*m,y=850;S(x,'#ffd42e',R(X-17,y-h,34,h,5),{lw:7,in:x=>{for(let i=0;i<32;i++)L(x,INK,4,x=>{x.moveTo(X+17,y-i*20);x.lineTo(X+(i%5?4:-8),y-i*20)})}});en(x,X-4,y-h-44,pop(t,.68,.22),-.06,x=>{S(x,'#ff4a5e',R(-78,-40,156,80,20),{lw:9,sd:[0,-9]});txt(x,'50%',0,2,58,{sw:.14})})}}};

// ================= KEVIN, el tornado mascota
function cuboAm(x,h,t,tapa=0){// origen base
 const w=h*.34;for(const X of[-w*.62])S(x,'#3a3547',Ci(X,-h*.07,h*.085),{lw:h*.03});
 S(x,'#ffce1f',Po([[-w,-h*.78],[w,-h*.78],[w*.8,-h*.02],[-w*.8,-h*.02]]),{lw:h*.042,sd:[-h*.07,0]});
 x.save();x.translate(0,-h*.4);for(let i=0;i<3;i++){x.save();x.rotate(i*TAU/3);L(x,'#fff',h*.055,x=>{x.moveTo(-h*.085,-h*.115);x.lineTo(h*.045,-h*.115)});S(x,'#fff',Po([[h*.04,-h*.165],[h*.115,-h*.1],[h*.03,-h*.06]]),{lw:0});x.restore()}x.restore();
 for(const q of[-1,1]){S(x,'#fff',El(q*w*.4,-h*.66,h*.055,h*.062),{lw:h*.022});S(x,INK,Ci(q*w*.4+sin(t*9)*h*.012,-h*.655,h*.027),{lw:0})}
 en(x,-w*1.05,-h*.8,1,-tapa,x=>{S(x,'#e0aa10',x=>{x.moveTo(0,0);x.lineTo(w*2.1,0);x.lineTo(w*2.02,-h*.09);x.quadraticCurveTo(w,-h*.15,w*.08,-h*.09);x.closePath()},{lw:h*.042,sd:[0,-h*.03]})})}
/** origen: punta en el suelo. H alto. o:{mx,my mirada, boca:'lengua'|'muerde'|'o', sit 0..1, lean, feliz 0..1, chapa, cola} */
function kev(x,X,Y,H,t,o={}){const{sit=0,lean=0,mx=0,my=0,boca='lengua',feliz=0,lam=1}=o;
 const hh=H*(1-.2*sit),W=v=>H*((.385+.04*sit)*Math.pow(1-v,1.28)+.05+.07*sit*sin(v*PI)),xc=v=>sin(t*4.3-v*4.2)*H*.035*(.25+v)*(1-.5*sit)-lean*H*.5*Math.pow(v,1.4)+lean*H*.16,yv=v=>-hh*(1-v);
 x.save();x.translate(X,Y);
 // remolino de polvo de la punta, detras
 const po=del=>{for(let i=0;i<9;i++){const a=t*5+i*TAU/9;if((sin(a)>0)!=del)continue;const z=H*(.052+.014*sin(t*9+i*2));S(x,'#e9dcc6',Ci(xc(1)+cos(a)*H*(.17+.06*sit),-H*.02+sin(a)*H*.035,z),{lw:H*.014,sd:[-z*.3,-z*.3]})}};
 x.save();x.globalAlpha*=.3;x.fillStyle='#0a0618';x.beginPath();x.ellipse(xc(1),H*.03,H*.3,H*.04,0,0,TAU);x.fill();x.restore();po(false);
 // cola de viento
 const cf=10+9*feliz,ca=sin(t*cf)*(.28+.3*feliz),vx=xc(.86)+W(.86)*.5,vy=yv(.86);x.save();x.translate(vx,vy);x.rotate(ca-.12);for(const[c,w]of[[INK,.105],['#a9b8d4',.066],['#eaf1fc',.02]])L(x,c,H*w,x=>{x.moveTo(0,0);x.bezierCurveTo(H*.14,H*.05,H*.27,-H*.01,H*.27,-H*.12);x.bezierCurveTo(H*.27,-H*.23,H*.12,-H*.23,H*.13,-H*.13);x.bezierCurveTo(H*.14,-H*.08,H*.2,-H*.09,H*.2,-H*.13)});x.restore();
 // restos que orbitan
 const rs=del=>{for(let i=0;i<7;i++){const r=rnd(i*13+2),v=.25+r()*.55,a=t*(3+r()*1.5)+r()*TAU;if((sin(a)>0)!=del)continue;const R0=W(v)+H*.1,k=H/420*(sin(a)>0?1:.75);en(x,xc(v)+cos(a)*R0,yv(v)+sin(a)*H*.05,k,a*2+i,x=>{[x=>{S(x,'#6fce5a',x=>{x.moveTo(-20,0);x.quadraticCurveTo(0,-20,20,0);x.quadraticCurveTo(0,20,-20,0)},{lw:6})},x=>S(x,'#c98a4b',R(-26,-7,52,14,3),{lw:6}),x=>S(x,'#ffce1f',Ci(0,0,8),{lw:5})][i%3](x)})}};rs(false);
 // orejas de nube
 for(const q of[-1,1])en(x,xc(.1)+q*W(.08)*.9,yv(.03),1.12,q*(.95+sin(t*8+q)*.18-feliz*.3)+lean*.6,x=>S(x,'#8fa0c2',x=>{x.moveTo(-H*.05,H*.03);x.bezierCurveTo(-H*.1,-H*.1,-H*.04,-H*.19,q*H*.03,-H*.18);x.bezierCurveTo(H*.1,-H*.17,H*.1,-H*.03,H*.055,H*.04);x.closePath()},{lw:H*.022,sd:[-H*.02,-H*.015]}));
 // cuerpo
 const n=7,cu=x=>{const P=i=>i/n*.96;x.moveTo(xc(0)-W(0)*.93,yv(0)+H*.01);for(let i=0;i<n;i++){const a=P(i),b=P(i+1),m=(a+b)/2;x.quadraticCurveTo(xc(m)-W(m)*1.2,yv(m),xc(b)-W(b)*.93,yv(b))}x.quadraticCurveTo(xc(1),H*.035,xc(.96)+W(.96)*.93,yv(.96));for(let i=n;i>0;i--){const a=P(i),b=P(i-1),m=(a+b)/2;x.quadraticCurveTo(xc(m)+W(m)*1.2,yv(m),xc(b)+W(b)*.93,yv(b)+(i==1?H*.01:0))}
  // copete de nube
  const w=W(0)*.93,c=xc(0),y=yv(0),K=[1,.52,.0,-.52,-1],yk=[.01,-.05,-.075,-.05,.01];for(let i=0;i<4;i++){const a=c+w*K[i],b=c+w*K[i+1],h=H*[.13,.19,.19,.13][i]*(1+.13*sin(t*6+i*1.7));x.bezierCurveTo(a+w*[.3,.1,0,-.05][i],y+H*yk[i]-h,b+w*[.05,0,-.1,-.3][i],y+H*yk[i+1]-h,b,y+H*yk[i+1])}x.closePath()};
 S(x,'#a3b2cf',cu,{lw:H*.026,sd:[-H*.05,-H*.015],sc:'rgba(40,40,110,.26)',in:x=>{x.fillStyle=grad(x,0,-hh*1.1,0,0,'#cfdbee',[.45,'#a5b5d3'],'#6f80a8');x.fillRect(-H,-H*1.3,2*H,1.4*H);
   for(let i=1;i<n;i++){const v=i/n*.96,w=W(v)*1.05;L(x,'rgba(52,62,112,.55)',H*.019,x=>x.ellipse(xc(v),yv(v)-w*.2,w,w*.3,0,.12,PI-.12))}
   for(let i=0;i<12;i++){const v=(i+.5)/12*.95,w=W(v)*.97,a=(t*6.5+i*1.9)%TAU-.5;const a0=max(.05,a-.55),a1=min(PI-.05,a+.25);if(a1>a0&&!(v>.14&&v<.5&&1))L(x,i%3?'rgba(255,255,255,.85)':'rgba(70,82,132,.6)',H*.017,x=>x.ellipse(xc(v),yv(v)-w*.16,w,w*.3,0,PI-a1,PI-a0))}
   for(const q of[-1,1])L(x,'rgba(255,255,255,.7)',H*.016,x=>x.ellipse(xc(.03),yv(.06),W(0)*.9,H*.05,0,q<0?2.5:.25,q<0?2.95:.5))}});
 const an=()=>{for(const[v,f,sp]of[[.10,1.34,5.2],[.44,1.75,6.1],[.74,2.3,7]]){const w=W(v)*f,a=(t*sp+v*9)%TAU,h=w*.24;for(const[c,l]of[[INK,.034],['#f4f9ff',.016]])L(x,c,H*l,x=>{let z=0;for(let i=0;i<=22;i++){const g=a+i*.1;if(abs(cos(g))<(v<.2?.8:v<.5?.86:.9)){z=0;continue}const X=xc(v)+cos(g)*w,Y=yv(v)+sin(g)*h;x[z?'lineTo':'moveTo'](X,Y);z=1}})}};
 // cara
 const cx=xc(.24)+mx*H*.03,cy=yv(.235),bl=((t+.7)%2.7)<.13,ey=H*.082;
 for(const q of[-1,1]){const ex=cx+q*H*.118;x.fillStyle='rgba(255,110,140,.42)';x.beginPath();x.ellipse(cx+q*H*.215,cy+H*.085,H*.045,H*.028,0,0,TAU);x.fill();
  if(bl||feliz>.8){L(x,INK,H*.028,x=>{const s=feliz>.8?-1:1;x.moveTo(ex-ey*.85,cy);x.quadraticCurveTo(ex,cy+s*ey*.95,ex+ey*.85,cy)});continue}
  S(x,'#fff',El(ex,cy,ey,ey*1.24),{lw:H*.022});const px=ex+mx*ey*.4-q*ey*.08,py=cy+my*ey*.5+ey*.08;S(x,'#2a2147',El(px,py,ey*.63,ey*.76),{lw:0});S(x,'#fff',El(px-ey*.2,py-ey*.28,ey*.24,ey*.28),{lw:0});S(x,'#fff',Ci(px+ey*.22,py+ey*.28,ey*.11),{lw:0})}
 for(const q of[-1,1])L(x,INK,H*.022,x=>{const b=sin(t*3+q)*H*.006+(boca=='muerde'?H*.03:0);x.moveTo(cx+q*H*.06,cy-ey*1.62+b);x.quadraticCurveTo(cx+q*H*.12,cy-ey*2.02+(boca=='muerde'?H*.02:0),cx+q*H*.18,cy-ey*1.6-b)});
 // morro y boca
 const my0=cy+H*.118,mw=H*.105;
 if(boca=='muerde'){L(x,INK,H*.026,x=>{x.moveTo(cx-mw*1.3,my0+H*.0);x.quadraticCurveTo(cx,my0+H*.05,cx+mw*1.3,my0)});o.presa&&en(x,cx,my0+H*.285,1,sin(t*17)*.13,o.presa);for(const q of[-.55,0,.55])S(x,'#fff',Po([[cx+q*mw*1.5-H*.02,my0+H*.012],[cx+q*mw*1.5+H*.02,my0+H*.012],[cx+q*mw*1.5,my0+H*.055]]),{lw:H*.014})}
 else if(boca=='o'){S(x,'#5a0f22',El(cx,my0+H*.055,mw*.62,H*.066),{lw:H*.022})}
 else{const le=sin(t*9)*.28,ab=H*(.085+.014*sin(t*11));const m=x=>{x.moveTo(cx-mw,my0);x.quadraticCurveTo(cx,my0+H*.035,cx+mw,my0);x.bezierCurveTo(cx+mw,my0+ab*1.35,cx-mw,my0+ab*1.35,cx-mw,my0);x.closePath()};S(x,'#5a0f22',m,{lw:H*.022,in:x=>{x.fillStyle='#fff';x.fillRect(cx-mw,my0-H*.01,mw*2,H*.036)}});
  en(x,cx+mw*.42,my0+ab*.5,1,-.35+le,x=>S(x,'#ff7f98',x=>{const l=H*.145*lam;x.moveTo(-H*.036,0);x.lineTo(-H*.042,l*.7);x.bezierCurveTo(-H*.045,l*1.15,H*.045,l*1.15,H*.042,l*.7);x.lineTo(H*.036,0);x.closePath()},{lw:H*.02,sd:[-H*.012,0],in:x=>L(x,'rgba(170,30,70,.6)',H*.012,x=>{x.moveTo(0,0);x.lineTo(0,H*.09*lam)})}))}
 S(x,'#2a2147',x=>{x.moveTo(cx-H*.038,cy+H*.073);x.bezierCurveTo(cx-H*.02,cy+H*.055,cx+H*.02,cy+H*.055,cx+H*.038,cy+H*.073);x.bezierCurveTo(cx+H*.03,cy+H*.105,cx-H*.03,cy+H*.105,cx-H*.038,cy+H*.073)},{lw:H*.012});S(x,'rgba(255,255,255,.8)',El(cx-H*.012,cy+H*.073,H*.012,H*.007),{lw:0});
 // collar con chapa
 const cv=.565,w=W(cv)*1.06;for(const[c,l]of[[INK,.082],['#e6304a',.05]])L(x,c,H*l,x=>x.ellipse(xc(cv),yv(cv)-w*.18,w,w*.34,0,.02,PI-.02));for(let i=0;i<5;i++){const a=.35+i*(PI-.7)/4;if(i!=2)S(x,'#ffd42e',Ci(xc(cv)+cos(a)*w,yv(cv)-w*.18+sin(a)*w*.34,H*.013),{lw:H*.008})}
 en(x,xc(cv),yv(cv)+w*.2,1,sin(t*5.2)*.13-lean*.6,x=>{const a=H*.135,b=H*.052,y=H*.07;L(x,INK,H*.014,x=>x.arc(0,H*.008,H*.016,0,TAU));const hu=x=>{x.moveTo(-a*.72,y-b);x.lineTo(a*.72,y-b);x.arc(a*.9,y-b*.72,b*.72,-PI*.85,PI*.42);x.arc(a*.9,y+b*.72,b*.72,-PI*.42,PI*.85);x.lineTo(-a*.72,y+b);x.arc(-a*.9,y+b*.72,b*.72,PI*.15,PI*1.42);x.arc(-a*.9,y-b*.72,b*.72,PI*.58,PI*1.85);x.closePath()};S(x,'#ffd42e',hu,{lw:H*.018,sd:[-H*.01,-H*.012],sc:'rgba(170,80,0,.4)'});txt(x,'KEVIN',0,y+H*.003,H*.068,{fill:INK,sw:0})});
 an();rs(true);po(true);
 x.restore()}
const kevin={cam:q=>q.arg=='lejos'&&q.k=='c'?{x:1130,y:520,z:1.3}:{x:960,y:540,z:1},
 // posicion de Kevin en cada plano: [x,y,H,mirada,lean,delante]
 pos(C){const t=C.ta,T=C.T;if(C.arg=='lejos'){if(C.p.k=='c'){const q=eo(seg(C.t,0,.35));return{X:1500-60*(1-q)+sin(T*2)*10,Y:850,H:560,mx:-.75,my:.15,lean:.03,fe:C.t>.9?1:.4}}
   const u=seg(t,0,C.d),X=lerp(1250,1190,eio(u))+sin(t*2.2)*34;return{X,Y:585-abs(sin(t*7.5))*22,H:lerp(300,370,u),mx:-.3+sin(t*2)*.4,my:.2,lean:sin(t*2.2)*.14,fe:.5}}
  if(C.arg=='cerca'){const d=C.d,k=[[0,1480,-.3],[.6,1226,0],[1.5,1226,0],[2.05,700,0],[2.9,700,0],[3.4,1226,0],[9,1226,0]].map(q=>[q[0]*min(1,d/4.6),q[1]]);let i=0;while(i<k.length-2&&t>k[i+1][0])i++;const q=eio(seg(t,k[i][0],k[i+1][0])),X=lerp(k[i][1],k[i+1][1],q),mv=sin(q*PI)*(k[i+1][1]-k[i][1])/526;return{X:X+sin(T*3)*6,Y:842-abs(mv)*60-(mv?abs(sin(t*14))*14:0),H:628,mx:X>960?-.8:.8,my:.35,lean:-mv*.34,fe:mv?0:.5+.5*(i==4||i==5),mv}}
  if(C.arg=='roba'){const a=-PI*.5+t*4.6,X=960+cos(a)*640,Y=588+sin(a)*50;return{X,Y,H:456+sin(a)*44,mx:-sin(a)*.9,my:.1,lean:sin(a)*.26,fe:0,muerde:1,a}}
  const s=pal(C,/^Good/,C.d*.66)-.42,tt=C.t,q=eo(seg(tt,0,.4)),si=back(seg(tt,s+.28,s+.6));return{X:lerp(760,1192,q),Y:846,H:632*(1+(tt<s&&tt>s-.3?.05*sin((tt-s+.3)/.3*PI):0)),mx:tt<s?-.75:.35,my:.25,lean:(1-q)*-.3,fe:tt>s+.6?1:0,muerde:tt<s,sit:si,s}},
 mueve(V,C){const K=this.pos(C),t=C.t,T=C.T;for(const k in V){if(!(C.arg=='lejos'&&k=='us'&&C.p.k!='c')){V[k].mira=[clamp((K.X-V[k].x)/380,-1,1),-.55]}}
  if(C.arg=='lejos'&&C.p.k=='c'){esconde(V,'de','it');V.us.mira=C.t>.25&&C.t<.8?[.9,-.1]:[.2,0]}
  if(C.arg=='cerca'){const q=eo(seg(C.ta,.1,.5));Pon(V,'es',{x:V.es.x-96*q});Pon(V,'gb',{x:V.gb.x-36*q});Pon(V,'de',{x:V.de.x+84*q});V.us.x-=34*q*clamp((K.X-963)/263,-1,1);Pon(V,'it',{x:V.it.x+30*q});for(const k of['es','gb'])V[k].rot-=.09*seg(700+300-K.X,0,300);for(const k of['de','it'])V[k].rot+=.09*seg(K.X,900,1200)}
  if(C.arg=='roba'){for(const k in V){V[k].sy*=.87;V[k].sx*=1.05;const d=abs(V[k].x-K.X);if(d<260){V[k].rot+=(1-d/260)*.16*(sin(K.a)>0?-1:1);V[k].y-=(1-d/260)*24}}}
  if(C.arg=='suelta'){V.es.x-=40;V.us.x-=84;V.gb.x-=20;V.de.x+=130;V.it.x+=64;V.us.mira=[.9,-.35];const d=t-K.s-.36;V.de.mira=d>-.2?[-.9,.35]:[-.8,-.5];if(d>0)V.de.y-=abs(sin(d*9))*34*Math.exp(-d)}},
 f0(x,C){const K=this.pos(C),T=C.T,t=C.ta;
  if(C.arg=='cerca'){// sus primos, al fondo
   for(let i=0;i<5;i++){const k=pop(t,1.1+i*.3,.3);if(k)kev(x,[90,410,1010,1560,1850][i]+sin(T*1.5+i*2)*26,[560,500,350,480,540][i]-abs(sin(T*5+i))*10,[170,140,110,150,175][i]*k,T+i*1.7,{mx:sin(T+i),fe:0})}}
  if(C.arg=='roba'){for(let i=0;i<14;i++){const a=K.a-.2-i*.085,X=960+cos(a)*640,Y=588+sin(a)*50;const z=(40-i*2.4);if(z>6)AL(x,.9-i*.05,()=>S(x,'#efe4d2',Ci(X,Y-12-i*4,z),{lw:6,sd:[-z*.3,-z*.3]}))}}
  else if(K.mv){for(let i=1;i<6;i++){const X=K.X-K.mv*i*62;S(x,'#efe4d2',Ci(X,K.Y-10-i*6,38-i*5),{lw:6,sd:[-10,-10]})}}
  kev(x,K.X,K.Y,K.H,T,{mx:K.mx,my:K.my,lean:K.lean,feliz:K.fe||0,sit:K.sit||0,boca:K.muerde?'muerde':'lengua',presa:x=>cuboAm(x,K.H*.33,T,.25+.2*sin(T*17))});
  if(C.arg=='lejos'&&C.p.k=='w'){for(let i=0;i<3;i++){const q=(t*1.3+i*.33)%1;AL(x,1-q,()=>L(x,'#fff',7,x=>x.ellipse(K.X,K.Y-K.H*.45,K.H*(.45+q*.4),K.H*(.12+q*.1),0,PI*.1+t*4,PI*.7+t*4)))}}},
 f1(x,C){const K=this.pos(C),T=C.T,t=C.t;
  if(C.arg=='cerca'&&K.fe>.8||C.arg=='lejos'&&C.p.k=='c')for(let i=0;i<4;i++){const q=(T*.8+i*.25)%1;corazon(x,K.X+(i-1.5)*80+sin(T*4+i)*14,K.Y-K.H*1.02-q*110+40,32*sin(q*PI)+1,sin(T*4+i)*.3)}
  if(C.arg=='roba')for(let i=0;i<9;i++){const q=(C.ta*1.2+i*.11)%1,r=rnd(i+20),a=K.a-.5-q;en(x,960+cos(a)*(560+r()*200),420+sin(a)*90-120*sin(q*PI)*r(),.62*sin(q*PI),q*12,cosas[i%4])}
  if(C.arg=='suelta'){const u=seg(t,K.s,K.s+.36),b=C.pos('de'),x1=1352,y1=872;if(u>0){const X=lerp(1192,x1,u),Y=lerp(600,y1,u*u)-sin(u*PI)*120,d=t-K.s-.36,sq=d>0?1-.3*Math.exp(-d*8)*cos(d*21):1;if(u<1)for(let i=1;i<5;i++)AL(x,.4,()=>S(x,'#9fe0ff',Ci(X-i*26,Y-60+i*4,16-i*2),{lw:4}));en(x,X,Y,2-sq,u<1?(1-u)*-5:sin(d*14)*.09*Math.exp(-d*3),x=>cuboAm(x,188,T,d>0?.7*abs(sin(d*11))*Math.exp(-d*3):.5),sq);if(d>0){polvo(x,x1,876,d,120,7,'#efe4d2',.9);// babas
     for(const[a,l]of[[-34,40],[22,58]])S(x,'#aee6ff',x=>{const h=l*(.6+.4*eo(seg(d,.1,.9)));x.moveTo(x1+a-9,y1-150);x.lineTo(x1+a-7,y1-150+h);x.arc(x1+a,y1-150+h,9,PI,0,true);x.lineTo(x1+a+9,y1-150);x.closePath()},{lw:5});
     for(let i=0;i<4;i++){const q=(d*.9+i*.25)%1;corazon(x,K.X+(i-1.5)*70+sin(T*4+i)*14,K.Y-540-q*110+40,32*sin(q*PI)+1,sin(T*4+i)*.3)}}}}}};

// ================= ATARDECER (sin dibujar el cañon)
const SOL=[1500,300];
const atardecer={f0(x,C){// luz detras, rayos, aguila y sombras largas
  const T=C.T;x.save();x.globalCompositeOperation='multiply';x.fillStyle=grad(x,0,0,0,1080,'#ffc08a','#ffb27a','#c98aa0');AL(x,.55,()=>x.fillRect(-400,-300,2720,1700));x.restore();
  x.save();x.globalCompositeOperation='screen';const s=1+.03*sin(T*1.3);halo(x,...SOL,900*s,'rgba(255,190,90,.95)','rgba(255,120,60,0)');halo(x,...SOL,330*s,'rgba(255,244,200,1)','rgba(255,210,120,0)');
  for(let i=0;i<9;i++){const a=PI*.62+i*.19+sin(T*.35+i*1.7)*.05,d=.035+.022*sin(i*2.1+T*.6);const g=x.createRadialGradient(...SOL,100,...SOL,1700);g.addColorStop(0,`rgba(255,226,150,${.42+.14*sin(T*.9+i*2)})`);g.addColorStop(1,'rgba(255,170,90,0)');x.fillStyle=g;x.beginPath();x.moveTo(...SOL);x.lineTo(SOL[0]+cos(a-d)*1800,SOL[1]+sin(a-d)*1800);x.lineTo(SOL[0]+cos(a+d)*1800,SOL[1]+sin(a+d)*1800);x.fill()}x.restore();
  // aguila
  const q=(C.ts*.045+.1)%1,ax=lerp(260,1500,q),ay=250-70*sin(q*PI)+sin(T*.9)*14,f=sin(T*1.5)>.2?sin(T*8)*.5:.18;const ag=(a,b,k,f)=>en(x,a,b,k,-.06+sin(T*.7)*.06,x=>{S(x,'#4a2540',x=>{x.moveTo(0,10);x.quadraticCurveTo(-50,-34-60*f,-128,-16-96*f);x.quadraticCurveTo(-118,-4-80*f,-132,6-86*f);x.quadraticCurveTo(-70,2-20*f,-14,24);x.quadraticCurveTo(0,40,-18,58);x.lineTo(18,58);x.quadraticCurveTo(0,40,14,24);x.quadraticCurveTo(70,2-20*f,132,6-86*f);x.quadraticCurveTo(118,-4-80*f,128,-16-96*f);x.quadraticCurveTo(50,-34-60*f,0,10);x.closePath()},{lw:0});S(x,'#fff1da',El(0,0,11,14),{lw:0})});ag(ax,ay,.95,f);ag(ax-230,ay+70,.42,sin(T*7+2)*.4);
  for(const k in C.e.p){if(!C.vis[k])continue;const b=C.pos(k);x.save();x.globalAlpha=.34;x.fillStyle='#4a1840';x.beginPath();x.moveTo(b.x-b.r*.8,846);x.lineTo(b.x+b.r*.8,846);x.lineTo(b.x-b.r*.5+(b.x-SOL[0])*.35,1010);x.lineTo(b.x-b.r*2.1+(b.x-SOL[0])*.35,1010);x.fill();x.restore()}},
 f1(x,C){const T=C.T;// contraluz en cada bola
  for(const k in C.e.p){if(!C.vis[k])continue;const b=C.pos(k);if(b.oculta)continue;x.save();x.translate(b.x,b.y+b.r*.95);x.rotate(b.rot||0);x.scale(b.sx||1,b.sy||1);x.translate(0,-b.r*.95);const d=Math.sign(SOL[0]-b.x)||1;x.save();N.forma(x,b.r*.97);x.clip();x.beginPath();x.rect(-b.r*1.3,-b.r*.5,b.r*2.6,b.r*2);x.clip();x.beginPath();x.rect(-3e3,-3e3,6e3,6e3);x.ellipse(-d*b.r*.24,b.r*.06,b.r*1.16,b.r*1.14,0,0,TAU);x.fillStyle='rgba(255,236,160,.8)';x.fill('evenodd');x.restore();x.restore()}
  // motas
  for(let i=0;i<42;i++){const r=rnd(i+3),v=10+r()*26,X=((r()*2100+T*v+sin(T*.8+i)*24)%2100)-90,Y=180+r()*720-((T*v*.5)%160)+sin(T*.9+i*2)*18,z=3+r()*7;AL(x,.35+.6*abs(sin(T*1.1+i*1.7)),()=>{halo(x,X,Y,z*3.2,'rgba(255,226,140,.8)','rgba(255,200,110,0)');S(x,'#fff3c8',Ci(X,Y,z*.6),{lw:0})})}},
 fs(x,C){x.save();x.globalCompositeOperation='soft-light';x.fillStyle=grad(x,1600,0,300,1080,'rgba(255,190,80,.85)','rgba(255,110,70,.45)','rgba(110,30,120,.6)');x.fillRect(-60,-60,2040,1200);x.restore();x.save();x.globalCompositeOperation='screen';const q=.05+.02*sin(C.T);x.globalAlpha=q;x.fillStyle='#ffb25a';x.fillRect(-60,-60,2040,1200);x.restore()}};

// ================= AIRE ACONDICIONADO, SOFA Y MANTAS
function manta(x,b,c,c2,t,i){en(x,b.x,b.y+b.r*.16,b.r,(b.rot||0)*.4,x=>{const s=sin(t*1.7+i)*.02,f=x=>{x.moveTo(-1.22,.5+s);x.bezierCurveTo(-.8,.34+s,-.4,.52,0,.45+s);x.bezierCurveTo(.4,.38,.8,.52+s,1.22,.46);x.bezierCurveTo(1.32,.7,1.27,.95,1.36,1.16);x.bezierCurveTo(.9,1.25,.5,1.14,0,1.2);x.bezierCurveTo(-.5,1.25,-.9,1.14,-1.38,1.18);x.bezierCurveTo(-1.28,.95,-1.32,.7,-1.22,.5+s);x.closePath()};
 S(x,c,f,{lw:.055,sd:[-.12,-.08],in:x=>{x.fillStyle=c2;if(i%2)for(let a=-5;a<=5;a++)for(let d=0;d<3;d++){x.beginPath();x.arc(a*.27+(d%2)*.13,.72+d*.2,.05,0,TAU);x.fill()}else{for(let a=-4;a<=4;a++)x.fillRect(a*.33-.05,.3,.1,1.1);x.fillStyle='rgba(40,10,60,.2)';for(let d=0;d<3;d++)x.fillRect(-1.5,.76+d*.18,3,.06)}x.fillStyle='#fff6e6';x.beginPath();x.moveTo(-1.4,.3);x.lineTo(1.4,.3);x.lineTo(1.4,.58);x.bezierCurveTo(.8,.66+s,.4,.53,0,.6+s);x.bezierCurveTo(-.4,.68,-.8,.5+s,-1.4,.66);x.fill();x.fillStyle=c2}})})}
const MAN={fr:['#4f7be0','#dfe9ff'],it:['#37b36b','#eafff0'],es:['#f0a81e','#fff0c2'],gb:['#c8405a','#ffe3e6'],us:['#8a5fd6','#eee2ff'],de:['#56506a','#ffce1f']};
function sofa(x,a,b,c,del){const w=b-a;if(!del){S(x,c[0],R(a,560,w,300,52),{lw:12,sd:[-18,-16]});L(x,'rgba(40,10,40,.35)',8,x=>{x.moveTo(a+w/2,590);x.lineTo(a+w/2,800)});for(const X of[.25,.75])for(const Y of[650])S(x,c[1],Ci(a+w*X,Y,10),{lw:5});return}
 S(x,c[2],R(a+30,800,w-60,76,24),{lw:11,sd:[0,-16]});L(x,INK,8,x=>{x.moveTo(a+w/2,806);x.lineTo(a+w/2,872)});for(const X of[a-26,b-50]){S(x,c[0],R(X,690,76,190,34),{lw:12,sd:[-14,-10]});S(x,c[2],Ci(X+38,728,20),{lw:6});S(x,'#7a4a2a',R(X+22,876,32,24,6),{lw:8})}}
const termo=(x,X,Y,r,t,k=1)=>en(x,X,Y,k,0,x=>{S(x,'#fff',Ci(0,0,r),{lw:11,sd:[-r*.1,-r*.1]});S(x,'#1f3b6e',Ci(0,0,r*.76),{lw:8});for(let i=0;i<=16;i++){const a=PI*.8+i/16*PI*1.4,on=i<5+sin(t*2);L(x,on?'#5fe0ff':'rgba(255,255,255,.3)',r*.055,x=>{x.moveTo(cos(a)*r*.58,sin(a)*r*.58);x.lineTo(cos(a)*r*.68,sin(a)*r*.68)})}txt(x,'20°',r*.04,r*.02,r*.56,{fill:'#dff8ff',sw:0});copo(x,0,r*.47,r*.13,t,'#8fe8ff',r*.035)});
const aire={cer:C=>C.p.k=='c'&&C.p.l.sp!='us',cam:q=>q.p.l.sp=='us'&&q.k=='c'?{x:960,y:560,z:1.5}:q.k=='c'?{x:690,y:610,z:1.36}:{x:960,y:540,z:1},
 mueve(V,C){if(C.p.k=='c'&&C.p.l.sp!='us')esconde(V,'us');for(const k in V)if(k!='us'){V[k].y-=48;if(C.p.k!='c'||k!='it')V[k].rot+=sin(C.T*1.6+k.charCodeAt(0))*.03}},
 f0(x,C){const T=C.T,t=C.ts,X=this.cer(C)?900:960,Y=this.cer(C)?262:60;
  sofa(x,76,786,['#e8795a','#ffd0b8','#f59a78'],false);sofa(x,1162,1884,['#4fa39a','#c8efe6','#74c4b8'],false);
  // rejilla
  const W=this.cer(C)?470:620,H=this.cer(C)?112:150;en(x,X,Y,1,0,x=>{S(x,'#eef3fb',R(-W/2,0,W,H,26),{lw:12,sd:[-12,-14]});S(x,'#33476e',R(-W/2+34,H*.36,W-68,H*.44,12),{lw:8});const a=sin(T*2.2)*.5;for(let i=0;i<4;i++)S(x,'#dbe6f5',R(-W/2+44,H*.4+i*H*.1+a*4,W-88,H*.055,5),{lw:4});for(let i=0;i<9;i++)L(x,'#dbe6f5',7,x=>{const q=-W/2+70+i*(W-140)/8;x.moveTo(q,H*.37);x.lineTo(q+sin(T*2.2)*12,H*.8)});S(x,sin(T*6)>0?'#37e07a':'#1f9a55',Ci(W/2-36,H*.18,8),{lw:5});txt(x,'COOL',-W/2+74,H*.19,H*.17,{fill:'#4a78c8',sw:0})});
  // viento fresco
  for(let i=0;i<13;i++){const q=(T*.55+i*.379)%1,s=i%2?1:-1,x0=X+(i-6)*W*.07,a=sin(q*PI);AL(x,a*1.4,()=>{for(const[c,w]of[['#3f9be0',24],['#e8fbff',12]])L(x,c,w,x=>{const y=Y+H+10+q*330,d=(i-6)*q*105;x.moveTo(x0+d,y-120);x.bezierCurveTo(x0+d+60*s,y-60,x0+d-50*s,y+0,x0+d+26*s,y+50);if(i%3==0)x.arc(x0+d+4*s,y+56,24,s>0?-.3:PI+.3,s>0?PI*1.1:PI*2.9-PI,s<0)})})}
  for(let i=0;i<16;i++){const r=rnd(i+60),q=(T*(.16+r()*.14)+r())%1,X=(this.cer(C)?860:960)+(r()-.5)*(500+1100*q)+sin(T*1.6+i)*26,Y=230+q*600;AL(x,sin(q*PI),()=>{const z=11+r()*13;copo(x,X,Y,z,T*.8+i,'#4f9ee0',z*.5);copo(x,X,Y,z,T*.8+i,'#fff',z*.24)})}
  if(this.cer(C))termo(x,960,560,100,T);else termo(x,1362,136,82,T,pop(t,.2,.3))},
 f1(x,C){const T=C.T;let i=0;for(const k in C.e.p){if(k=='us'||!C.vis[k])continue;const b=C.pos(k);if(!b.oculta)manta(x,b,...MAN[k],T,i);i++}
  sofa(x,76,786,['#e8795a','#ffd0b8','#f59a78'],true);sofa(x,1162,1884,['#4fa39a','#c8efe6','#74c4b8'],true);
  for(const k in C.e.p){if(k=='us'||(C.p.k=='c'&&k=='it'))continue;const b=C.pos(k);for(let j=0;j<3;j++){const q=(T*.42+j*.333+b.x*.001)%1;AL(x,sin(q*PI)*1.3,()=>txt(x,'Z',b.x+b.r*.55+q*70+sin(q*8)*12,b.y-b.r*1.35-q*130,30+q*44,{rot:sin(q*6)*.25,fill:'#e8f6ff'}))}}}};
// Francia vive aqui: abrazado a su vaso
const cubo={cam:()=>({x:560,y:560,z:1.5}),mueve(V,C){esconde(V,'us','it','es','gb');const a=sin(C.T*1.7);Pon(V,'fr',{x:330+a*3,y:V.fr.y-72});V.fr.rot+=.12+a*.015;V.fr.mira=C.ta<.7?[.75,-.1]:[0,.1]},
 f0(x,C){const T=C.T;sofa(x,76,1010,['#e8795a','#ffd0b8','#f59a78'],false);AL(x,1,()=>halo(x,650,540,420,'rgba(255,214,140,.55)','rgba(255,214,140,0)'));en(x,692,838,1,-.09+sin(T*1.7)*.016,x=>{const d=sin(T*1.7)*.012;x.scale(1+d,1-d);vasoAtras(x,452,T,{meneo:sin(T*1.7)*.05});vasoFrente(x,452,T)})},
 f1(x,C){const T=C.T,b=C.pos('fr');// la manta tapa tambien al vaso
  x.save();x.beginPath();x.rect(-400,-400,3000,1218);x.clip();
  en(x,692,838,1,-.09+sin(T*1.7)*.016,x=>{x.translate(0,62);const s=sin(T*1.7)*4,f=x=>{x.moveTo(-170,-150+s);x.bezierCurveTo(-90,-176,-30,-132,40,-154+s);x.bezierCurveTo(90,-168,130,-140,172,-156);x.bezierCurveTo(186,-90,178,-40,196,26);x.lineTo(-190,26);x.bezierCurveTo(-176,-40,-184,-90,-170,-150+s);x.closePath()};S(x,'#4f7be0',f,{lw:10,sd:[-20,-10],in:x=>{x.fillStyle='#dfe9ff';for(let a=-4;a<=4;a++)x.fillRect(a*56-8,-200,16,260);x.fillStyle='rgba(40,10,60,.2)';for(let d=0;d<4;d++)x.fillRect(-220,-112+d*36,440,11);x.fillStyle='#fff6e6';x.beginPath();x.moveTo(-220,-200);x.lineTo(220,-200);x.lineTo(220,-126);x.bezierCurveTo(130,-112,90,-138,40,-124+s);x.bezierCurveTo(-30,-104,-90,-146,-220,-118);x.fill()}})});
  manta(x,b,...MAN.fr,T,0);x.restore();sofa(x,76,1010,['#e8795a','#ffd0b8','#f59a78'],true);
  for(let i=0;i<5;i++){const q=(C.ta*.6+i*.2)%1;corazon(x,500+i*48+sin(T*3+i)*18,420-q*170,32*sin(q*PI)+1,sin(T*3+i)*.3)}}};

// ================= FUEGOS ARTIFICIALES Y TARTA
const FU=[[.0,420,250,'#ff4a5e',0],[.22,1470,220,'#4fb4ff',1],[.5,960,120,'#ffd42e',2],[.8,250,330,'#ff8df0',1],[1.0,1650,330,'#6fe07a',0],[1.3,690,180,'#4fb4ff',2],[1.55,1260,160,'#ff4a5e',1],[1.9,420,220,'#ffd42e',0],[2.15,1500,240,'#ff8df0',2],[2.5,960,130,'#4fb4ff',1]];
function fuego(x,t,f){const[s,X,Y,c,tp]=f,d=t-s+.28;if(d<0)return;if(d<.28){const q=d/.28,y=lerp(900,Y,eo(q));for(let i=0;i<7;i++)AL(x,1-i*.13,()=>S(x,i?'#ffe9a0':'#fff',Ci(X+sin((q-i*.04)*14)*10,y+i*34,13-i*1.4),{lw:0}));return}
 const b=d-.28,T=1.25;if(b>T)return;const u=b/T,al=1-Math.pow(u,2.6),rr=eo(min(1,u*1.5));if(b<.14)halo(x,X,Y,420*(1-b*3),'rgba(255,255,255,.9)');halo(x,X,Y,330*rr+60,c.replace('#','#')+'55',c+'00');
 const n=tp==2?30:26;for(const[k,R0,cc]of[[1,265,c],[.58,265,'#fff6d0']])for(let i=0;i<n;i++){const a=i/n*TAU+(k<1?.12:0);let R1=R0*k;if(tp==2){const z=((a+PI/2)/(TAU/5))%1,w=abs(((z+1)%1)-.5)*2;R1*=.5+.5*Math.pow(w,1.5)}if(tp==0&&i%2)R1*=.8;const P=q=>{const r=eo(min(1,max(0,q)*1.5))*R1;return[X+cos(a)*r,Y+sin(a)*r+150*q*q]};const p=P(u),p0=P(max(0,u-.17));AL(x,al*(.75+.25*sin(b*40+i*3)),()=>{L(x,cc,k<1?6:10,x=>{x.moveTo(...p0);x.lineTo(...p)});S(x,'#fff',Ci(p[0],p[1],k<1?6:9),{lw:0})})}}
const artificio={cam:()=>({x:960,y:540,z:1.12}),mueve(V,C){for(const k in V)if(k!='us')V[k].mira=[sin(C.t*3+V[k].x)*.5,-.9];V.us.mira=C.t<.5?[0,-.2]:[.1,-.6]},
 f0(x,C){const a=min(1,C.ts*5)*.72;AL(x,a,()=>{x.fillStyle=grad(x,0,-200,0,1080,'#0c0a3a','#2a1a66','#5a2a78');x.fillRect(-400,-300,2720,1700)});for(const f of FU)fuego(x,C.ts,f)},
 f1(x,C){const t=C.ts;let l=0,c='#fff';for(const f of FU){const d=t-f[0];if(d>0&&d<.4&&1-d/.4>l){l=1-d/.4;c=f[3]}}if(l)for(const k in C.e.p){const b=C.pos(k);if(b.oculta)continue;x.save();x.translate(b.x,b.y+b.r*.95);x.rotate(b.rot||0);x.translate(0,-b.r*.95);N.forma(x,b.r*.97);x.clip();x.beginPath();x.rect(-b.r*1.3,-b.r*.5,b.r*2.6,b.r*2);x.clip();x.globalCompositeOperation='screen';x.globalAlpha=l*.55;x.fillStyle=grad(x,0,-b.r*.5,0,b.r*.6,c,'rgba(0,0,0,0)');x.fillRect(-b.r*1.2,-b.r*1.2,b.r*2.4,b.r*2.4);x.restore()}
  for(let i=0;i<22;i++){const r=rnd(i+9),q=(t*(.3+r()*.2)+r())%1,X=r()*1920;en(x,X+sin(t*3+i)*30,-40+q*980,1,t*5+i,x=>S(x,['#ff4a5e','#fff','#4f7be0'][i%3],R(-13,-8,26,16,3),{lw:5}))}}};
function pastel(x,t,falta){// origen base centro
 const pi=(y,w,h,i)=>{const f=x=>{x.moveTo(-w,y-h);x.lineTo(-w,y);x.ellipse(0,y,w,w*.15,0,PI,0,true);x.lineTo(w,y-h);x.closePath()};S(x,'#fff',f,{lw:10,in:x=>{if(i!=1){for(let k=-7;k<8;k++){x.fillStyle=k%2?'#e0304a':'#fff';x.fillRect(k*w/5.5-w/11,y-h-20,w/5.5,h+80)}}else{x.fillStyle='#2f4fae';x.fillRect(-w,y-h-20,2*w,h+80);for(let k=-3;k<=3;k++){S(x,'#fff',Es(k*w/3.3,y-h*.38+w*.1*(1-k*k/12),h*.25,.45,sin(t*2+k)*.15),{lw:0})}}x.fillStyle=grad(x,-w,0,w,0,'rgba(255,255,255,.25)',[.35,'rgba(255,255,255,0)'],'rgba(40,0,60,.32)');x.fillRect(-w,y-h-30,2*w,h+120)}});
  // cobertura
  S(x,'#fff6ea',x=>{x.moveTo(-w-5,y-h);x.ellipse(0,y-h,w+5,w*.16,0,PI,TAU);const n=7;for(let k=0;k<n;k++){const a=lerp(w+5,-w-5,k/n),b=lerp(w+5,-w-5,(k+1)/n),m=(a+b)/2,yy=y-h+w*.15*Math.sqrt(max(0,1-(m/w)**2)),d=22+12*((k*3)%4)/3;x.lineTo(a,yy);x.quadraticCurveTo(a,yy+d,m,yy+d);x.quadraticCurveTo(b,yy+d,b,yy)}x.closePath()},{lw:9,sd:[-6,-8],sc:'rgba(190,110,90,.3)'})};
 S(x,'#dfe5ef',El(0,-12,250,38),{lw:10,sd:[0,-12]});S(x,'#fff',El(0,-20,222,28),{lw:5});
 pi(-24,190,118,0);pi(-160,142,104,1);pi(-282,92,82,2);
 for(const q of[-3,-1.5,0,1.5,3]){const X=q*24,Y=-372+abs(q)*2;S(x,q%2?'#fff':'#4fb4ff',R(X-9,Y-74,18,78,5),{lw:7,in:x=>{x.fillStyle=q%2?'#e0304a':'#fff';for(let k=0;k<5;k++){x.save();x.translate(X,Y-66+k*19);x.rotate(-.5);x.fillRect(-16,-4,32,8);x.restore()}}});const f=1+.16*sin(t*17+q*4),s=sin(t*11+q*3)*.13;halo(x,X,Y-104,70,'rgba(255,200,80,.6)','rgba(255,200,80,0)');en(x,X,Y-78,1,s,x=>{const L0=k=>x=>{x.moveTo(0,-52*f*k);x.bezierCurveTo(20*k,-26*k,18*k,2,0,2);x.bezierCurveTo(-18*k,2,-20*k,-26*k,0,-52*f*k)};S(x,'#ff8a2e',L0(1),{lw:6});S(x,'#ffe98a',L0(.56),{lw:0})})}
 // banderita
 for(const q of[-1,1])en(x,q*166,-146,1,q*.16+sin(t*3+q)*.05,x=>{L(x,INK,11,x=>{x.moveTo(0,0);x.lineTo(0,-120)});L(x,'#ffd42e',4,x=>{x.moveTo(0,0);x.lineTo(0,-118)});const w=q*92,on=u=>sin(t*6-u*4)*7*u;S(x,'#fff',x=>{x.moveTo(0,-120);for(let i=0;i<=6;i++)x.lineTo(w*i/6,-120+on(i/6));for(let i=6;i>=0;i--)x.lineTo(w*i/6,-62+on(i/6));x.closePath()},{lw:7,in:x=>{x.fillStyle='#e0304a';for(let k=0;k<4;k++)x.fillRect(min(0,w)-10,-128+k*17,abs(w)+20,8.5);x.fillStyle='#2f4fae';x.fillRect(q>0?0:-40,-130,40,38);S(x,'#fff',Es(q*19,-106,10),{lw:0})}})})}
const porcion=(x,t)=>{S(x,'#dfe5ef',El(0,8,112,24),{lw:9,sd:[0,-9]});S(x,'#ffe2b0',Po([[-78,-8],[74,-14],[74,-96],[-78,-64]]),{lw:9,in:x=>{x.fillStyle='#e0304a';x.fillRect(-90,-42,180,13);x.fillStyle='#fff';x.fillRect(-90,-66,180,11)}});S(x,'#fff6ea',x=>{x.moveTo(-84,-60);x.lineTo(20,-116);x.lineTo(80,-96);x.lineTo(80,-78);x.quadraticCurveTo(50,-62,34,-78);x.quadraticCurveTo(10,-56,-14,-72);x.quadraticCurveTo(-40,-50,-60,-60);x.closePath()},{lw:9});S(x,'#e0304a',Ci(28,-122,20),{lw:7,sd:[-5,-5]});L(x,INK,6,x=>{x.moveTo(28,-140);x.quadraticCurveTo(34,-160,48,-162)})};
const tarta={cam:()=>({x:1340,y:592,z:1.42}),mueve(V,C){esconde(V,'us','de','it','fr');const s=pal(C,/more/,C.d*.6)-.2,d=C.t-s;V.gb.x=1700;V.gb.mira=d>0?[-.95,.2]:C.t<s*.5?[.5,-.1]:[-.8,-.2];if(d>.4)V.gb.y-=abs(sin((d-.4)*8))*22},
 f0(x,C){rayos(x,1150,560,560*eo(seg(C.ta,.1,.5)),C.T,12,'rgba(255,244,190,.5)')},
 f1(x,C){const t=C.ta,T=C.T,k=seg(t,0,.3),d=t-.22,sq=d>0?1+.14*Math.exp(-d*6)*cos(d*18):1;sombra(x,1150,862,250,30);en(x,1150,862-(1-k*k)*500,(2-sq),sin(T*2)*.01,x=>pastel(x,T),sq);if(d>0)polvo(x,1150,864,d,230,9,'#fff1e0',1);
  const s=pal(C,/more/,C.d*.6)-.2,u=seg(C.t,s,s+.45);if(u){const e=eio(u),X=lerp(1180,1470,e),Y=lerp(700,852,e)-sin(u*PI)*150;if(u<1)for(let i=1;i<5;i++)AL(x,.3,()=>S(x,'#ffe27a',Ci(X-i*26,Y-50-i*6,34-i*5),{lw:0}));en(x,X,Y,lerp(.4,1,eo(u)),sin(u*PI)*.4+(u==1?sin(T*6)*.03:0),x=>porcion(x,T));if(u==1)for(let i=0;i<5;i++){const q=(T*.9+i*.2)%1;brillo(x,1380+i*45,760-i%2*60-q*30,28*sin(q*PI),T,'#ffe27a')}}}};

// ================= LA REUNION (mesa nevada)
const MY=772;
function carambano(x,X,Y,w,h){S(x,'#c9efff',x=>{x.moveTo(X-w/2,Y-4);x.lineTo(X+w/2,Y-4);x.quadraticCurveTo(X+w*.28,Y+h*.5,X,Y+h);x.quadraticCurveTo(X-w*.3,Y+h*.5,X-w/2,Y-4);x.closePath()},{lw:6,sd:[-w*.2,0],sc:'rgba(60,140,210,.35)'});L(x,'#fff',w*.14,x=>{x.moveTo(X-w*.2,Y+6);x.lineTo(X-w*.1,Y+h*.45)})}
function mesa(x,T){const s=sin(T*52)*1.3;x.save();x.translate(s,0);
 S(x,'#7a4a34',R(-60,MY+34,2040,112,8),{lw:12,in:x=>{x.fillStyle=grad(x,0,MY+34,0,MY+146,'#95603f','#5e3528');x.fillRect(-60,MY,2040,200);for(let i=0;i<9;i++)S(x,null,R(-20+i*224,MY+66,196,62,10),{lw:6,st:'rgba(40,10,20,.45)'})}});
 S(x,'#a9714a',R(-60,MY+4,2040,42,8),{lw:11,sd:[0,-14]});
 const r=rnd(12);for(let i=0;i<24;i++)carambano(x,20+i*82+r()*26,MY+46,20+r()*16,26+r()*48);
 S(x,'#fff',x=>{x.moveTo(-60,MY+40);x.lineTo(-60,MY-8);const q=rnd(5);for(let i=0;i<18;i++){const a=-60+i*114,h=14+q()*24;x.quadraticCurveTo(a+57,MY-8-h,a+114,MY-8)}for(let i=18;i>0;i--){const a=-60+i*114,h=14+q()*30;x.quadraticCurveTo(a-57,MY+20+h,a-114,MY+22)}x.closePath()},{lw:10,sd:[0,-13],sc:'rgba(90,130,210,.34)'});x.restore()}
const micro=(x,X,T,on)=>en(x,X,MY+6,1,sin(T*2+X)*.03,x=>{S(x,'#3a3547',El(0,0,40,13),{lw:8});for(const[c,w]of[[INK,16],['#6b6580',6]])L(x,c,w,x=>{x.moveTo(0,-4);x.quadraticCurveTo(0,-40,16,-58)});en(x,20,-70,1,.35,x=>{S(x,'#4a4360',R(-17,-32,34,56,17),{lw:8,sd:[-6,-4]});for(let i=0;i<3;i++)L(x,'rgba(255,255,255,.3)',3,x=>{x.moveTo(-12,-18+i*11);x.lineTo(12,-18+i*11)});S(x,'#fff',x=>{x.arc(0,-22,18,PI,0);x.quadraticCurveTo(6,-14,0,-18);x.quadraticCurveTo(-8,-12,-18,-22);x.closePath()},{lw:6})});if(on)halo(x,0,0,46,'rgba(255,60,60,.8)','rgba(255,60,60,0)');S(x,on?'#ff4a4a':'#7a2a3a',Ci(-14,0,6),{lw:4})});
const MIC={de:-118,it:-96,fr:96,gb:96,es:-96};
const mesareunion={cam:q=>{const b=q.pos(q.p.l.sp);return b?q.k=='c'?{x:b.x+(960-b.x)*.14,y:590,z:1.5}:{x:b.x+(960-b.x)*.3,y:568,z:1.26}:{x:960,y:540,z:1}},mueve(V){for(const k in V)V[k].y-=16},f1(x,C){const T=C.T;mesa(x,T);for(const k in MIC)micro(x,C.e.p[k].x+MIC[k],T,C.p.l.sp==k&&sin(T*9)>-.4);// tazas congeladas
  for(const X of[330,1230]){S(x,'#fff',x=>{x.moveTo(X-26,MY-40);x.lineTo(X+26,MY-40);x.lineTo(X+19,MY+4);x.lineTo(X-19,MY+4);x.closePath()},{lw:8,sd:[-8,0]});S(x,'#bfeaff',R(X-22,MY-66,44,30,8),{lw:7,sd:[-6,-6]})}
  for(const k in C.e.p){const b=C.pos(k),q=(T*.55+b.x*.0013)%1;if(k!='us')AL(x,(1-q)*.75,()=>S(x,'#eef8ff',Ci(b.x+b.r*.35+q*50,b.y+b.r*.42-q*46,8+q*20),{lw:0}))}}};
const pergamino={f1(x,C){const t=C.ta,X=960,W=196,y0=MY-6,u=seg(t,.12,.75);if(t<.02)return;const fin=lerp(y0+30,884,u*u*.6+u*.4);
  const bob=sin(C.T*18)*2*(1-seg(t,C.d-.5,C.d)),N0=C.d-.55,v=clamp((t-.35)/max(.6,N0-.35)),n=1+93*Math.pow(v,2.2);
  S(x,'#fff0c4',x=>{x.moveTo(X-W,y0);for(let i=0;i<=6;i++)x.lineTo(X-W+sin(C.T*5+i*.9)*6,lerp(y0,fin,i/6));for(let i=6;i>=0;i--)x.lineTo(X+W+sin(C.T*5+i*.9)*6,lerp(y0,fin,i/6));x.closePath()},{lw:10,sd:[-20,0],sc:'rgba(150,90,20,.28)',in:x=>{const p=96,f=n%1;for(let j=-1;j<5;j++){const k=Math.floor(n)+j;if(k<1||k>94)continue;const Y=y0+66+(j-f)*p;if(Y<y0-40)continue;txt(x,'STEP '+k,X-6,Y,58,{fill:k==94?'#d8283a':'#4a2f1c',sw:0});L(x,'rgba(120,70,20,.4)',5,x=>{x.moveTo(X-W+40,Y+46);x.lineTo(X+W-40,Y+46)})}x.fillStyle=grad(x,0,y0,0,y0+60,'rgba(120,70,20,.4)','rgba(120,70,20,0)');x.fillRect(X-W-9,y0,W*2+18,60)}});
  // rodillo de arriba, con lacre
  en(x,X,y0-4+bob,1,0,x=>{S(x,'#f3d794',R(-W-16,-30,2*W+32,54,27),{lw:10,sd:[0,-16],sc:'rgba(150,90,20,.35)'});for(const q of[-1,1]){S(x,'#a8642e',R(q>0?W+8:-W-46,-16,38,28,10),{lw:9});S(x,'#ffd42e',Ci(q*(W+52),-2,15),{lw:8})}});
  if(u<1)en(x,X,fin,1,0,x=>{S(x,'#f3d794',R(-W-10,-30,2*W+20,58,29),{lw:10,sd:[0,-16]});});
  if(v>=1){const d=t-N0;AL(x,1-seg(d,.25,.5),()=>lineas(x,X,y0+88,230,230+70*eo(seg(d,0,.25)),14,1,.1,'#ffd42e',10))}}};
const sierra={mueve(V,C){const b=V.it;b.hat='-';const on=C.ta>.42,T=C.T;b.x-=96;if(V.gb)V.gb.x-=70;if(on){b.x+=sin(T*71)*5;b.y+=cos(T*83)*4;b.rot+=sin(T*67)*.02}else b.rot+=-.14*sin(seg(C.ta,.12,.42)*PI);for(const k of['de','fr'])V[k].mira=[-.95,-.1];V.de.x+=70*eo(seg(C.ta,.4,.7));V.de.rot+=.1*eo(seg(C.ta,.4,.7))},
 f1(x,C){const b=C.pos('it'),T=C.T,t=C.ta,on=t>.42,v=on?1:0;
  // gorro de chef
  x.save();x.translate(b.x,b.y+b.r*.95);x.rotate(b.rot);x.scale(b.sx||1,b.sy||1);x.translate(0,-b.r*.95);x.scale(b.r,b.r);en(x,0,-.78,1,sin(T*(on?40:4))*(on?.035:.03),x=>{const f=x=>{x.moveTo(-.6,-.2);x.bezierCurveTo(-1.15,-.3,-1.05,-1.0,-.55,-.92);x.bezierCurveTo(-.45,-1.35,.1,-1.4,.2,-1.05);x.bezierCurveTo(.5,-1.35,1.05,-1.05,.88,-.72);x.bezierCurveTo(1.15,-.45,.9,-.2,.6,-.2);x.closePath()};S(x,'#fff',f,{lw:.062,sd:[-.14,-.08],sc:'rgba(90,110,180,.3)'});for(const[a,c]of[[-.32,-.06],[0,0],[.32,.06]])L(x,'rgba(60,60,110,.35)',.035,x=>{x.moveTo(a,-.24);x.lineTo(a+c,-.62)});S(x,'#fff',R(-.66,-.28,1.32,.34,.08),{lw:.062,sd:[0,-.09],sc:'rgba(90,110,180,.3)'})});x.restore();
  // motosierra de dibujos
  const X=b.x+b.r*1.62+(on?sin(T*90)*6:0),Y=b.y+b.r*.42+(on?cos(T*77)*6:0)-14*sin(seg(t,.12,.42)*PI),g=-1.12+(on?sin(T*59)*.035+sin(t*3)*.07:.25*(1-seg(t,0,.42)));
  for(let i=0;i<7&&on;i++){const q=(T*1.9+i*.143)%1,z=(14+q*40)*(1-q*.6);AL(x,1-q*.5,()=>S(x,'#d9dde8',Ci(X-10-q*90+sin(i*3)*16,Y+30-q*190,z),{lw:6,sd:[-z*.25,-z*.25]}))}
  en(x,X,Y,1.06*pop(t,0,.25),g,x=>{const l=285,h=34,ba=x=>{x.moveTo(50,-h);x.lineTo(l-h,-h);x.arc(l-h,0,h,-PI/2,PI/2);x.lineTo(50,h);x.closePath()};
   const P=(d)=>{const a=l-h-50,per=2*a+PI*h;d=((d%per)+per)%per;if(d<a)return[50+d,-h,-PI/2];if(d<a+PI*h){const w=(d-a)/h-PI/2;return[l-h+cos(w)*h,sin(w)*h,w]}return[l-h-(d-a-PI*h),h,PI/2]};const off=on?T*900:0;for(let i=0;i<21;i++){const p=P(i*29+off%29);en(x,p[0],p[1],1,p[2],x=>S(x,'#ffd42e',Po([[0,-10],[19,-2],[0,11]]),{lw:5}))}
   S(x,'#e3e9f4',ba,{lw:10,sd:[0,-9],in:x=>{x.fillStyle='rgba(60,60,110,.28)';x.beginPath();x.roundRect(95,-8,l-180,16,8);x.fill()}});
   S(x,'#ff6a2e',x=>{x.moveTo(-84,-44);x.lineTo(44,-54);x.quadraticCurveTo(66,-54,66,-34);x.lineTo(66,40);x.quadraticCurveTo(66,54,50,54);x.lineTo(-70,54);x.quadraticCurveTo(-92,54,-92,34);x.lineTo(-92,-34);x.closePath()},{lw:10,sd:[-12,-14]});S(x,'#3a3547',R(-70,-4,62,38,8),{lw:7});for(let i=0;i<3;i++)L(x,'#8c86a0',5,x=>{x.moveTo(-60,6+i*9);x.lineTo(-18,6+i*9)});for(const[c,w]of[[INK,32],['#3a3547',16]])L(x,c,w,x=>{x.moveTo(-76,-50);x.quadraticCurveTo(-60,-104,0,-98);x.quadraticCurveTo(44,-94,44,-56)});S(x,'#fff',Ci(28,8,20),{lw:7});S(x,'#37b36b',x=>{x.arc(28,8,17,PI/2,PI*1.5)},{lw:0});S(x,'#e0304a',x=>{x.arc(28,8,17,-PI/2,PI/2)},{lw:0});
   if(!on){const q=sin(seg(t,.12,.42)*PI);L(x,INK,6,x=>{x.moveTo(-40,-20);x.lineTo(-70-80*q,-60-40*q)});S(x,'#e0304a',R(-92-80*q,-72-40*q,36,18,8),{lw:6})}
   if(on)for(let i=0;i<3;i++)L(x,'#fff',7,x=>{const a=l+18+((T*300+i*20)%50);x.moveTo(a,-30+i*30);x.lineTo(a+26,-36+i*36)})});
  if(on){const q=pop(t,.42,.18),z=1+.05*sin(T*50);txt(x,'BRRRR!',760,262+sin(T*61)*4,104*q*z,{rot:-.08+sin(T*47)*.012,fill:'#ffd42e'})}}};
const asoma={cam:()=>({x:960,y:540,z:1}),mueve(V,C){const q=eio(seg(C.ta,.0,.45));for(const[k,d]of[['de',-196],['it',-150],['gb',-40],['fr',150],['es',30]])if(V[k]){V[k].x+=d*q;V[k].y-=16;V[k].mira=[clamp((1130-V[k].x)/300,-1,1),-.75];V[k].rot+=(d<0?-.05:.05)*q}},
 f0(x,C){const t=C.ta,T=C.T,q=back(seg(t,.12,.62)),q2=seg(t,.12,.62),ti=sin(T*1.6)*5,Y=lerp(1180,528,q2<1?lerp(0,1,q):1)+ti;halo(x,1130,Y,520,'rgba(255,236,190,.55)','rgba(255,236,190,0)');
  C.bola(x,{c:'us',x:1136+sin(T*1.1)*8,y:Y,r:270,rot:.05*sin(T*1.3)+.03,seq:['scared','sad'],hab:C.hab('us'),tt:t,dd:C.d*.7,mira:[sin(T*.9)*.5-.2,.55]})},
 f1(x,C){mesareunion.f1(x,C);// nieve que tiembla al asomarse
  const d=C.ta-.35;if(d>0&&d<.9)for(let i=0;i<16;i++){const r=rnd(i+4),X=1130+(r()-.5)*620,Y=MY-10-(200+r()*240)*d+760*d*d;if(Y<MY+20)S(x,'#fff',Ci(X+(r()-.5)*120*d,Y,8+r()*10),{lw:5,sd:[-4,-4]})}}};

// ================= DESPEDIDAS
function barra(x,L0,T){const w=L0*.115,f=x=>{x.moveTo(-L0/2,0);x.bezierCurveTo(-L0*.49,-w*.9,-L0*.36,-w,-L0*.25,-w);x.lineTo(L0*.25,-w);x.bezierCurveTo(L0*.36,-w,L0*.49,-w*.9,L0/2,0);x.bezierCurveTo(L0*.49,w*.9,L0*.36,w,L0*.25,w);x.lineTo(-L0*.25,w);x.bezierCurveTo(-L0*.36,w,-L0*.49,w*.9,-L0/2,0);x.closePath()};
 S(x,'#e8a548',f,{lw:10,sd:[-6,-w*.42],sc:'rgba(150,60,10,.38)',in:x=>{x.fillStyle=grad(x,0,-w,0,w,'#f6c870','#dc8f34');x.fillRect(-L0,-w*2,2*L0,w*4);for(let i=-3;i<=3;i++){if(!i)continue;en(x,i*L0*.125,-w*.1,1,.55,x=>{S(x,'#ffe7b4',El(0,0,w*.24,w*.72),{lw:4,st:'rgba(140,70,20,.75)'})})}L(x,'rgba(255,255,255,.6)',w*.13,x=>{x.moveTo(-L0*.34,-w*.68);x.lineTo(-L0*.08,-w*.76)})}})}
function lazo(x,s,T){for(const q of[-1,1])en(x,0,s*.1,1,q*(.35+sin(T*3+q)*.08),x=>S(x,'#c4203c',Po([[-s*.13,0],[s*.13,0],[s*.22,s*.95],[0,s*.75],[-s*.2,s*.95]]),{lw:8}));for(const q of[-1,1])S(x,'#e6304a',x=>{const b=sin(T*4)*s*.03;x.moveTo(0,0);x.bezierCurveTo(q*s*.3,-s*.75-b,q*s*1.0,-s*.6,q*s*.9,-s*.02);x.bezierCurveTo(q*s*.95,s*.42,q*s*.35,s*.42+b,0,0);x.closePath()},{lw:9,sd:[-s*.08,-s*.08],in:x=>L(x,'rgba(110,0,25,.5)',6,x=>{x.moveTo(q*s*.1,-s*.02);x.lineTo(q*s*.5,-s*.14)})});S(x,'#ff5068',R(-s*.19,-s*.2,s*.38,s*.4,s*.12),{lw:9,sd:[-5,-5]})}
const baguette={cam:q=>q.arg=='tiene'?{x:700,y:590,z:1.22}:{x:960,y:560,z:1.05},
 mueve(V,C){const t=C.ta;if(C.arg=='tiene'){V.us.rot+=.07+sin(C.T*2.4)*.05;V.us.mira=[.5,.55];V.fr.x+=60;V.fr.mira=[-.5,.3];return}const q=sin(seg(t,.05,.55)*PI);V.fr.rot-=q*.1;V.fr.mira=t<.6?[-.7,.3]:[.8,-.1];V.us.mira=[.8,.25]},
 f1(x,C){const t=C.ta,T=C.T,A=C.pos('us'),B=C.pos('fr');
  if(C.arg=='tiene'){const X=A.x+A.r*.99,Y=A.y+A.r*.18,r=-1.16+A.rot*.8;en(x,X,Y,1,r,x=>{barra(x,470,T);en(x,-8,0,1,-r+.05,x=>lazo(x,78,T))});
   // lagrima congelada: resbala, cuaja y cae
   const ex=A.x-A.r*.47,ey=A.y+A.r*.2,a=seg(t,.05,.45),d=t-.62,y=ey+A.r*.42*eo(a)+(d>0?900*d*d:0),ys=846,gota=(X,Y,k,fr)=>en(x,X,Y,k,0,x=>{S(x,fr?'#bdeeff':'#7fd0ff',x=>{x.moveTo(0,-46);x.bezierCurveTo(14,-18,30,-4,30,14);x.bezierCurveTo(30,46,-30,46,-30,14);x.bezierCurveTo(-30,-4,-14,-18,0,-46)},{lw:8,sd:[-8,-5],sc:'rgba(40,120,200,.4)'});L(x,'#fff',7,x=>{x.moveTo(-13,10);x.quadraticCurveTo(-14,22,-6,28)});if(fr){copo(x,4,8,15,.3,'#fff',4);brillo(x,20,-16,18*abs(sin(T*5)),0)}});
   const loop=t>1.5?0:1;if(y<ys)gota(ex,y,.45+.6*a,a>.7);else{const td=.62+Math.sqrt(max(0,(ys-ey-A.r*.42))/900),b=t-td;for(let i=0;i<9;i++){const r=rnd(i+2),vx=(r()-.5)*420,vy=-300-r()*260,Xx=ex+vx*b,Yy=ys+vy*b+1100*b*b;if(Yy<ys+6)en(x,Xx,Yy,1,b*12+i,x=>S(x,'#bdeeff',Po([[-10,8],[0,-13],[11,7]]),{lw:5}));else S(x,'#bdeeff',Po([[ex+vx*.55-9,ys+10],[ex+vx*.55,ys-4],[ex+vx*.55+10,ys+10]]),{lw:5})}if(b<.5)txt(x,'TINK!',ex-120,ys-110,56*pop(b,0,.14)*(1-seg(b,.35,.5)),{rot:-.15,fill:'#dff6ff'})}
   return}
  const u=seg(t,.08,.55),e=back(u),X=lerp(B.x-40,975,e),Y=lerp(820,690,eo(u))-sin(u*PI)*70+(u==1?sin(T*3)*9:0);if(t<.05)return;if(u>.8)halo(x,X,Y,340,'rgba(255,236,160,.65)','rgba(255,236,160,0)');en(x,X,Y,lerp(.4,1,eo(u)),lerp(1.4,-.42,eo(u))+sin(T*2.4)*.04,x=>{barra(x,430,T)});en(x,X,Y,pop(t,.3,.25),sin(T*2.4)*.05,x=>lazo(x,84,T));for(let i=0;i<6;i++){const q=(T*.8+i*.167)%1,g=i*1.05;if(u==1)brillo(x,X+cos(g)*230,Y+sin(g)*150,34*sin(q*PI),T,'#fff6c8')}}};
// bufanda tejida a escondidas
function tejido(x,P,w,col,o={}){// P: puntos [x,y] muestreados; franjas de color y puntadas
 const n=P.length;if(n<3)return;const Nn=P.map((p,i)=>{const a=P[max(0,i-1)],b=P[min(n-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[-(b[1]-a[1])/l,(b[0]-a[0])/l]});const I=P.map((p,i)=>[p[0]+Nn[i][0]*w/2,p[1]+Nn[i][1]*w/2]),D=P.map((p,i)=>[p[0]-Nn[i][0]*w/2,p[1]-Nn[i][1]*w/2]);
 x.lineJoin='round';S(x,null,Po([...I,...[...D].reverse()]),{lw:20});const st=o.st||5;for(let i=0;i<n-1;i++){const c=col[Math.floor((i+(o.off||0))/st)%col.length];x.beginPath();x.moveTo(...I[i]);x.lineTo(...I[i+1]);x.lineTo(...D[i+1]);x.lineTo(...D[i]);x.closePath();x.fillStyle=c;x.fill();x.lineWidth=2;x.strokeStyle=c;x.stroke()}
 for(let i=0;i<n-1;i++)for(const q of[-.3,0,.3]){const a=P[i],b=P[i+1],N1=Nn[i];const m=[(a[0]+b[0])/2+N1[0]*w*q,(a[1]+b[1])/2+N1[1]*w*q],dx=(b[0]-a[0])*.42,dy=(b[1]-a[1])*.42;L(x,'rgba(30,10,50,.24)',3.5,x=>{x.moveTo(m[0]-dx+N1[0]*w*.11,m[1]-dy+N1[1]*w*.11);x.lineTo(m[0]+dx*.4,m[1]+dy*.4);x.lineTo(m[0]-dx-N1[0]*w*.11,m[1]-dy-N1[1]*w*.11)})}
 x.save();x.globalAlpha*=.2;x.beginPath();D.forEach((p,i)=>x[i?'lineTo':'moveTo'](lerp(P[i][0],p[0],.72),lerp(P[i][1],p[1],.72)));x.lineWidth=w*.26;x.strokeStyle='#1a0640';x.lineCap='butt';x.stroke();x.restore()}
const BC=['#e0304a','#fff6ea','#3457c0','#fff6ea'];
const bufanda={cam:()=>({x:965,y:560,z:1.06}),mueve(V,C){esconde(V,'li');const t=C.ta;V.gb.rot+=sin(seg(t,.0,.5)*PI)*.12;V.gb.mira=t<.45?[.9,-.1]:[-.9,.05];V.us.mira=[.85,.1];const d=t-1.0;if(d>0)V.us.y-=abs(sin(d*9))*22*Math.exp(-d*1.6)},
 f0(x,C){},f1(x,C){const t=C.ta,T=C.T,A=C.pos('us'),B=C.pos('gb'),d=min(1,C.d/3);
  const ov=a=>[A.x+cos(a)*A.r*1.05,A.y+A.r*.68+sin(a)*A.r*.2];
  // recorrido: de la bola inglesa, en arco, hasta dar la vuelta al cuello de EE. UU.
  const S0=[B.x-B.r*.55,B.y+B.r*.72],F=ov(.05),pts=[];for(let i=0;i<=44;i++){const u=i/44,on=sin(u*9-T*4)*26*sin(u*PI);pts.push([lerp(S0[0],F[0],u),lerp(S0[1],F[1],u)+sin(u*PI)*-26+on+90*sin(u*PI)*(seg(t,1.1*d,1.7*d))])}for(let i=1;i<=26;i++)pts.push(ov(.05+i/26*(PI*.98)));
  const av=eo(seg(t,.06,.95*d)),n=Math.round(pts.length*av);
  // ovillo y agujas
  const ox=B.x+B.r*.98,oy=812;L(x,INK,12,x=>{x.moveTo(ox,oy);x.quadraticCurveTo(B.x+B.r*.4,880,B.x-B.r*.2,852)});L(x,'#e0304a',5,x=>{x.moveTo(ox,oy);x.quadraticCurveTo(B.x+B.r*.4,880,B.x-B.r*.2,852)});en(x,ox,oy,pop(t,.02,.25),-T*3*(1-seg(t,1,1.4)),x=>{S(x,'#e0304a',Ci(0,0,58),{lw:9,sd:[-10,-10]});for(let i=0;i<4;i++)L(x,'rgba(110,0,30,.55)',5,x=>x.ellipse(0,0,54,12+i*12,i*.8,.2,2.9))});
  for(const q of[-1,1])en(x,ox+q*8,oy-34,pop(t,.06,.25),q*.45+sin(T*9*(t<1?1:.3)+q)*.1,x=>{S(x,'#ffd27a',R(-6,-130,12,150,6),{lw:7});S(x,'#37b36b',Ci(0,-134,14),{lw:7})});
  if(n>2){const P=pts.slice(0,n),e=P.at(-1),a=P.at(-2),g=Math.atan2(e[1]-a[1],e[0]-a[0]);
   const fleco=(p,g,w)=>en(x,p[0],p[1],1,g,x=>{for(let i=-2;i<=2;i++)for(const[c,l]of[[INK,17],['#fff6ea',8]])L(x,c,l,x=>{x.moveTo(-4,i*w*.2);x.quadraticCurveTo(20,i*w*.22+sin(T*7+i)*5,38,i*w*.25+sin(T*7+i)*8)})});
   fleco(e,g,70);tejido(x,P,72,BC,{st:4})}
  // nudo y punta colgando
  const k=pop(t,1.0*d,.28);if(k){const p=ov(2.2);const c=[];for(let i=0;i<=12;i++)c.push([p[0]-6+sin(i*.5-T*3)*i*1.3-i*2,p[1]+i*9.5*k]);const e=c.at(-1);en(x,e[0],e[1],1,PI/2,x=>{for(let i=-2;i<=2;i++)for(const[c,l]of[[INK,16],['#fff6ea',7]])L(x,c,l,x=>{x.moveTo(-4,i*12);x.lineTo(30,i*14+sin(T*6+i)*5)})});tejido(x,c,64,BC,{st:3,off:1});en(x,p[0],p[1]-4,k,.1,x=>S(x,'#e0304a',R(-44,-40,88,80,26),{lw:10,sd:[-9,-9],in:x=>{for(let i=-3;i<4;i++)L(x,'rgba(110,0,30,.4)',5,x=>{x.moveTo(i*16-6,-40);x.lineTo(i*16+6,0);x.lineTo(i*16-6,40)})}}));for(let i=0;i<5;i++){const q=(t*.7+i*.2)%1;if(t>1.15*d)corazon(x,A.x-150+i*80+sin(T*4+i)*16,A.y-A.r*1.2-q*130,30*sin(q*PI)+1,sin(T*3+i)*.3)}}}};

export default{vaso,eco,mapatienda,carrito,recibo,propina,bus,vasorojo,ventanilla,torrevegas,kevin,atardecer,aire,cubo,artificio,tarta,mesareunion,pergamino,sierra,asoma,baguette,bufanda};

export const KEV=kev;

export const VA_=vasoAtras,VF_=vasoFrente;
