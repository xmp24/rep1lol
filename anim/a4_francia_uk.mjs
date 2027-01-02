// ACTOS 6 y 7 (Francia, Reino Unido, pub) + coche de todos los actos
import * as N from '../nucleo.mjs';import {actua,pintaCara} from '../cara.mjs';import {hat} from '../gorros.mjs';
const {INK,clamp,lerp,seg,eo,eio,back,rnd,txt,rr,createCanvas}=N,TAU=6.28319,S=Math.sin,Co=Math.cos,ab=Math.abs;
// ---------------------------------------------------------------- utiles
const P=(x,fill,f,lw=8,st=INK)=>{x.beginPath();f(x);if(fill){x.fillStyle=fill;x.fill()}if(lw){x.lineWidth=lw;x.strokeStyle=st;x.lineJoin=x.lineCap='round';x.stroke()}};
const En=(x,f,g)=>{x.save();x.beginPath();f(x);x.clip();g(x);x.restore()};
const circ=(a,b,r)=>x=>{x.moveTo(a+r,b);x.arc(a,b,r,0,TAU)},el=(a,b,r,s,g=0)=>x=>x.ellipse(a,b,r,s,g,0,TAU),caja=(a,b,w,h,r=0)=>x=>x.roundRect(a,b,w,h,r),pol=(...p)=>x=>{p.forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));x.closePath()};
const SH='rgba(20,5,40,.24)',LT='rgba(255,255,255,.42)';
const L=(x,col,lw,...p)=>{x.beginPath();p.forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));x.lineWidth=lw;x.strokeStyle=col;x.lineCap=x.lineJoin='round';x.stroke()};
const cu=(x,col,lw,f)=>{x.beginPath();f(x);x.lineWidth=lw;x.strokeStyle=col;x.lineCap=x.lineJoin='round';x.stroke()};
/** forma rellena con sombra a la derecha y brillo */
const F=(x,col,f,{lw=8,dx=18,sh=SH}={})=>{P(x,col,f,0);En(x,f,x=>{x.fillStyle=sh;x.save();x.beginPath();x.rect(-3000,-3000,6000,6000);x.translate(-dx,-dx*.3);f(x);x.fill('evenodd');x.restore()});P(x,null,f,lw)};
const G=(x,X,Y,o,fn)=>{x.save();x.translate(X,Y);if(o.rot)x.rotate(o.rot);if(o.s!=null)x.scale(o.s,o.s);if(o.sx!=null||o.sy!=null)x.scale(o.sx??1,o.sy??1);if(o.al!=null)x.globalAlpha*=o.al;fn(x);x.restore()};
const pop=(t,a=0,d=.34)=>{const q=seg(t,a,a+d);return q<=0?0:back(q)};
const estr=(a,b,r,k=.42,g=0,n=5)=>x=>{for(let i=0;i<2*n;i++){const z=i%2?r*k:r,w=-Math.PI/2+g+i*Math.PI/n;x[i?'lineTo':'moveTo'](a+Co(w)*z,b+S(w)*z)}x.closePath()};
const coraz=(a,b,r)=>x=>{x.moveTo(a,b+r*.9);x.bezierCurveTo(a-r*1.5,b-r*.1,a-r*.8,b-r*1.1,a,b-r*.35);x.bezierCurveTo(a+r*.8,b-r*1.1,a+r*1.5,b-r*.1,a,b+r*.9);x.closePath()};
const chispa=(x,a,b,r,col='#fff6c8')=>{x.save();x.fillStyle=col;x.beginPath();estr(a,b,r,.16,0,4)(x);x.fill();x.restore()};
const gota=(x,a,b,r,col='#6fc8ff',rot=0)=>G(x,a,b,{rot},x=>P(x,col,x=>{x.moveTo(0,-r*1.5);x.quadraticCurveTo(r*1.1,0,0,r*.9);x.quadraticCurveTo(-r*1.1,0,0,-r*1.5);x.closePath()},Math.max(3,r*.32)));
const polvo=(x,a,b,t,n=6,R=60,col='255,255,255',sd=3)=>{if(t<=0||t>.6)return;const r=rnd(sd),q=t/.6;for(let i=0;i<n;i++){const g=Math.PI+(i+.5)/n*Math.PI,d=R*(.5+r())*eo(q)*1.6;x.fillStyle=`rgba(${col},${.85*(1-q)})`;x.beginPath();x.arc(a+Co(g)*d*1.5,b+S(g)*d*.55,R*.3*(1-.5*q)*(.7+r()*.6),0,TAU);x.fill()}};
const rayos=(x,a,b,r0,r1,n,col,rot=0,lw=8)=>{for(let i=0;i<n;i++){const g=rot+i/n*TAU;L(x,col,lw,[a+Co(g)*r0,b+S(g)*r0],[a+Co(g)*r1,b+S(g)*r1])}};
/** cuando empieza una palabra, en segundos del plano */
const pal=(C,re,def)=>{const w=C.p.T.w.find(w=>re.test(w[0]));return w?w[1]-C.p.t0:def*C.d};
const enBola=(x,q,fn)=>{x.save();const r=q.r;x.translate(q.x,q.y);x.translate(0,r*.95);x.rotate(q.rot||0);x.scale(q.sx||1,q.sy||1);x.translate(0,-r*.95);fn(x,r);x.restore()};
const CACHE={};const spr=(k,w,h,fn,e=2)=>CACHE[k]??=(()=>{const c=createCanvas(w*e,h*e),x=c.getContext('2d');x.scale(e,e);x.translate(w/2,h/2);x.lineJoin=x.lineCap='round';fn(x);c.w=w;c.h=h;return c})();
const pon=(x,c,X,Y,o={})=>G(x,X,Y,o,x=>x.drawImage(c,-c.w/2,-c.h/2,c.w,c.h));
const nota=(x,a,b,s,col,rot=0,d=0)=>G(x,a,b,{rot,s},x=>{for(const[c,w]of[[INK,13],[col,0]]){if(w){L(x,c,20,[13,0],[13,-58]);if(d)L(x,c,20,[13,-58],[58,-70],[58,-12]);else cu(x,c,20,x=>{x.moveTo(13,-58);x.quadraticCurveTo(40,-50,36,-22)});P(x,c,el(0,0,16,12,-.3),14);if(d)P(x,c,el(45,-12,16,12,-.3),14)}else{L(x,c,8,[13,0],[13,-58]);if(d){L(x,c,8,[58,-70],[58,-12]);L(x,c,14,[13,-56],[58,-68])}else cu(x,c,8,x=>{x.moveTo(13,-58);x.quadraticCurveTo(40,-50,36,-22)});P(x,c,el(0,0,16,12,-.3),0);if(d)P(x,c,el(45,-12,16,12,-.3),0)}}});
const moneda=(x,a,b,r,giro=0,s='€')=>G(x,a,b,{sx:Math.max(.12,ab(Co(giro)))},x=>{P(x,'#ffc928',circ(0,0,r),r*.16);P(x,null,circ(0,0,r*.72),r*.08,'#c98a10');txt(x,s,0,r*.06,r*1.15,{sw:0,fill:'#a8660a'});cu(x,'rgba(255,255,255,.8)',r*.1,x=>x.arc(0,0,r*.84,3.5,4.5))});
const voz=(x,a,b,s,T)=>{}; // (reservado)

// ================================================================ FRANCIA
const MX=948,MY=730;
function mesaCafe(x,k=1){ // mesita redonda de marmol con mantel
 G(x,MX,MY,{},x=>{x.fillStyle='rgba(10,6,24,.26)';x.beginPath();x.ellipse(0,134,140,20,0,0,TAU);x.fill();
  for(const q of[-1,1]){cu(x,INK,26,x=>{x.moveTo(0,92);x.quadraticCurveTo(q*30,126,q*96,130)});cu(x,'#4a4658',12,x=>{x.moveTo(0,92);x.quadraticCurveTo(q*30,126,q*96,130)})}
  F(x,'#4a4658',caja(-15,10,30,100,8),{dx:9});F(x,'#6a6580',el(0,98,26,13),{dx:6,lw:7});
  F(x,'#d9d3dd',x=>{x.ellipse(0,18,172,38,0,0,Math.PI);x.lineTo(-172,0);x.lineTo(172,0);x.closePath()},{dx:26});
  P(x,'#f7f3f4',el(0,0,172,38));En(x,el(0,0,168,35),x=>{for(const[a,b,c,d]of[[-160,-8,-60,22],[40,-36,130,10],[-90,-34,-20,-6],[70,8,165,2]])cu(x,'rgba(120,110,140,.38)',4,x=>{x.moveTo(a,b);x.bezierCurveTo(a+30,b+18,c-30,d-16,c,d)})});
  // mantel a cuadros, en rombo, que cuelga por delante
  const tela=x=>{x.moveTo(-148,-2);x.lineTo(0,-32);x.lineTo(148,-2);x.quadraticCurveTo(140,20,112,28);x.quadraticCurveTo(64,46,0,104);x.quadraticCurveTo(-64,46,-112,28);x.quadraticCurveTo(-140,20,-148,-2);x.closePath()};
  P(x,'#fff',tela,0);En(x,tela,x=>{x.fillStyle='rgba(222,44,62,.55)';for(let i=-4;i<5;i++){x.beginPath();pol([i*40-10,-40],[i*40+10,-40],[i*40+10+i*3,120],[i*40-10+i*3,120])(x);x.fill()}for(const[a,h]of[[-26,7],[-8,9],[14,12],[40,18],[74,20]]){x.fillRect(-170,a,340,h)}x.fillStyle=SH;x.beginPath();x.moveTo(-170,30);x.quadraticCurveTo(0,52,170,30);x.lineTo(170,22);x.quadraticCurveTo(0,40,-170,22);x.fill();x.fillStyle='rgba(255,255,255,.35)';x.fillRect(-150,-40,80,160)});P(x,null,tela,7)})}
/** vaso grande; base en (0,0) */
function vaso(x,niv,t,{paja=1,agita=0}={}){const H=150,a=35,b=50,w=y=>lerp(a,b,y/H),f=pol([-b,-H],[b,-H],[a,0],[-a,0]);
 if(paja){L(x,INK,20,[-8,-12],[20,-178],[58,-196]);L(x,'#fff',10,[-8,-12],[20,-178],[58,-196]);for(let i=0;i<7;i++){const q=i/7;L(x,'#e23346',10,[lerp(-8,20,q),lerp(-12,-178,q)],[lerp(-8,20,q+.06),lerp(-12,-178,q+.06)])}}
 P(x,'rgba(225,245,255,.42)',f,0);if(niv>.02){const y=-10-(H-34)*niv,ww=w(-y)-5;P(x,'rgba(92,190,248,.78)',x=>{x.moveTo(-a+5,-7);x.lineTo(-ww,y+S(t*6)*3);x.quadraticCurveTo(-ww*.3,y-6+S(t*6+2)*5-agita*8,0,y);x.quadraticCurveTo(ww*.4,y+6+S(t*6+3)*5+agita*8,ww,y+S(t*6+4)*3);x.lineTo(a-5,-7);x.closePath()},0);cu(x,'rgba(255,255,255,.9)',5,x=>{x.moveTo(-ww+4,y+S(t*6)*3);x.quadraticCurveTo(0,y+S(t*6+2)*6,ww-4,y+S(t*6+4)*3)});for(let i=0;i<4;i++){const q=(t*.6+i*.27)%1;x.fillStyle=`rgba(255,255,255,${.8*(1-q)})`;x.beginPath();x.arc(-18+i*13,lerp(-12,y+8,q),4,0,TAU);x.fill()}}
 L(x,'rgba(255,255,255,.85)',8,[-b+15,-H+22],[-a+12,-26]);P(x,null,f,8);P(x,'rgba(255,255,255,.35)',el(0,-H,b,9),6)}
const cubo=(x,a,b,s,r)=>G(x,a,b,{rot:r},x=>{P(x,'#bfe9ff',caja(-s/2,-s/2,s,s,s*.2),6);x.fillStyle='rgba(255,255,255,.85)';x.beginPath();x.roundRect(-s*.32,-s*.32,s*.3,s*.16,4);x.fill();x.beginPath();x.arc(s*.2,s*.2,s*.07,0,TAU);x.fill()});
const mesa={f1(x,C){const cap=C.p.l.cap,A=/Water, please/.test(cap),B=/refill/.test(cap);const e=A?pop(C.ts,0,.34):1;
  G(x,0,(1-e)*260,{},x=>mesaCafe(x));
  const top=MY-4;
  if(A){ // el vaso llega patinando; EE. UU. suena con un vaso a rebosar de hielo
   const q=eo(seg(C.t,.12,.5)),X=lerp(MX+30,MX-34,q),v=1-q;if(C.t>.1)G(x,X,top+6-v*560,{rot:.34*v+S(C.t*22)*.07*Math.exp(-(C.t-.1)*4)},x=>vaso(x,.72,C.T,{agita:v*2}));
   const k=pop(C.t,C.d*.44,.3);if(k>0){const fl=S(C.T*2.4)*6;for(const[a,b,r,d]of[[800,470,13,0],[835,425,20,.06]]){const z=pop(C.t,C.d*.4+d,.2);if(z)P(x,'#fff',circ(a,b+fl,r*z),7)}
    G(x,985,290+fl,{s:k},x=>{const nube=x=>{const n=9;for(let i=0;i<=n;i++){const g=i/n*TAU,X=Co(g)*128,Y=S(g)*112;if(!i)x.moveTo(X,Y);else{const h=(i-.5)/n*TAU;x.quadraticCurveTo(Co(h)*182,S(h)*160,X,Y)}}x.closePath()};F(x,'#fff',nube,{dx:16,sh:'rgba(90,110,190,.18)'});
     G(x,0,92,{s:.86,rot:S(C.T*3)*.05},x=>{const r=rnd(8);for(let i=0;i<6;i++){const b=ab(S(C.T*5+i*1.3))*12;cubo(x,-42+i*17+r()*6,-158-(i%3)*20-b,38,r()*2-1+S(C.T*3+i)*.1)}vaso(x,.86,C.T,{paja:0});for(let i=0;i<5;i++)cubo(x,[-16,18,-22,14,0][i],[-28,-44,-78,-92,-120][i],33,i*.7+S(C.T*2+i)*.12)});for(let i=0;i<3;i++)chispa(x,[-104,104,86][i],[-46,10,-66][i],22*ab(S(C.T*4+i*2)),'#7fd0ff')})}}
  else if(B){ // se lo bebe de un sorbo y lo planta pidiendo mas
   const s=seg(C.t,.05,.5),g=seg(C.t,.5,.66),h=seg(C.t,.66,.78),X=lerp(MX-34,MX-90,eio(seg(C.t,0,.18))),alt=Math.sin(g*Math.PI*.5)*70*(1-h*h);const niv=.72*(1-s);
   G(x,X+50*h,top+6-alt,{rot:-.16*(1-g)+.1*g*(1-h),sx:1+.14*S(h*Math.PI),sy:1-.14*S(h*Math.PI)},x=>vaso(x,niv,C.T,{agita:s}));
   if(s<1){for(let i=0;i<4;i++){const q=(C.t*5+i/4)%1;L(x,'rgba(255,255,255,.9)',6,[X+66+q*20,top-180-i*16],[X+92+q*20,top-188-i*20])}}
   const z=C.t-.78;if(z>0){const k=Math.exp(-z*5);if(k>.05)rayos(x,X+50,top-10,92,92+50*k,9,'#fff',.3,8*k+2);const ro=z*3.2;G(x,MX-2,top-250+S(C.T*5)*6,{s:pop(z,0,.3),rot:0},x=>{for(const w of[24,12])for(let i=0;i<2;i++){const g=ro+i*Math.PI;cu(x,w==24?INK:'#4fc0ff',w,x=>x.arc(0,0,58,g,g+2.2));const e=g+2.35,a=Co(e)*58,b=S(e)*58;G(x,a,b,{rot:e+Math.PI/2},x=>P(x,w==24?INK:'#4fc0ff',pol([-22,-24],[20,0],[-22,24]),w==24?10:0))}gota(x,0,6,24)})}
   }
  else{ // c: llega el platillo con la cuenta
   G(x,MX-54,top+6,{rot:S(C.t*26)*.05*Math.exp(-C.t*5)},x=>{vaso(x,.0,C.T);const q=(C.T*1.1)%1;if(C.t>.2)gota(x,47,-150+q*q*130,7*(1-q*.4))});
   const q=seg(C.t,.18,.42),Y=lerp(-420,0,q*q),b=Math.exp(-Math.max(0,C.t-.42)*7)*(C.t>.42?1:0);G(x,MX+66,top+Y-ab(S((C.t-.42)*16))*26*b,{sx:1+.12*b,sy:1-.12*b},x=>{F(x,'#c9ccd8',el(0,0,74,17),{dx:12,lw:7});P(x,'#eef0f6',el(0,-4,56,10),4);G(x,0,-12,{rot:-.08+S(C.T*5)*.03},x=>{F(x,'#fffdf2',x=>{x.moveTo(-36,2);x.lineTo(-30,-92);x.lineTo(34,-96);x.lineTo(38,0);x.closePath()},{dx:9,lw:7});for(let i=0;i<3;i++)L(x,'rgba(23,18,31,.35)',5,[-18,-74+i*18],[20-i*8,-76+i*18]);txt(x,'€ ?',3,-22,30,{sw:0,fill:'#d8283a'})})});if(C.t>.42)polvo(x,MX+66,top+4,C.t-.42,5,34)}
 }};
const ticket={f1(x,C){const n=C.arg=='1'?1:4,t=C.ts;const e=pop(t,0,.3);mesaCafe(x);const X=MX-4,Y=MY-6;
  const din=t-.42,sac=din>0?S(din*42)*Math.exp(-din*6):0;
  // ticket (detras de la caja) que brota y se riza
  const q=eo(seg(t,.44,.8)),h=270*q,bal=S(C.T*2.6)*.05+.05;if(q>0)G(x,X-6,Y-218*e,{rot:bal*q},x=>{const w=98,f=x=>{x.moveTo(-w,16);x.lineTo(-w+4,-h);for(let i=0;i<9;i++)x.lineTo(-w+4+(i+.5)*(2*w-4)/9,-h+(i%2?0:-15));x.lineTo(w,-h);x.lineTo(w,16);x.closePath()};F(x,'#fffdf3',f,{dx:16});En(x,f,x=>{x.translate(0,-h);txt(x,n==4?'WATER':'TOILET',0,42,42,{sw:0,fill:'#4a4456'});for(let i=0;i<11;i++)L(x,'#4a4456',5,[-76+i*14,76],[-70+i*14,76]);const z=1+.10*ab(S(C.T*4));txt(x,n+' €',0,152,98*z,{fill:'#e02a40',sw:0});L(x,'#4a4456',5,[-70,228],[70,228])})});
  G(x,X,Y,{s:e,rot:sac*.05,sx:1+ab(sac)*.05,sy:1-ab(sac)*.06},x=>{ // caja registradora antigua
   const ca=eo(seg(t,.42,.6))*(1-.18*seg(t,.6,.8));
   F(x,'#8a4f22',caja(-118,-54,236,54,10));G(x,-10*ca,20*ca,{s:1+.05*ca},x=>{F(x,'#a9642e',caja(-104,-46,208,38,7),{dx:12,lw:7});P(x,'#ffd35a',circ(0,-27,8),5)});
   F(x,'#d9a22a',x=>{x.moveTo(-112,-54);x.bezierCurveTo(-108,-130,-92,-150,-84,-206);x.lineTo(84,-206);x.bezierCurveTo(92,-150,108,-130,112,-54);x.closePath()},{dx:24});
   cu(x,'rgba(255,255,255,.55)',9,x=>{x.moveTo(-94,-72);x.bezierCurveTo(-90,-130,-78,-150,-72,-186)});cu(x,'#a8741a',5,x=>{x.moveTo(-70,-192);x.lineTo(70,-192)});
   const r=Math.floor(t*14);for(let j=0;j<3;j++)for(let i=0;i<4;i++){const d=(r%12==j*4+i)&&t<.5?5:0;P(x,['#fff','#e8404e','#fff'][j],circ(-57+i*38,-156+j*32+d,12),6);x.fillStyle='rgba(20,5,40,.2)';x.beginPath();x.arc(-54+i*38,-153+j*32+d,7,0,TAU);x.fill()}
   F(x,'#7a4a1e',caja(-96,-226,192,26,9),{lw:7});
   G(x,118,-120,{rot:-1.1+eio(seg(t,.3,.42))*1.3-seg(t,.5,.7)*.9},x=>{L(x,INK,22,[0,0],[46,-30]);L(x,'#c9ccd8',10,[0,0],[46,-30]);P(x,'#e8404e',circ(52,-34,15),7)})});
  // campanilla
  const B=[X+128,Y-226];G(x,B[0],B[1],{s:.86*pop(t,.24,.26),rot:sac*.5},x=>{F(x,'#ffd02e',x=>{x.moveTo(-44,22);x.bezierCurveTo(-34,8,-38,-46,0,-48);x.bezierCurveTo(38,-46,34,8,44,22);x.closePath()},{dx:12,lw:7});P(x,'#c98a10',circ(sac*14,30,10),6);P(x,'#ffd02e',circ(0,-54,8),6);cu(x,'rgba(255,255,255,.8)',6,x=>{x.moveTo(-22,4);x.quadraticCurveTo(-22,-26,-8,-34)})});
  if(din>0){const k=Math.exp(-(din%.95)*4.5);if(k>.08)for(const q of[-1,1])for(let i=0;i<2;i++)cu(x,`rgba(255,212,46,${k})`,9,x=>{const g=q<0?Math.PI:0;x.arc(B[0],B[1]-6,70+i*26+(1-k)*16,g-.42,g+.42)})}
  // monedas que saltan del cajon
  for(let i=0;i<n+1;i++){const z=(t-.46-i*.05)/.8;if(z>0&&z<1){const g=-1.9+i*.5,vx=Co(g)*210,vy=-420-i*24;moneda(x,X+vx*z,Y-30+vy*z+760*z*z,22,z*14+i)}}
 }};
// patitas cruzadas
const bano=T=>{const q=S(T*9.5);return{dx:q*12,dy:-112-ab(S(T*9.5))*12,rot:q*.07,q}};
const piernascruz={cam:q=>({x:800,y:540,z:1.05}),
 mueve(V,C){const b=bano(C.T);V.us.x+=b.dx-40;V.us.y=850-V.us.r*.95+b.dy;V.us.rot=b.rot;V.us.sx=1-.03*b.q;V.fr.x=1420;V.fr.mira=[-1,0]},
 f0(x,C){const e=C.e.p.us,b=bano(C.T),X=e.x-40,r=e.r;x.fillStyle='rgba(10,6,24,.28)';x.beginPath();x.ellipse(X,858,110,16,0,0,TAU);x.fill();
  const bota=(x,a,c,d,lev)=>G(x,a,c-lev,{sx:d},x=>{F(x,'#a35a28',x=>{x.moveTo(-22,-46);x.lineTo(20,-46);x.lineTo(20,-16);x.bezierCurveTo(44,-16,66,-8,66,8);x.lineTo(-20,8);x.closePath()},{dx:8,lw:7});L(x,INK,9,[-20,10],[66,10]);P(x,'#ffd42e',estr(0,-28,9,.45),3)});
  const pi=(s,lev)=>{const hx=X+b.dx+s*r*.34,hy=850+b.dy-26,kx=X-s*6+b.dx*.6+b.q*9*s,ky=806-lev*.5,fx=X-s*48;for(const[c,w]of[[INK,46],['#3f66c4',31]])cu(x,c,w,x=>{x.moveTo(hx,hy);x.quadraticCurveTo(kx+s*22,ky-26,fx,838-lev)});bota(x,fx,850,-s,lev)};
  pi(-1,Math.max(0,b.q)*20);pi(1,Math.max(0,-b.q)*20)},
 f1(x,C){const t=C.ts,T=C.T,e=pop(t,0,.3);const X=1110,pal2=C.d*.5,z=C.t-pal2,tem=z>0?S(z*46)*Math.exp(-((z)%.7)*6):0;
  G(x,X,852,{sy:e,rot:tem*.012},x=>{x.fillStyle='rgba(10,6,24,.28)';x.beginPath();x.ellipse(10,4,170,16,0,0,TAU);x.fill();
   F(x,'#3b6a58',caja(-148,-508,296,508,12),{dx:22});F(x,'#2b4f42',caja(-120,-420,240,420,6),{dx:0,lw:6});
   F(x,'#4fa184',caja(-110,-412,220,404,8),{dx:20,lw:7});for(const[a,h]of[[-388,120],[-176,140]]){P(x,'#438d73',caja(-82,a,118+46,h,8),6,'rgba(18,50,42,.75)');L(x,'rgba(255,255,255,.3)',6,[-70,a+12],[60,a+12])}
   // rotulo WC
   F(x,'#fff9e6',caja(-96,-494,192,64,14),{dx:10,lw:7});txt(x,'WC',0,-459,54,{sw:0,fill:'#1f4fae'});
   // cerradura de moneda
   G(x,-62,-226,{rot:tem*.06},x=>{F(x,'#e0ac35',caja(-44,-64,88,128,14),{dx:12,lw:7});P(x,INK,caja(-5,-48,10,34,5),0);L(x,'rgba(255,255,255,.7)',5,[-33,-50],[-33,20]);P(x,'#c0392f',circ(0,28,16),6);L(x,'#fff',6,[-8,28],[8,28])});
   G(x,-30,-130,{rot:tem*.5},x=>{L(x,INK,26,[0,0],[-46,0]);L(x,'#d9dce6',12,[0,0],[-46,0]);P(x,'#d9dce6',circ(0,0,12),6)})});
  // moneda imaginaria que senala la ranura
  const k=pop(t,.35,.25);if(k){const q=(T*1.3)%1,a=q<.7?eio(q/.7):1;G(x,lerp(900,1016,a),626+S(q*Math.PI)*-26,{s:k*(q>.86?1-(q-.86)/.14:1),al:.95},x=>moneda(x,0,0,34,0,'1€'))}
  if(tem&&z%.7<.25)rayos(x,X-82,720,58,88,8,'#fff',.2,7);
  // sudor
  const us=C.pos('us');for(let i=0;i<5;i++){const q=(T*1.5+i*.37)%1,s=i%2?1:-1;gota(x,us.x+s*(us.r*.95+q*70),us.y-us.r*.35-i*16-S(q*Math.PI)*60+q*50,19*(1-q*.5),'#7fd0ff',s*.7)}
 }};
/** tubo transparente con agua hasta k (0..1) */
function curva(pts,n=90){const o=[];const m=pts.length-1;for(let i=0;i<m;i++){const a=pts[Math.max(0,i-1)],b=pts[i],c=pts[i+1],d=pts[Math.min(m,i+2)];const K=Math.ceil(n/m);for(let j=0;j<K+(i==m-1?1:0);j++){const t=j/K,u=t*t,v=u*t;o.push([0,1].map(k=>.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*u+(3*b[k]-a[k]-3*c[k]+d[k])*v)))}}return o}
function tubo(x,q,R,k,T,bul=-1){const N_=q.length,nor=q.map((p,i)=>{const a=q[Math.max(0,i-1)],b=q[Math.min(N_-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[-(b[1]-a[1])/l,(b[0]-a[0])/l]});const an=i=>R*(1+.42*Math.exp(-Math.pow((i/N_-bul)*13,2)));
 const lado=(s,f,M=N_)=>{const o=[];for(let i=0;i<M;i++){const r=an(i)*f;o.push([q[i][0]+nor[i][0]*r*s,q[i][1]+nor[i][1]*r*s])}return o};const tr=(a,b)=>x=>{[...a,...b.reverse()].forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath()};
 P(x,'rgba(226,244,255,.5)',tr(lado(1,1),lado(-1,1)),0);const M=Math.round(k*N_);if(M>2){P(x,'#48b4f6',tr(lado(1,.8,M),lado(-1,.8,M)),0);const pt=lado(-1,.3,M);cu(x,'rgba(255,255,255,.55)',6,x=>pt.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p)));const c=q[M-1];P(x,'#48b4f6',circ(c[0],c[1],R*.8),0);for(let i=0;i<M/7;i++){const j=Math.floor((i*7+T*60)%M),s=(i*37%10)/10-.5;x.fillStyle='rgba(255,255,255,.8)';x.beginPath();x.arc(q[j][0]+nor[j][0]*R*s,q[j][1]+nor[j][1]*R*s,4+i%3,0,TAU);x.fill()}}
 const br=lado(1,.58);cu(x,'rgba(255,255,255,.75)',7,x=>br.slice(2,-2).forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p)));for(const s of[1,-1]){const l=lado(s,1);cu(x,INK,8,x=>l.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p)))}}
const TA=curva([[905,250],[905,330],[800,402],[560,392],[330,400],[262,520],[262,690]],84),TB=curva([[262,690],[290,800],[420,838],[600,842],[760,828],[880,770],[960,716],[1010,740],[1016,790]],84);
const aro=(x,a,b,r)=>G(x,a,b,{rot:r},x=>{F(x,'#e0ac35',caja(-40,-13,80,26,8),{dx:10,lw:7})});
const tuberia={K(C){const a=pal(C,/^put/i,.28),b=pal(C,/^take/i,.62);return clamp(C.t<a?seg(C.t,a-.45,a)*.5*0+.5*eio(seg(C.t,a-.35,a+.25)):.5*eio(seg(C.t,a-.35,a+.25))+.5*eio(seg(C.t,b-.5,b+.05)))},
 mueve(V,C){const k=this.K(C),h=S(clamp((k-.35)/.45)*Math.PI);V.us.sx*=1+.07*h;V.us.sy*=1+.03*h;V.us.x+=S(C.T*40)*3*h},
 f0(x,C){const k=this.K(C),e=pop(C.ts,0,.34);G(x,0,(1-e)*-420,{},x=>tubo(x,TA,27,clamp(k*2),C.T,k<.5?k*2:-1));G(x,0,(1-e)*-420,{},x=>{aro(x,262,560,0);
   // embudo + chorro
   const ch=seg(C.t,.25,.45);F(x,'#e0ac35',x=>{x.moveTo(820,178);x.lineTo(990,178);x.bezierCurveTo(984,232,936,236,934,272);x.lineTo(876,272);x.bezierCurveTo(874,236,826,232,820,178);x.closePath()},{dx:18});if(ch){P(x,'#48b4f6',x=>{x.moveTo(886,60);x.lineTo(924,60);x.lineTo(928+S(C.T*20)*4,178);x.lineTo(882+S(C.T*17)*4,178);x.closePath()},0);L(x,'rgba(255,255,255,.7)',6,[896,62],[896,172])}P(x,ch?'#48b4f6':'#a8741a',el(905,178,85,15),8);for(let i=0;i<4&&ch;i++){const q=(C.T*2.4+i/4)%1,s=i%2?1:-1;gota(x,905+s*(30+q*70),172-S(q*Math.PI)*46,8*(1-q*.4))}})},
 f1(x,C){const k=this.K(C),e=pop(C.ts,.06,.34);G(x,0,(1-e)*420,{},x=>{tubo(x,TB,27,clamp(k*2-1),C.T,k>.5?k*2-1:-1);aro(x,262,694,0);aro(x,905,757,.95);F(x,'#e0ac35',caja(978,776,76,30,8),{dx:10,lw:7});
   // ruedecilla
   G(x,960,690,{rot:C.T*2*(k>.5?3:.3)},x=>{for(let i=0;i<4;i++){const g=i*Math.PI/2;P(x,'#e8404e',circ(Co(g)*24,S(g)*24,13),6)}P(x,'#fff',circ(0,0,10),5)})});
  if(k>.97){const q=C.T;P(x,'#48b4f6',x=>{x.moveTo(996,806);x.lineTo(1036,806);x.lineTo(1042+S(q*21)*4,862);x.lineTo(990+S(q*18)*4,862);x.closePath()},0);L(x,'rgba(255,255,255,.75)',6,[1007,808],[1005,856]);P(x,'rgba(72,180,246,.9)',el(1016,866,92,15),6);for(let i=0;i<6;i++){const z=(q*2.1+i/6)%1,s=i%2?1:-1;gota(x,1016+s*(20+z*78),858-S(z*Math.PI)*48,8*(1-z*.4))}}
  // carteles
  const a=pop(C.ts,.3,.3),pa=pal(C,/^put/i,.28),pb=pal(C,/^take/i,.62);const car=(X,Y,s,col,z,rot,w)=>{const g=C.t-z,lat=g>0?Math.exp(-g*5)*.28:0;G(x,X,Y,{s:s*(1+lat),rot:rot+S(C.T*3+X)*.03},x=>{F(x,col,caja(-w/2,-58,w,116,22),{dx:14});P(x,null,caja(-w/2+12,-46,w-24,92,14),4,'rgba(255,255,255,.6)')})};
  if(a){car(1090,206,a,'#e8404e',pa,-.05,210);txt(x,'4 €',1090,212,84*a,{rot:-.05,sw:.16})}
  const b=pop(C.t,pb-.02,.3);if(b){const g=C.t-pb;if(g<.5)rayos(x,1035,600,120,120+90*eo(g*2),12,`rgba(255,255,255,${1-g*2})`,.2,10);G(x,0,0,{},x=>{const w=250;G(x,1020,600,{s:b,rot:.06+S(C.T*9)*.03},x=>{F(x,'#ffb31f',caja(-w/2,-62,w,124,22),{dx:14});P(x,null,caja(-w/2+12,-50,w-24,100,14),4,'rgba(255,255,255,.7)');txt(x,'+1 €',0,5,92,{sw:.16})})})}
 }};

// ---------------------------------------------------------------- quesos
const ojoQ=(x,l)=>{for(const[a,b,r]of l){P(x,'rgba(150,84,10,.55)',el(a,b,r,r*.78),0);x.fillStyle='rgba(90,40,0,.35)';x.beginPath();x.ellipse(a-r*.12,b-r*.2,r*.78,r*.5,0,0,TAU);x.fill()}};
const QZ=[
 x=>{F(x,'#f5b72a',caja(-44,-40,88,40,10),{dx:10,lw:6});P(x,'#ffd65c',el(0,-40,44,13),6);ojoQ(x,[[-20,-20,6],[8,-14,8],[28,-26,5]])},
 x=>{F(x,'#ffc93a',pol([-46,0],[-46,-30],[36,-58],[46,-30],[46,0]),{dx:10,lw:6});L(x,'#fff0a8',6,[-38,-29],[32,-52]);ojoQ(x,[[-24,-12,7],[6,-22,9],[28,-10,6],[22,-38,5]])},
 x=>{F(x,'#d8313f',circ(0,-32,32),{dx:10,lw:6});P(x,'#fff3c9',caja(-14,-46,28,22,5),4);P(x,'rgba(255,255,255,.6)',el(-16,-46,6,9,.5),0)},
 x=>{F(x,'#f6efe0',caja(-46,-28,92,28,12),{dx:10,lw:6});P(x,'#fffaf0',el(0,-28,46,14),6);P(x,'#ffe79a',pol([0,-28],[30,-18],[8,-14]),4)},
 x=>{F(x,'#eef0dd',pol([-42,0],[-34,-50],[34,-50],[42,0]),{dx:10,lw:6});for(const[a,b,r]of[[-18,-34,6],[6,-22,7],[20,-38,5],[-8,-12,5],[24,-12,6]]){P(x,'#5f86a8',el(a,b,r,r*.7,.4),0)}},
 x=>{F(x,'#b9b4bd',caja(-46,-30,92,30,15),{dx:9,lw:6});P(x,'#fff6e2',el(38,-15,10,14),5);for(let i=0;i<3;i++)L(x,'rgba(60,50,70,.4)',4,[-28+i*18,-26],[-32+i*18,-6])},
 x=>{F(x,'#c9c2b2',pol([-38,0],[-20,-54],[20,-54],[38,0]),{dx:9,lw:6});L(x,'#8f7a56',5,[-34,-14],[34,-14])},
 x=>{for(const[a,w]of[[0,42],[-20,36],[-40,28]]){F(x,['#ffdf8a','#ff9d3a','#fff2cf'][-a/20],caja(-w,a-20,2*w,20,9),{dx:8,lw:6})}}];
const queso=(i,osc)=>spr('q'+i+osc,110,80,x=>{x.translate(0,34);QZ[i](x);if(osc){x.globalCompositeOperation='source-atop';x.fillStyle='rgba(24,12,34,.72)';x.fillRect(-60,-80,120,90)}},1.5);
let PARED=null;const pared=()=>PARED??=(()=>{const c=createCanvas(2200,900),x=c.getContext('2d');x.translate(100,0);let g=x.createLinearGradient(0,0,0,860);g.addColorStop(0,'#2c1a1e');g.addColorStop(1,'#4a2b22');x.fillStyle=g;x.fillRect(-100,0,2200,812);const r=rnd(5);for(let i=0;i<34;i++){const a=-100+i*66;L(x,'rgba(10,4,10,.35)',4,[a,0],[a,800]);for(let j=0;j<3;j++)L(x,'rgba(255,190,120,.05)',3,[a+12+r()*40,r()*700],[a+12+r()*40,r()*700+80])}
 for(let j=0;j<8;j++){const y=102*(j+1)-10;x.fillStyle='rgba(0,0,0,.35)';x.fillRect(-100,y+14,2200,16);P(x,'#9a6236',caja(-120,y,2240,18,4),6);L(x,'#c98a52',4,[-100,y+5],[2100,y+5])}
 for(let i=0;i<6;i++){const a=-70+i*408;F(x,'#7d4c29',caja(a-15,-20,30,835,4),{dx:9,lw:6})}P(x,'#6b4023',caja(-120,792,2240,34,6),7);return c})();
const gerardo=(x,T,{boina=0,cara='sleepy',mira=null,gx=0,aplasta=0,tt=T,semi=5,R=68}={})=>{ // queso vivo, base en (0,0)
 const h=S(T*3.1),w=128*(1+.045*h)-aplasta*12,H=142*(1-.05*h)+aplasta*6;const f=x=>{x.moveTo(-w,-8);x.bezierCurveTo(-w-16,-H*.55,-w*.86,-H-6,-w*.3+gx,-H-4);x.bezierCurveTo(-w*.1+gx,-H-16*h-8,w*.2+gx,-H+8*h-6,w*.42+gx,-H-2);x.bezierCurveTo(w*.95,-H+2,w+14,-H*.5,w+2,-8);x.bezierCurveTo(w*.6,8,w*.5,-4+4*h,w*.2,6);x.bezierCurveTo(-w*.1,14,-w*.3,2,-w*.55,8);x.bezierCurveTo(-w*.8,14,-w,6,-w,-8);x.closePath()};
 F(x,'#f0b04a',f,{dx:26});En(x,f,x=>{x.fillStyle='rgba(255,250,232,.9)';x.beginPath();x.moveTo(-w-20,-H-40);x.lineTo(w+20,-H-40);x.lineTo(w+20,-H*.74);x.bezierCurveTo(w*.7,-H*.55-6*h,w*.55,-H*.95,w*.25,-H*.76);x.bezierCurveTo(0,-H*.6,-w*.2,-H*.9,-w*.45,-H*.78);x.bezierCurveTo(-w*.7,-H*.62+6*h,-w*.8,-H*.8,-w-20,-H*.7);x.fill();for(const[a,b,r]of[[-.78,-.3,12],[.74,-.36,14],[.84,-.14,8],[-.55,-.12,9]])P(x,'rgba(170,98,22,.5)',el(a*w,b*H,r,r*.75),0);for(const[a,b,r]of[[-.5,-.93,9],[.6,-.88,11],[.1,-.97,7]])P(x,'#8fb562',el(a*w,b*H,r*1.3,r*.7),0);P(x,LT,el(-w*.72,-H*.6,9,22,.25),0)});P(x,null,f,8);
 x.save();x.translate(gx*.7,-H*.47);pintaCara(x,R,actua(Array.isArray(cara)?cara:[cara],tt,2,T,0,mira,semi),{piel:'#e59a34'});x.restore();
 if(boina)G(x,gx-4,-H*.44,{rot:-.06,s:boina},x=>{G(x,0,-12,{},x=>hat(x,undefined,'fr',84,T));const b=x=>{x.translate(0,2);x.moveTo(0,16);x.bezierCurveTo(-12,8,-30,14,-42,22);x.quadraticCurveTo(-54,26,-60,10);x.bezierCurveTo(-62,36,-44,40,-30,36);x.quadraticCurveTo(-10,32,0,26);x.quadraticCurveTo(10,32,30,36);x.bezierCurveTo(44,40,62,36,60,10);x.quadraticCurveTo(54,26,42,22);x.bezierCurveTo(30,14,12,8,0,16);x.closePath()};P(x,'#2b2733',b,5)})};
const barril=(x,X)=>G(x,X,0,{},x=>{x.fillStyle='rgba(10,6,24,.3)';x.beginPath();x.ellipse(8,864,136,18,0,0,TAU);x.fill();const f=x=>{x.moveTo(-104,706);x.bezierCurveTo(-130,760,-130,810,-104,864);x.quadraticCurveTo(0,884,104,864);x.bezierCurveTo(130,810,130,760,104,706);x.closePath()};F(x,'#a5652f',f,{dx:30});En(x,f,x=>{for(const a of[-66,-24,24,66])cu(x,'rgba(60,26,8,.5)',5,x=>{x.moveTo(a*.9,700);x.quadraticCurveTo(a*1.2,785,a*.9,880)});for(const y of[742,832]){cu(x,INK,26,x=>{x.moveTo(-140,y-8);x.quadraticCurveTo(0,y+16,140,y-8)});cu(x,'#8b8f9f',14,x=>{x.moveTo(-140,y-8);x.quadraticCurveTo(0,y+16,140,y-8)})}});P(x,null,f);P(x,'#c98a4c',el(0,706,104,20))});
const peste=(x,T,X,Y,n,alc,dir)=>{for(let i=0;i<n;i++){const q=(T*.42+i/n)%1,a=S(Math.min(1,q*4)*Math.PI/2)*(1-q*q);x.save();x.globalAlpha*=a*.9;const bx=X+(i%3-1)*56+dir*q*alc,by=Y-q*210+(dir?q*q*60:0);for(const[c,w]of[['rgba(40,70,10,.45)',24],['#a6d845',15],['#d6f27a',5]])cu(x,c,w,x=>{for(let k=0;k<=12;k++){const z=k/12,px=bx+S(z*7+T*4+i*2)*17,py=by-z*92;k?x.lineTo(px,py):x.moveTo(px,py)}});x.restore()}};
function pueblo(x,X,Y,s,tipo,t,T,d,enf,mira){ // queso con pueblecito encima y cara de odio
 G(x,X,Y,{s,rot:S(T*(tipo?2.2:1.9)+tipo)*.018},x=>{x.fillStyle='rgba(10,6,24,.3)';x.beginPath();x.ellipse(6,4,160,18,0,0,TAU);x.fill();const A=tipo?{q:'#e2803a',c:'#ffb35c',te:'#4a6fb0',pa:'#eadfcb'}:{q:'#f3b62c',c:'#ffdc6a',te:'#d2463c',pa:'#fff3dc'};
  const H=132,top=-H;const casa=(a,w,h,sd)=>{F(x,A.pa,caja(a-w/2,top-h,w,h+6,2),{dx:8,lw:6});P(x,A.te,pol([a-w/2-9,top-h+3],[a,top-h-w*.62],[a+w/2+9,top-h+3]),6);const luzV=S(T*3+sd*2)>-.2;P(x,luzV?'#ffe14f':'#6b6a86',caja(a-7,top-h+12,14,16,3),4);P(x,'#7a4a24',caja(a-6,top-16,12,18,3),4)};
  casa(-98,42,40,1);casa(98,44,46,2);casa(-52,38,58,3);
  // iglesia
  const ca=tipo?34:8;F(x,A.pa,caja(ca-26,top-96,52,100,2),{dx:10,lw:6});P(x,A.te,pol([ca-33,top-92],[ca,top-(tipo?168:156)],[ca+33,top-92]),6);P(x,'#fff',circ(ca,top-66,13),5);L(x,INK,4,[ca,top-66],[ca,top-75]);L(x,INK,4,[ca,top-66],[ca+7,top-63]);P(x,'#7a4a24',caja(ca-9,top-28,18,30,9),4);
  if(!tipo)casa(56,36,46,4);else{P(x,'#4f9a4a',circ(-10,top-34,20),6);L(x,'#7a4a24',8,[-10,top-14],[-10,top])}
  // banderola
  const B=tipo?62:-22;L(x,INK,7,[ca,top-(tipo?168:156)],[ca,top-206]);P(x,tipo?'#3f7be0':'#e8404e',x=>{const y=top-206;x.moveTo(ca,y);x.quadraticCurveTo(ca+18,y-6+S(T*8)*5,ca+44,y+12+S(T*8+1)*6);x.lineTo(ca,y+28);x.closePath()},5);
  const f=x=>{x.moveTo(-146,top);x.lineTo(146,top);x.quadraticCurveTo(158,-60,146,-6);x.quadraticCurveTo(0,26,-146,-6);x.quadraticCurveTo(-158,-60,-146,top);x.closePath()};F(x,A.q,f,{dx:26});P(x,A.c,el(0,top,146,19),8);P(x,'rgba(90,150,60,.9)',el(0,top,118,11),0);
  // repone las fachadas sobre la tapa
  ojoQ(x,[[-118,-36,13],[-104,-88,9],[116,-44,12],[104,-92,9],[-84,-18,8],[92,-16,7]]);
  x.save();x.translate(0,-66);pintaCara(x,82,actua(enf,t,d,T,0,mira,tipo*3+4),{piel:A.q});x.restore()})}
const quesos={cam(q){return q.arg=='2'?{x:1270,y:566,z:1.4}:q.arg=='gerard'?{x:1130,y:590,z:1.3}:null},
 mueve(V,C){if(C.arg=='2'){V.us.x-=420;const a=pal(C,/^next/i,.45);V.fr.mira=C.t<a-.5?[-1,.1]:C.t<a+1?[1,.1]:[S(C.t*5)>0?1:-1,.1]}
  if(C.arg=='gerard'){const q=eio(seg(C.t,.1,.5)),r=S(C.T*5.2);V.fr.x+=q*(-62+r*13);V.fr.rot+=q*(-.1+r*.035);V.fr.mira=[-1,.2];V.us.x-=420}
  if(C.arg=='vivo'){const a=C.d*.5,q=eo(seg(C.t,a,a+.3));V.us.x-=q*50;V.us.rot-=q*.09;V.us.mira=[1,.2]}},
 f0(x,C){const T=C.T;
  if(C.arg==''){const c=pared();x.drawImage(c,-100,0);const r=rnd(21);const d=Math.min(1.5,C.d*.62);let onda=eo(seg(C.ts,.05,d));
   for(let j=0;j<8;j++)for(let i=0;i<28;i++){const k=Math.floor(r()*8),a=-64+i*75+(r()-.5)*9,y=102*(j+1)-7,ro=(r()-.5)*.08,dd=Math.hypot(a-1330,(y-560)*1.25)/1480*d*.9+r()*.08,q=C.ts-dd,s=.78+r()*.08;if(q<0){pon(x,queso(k,1),a,y-34*s,{s,rot:ro});continue}const b=Math.exp(-q*6)*S(q*22),sal=Math.max(0,S((q-.06)*9))*(q<.42?1:0)*16,vida=Math.max(0,S(T*3-a*.006+j*.7)-.93)*90;pon(x,queso(k,0),a,y-34*s-sal-vida,{rot:ro+b*.16,sx:s*(1-b*.12),sy:s*(1+b*.2)});if(q<.3){x.globalAlpha=1-q/.3;chispa(x,a+20,y-56,44*S(q/.3*Math.PI));x.globalAlpha=1}}
   x.save();x.globalCompositeOperation='lighter';const g=x.createRadialGradient(1330,500,60,1330,500,1500*Math.max(.05,onda));g.addColorStop(0,'rgba(255,190,70,.20)');g.addColorStop(.86,'rgba(255,180,60,.12)');g.addColorStop(.95,`rgba(255,220,120,${.34*(1-onda)})`);g.addColorStop(1,'rgba(255,180,60,0)');x.fillStyle=g;x.fillRect(-100,0,2200,812);x.restore();
   const rr2=rnd(4);for(let i=0;i<9;i++){const q=(T*.8+i*.31)%1;chispa(x,rr2()*1900,60+rr2()*640,26*S(q*Math.PI))}}
  if(C.arg=='vivo'||C.arg=='gerard')peste(x,T,945,560,C.arg=='vivo'?5:3,C.arg=='vivo'?-150:-30,1)},
 f1(x,C){const T=C.T,t=C.t;
  if(C.arg=='2'){const a=pal(C,/^next/i,.45)-.35,z=pal(C,/speak/i,.85),fr=C.pos('fr');const e1=pop(t,.02,.34),e2=pop(t,a,.34);const odio=z-1;
   if(e1)pueblo(x,812,860-(1-e1)*-340,.94,0,t,T,C.d,t<a?['happy']:['angry'],[1,-.1]);if(e2)pueblo(x,1758,860+(1-e2)*340,.94,1,t,T,C.d,['angry'],[-1,-.1]);polvo(x,812,864,t-.2,7,60);polvo(x,1772,864,t-a-.2,7,60);
   // venas de enfado y canonazos de migas por encima de la boina
   if(t>a+.35)for(const[X,s]of[[690,1],[1888,-1]]){const k=1+.16*S(T*14+s);G(x,X+s*10,664,{s:k*pop(t,a+.35,.2)},x=>{for(const g of[0,1,2,3])G(x,0,0,{rot:g*Math.PI/2},x=>{cu(x,INK,16,x=>x.arc(20,20,13,2.6,5.2));cu(x,'#ff3b4e',8,x=>x.arc(20,20,13,2.6,5.2))})})}
   if(t>odio)for(let i=0;i<5;i++){const q=((t-odio)*.95-i*.19);if(q<0||q>1)continue;const s=i%2?-1:1,x0=s>0?850:1770,x1=s>0?1750:830,X=lerp(x0,x1,q),Y=640-S(q*Math.PI)*330-(i*17);for(let k=1;k<4;k++){const w=Math.max(0,q-k*.03);P(x,`rgba(255,255,255,${.5-k*.13})`,circ(lerp(x0,x1,w),640-S(w*Math.PI)*330-i*17,13-k*2),0)}G(x,X,Y,{rot:T*9*s},x=>P(x,s>0?'#ffd24a':'#ff9a4a',pol([-17,12],[-15,-8],[16,-16],[18,12]),6));if(q<.14)P(x,'rgba(255,255,255,.8)',circ(x0,640,46*q/.14),0);if(q>.93)rayos(x,x1,640,16,46,7,'#fff',i,6)}}
  if(C.arg=='vivo'){barril(x,945);const a=C.d*.5,q=C.t-a,sal=q>0&&q<.3?S(q/.3*Math.PI)*46:0,av=eo(seg(C.t,a+.3,C.d))*-34;G(x,945+av+(q<0&&q>-.5?S(T*44)*3:0),706-sal,{rot:q>0?S(T*13)*.05:S(T*3)*.02},x=>gerardo(x,T,{cara:q<-.1?'sleep':q<.45?'shock':'happy',tt:9,mira:[-1,-.1],gx:q>0?-14:S(T*2.2)*12}));if(q>0&&q<.5)rayos(x,945,600-sal,170,170+60*eo(q*2),11,`rgba(255,255,255,${1-q*2})`,0,8);
   const r=rnd(6);for(let i=0;i<3;i++){const g=T*(2.3+i*.4)+i*2.1,X=945+Co(g)*(120+i*18),Y=520+S(g*1.7)*48;G(x,X,Y,{rot:S(g)*.4},x=>{P(x,'rgba(220,240,255,.9)',el(-6,-9,10,6,.5+S(T*60)*.5),3);P(x,'rgba(220,240,255,.9)',el(6,-9,10,6,-.5-S(T*60)*.5),3);P(x,INK,el(0,0,9,7),0)})}}
  if(C.arg=='gerard'){barril(x,945);const r=S(T*5.2),b=pop(C.t,.12,.34);G(x,945,706,{rot:-.02+r*.02},x=>gerardo(x,T,{boina:b||.001,cara:C.t<C.d*.6?'happy':'love',mira:[1,-.1],gx:-8+r*4,aplasta:1+r*.5}));for(let i=0;i<4;i++){const q=(T*.62+i/4)%1;G(x,985+S(q*6+i)*26-i*26,470-q*230,{s:S(Math.min(1,q*4)*Math.PI/2)*(1-q*q),rot:S(q*7+i)*.3},x=>{P(x,i%2?'#ff5f86':'#ffd24a',coraz(0,0,25),7);P(x,'rgba(255,255,255,.75)',el(-10,-9,5,7,.6),0)})}}
 }};

// ---------------------------------------------------------------- queso en spray
/** bote: base en (0,0), alto ~300 sin boquilla */
function bote(x,T,{pulsa=0,alas=0,vacio=0,ojos=0}={}){const w=66,H=236;
 if(alas)for(const s of[-1,1])G(x,s*58,-168,{sx:s,rot:0},x=>{const a=S(T*9)*.24-.12;x.rotate(-a);for(const[i,l]of[[2,70],[1,98],[0,122]])F(x,'#fff',x=>{x.moveTo(0,i*18-4);x.bezierCurveTo(l*.4,i*16-62+i*12,l*.9,i*16-58+i*12,l,i*18-34+i*8);x.bezierCurveTo(l*.9,i*18+2,l*.4,i*18+22,0,i*18+18);x.closePath()},{dx:8,lw:7,sh:'rgba(90,120,210,.25)'})});
 const c=caja(-w,-H,2*w,H,16);F(x,'#ff8a1e',c,{dx:26});En(x,c,x=>{x.fillStyle='#2f6fd6';x.fillRect(-w,-H,2*w,52);x.fillRect(-w,-46,2*w,50);L(x,'#fff',7,[-w,-H+54],[w,-H+54]);L(x,'#fff',7,[-w,-48],[w,-48]);x.fillStyle=SH;x.fillRect(w-26,-H,30,H);x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.roundRect(-w+12,-H+12,12,H-26,6);x.fill()});
 // etiqueta: cuna de queso sonriente
 G(x,0,-122,{rot:-.08},x=>{P(x,'#ffe14f',pol([-40,26],[-38,-8],[34,-36],[42,-6],[42,26]),7);ojoQ(x,[[28,12,6],[20,-18,5]]);P(x,INK,circ(-16,2,4.5),0);P(x,INK,circ(8,2,4.5),0);cu(x,INK,5,x=>x.arc(-4,8,8,.3,2.8))});txt(x,'CHEESE',0,-H+28,29,{sw:.0});
 P(x,null,c);F(x,'#dfe3ee',x=>{x.moveTo(-w+4,-H);x.quadraticCurveTo(-w+10,-H-26,-24,-H-30);x.lineTo(24,-H-30);x.quadraticCurveTo(w-10,-H-26,w-4,-H);x.closePath()},{dx:16,lw:7});
 G(x,0,-H-30+pulsa*9,{rot:pulsa*.16},x=>{F(x,'#fff',x=>{x.moveTo(-20,2);x.lineTo(-17,-32);x.lineTo(-7,-66);x.lineTo(7,-66);x.lineTo(17,-32);x.lineTo(20,2);x.closePath()},{dx:9,lw:7});P(x,'#e8404e',caja(-22,-8,44,14,5),6)})}
const NAR='#ff9a1f';const chorro=(x,pts,w)=>{if(pts.length<2)return;for(const[c,l]of[[INK,w+13],[NAR,w],['#ffc65a',w*.34]])cu(x,c,l,x=>pts.forEach((p,i)=>i?x.lineTo(p[0]-(l<w?w*.18:0),p[1]-(l<w?w*.2:0)):x.moveTo(p[0],p[1])))};
const rosa=(x,X,Y,s)=>G(x,X,Y,{s},x=>{for(const[a,w]of[[0,58],[-24,44],[-46,28]]){F(x,NAR,el(0,a,w,20),{dx:12,lw:7});cu(x,'#ffc65a',7,x=>x.ellipse(-4,a-3,w*.62,10,0,3.5,5.4))}P(x,NAR,x=>{x.moveTo(-14,-56);x.quadraticCurveTo(-2,-98,14,-92);x.quadraticCurveTo(8,-76,16,-58);x.closePath()},7)});
const migas=(x,q,T,n=16)=>enBola(x,q,(x,r)=>{const R=rnd(14);for(let i=0;i<n;i++){const g=R()*TAU,d=.2+.16*R(),a=Co(g)*d*r*1.1,b=.44*r+S(g)*d*r*.62;P(x,i%3?NAR:'#ffc65a',circ(a,b,r*(.028+R()*.03)),r*.022)}});
const halo=(x,a,b,T,r1,al=1)=>{x.save();x.globalAlpha*=al;const g=x.createRadialGradient(a,b,20,a,b,r1);g.addColorStop(0,'rgba(255,246,190,.95)');g.addColorStop(.35,'rgba(255,224,110,.55)');g.addColorStop(1,'rgba(255,214,80,0)');x.fillStyle=g;for(let i=0;i<14;i++){const w=T*.35+i/14*TAU,h=i%2?.14:.085;x.beginPath();x.moveTo(a,b);x.arc(a,b,r1,w-h,w+h);x.fill()}x.beginPath();x.arc(a,b,r1*.55,0,TAU);x.fill();x.restore()};
const spray={cam(q){return q.arg=='lata'?{x:760,y:575,z:1.42}:q.arg=='ofrece'?{x:1160,y:560,z:1.4}:q.arg=='prueba'||q.arg=='abraza'?{x:1265,y:590,z:1.5}:q.arg=='vacio'?{x:880,y:590,z:1.42}:null},
 mueve(V,C){const t=C.t,T=C.T;if(C.arg=='lata')for(const k in V)if(k!='it')V[k].oculta=true;if(C.arg=='lata')V.it.mira=[1,-.25];
  if(C.arg=='ofrece'){const p=this.emp(C);V.fr.x+=24+p*30;V.fr.rot=.07+p*.1;V.fr.mira=p>.4?[.8,-.5]:[-1,.2];V.us.x-=26;V.us.rot+=.05;V.us.mira=[1,.1]}
  if(C.arg=='prueba'){const a=C.d*.47,L_=C.d*.69;V.us.x-=90;if(t<a-.15){const q=S(t*7.5);V.fr.rot+=q*.13;V.fr.x+=q*16+18;V.fr.mira=[q>0?1:-.2,-.5]}else if(t<L_){V.fr.mira=[0,-.1]}else{const q=t-L_;V.fr.y-=eo(clamp(q/.4))*58+S(q*5)*10;V.fr.rot+=S(q*6)*.07;V.fr.sx=1+.05*Math.exp(-q*4);V.fr.mira=[0,-.5]}}
  if(C.arg=='abraza'){const b=S(T*2.4);V.us.x-=90;V.fr.rot=-.1+b*.05;V.fr.x+=-4+b*6;V.fr.sx=(V.fr.sx||1)*.985;if(t<C.d*.5)V.fr.mira=[S(t*7)>0?1:-1,0]}
  if(C.arg=='vacio'){const q=this.sac(C);V.fr.rot+=q*.06;V.fr.y-=ab(q)*12;V.fr.mira=[1,0]}},
 emp:C=>{const q=(C.t*1.25)%1;return C.t<.15?0:S(clamp(q/.6)*Math.PI)},sac:C=>C.t<C.d*.55?S(C.t*26)*clamp(C.t*5):0,
 f0(x,C){const T=C.T,t=C.t;
  if(C.arg=='lata'){x.fillStyle=`rgba(14,8,40,${.62*seg(t,0,.25)})`;x.fillRect(-200,-200,2400,1500);halo(x,975,410,T,720,eo(seg(t,.1,.5)));
   const v=x.createLinearGradient(0,0,0,640);v.addColorStop(0,'rgba(255,246,190,.65)');v.addColorStop(1,'rgba(255,236,150,.1)');x.fillStyle=v;x.beginPath();pol([900,-50],[1050,-50],[1170,640],[780,640])(x);x.fill()}
  if(C.arg=='prueba'){const q=t-C.d*.69;if(q>0){const f=C.pos('fr'),X=C.e.p.fr.x,Y=640;x.fillStyle=`rgba(255,140,30,${.9*clamp(q*6)})`;x.fillRect(-200,-200,2400,1500);for(let i=0;i<18;i++){const g=T*.7+i/18*TAU,R=1500*clamp(q*5);x.fillStyle=i%2?'#ffc83a':'#ff9a1f';x.beginPath();x.moveTo(X,Y);x.arc(X,Y,R,g,g+TAU/18);x.fill()}const z=x.createRadialGradient(X,Y,80,X,Y,520);z.addColorStop(0,'rgba(255,255,230,.95)');z.addColorStop(1,'rgba(255,255,200,0)');x.fillStyle=z;x.fillRect(-200,-200,2400,1500);if(q>0){const z=q,f={x:X,y:Y};if(z<.45)rayos(x,f.x,f.y,220,220+260*eo(z/.45),16,`rgba(255,255,255,${1-z/.45})`,0,14);for(let i=0;i<12;i++){const g=i/12*TAU+.3,d=eo(clamp(z/.8))*(330+(i%3)*50),X=f.x+Co(g)*d,Y=f.y+S(g)*d*.8+z*z*60;i%3?chispa(x,X,Y,40*ab(S(T*5+i)),'#fff'):G(x,X,Y,{rot:S(T*4+i)*.3},x=>P(x,'#ff5f86',coraz(0,0,24),7))}}}}
  if(C.arg=='abraza'){const g=x.createRadialGradient(1290,640,100,1290,640,620);g.addColorStop(0,'rgba(255,190,80,.5)');g.addColorStop(1,'rgba(255,170,60,0)');x.fillStyle=g;x.fillRect(300,-100,1700,1100)}},
 f1(x,C){const T=C.T,t=C.t;
  if(C.arg==''){const e=pop(C.ts,.02,.34),X=958,Y=720+S(T*2.6)*8;halo(x,X,Y-150,T,330*e,.85);const a=.42,u=seg(t,a,a+Math.min(1.1,C.d*.5)),pr=u>0&&u<1?1:0;
   // el chorro dibuja un corazon en el aire
   const H=[];for(let i=0;i<=60;i++){const g=i/60*TAU,s=S(g);H.push([X+6.3*16*s*s*s*1.0,268-6.1*(13*Co(g)-5*Co(2*g)-2*Co(3*g)-Co(4*g))+0])}const ini=[X,Y-330];const tr=curva([ini,[X-4,Y-350],[H[30][0],H[30][1]]],14).concat([...H.slice(30),...H.slice(1,31)]);const n=Math.round(u*tr.length);
   G(x,X,Y,{s:e,rot:S(T*3)*.05+(pr?S(T*60)*.012:0)},x=>bote(x,T,{pulsa:pr}));if(n>1){const q=u<1?tr.slice(0,n):tr.slice(15);chorro(x,q,20);if(u<1){const c=tr[n-1];for(let i=0;i<6;i++){const g=i*1.1+T*30;P(x,NAR,circ(c[0]+Co(g)*26,c[1]+S(g)*26,5),3)}}else for(let i=0;i<4;i++)chispa(x,X+[-118,116,70,-60][i],268+[-50,-20,74,60][i],30*ab(S(T*4+i*1.4)))}}
  if(C.arg=='lata'){const e=pop(t,.06,.34),fl=S(T*2)*9;G(x,975,0,{},x=>{F(x,'#a9642e',caja(-190,640,380,34,8),{dx:16});for(const s of[-1,1])P(x,'#7d4c29',pol([s*140-14,674],[s*140+14,674],[s*140+(s>0?14:-14),734]),7);L(x,'rgba(255,220,150,.6)',5,[-176,648],[170,648])});
   x.fillStyle='rgba(120,60,0,.35)';x.beginPath();x.ellipse(975,642,62-fl,9,0,0,TAU);x.fill();G(x,975,612+fl+(1-e)*-300,{s:.98,rot:S(T*1.5)*.03},x=>bote(x,T,{alas:1}));
   G(x,975,612+fl-362+(1-e)*-300,{rot:S(T*1.7)*.08},x=>{x.lineWidth=24;x.strokeStyle=INK;x.beginPath();x.ellipse(0,0,56,15,0,0,TAU);x.stroke();x.lineWidth=11;x.strokeStyle='#ffe14f';x.stroke()});
   for(let i=0;i<7;i++){const q=(T*.7+i/7)%1;chispa(x,975+S(i*2.4)*210,600-q*420,34*S(q*Math.PI),'#fff')}
   for(let i=0;i<3;i++){const q=(T*.45+i/3)%1;x.save();x.globalAlpha=S(q*Math.PI);nota(x,975+(i-1)*190+S(q*6)*20,360-q*150,.9,'#ffe14f',S(q*5)*.2,i%2);x.restore()}}
  if(C.arg=='ofrece'){const p=this.emp(C),e=pop(t,0,.3),X=1168+p*34,Y=884-p*36;if(p>.5)for(let i=0;i<3;i++)L(x,'rgba(255,255,255,.9)',8,[X-104-i*6,Y-210+i*62],[X-146-i*6,Y-210+i*62]);G(x,X,Y+(1-e)*300,{s:.92,rot:.06+p*.16},x=>bote(x,T));for(let i=0;i<3;i++)chispa(x,X+[-70,74,56][i],Y+[-250,-190,-40][i],30*ab(S(T*4+i*1.9)))}
  if(C.arg=='prueba'){const a=C.d*.47,b=a+.24,Lz=C.d*.69,f=C.pos('fr'),q=eio(seg(t,a-.3,a)),fu=eio(seg(t,Lz-.05,Lz+.25));const X=lerp(lerp(1120,f.x-352,q),1085,fu),Y=lerp(lerp(890,C.e.p.fr.r*-1+1018,q),890,fu),rot=lerp(lerp(.12,1.2,q),.1,fu)+(t<a?S(t*9)*.04:0);const pr=t>a&&t<b;
   if(t>=a&&t<Lz+.1){const m=[f.x-10,f.y+f.r*.42];const g=[X+S(rot)*330*.86,Y-Co(rot)*330*.86];if(pr)chorro(x,curva([g,[(g[0]+m[0])/2,Math.min(g[1],m[1])-14],m],12).slice(0,Math.ceil(13*clamp((t-a)/.09))+1),15)}
   G(x,X,Y,{s:.86,rot},x=>bote(x,T,{pulsa:pr?1:0}));if(t>a+.1)migas(x,f,T,6);
  }
  if(C.arg=='abraza'){const f=C.pos('fr'),b=S(T*2.4);migas(x,f,T,20);G(x,f.x-f.r*1.06,f.y+f.r*1.05,{s:.76,rot:.02+b*.05},x=>bote(x,T,{pulsa:0}));for(let i=0;i<6;i++){const q=(T*1.1+i/6)%1;P(x,NAR,circ(f.x-30+i*18+S(i*3)*14,f.y+f.r*.6+q*q*100,6.5*(1-q*.3)),3)}for(let i=0;i<3;i++){const q=(T*.6+i/3)%1;G(x,f.x-f.r*1.1+S(q*6+i)*22-20,f.y-f.r*.95-q*150,{s:S(Math.min(1,q*4)*Math.PI/2)*(1-q*q)},x=>P(x,'#ff5f86',coraz(0,0,24),7))}}
  if(C.arg=='vacio'){const a=C.d*.55,q=this.sac(C),z=eio(seg(t,a,a+.25)),f=C.pos('fr'),X=lerp(995,1000,z),Y=lerp(895-ab(q)*34,700,z),rot=lerp(.1+q*.2,-2.35,z);if(t<a&&t>.15)for(const s of[-1,1])for(let i=0;i<2;i++)cu(x,'rgba(255,255,255,.9)',8,x=>x.arc(X,Y-100,92+i*20,(s<0?Math.PI:0)-.3,(s<0?Math.PI:0)+.3));
   G(x,X,Y,{s:.76,rot},x=>{bote(x,T,{pulsa:z>=1&&S(t*16)>0?1:0})});if(z>=1){const gx=X+S(rot)*330*.76,gy=Y-Co(rot)*330*.76,k=(t-a-.25);if(S(t*16)>0){for(let i=0;i<3;i++)P(x,'rgba(255,255,255,.8)',circ(gx-16-i*15,gy+12+i*9,7+i*4),4,'rgba(60,50,80,.5)')}const c=k-.35;if(c>0&&c<.7)P(x,NAR,circ(gx-6,gy+14+c*c*330,8),4)}}
 }};

// ---------------------------------------------------------------- calle vacia, huelga, torre
const viento=(x,T,n,y0,y1,al=.8)=>{const r=rnd(31);for(let i=0;i<n;i++){const v=900+r()*700,X=((T*v+r()*3000)%2900)-500,Y=lerp(y0,y1,r()),l=140+r()*170;cu(x,`rgba(255,255,255,${al*(.5+r()*.5)})`,6,x=>{x.moveTo(X,Y);x.bezierCurveTo(X+l*.5,Y-14,X+l*.7,Y+16,X+l,Y);if(i%3==0)x.bezierCurveTo(X+l+50,Y-16,X+l+46,Y-58,X+l+14,Y-48)})}};
const periodico=(x,X,Y,s,rot,fl)=>G(x,X,Y,{s,rot},x=>{const f=x=>{x.moveTo(-74,-50);x.quadraticCurveTo(-36,-66-fl*22,0,-48);x.quadraticCurveTo(38,-66+fl*22,76,-50+fl*16);x.lineTo(74,54+fl*12);x.quadraticCurveTo(38,38+fl*20,0,56);x.quadraticCurveTo(-36,40-fl*20,-76,54);x.closePath()};F(x,'#f4f0e2',f,{dx:12,lw:7});L(x,INK,5,[0,-46],[0,54]);G(x,-38,-34,{rot:-.06},x=>txt(x,'NEWS',0,0,25,{sw:0,fill:INK}));for(let i=0;i<4;i++){L(x,'rgba(40,34,56,.5)',5,[-62,-12+i*15],[-14,-14+i*15]);if(i>1)L(x,'rgba(40,34,56,.5)',5,[14,-14+i*15],[62,-12+i*15])}P(x,'#b9c4d6',caja(14,-38,46,38,3),4)});
const papelvuela={f0(x,C){const T=C.T,ti=C.ts;viento(x,T,9,190,760,.55);
  // planta rodadora
  for(const[t0,sc,y]of[[.0,1.12,858],[1.5,.8,836]]){const q=(ti-t0)*760-260;if(q<-200||q>2300)continue;const bo=ab(S((ti-t0)*4.6)),Y=y-88*sc-bo*80*sc,ap=Math.max(0,1-bo*5);x.fillStyle=`rgba(10,6,24,${.3-.2*bo})`;x.beginPath();x.ellipse(q,y+4,88*sc*(1-bo*.3),13*sc,0,0,TAU);x.fill();if(bo<.3)for(let i=0;i<4;i++)P(x,`rgba(236,220,190,${.7-i*.15})`,circ(q-70*sc-i*34*sc,y-8-i*7,(20-i*2)*sc),0);
   G(x,q,Y,{s:sc,rot:0},x=>{x.scale(1+.14*ap,1-.18*ap);x.rotate((ti-t0)*8.6);const r=rnd(12);P(x,'rgba(150,104,52,.55)',circ(0,0,78),0);for(const[c,w,n]of[[INK,15,10],['#b9813f',7,10],['#dba75c',4,9]]){const r=rnd(n==9?5:12);for(let i=0;i<n;i++){const g=r()*TAU,k=40+r()*44,e=.35+r()*.6;cu(x,c,w,x=>x.ellipse(Co(g)*12,S(g)*12,k,k*e,g,r()*2,4.2+r()*2))}}for(let i=0;i<9;i++){const g=i/9*TAU;L(x,INK,11,[Co(g)*70,S(g)*70],[Co(g+.16)*98,S(g+.16)*98]);L(x,'#b9813f',5,[Co(g)*70,S(g)*70],[Co(g+.16)*97,S(g+.16)*97])}})}
  for(let i=0;i<5;i++){const q=((ti*.42+i*.23)%1);G(x,-80+q*2100,420+i*92+S(q*14+i)*70,{rot:T*(5+i)},x=>{F(x,i%2?'#e0782a':'#d8a32c',x=>{x.moveTo(-24,0);x.quadraticCurveTo(-4,-22,26,0);x.quadraticCurveTo(-4,22,-24,0);x.closePath()},{dx:5,lw:5});L(x,INK,3.5,[-32,2],[14,0])})}},
 f1(x,C){const T=C.T,t=C.t,ti=C.ts;
  // cartel CLOSED que se tambalea y cae de bruces a mitad
  const a=C.d*.52,c=clamp((t-a)/.34),cae=c*c,b=t>a+.34?Math.exp(-(t-a-.34)*8)*S((t-a-.34)*26)*.07:0,rot=(t<a?S(T*7)*.06*(1+t):-.06)-(1.44*cae-b)*(t<a?0:1);
  polvo(x,860,852,t-a-.33,9,85,'240,228,205');G(x,950,858-72*cae,{rot},x=>{L(x,INK,24,[46,-10],[22,-190]);L(x,'#7d4c29',11,[46,-10],[22,-190]);F(x,'#9a5f31',x=>{x.moveTo(-94,0);x.lineTo(-74,-226);x.quadraticCurveTo(0,-262,74,-226);x.lineTo(94,0);x.lineTo(70,0);x.lineTo(66,-26);x.lineTo(-66,-26);x.lineTo(-70,0);x.closePath()},{dx:14});P(x,'#2f3b46',pol([-74,-44],[-60,-212],[60,-212],[74,-44]),6);txt(x,'CLOSED',0,-164,34,{sw:0,rot:-.03});G(x,0,-94,{},x=>{const k='#ffd9a0';cu(x,k,6,x=>{x.moveTo(-34,8);x.quadraticCurveTo(-30,-26,0,-26);x.quadraticCurveTo(30,-26,34,8);x.quadraticCurveTo(18,-4,0,-6);x.quadraticCurveTo(-18,-4,-34,8)});L(x,k,5,[-14,-22],[-18,-4]);L(x,k,5,[14,-22],[18,-4])})});
  // periodicos: uno cruza haciendo un rizo, otro al fondo
  for(const[o,s,y,v]of[[.15,1,240,640],[1.25,.72,170,540],[2.3,.85,300,600]]){const q=(ti+.35-o);if(q<0)continue;const X=-150+q*v,w=q*2.3,Y=y+S(w)*96;if(X>2150)continue;periodico(x,X+Co(w*1.6)*60,Y,s,S(w*1.3)*.75,S(T*11+o))}

 }};
const pancarta={cam:q=>({x:1090,y:560,z:1.1}),
 mueve(V,C){V.us.x-=95;V.fr.x+=70;const q=S(C.T*6.2);V.fr.y-=ab(q)*10;V.fr.rot+=q*.02},
 f1(x,C){const T=C.T,t=C.t,bl=C.arg=='blanco',e=bl?1:pop(t,.02,.36),q=S(T*6.2),g=bl?eio(seg(t,.22,.58)):0,ca=Co(g*Math.PI),vu=bl&&g>.5;
  G(x,1010,860+(1-e)*560-ab(q)*16,{rot:-.05+q*.035},x=>{L(x,INK,32,[0,6],[0,-420]);L(x,'#b9783c',17,[0,6],[0,-420]);L(x,'#e0a562',5,[-4,0],[-4,-300]);
   G(x,0,-506,{sx:Math.max(.05,ab(ca)),sy:1+.08*S(g*Math.PI),rot:S(g*Math.PI)*-.08},x=>{const w=228,o=S(T*9)*5;const f=x=>{x.moveTo(-w,-112+o);x.quadraticCurveTo(-w*.4,-124-o,0,-114);x.quadraticCurveTo(w*.5,-104+o,w,-116-o);x.lineTo(w-4,108-o);x.quadraticCurveTo(w*.4,120+o,0,110);x.quadraticCurveTo(-w*.5,100-o,-w+4,112+o);x.closePath()};F(x,vu?'#fdfbf4':'#e8303f',f,{dx:22});
    if(!vu){P(x,null,caja(-w+20,-92,2*w-40,182,14),6,'rgba(255,255,255,.55)');txt(x,'STRIKE!',0,4,98*(1+.05*ab(q)),{rot:-.03,sw:.16})}
    else{L(x,'rgba(40,34,56,.14)',5,[-w+24,-56],[w-24,-60]);L(x,'rgba(40,34,56,.14)',5,[-w+24,58],[w-24,54]);txt(x,'WHY:',-96,2,84,{fill:INK,sw:0,rot:-.04});for(let i=0;i<3;i++){const k=pop(t,.62+i*.14,.24);if(k)txt(x,'?',62+i*54,0-ab(S(T*5-i*.7))*12,104*k,{fill:'#e8303f',sw:.1,rot:(i-1)*.14})}}
    for(const s of[-1,1])P(x,'#8d93a3',circ(0,s*84,8),5)})})},
 f0(x,C){const T=C.T,t=C.t;if(C.arg=='blanco')return;const z=t-.36;if(z>0&&z<.45)rayos(x,1010,352,270,270+90*eo(z/.45),14,`rgba(255,255,255,${1-z/.45})`,.1,11);if(t<.3)return;const r=rnd(9);for(let i=0;i<16;i++){const q=clamp((t-.3)/1.9),g=-Math.PI*(.05+.9*r()),v=620+r()*420;const X=1010+Co(g)*v*q*1.5,Y=380+S(g)*v*q*1.2+760*q*q;G(x,X,Y,{rot:T*3+i,sx:S(T*7+i)},x=>P(x,['#fff','#ffe08a','#bcd8ff'][i%3],caja(-20,-14,40,28,3),5))}}};
const torre={f0(x,C){const T=C.T,r=rnd(44);for(let i=0;i<26;i++){const p=.9+r()*1.5,f=((T+r()*5)/p)%1,X=120+r()*1700,Y=720-r()*620*r();if(f<.16){const k=S(f/.16*Math.PI);x.save();x.globalAlpha=k;const g=x.createRadialGradient(X,Y,2,X,Y,76);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(X-80,Y-80,160,160);chispa(x,X,Y,74*k,'#fff');x.restore()}}
  const q=seg(C.t,.15,.95);if(q>0&&q<1){x.save();x.globalCompositeOperation='lighter';x.globalAlpha=S(q*Math.PI)*.55;const X=lerp(560,1420,q);x.fillStyle='rgba(255,244,200,.6)';x.beginPath();pol([X,60],[X+90,60],[X-60,820],[X-190,820])(x);x.fill();x.restore()}},
 f1(x,C){const T=C.T,t=C.t,us=C.pos('us'),f1=.55,per=.85,k=(t-f1),fl=k>0?Math.exp(-(k%per)*9):0,pre=clamp(1-ab(k%per-per)*8),e=pop(t,.02,.34);
  // polaroids que va escupiendo la camara
  for(let i=0;i<5;i++){const z=t-f1-i*per-.08;if(z<0)continue;const q=eo(clamp(z/.6)),r=rnd(i+3),X=lerp(905,[930,1040,860,1000,790][i],q),Y=lerp(740,[838,870,886,900,850][i],q)-S(q*Math.PI)*190;G(x,X,Y,{rot:lerp(2,(r()-.5)*.9,q),s:lerp(.4,1,q)},x=>{F(x,'#fffdf6',caja(-48,-56,96,112,6),{dx:8,lw:6});P(x,['#7cc7f2','#ffb978','#b9a2ee'][i%3],caja(-38,-46,76,72,3),5);P(x,'#fff',el(12,-26,14,7),0);En(x,caja(-38,-46,76,72,3),x=>P(x,'#4f8f58',el(0,34,60,24),4))})}
  G(x,us.x+us.r*1.4,742-fl*14+S(T*3)*5+(1-e)*300,{rot:-.14-fl*.12,s:1.12},x=>{cu(x,INK,17,x=>{x.moveTo(-76,-34);x.bezierCurveTo(-120,-70,-150,-10,-112,46)});cu(x,'#e8404e',8,x=>{x.moveTo(-76,-34);x.bezierCurveTo(-120,-70,-150,-10,-112,46)});F(x,'#3d4256',caja(-34,-84,62,40,9),{dx:9,lw:7});F(x,'#4d546e',caja(-88,-54,176,112,18),{dx:18});P(x,'#c9cede',caja(-88,-22,176,15,0),5);P(x,'#e8404e',caja(44,-68,28,18,6),6);F(x,'#dfe3ee',circ(-4,8,44),{dx:10,lw:7});P(x,'#20263c',circ(-4,8,30),6);P(x,'#3f6fb8',circ(-4,8,17),0);P(x,'rgba(255,255,255,.85)',el(-15,-4,8,5,-.6),0);P(x,fl>.3?'#fff':'#ffe9a0',caja(-24,-76,42,22,5),5)});
  if(fl>.05){const X=us.x+us.r*1.4-6,Y=668;x.save();x.globalAlpha=fl;const g=x.createRadialGradient(X,Y,6,X,Y,330);g.addColorStop(0,'#fff');g.addColorStop(.3,'rgba(255,255,255,.65)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(X-340,Y-340,680,680);rayos(x,X,Y,60,170,10,'#fff',.2,11);x.restore()}},
 fs(x,C){const k=C.t-.55;if(k>0){x.fillStyle=`rgba(255,255,255,${.34*Math.exp(-(k%.85)*13)})`;x.fillRect(-20,-20,1960,1120)}}};

// ---------------------------------------------------------------- rotonda (vista desde arriba, suelo inclinado)
const RC=[720,600],RX=520,RY=285;
const angR=(a,ta)=>a=='1'?-.5+ta*1.5+ta*ta*.12:a=='2'?ta*6.2+.8*S(ta*1.3):0;
const rPos=C=>{if(C.arg=='3')return{x:900,y:652,g:2.75,r:122,v:0};const g=-angR(C.arg,C.ta)+.9,X=RC[0]+Co(g)*RX,Y=RC[1]+S(g)*RY;return{x:X,y:Y,g:Math.atan2(-Co(g)*RY/.55,S(g)*RX),r:lerp(106,170,(S(g)+1)/2),v:C.arg=='2'?1:.4,s:S(g)}};
function cocheTop(x,p,capa,T){const k=p.r/110;G(x,p.x,p.y,{s:k},x=>{const suelo=(h,f)=>{x.save();x.translate(0,-h);x.scale(1,.58);x.rotate(p.g);f(x);x.restore()};const cuerpo=caja(-172,-92,344,184,[46,70,70,46]);
  const todo=()=>{x.fillStyle='rgba(10,6,24,.32)';x.save();x.translate(8,16);x.scale(1,.58);x.rotate(p.g);x.beginPath();caja(-178,-98,356,196,60)(x);x.fill();x.restore();
   suelo(4,x=>{for(const a of[-108,104])for(const b of[-92,92])P(x,'#25212e',caja(a-34,b-17,68,34,10),7)});
   for(let h=12;h<=58;h+=3)suelo(h,x=>P(x,h<20?INK:h>50?'#1f66c9':'#1a56ac',cuerpo,h<15||h>56?0:0));
   suelo(12,x=>P(x,null,cuerpo,10));for(let h=14;h<=56;h+=3)suelo(h,x=>P(x,h>44?'#2a74da':'#1a56ac',cuerpo,0));
   suelo(58,x=>{F(x,'#3f8cf0',cuerpo,{dx:16});En(x,cuerpo,x=>{x.fillStyle='#fff';x.fillRect(66,-22,120,16);x.fillRect(66,6,120,16);x.fillRect(-180,-22,60,16);x.fillRect(-180,6,60,16)});P(x,null,cuerpo);P(x,'#fff6c8',caja(146,-74,20,38,9),6);P(x,'#fff6c8',caja(146,36,20,38,9),6);P(x,'#e8303f',caja(-168,-70,14,32,6),5);P(x,'#e8303f',caja(-168,38,14,32,6),5);P(x,'#cfeaff',caja(66,-74,18,148,8),6)})};
  if(capa==0){todo();x.save();x.translate(0,-58);P(x,'#2b1d22',el(0,0,118,58));x.restore()}
  else{x.beginPath();x.moveTo(-300,-58);x.lineTo(-118,-58);x.ellipse(0,-58,118,58,0,Math.PI,0,true);x.lineTo(300,-58);x.lineTo(300,300);x.lineTo(-300,300);x.closePath();x.clip();todo();x.save();x.translate(0,-58);P(x,null,el(0,0,118,58));x.restore()}})}
let SUR=null;const suelR=()=>SUR??=(()=>{const c=createCanvas(2400,1400),x=c.getContext('2d');x.translate(240,160);x.fillStyle='#86bd5c';x.fillRect(-240,-160,2400,1400);const r=rnd(8);for(let i=0;i<46;i++){x.fillStyle=i%2?'rgba(40,110,40,.13)':'rgba(255,255,190,.16)';x.beginPath();x.ellipse(-240+r()*2400,-160+r()*1400,60+r()*130,18+r()*30,0,0,TAU);x.fill()}
 const E=(a,b,f)=>el(RC[0],RC[1]+(f||0),a,b);
 const carr=(w,c)=>{for(const[a,b]of[[2200,RC[1]-10],[-400,RC[1]-30]])L(x,c,w*.62,[RC[0],RC[1]],[a,b]);L(x,c,w*.9,[RC[0]-20,RC[1]],[RC[0]-190,-260]);L(x,c,w*1.05,[RC[0]+60,RC[1]],[RC[0]+230,1400])};
 carr(330,INK);P(x,INK,E(RX+150,RY+96),0);carr(312,'#f1ead9');P(x,'#f1ead9',E(RX+141,RY+88),0);carr(268,'#59586a');P(x,'#59586a',E(RX+118,RY+70),0);
 x.setLineDash([44,34]);for(const[a,b]of[[2200,RC[1]-10],[-400,RC[1]-30]])L(x,'#fff',9,[RC[0]+(a>0?RX+150:-RX-150),RC[1]-8],[a,b]);L(x,'#fff',9,[RC[0]-148,RC[1]-RY-110],[RC[0]-190,-260]);L(x,'#fff',11,[RC[0]+172,RC[1]+RY+100],[RC[0]+230,1400]);x.lineWidth=8;x.strokeStyle='rgba(255,255,255,.8)';x.beginPath();x.ellipse(RC[0],RC[1],RX+6,RY+4,0,0,TAU);x.stroke();x.setLineDash([]);
 P(x,INK,E(RX-116,RY-58,8),0);P(x,'#cfc5ae',E(RX-124,RY-64,8),0);P(x,'#f6f0e0',E(RX-124,RY-64),7);P(x,'#6fb04a',E(RX-150,RY-82),6);P(x,'rgba(255,255,255,.16)',el(RC[0]-90,RC[1]-50,190,70),0);
 for(let i=0;i<30;i++){const g=i/30*TAU,a=RC[0]+Co(g)*(RX-178),b=RC[1]+S(g)*(RY-100);P(x,['#ff5f7c','#fff','#ffd23c'][i%3],circ(a,b,12),5);P(x,'#e89a1e',circ(a,b,4),0)}return c})();
const cartelR=(x,T,giro)=>G(x,1392,300,{},x=>{x.fillStyle='rgba(10,6,24,.25)';x.beginPath();x.ellipse(10,92,54,12,0,0,TAU);x.fill();L(x,INK,24,[0,90],[0,-40]);L(x,'#c9cede',11,[0,90],[0,-40]);const c=Co(giro);G(x,0,-92,{sx:Math.max(.06,ab(c)),sy:1,rot:S(T*5)*.03},x=>{F(x,c<0?'#9aa0b2':'#1f9a58',x=>{x.moveTo(-142,-56);x.lineTo(96,-56);x.lineTo(154,0);x.lineTo(96,56);x.lineTo(-142,56);x.closePath()},{dx:14});if(c>=0){P(x,null,x=>{x.moveTo(-130,-45);x.lineTo(91,-45);x.lineTo(138,0);x.lineTo(91,45);x.lineTo(-130,45);x.closePath()},4,'#fff');txt(x,'3rd EXIT',-8,3,52,{sw:0})}})});
const casita=(x,X,Y,s,T)=>G(x,X,Y,{s},x=>{x.fillStyle='rgba(10,6,24,.28)';x.beginPath();x.ellipse(10,2,178,26,0,0,TAU);x.fill();F(x,'#9a4a3a',caja(62,-276,40,80,4),{dx:8,lw:7});for(let i=0;i<3;i++){const q=(T*.5+i/3)%1;P(x,`rgba(255,255,255,${.9*(1-q)})`,circ(82+S(q*5)*16,-286-q*130,14+q*24),q<.7?5:0,`rgba(23,18,31,${1-q})`)}F(x,'#fff6e2',caja(-128,-156,256,160,4),{dx:22});F(x,'#d8303f',pol([-164,-150],[-6,-272],[10,-272],[164,-150]),{dx:20});for(const a of[-84,46])G(x,a,-108,{},x=>{P(x,'#ffe36a',caja(-2,0,46,44,5),7);L(x,INK,5,[21,2],[21,42]);L(x,INK,5,[0,22],[42,22])});F(x,'#2f6fd6',caja(-26,-92,48,96,[20,20,0,0]),{dx:8,lw:7});P(x,'#ffd42e',circ(12,-42,5),4);P(x,'#b9783c',caja(-40,-2,76,12,4),5);
  // buzon con banderita
  G(x,176,0,{},x=>{L(x,INK,20,[0,2],[0,-62]);L(x,'#b9783c',9,[0,2],[0,-62]);F(x,'#3f8cf0',x=>{x.moveTo(-38,-60);x.lineTo(-38,-92);x.quadraticCurveTo(-36,-116,-8,-116);x.lineTo(18,-116);x.quadraticCurveTo(40,-114,40,-92);x.lineTo(40,-60);x.closePath()},{dx:9,lw:7});txt(x,'US',0,-85,30,{sw:0});G(x,40,-90,{rot:-.1+S(T*3)*.05},x=>{L(x,INK,6,[0,0],[0,-48]);P(x,'#e8303f',pol([0,-50],[26,-42],[0,-30]),5)})})});
const estat=(x,T)=>G(x,RC[0],RC[1],{},x=>{F(x,'#d9d3c4',el(0,20,126,44),{dx:18});P(x,'#8fd4f5',el(0,12,98,30),6);F(x,'#e8e2d2',caja(-17,-86,34,104,10),{dx:10,lw:7});F(x,'#f4efdf',el(0,-88,56,17),{dx:10,lw:7});for(let i=0;i<10;i++){const q=(T*1.3+i/10)%1,s=i%2?1:-1;gota(x,s*q*92*(.6+(i%3)*.2),-104-S(q*Math.PI)*78+q*100,10*(1-q*.35),'#9fe0ff')}});
const rotonda={cam(q){return q.k=='w'?{x:960,y:540,z:1}:q.arg=='1'?{x:1182,y:562,z:1.3}:q.arg=='2'?{x:745,y:545,z:1.2}:{x:1085,y:560,z:1.16}},
 mueve(V,C){const p=rPos(C),a=C.arg;V.us.x=p.x;V.us.r=p.r*.98;V.us.y=p.y-p.r*(58/110)-V.us.r*.62+(a=='3'?0:S(C.T*23)*3);V.us.sx=V.us.sy=1;V.us.rot=a=='3'?S(C.T*2)*.03:a=='2'?S(C.T*9)*.13:S(C.T*3)*.05;if(a=='3'){V.us.seq=['dead','cry'];V.us.mira=[1,.1]}if(a=='2')V.us.mira=[S(C.T*9),Co(C.T*9)*.6];
  V.fr.x=a=='2'?1790:1630;V.fr.r=188;V.fr.y=800-188*.95-(C.hab('fr')*6);V.fr.mira=[clamp((p.x-1630)/900,-1,-.2),.1]},
 f0(x,C){const T=C.T,p=rPos(C),a=C.arg;x.drawImage(suelR(),-240,-160);
  if(a=='2'){for(let i=0;i<2;i++)cu(x,'rgba(24,18,34,.5)',17,x=>x.ellipse(RC[0],RC[1]+10,RX-42+i*84,RY-22+i*46,0,0,TAU))}
  // otros coches pequenos que entran y salen
  const casa=a=='3',hP=casa?pop(C.t,.05,.36):0;cartelR(x,T,a=='2'?C.ta*13:a=='1'&&C.ta<.0?0:casa?.18:0);
  const cen=()=>{if(casa)casita(x,600,612,1.12*(hP||.001),T);else estat(x,T)};
  if(a!='3'&&p.s<0){this.estela(x,C,p);cocheTop(x,p,0,T)}else{cen();this.estela(x,C,p);cocheTop(x,p,0,T)}},
 estela(x,C,p){if(C.arg!='2')return;const g0=-angR('2',C.ta)+.9;for(let i=1;i<16;i++){const g=g0+i*.09,k=1-i/16;x.fillStyle=`rgba(255,255,255,${.42*k})`;x.beginPath();x.arc(RC[0]+Co(g)*RX+S(i*7)*12,RC[1]+S(g)*RY-16-i*2,(46-i)*(.8+.3*S(i*3)),0,TAU);x.fill()}},
 f1(x,C){const p=rPos(C),T=C.T,a=C.arg;cocheTop(x,p,1,T);if(a!='3'&&p.s<0)estat(x,T);
  // arboles de las esquinas
  for(const[X,Y,s]of[[90,250,1],[1830,330,1.1],[150,985,1.15]])G(x,X,Y,{s},x=>{x.fillStyle='rgba(10,6,24,.25)';x.beginPath();x.ellipse(8,4,70,16,0,0,TAU);x.fill();F(x,'#8a5a30',caja(-12,-50,24,54,5),{dx:7,lw:7});G(x,0,-94,{rot:S(T*1.6+X)*.04},x=>F(x,'#4f9a4a',x=>{for(let i=0;i<=8;i++){const g=i/8*TAU,a=Co(g)*62,b=S(g)*56;if(!i)x.moveTo(a,b);else{const h=(i-.5)/8*TAU;x.quadraticCurveTo(Co(h)*88,S(h)*80,a,b)}}x.closePath()},{dx:18}))});
  if(a=='2'){ // contador de vueltas + mareo
   const us=C.pos('us');for(let i=0;i<4;i++){const g=T*6+i*TAU/4;G(x,us.x+Co(g)*us.r*1.35,us.y-us.r*1.15+S(g)*us.r*.34,{rot:T*4+i},x=>P(x,'#ffd42e',estr(0,0,26),6))}
   const ni=pal(C,/nine/i,.7),n=C.t>=ni?9:Math.min(8,5+Math.floor(C.t/Math.max(.2,ni)*4)),u=C.t>=ni?C.t-ni:(C.t/Math.max(.2,ni)*4%1)*ni/4;G(x,RC[0],RC[1]-54,{s:(n==9?1.3:1)*(1+.35*Math.exp(-u*9)),rot:-.05+S(T*9)*.02},x=>{F(x,n==9?'#e8303f':'#fff',circ(0,0,92),{dx:16});P(x,null,circ(0,0,76),5,n==9?'rgba(255,255,255,.7)':'rgba(23,18,31,.25)');txt(x,'x'+n,-2,5,92,n==9?{sw:.14}:{sw:0,fill:INK})})}
  if(a=='3'){polvo(x,600,620,C.t-.2,10,120);const z=C.t-.3;if(z>0)for(let i=0;i<14;i++){const r=rnd(i+2),q=clamp(z/1.5),g=-Math.PI*(.15+.7*r()),v=430+r()*260;G(x,600+Co(g)*v*q*1.3,430+S(g)*v*q+640*q*q,{rot:T*6+i,sy:S(T*9+i)},x=>P(x,['#ffd42e','#ff5f86','#4fc0ff','#7fdc6a'][i%4],caja(-13,-8,26,16,3),4))}}
 }};

// ================================================================ REINO UNIDO
const copa=(k,us)=>us?[[-1.25,-1.02],[-.8,-.95],[-.3,-1.68],[.3,-1.68],[.85,-.95],[1.25,-1.02]]:[[-1.1,-.9],[-.5,-1.42],[0,-1.56],[.5,-1.42],[1.1,-.9]];
const lluvia={mueve(V,C){V.us.frio=1;V.us.mira=[.2,-.6]},
 f0(x,C){const T=C.T;// nubarrones
  for(const[y,s,v,c]of[[30,1.25,16,'#7f8ba3'],[-20,1.05,34,'#9aa6bd']])for(let i=-1;i<7;i++){const X=((i*390+T*v)%2730+2730)%2730-360;G(x,X,y+S(T*.8+i)*8,{s},x=>{const f=x=>{x.moveTo(-230,20);x.bezierCurveTo(-240,90,-130,104,-110,74);x.bezierCurveTo(-80,122,20,120,40,82);x.bezierCurveTo(80,116,180,104,180,58);x.bezierCurveTo(240,60,240,0,200,-10);x.lineTo(-210,-10);x.closePath()};F(x,c,f,{dx:0,lw:7});En(x,f,x=>{x.fillStyle='rgba(30,30,70,.22)';x.fillRect(-300,62,600,80)})})}
  // charcos con ondas
  for(const[X,Y,w]of[[930,892,170],[230,898,150],[1700,892,170]]){P(x,'rgba(122,160,200,.85)',x=>{x.moveTo(X-w,Y);x.bezierCurveTo(X-w,Y-26,X-w*.4,Y-20,X-w*.1,Y-25);x.bezierCurveTo(X+w*.5,Y-32,X+w,Y-20,X+w,Y);x.bezierCurveTo(X+w,Y+24,X+w*.3,Y+18,X,Y+25);x.bezierCurveTo(X-w*.5,Y+30,X-w,Y+22,X-w,Y);x.closePath()},6);const r=rnd(X);for(let i=0;i<5;i++){const q=(T*1.5+r()*3)%1,a=X+(r()-.5)*w*1.2,b=Y+(r()-.5)*16;x.save();x.globalAlpha=1-q;cu(x,'#fff',4,x=>x.ellipse(a,b,8+q*46,2+q*9,0,0,TAU));x.restore()}L(x,'rgba(255,255,255,.5)',5,[X-w*.6,Y-8],[X-w*.25,Y-11])}},
 f1(x,C){const T=C.T,par=C.p.an.some(a=>a.n=='paraguas');for(const k of['us','gb']){if(!C.e.p[k]||(k=='gb'&&par))continue;const q=C.pos(k);if(!q)continue;enBola(x,q,(x,r)=>{const pts=copa(0,k=='us');for(let i=0;i<14;i++){const z=(T*3.1+i*.37)%1,n=Math.floor(T*3.1+i*.37),R=rnd(n*31+i),j=Math.floor(R()*(pts.length-1)),u=R(),a=lerp(pts[j][0],pts[j+1][0],u)*r,b=lerp(pts[j][1],pts[j+1][1],u)*r;x.save();x.globalAlpha=1-z*z;for(const s of[-1,0,1])gota(x,a+s*z*46,b-S(z*Math.PI)*(40+(s?0:16))-4,12*(1-z*.4),'#d3efff');x.restore()}
    for(let i=0;i<3;i++){const z=(T*1.1+i/3)%1,s=i%2?1:-1,Xb=(k=='us'?1.3:1.12)*s*r*(1-.0*i);gota(x,Xb,-(k=='us'?.84:.7)*r+z*z*r*1.35,11,'#a9dcff')}})}},
 fs(x,C){const T=C.T;for(const[n,l,v,w,al,sd]of[[90,70,2300,4,.55,1],[64,120,3000,6,.68,2],[20,190,3900,9,.6,3]]){const r=rnd(sd*71);x.beginPath();for(let i=0;i<n;i++){const X0=r()*2300,Y=((r()*1400+T*v*(.9+r()*.2))%1400)-200,X=X0-Y*.17;x.moveTo(X,Y);x.lineTo(X-l*.17,Y+l)}x.lineWidth=w;x.lineCap='round';x.strokeStyle=`rgba(214,236,255,${al})`;x.stroke()}x.fillStyle='rgba(50,80,140,.13)';x.fillRect(-20,-20,1960,1120)}};
/** paraguas: mastil en (0,0) hacia arriba L, copa radio R; inv 0..1 dado la vuelta */
function paragua(x,R,M,col,col2,inv,T,{garfio=1,luz_=1}={}){const k=lerp(1,-.72,inv),H=R*.62*k,y0=-M;
 const dor=()=>{const f=x=>{x.moveTo(-R,y0);x.quadraticCurveTo(-R*.9,y0-H*1.28,0,y0-H*1.36);x.quadraticCurveTo(R*.9,y0-H*1.28,R,y0);for(let i=0;i<4;i++){const a=R-(i+.5)*R/2,b=R-(i+1)*R/2;x.quadraticCurveTo(a,y0-R*.15*k,b,y0)}x.closePath()};return f};const f=dor();
 if(inv>.5){for(let i=0;i<=4;i++)L(x,INK,7,[0,y0+R*.3],[-R+i*R/2,y0])}
 L(x,INK,19,[0,6],[0,y0-H*1.1-R*.1]);L(x,'#b9783c',8,[0,6],[0,y0-H*1.1-R*.1]);if(garfio){cu(x,INK,26,x=>{x.moveTo(0,-14);x.lineTo(0,16);x.arc(-24,16,24,0,Math.PI)});cu(x,'#8a5226',13,x=>{x.moveTo(0,-14);x.lineTo(0,16);x.arc(-24,16,24,0,Math.PI)})}
 if(inv<=.5){L(x,INK,13,[0,y0-H*1.3],[0,y0-H*1.36-R*.13]);P(x,'#d9b04a',circ(0,y0-H*1.36-R*.13,7),5)}
 P(x,col,f,0);En(x,f,x=>{if(col2){x.fillStyle=col2;for(const s of[-1,1]){x.beginPath();x.moveTo(0,y0-H*1.4);x.quadraticCurveTo(s*R*.5,y0-H*.9,s*R*.5,y0+30*k);x.lineTo(s*R*1.05,y0+30*k);x.lineTo(s*R*1.05,y0-H*1.5);x.closePath();x.fill()}}x.fillStyle='rgba(20,5,40,.26)';x.beginPath();x.moveTo(R*.3,y0-H*1.5);x.quadraticCurveTo(R*.72,y0-H*.9,R*.66,y0+R*.3*k);x.lineTo(R*1.2,y0);x.lineTo(R,y0-H*1.6);x.fill();if(luz_)cu(x,'rgba(255,255,255,.5)',R*.05,x=>{x.moveTo(-R*.8,y0-H*.5);x.quadraticCurveTo(-R*.66,y0-H*1.0,-R*.3,y0-H*1.18)})});
 for(const s of[-1,0,1])cu(x,'rgba(10,6,20,.55)',5,x=>{x.moveTo(0,y0-H*1.36);x.quadraticCurveTo(s*R*.5,y0-H*.95,s*R*.5,y0)});P(x,null,f)}
const paraguas={cam(q){return q.k=='c'?{x:1060,y:540,z:1.11}:{x:935,y:540,z:1.04}},
 mueve(V,C){if(C.p.k=='w'){V.us.x+=62;const a=C.d*.42,q=C.t-a;if(q>0){V.us.rot-=.12*Math.exp(-q*2.2)*(1+.3*S(q*20));V.us.mira=[-.6,-1]}}},
 f0(x,C){const T=C.T,t=C.t,gb=C.e.p.gb;const e=C.arg==''&&C.ts<.4&&C.p.k=='w'?pop(C.ts,.02,.34):1;
  if(C.p.k=='w'){const a=C.d*.42,inv=eio(clamp((t-a)/.13)),v=eo(seg(t,a+.35,a+1.0)),vi=S(T*17)*.03;const fuera=Math.pow(seg(t,a+1.0,a+2.1),1.6);G(x,lerp(356,262,v)-fuera*fuera*620,lerp(600,560,v)-fuera*520+S(T*5)*6*(1-v),{s:pop(t,.06,.34),rot:lerp(-.34,-.62,v)+vi-fuera*3.4-.2*S(clamp((t-a)/.2)*Math.PI)},x=>paragua(x,166,270,'#f7f3ea','#e8303f',inv,T));
   if(t>a&&t<a+.5)viento(x,T,7,120,640,.9)}
  else{ // el paraguas roto, tirado y llenandose de agua
   G(x,300,846,{rot:2.1+S(T*3)*.02},x=>paragua(x,150,190,'#f7f3ea','#e8303f',1,T))}},
 f1(x,C){const T=C.T,t=C.t,gb=C.pos('gb'),e=C.p.k=='w'?pop(C.ts,.02,.36):1,r=gb.r;const X=gb.x+r*.0,ab_=C.p.k=='w'?eo(seg(C.ts,.1,.34)):1,M=r*1.95,R=r*1.36*lerp(.3,1,ab_);
  const bx=gb.x-r*1.0,by=gb.y+r*.58;G(x,bx,by+(1-e)*300,{rot:.0+S(T*1.1)*.012+(gb.rot||0)*.5},x=>{ // mastil inclinado hacia su cabeza
   x.rotate(.2);paragua(x,R,M,'#2f2c3b',null,0,T)});
  // salpicaduras sobre la copa
  const cx=bx+S(.2)*M,cy=by-Co(.2)*M;for(let i=0;i<16;i++){const z=(T*3+i*.41)%1,n=Math.floor(T*3+i*.41),q=rnd(n*17+i),u=q()*2-1,a=cx+u*R*.9+10,b=cy+u*R*.18-R*.62*1.05*Math.sqrt(1-u*u*.82);x.save();x.globalAlpha=1-z*z;for(const s of[-1,0,1])gota(x,a+s*z*40,b-S(z*Math.PI)*46,12*(1-z*.4),'#d3efff');x.restore()}
  for(let i=0;i<5;i++){const z=(T*.95+i*.21)%1,u=i/2-1;gota(x,cx+u*R*.98,cy+u*R*.2+8+z*z*(430-u*80),11,'#a9dcff')}}};

const COLA=['fr','it','es','de','ie','pt','nl','ca','mx','au','gr','ma','lu'];
const cola={bolas:COLA,cam(q){return q.k=='w'?{x:960,y:560,z:1.02}:{x:870,y:575,z:1.2}},
 paso(T,i){const p=1.25,f=((T-i*.02)/p),n=Math.floor(f),q=clamp((f-n)*p/.34);return{n:n+eio(q),h:S(q*Math.PI)}},
 f0(x,C){const T=C.T;const filas=[[568,27,80,-1,7],[634,38,116,1,5],[718,55,170,-1,2]];
  for(const[y,r,sep,dir,sd]of filas){x.fillStyle='rgba(20,14,40,.14)';x.fillRect(-300,y+r*.72,2600,r*.5);const m=Math.ceil(2500/sep);const a=this.paso(T,0);const base=Math.floor(a.n+1e-6);
   for(let i=-2;i<m;i++){const pa=this.paso(T,(dir>0?m-i:i)*1.0);let X=-240+i*sep+((pa.n*dir*sep*.5)%sep+sep)%sep;const id=i-dir*Math.floor(pa.n*.5+(dir>0?0:0));const c=COLA[((id*5+sd*3)%13+13)%13];const X2=X;C.bola(x,{c,x:X2,y:y-r*.95+r*.72-pa.h*r*.34,r,rot:dir*pa.h*.1+S(T*2+i)*.03,seq:[['flat','happy','sleepy','smug'][((id*3)%4+4)%4]],mira:[dir,0],sem:((id*7)%50+50)%50,tt:2,dd:2})}}
  // la fila sigue en primer plano y se sale por la derecha
  const q=this.paso(T,0),s=168;for(let i=0;i<7;i++){const a=((q.n*.5)%1+1)%1,X=1160+(i+a-1)*s*1.12,k=1;const id=i-Math.floor(q.n*.5),c=COLA[((id*5)%13+13)%13];if(k<=0)continue;C.bola(x,{c,x:X,y:850-84*.95-q.h*26,r:84,rot:q.h*.08,seq:[['happy','flat','smug'][((id)%3+3)%3]],mira:[1,0],sem:((id*3)%40+40)%40,tt:2,dd:2})}
  for(let i=0;i<4;i++){const a=((q.n*.5)%1+1)%1,X=-150+(i+a-1)*s*1.12+20,k=1;const id=i+20-Math.floor(q.n*.5),c=COLA[((id*5)%13+13)%13];if(k<=0)continue;C.bola(x,{c,x:X,y:850-84*.95-q.h*26,r:84,rot:q.h*.08,seq:[['sleepy','happy','flat'][((id)%3+3)%3]],mira:[1,0],sem:((id*3)%40+40)%40,tt:2,dd:2})}
 },
 f1(x,C){const T=C.T,e=pop(C.ts,.05,.34);const q=this.paso(T,0);
  // postes con cordon
  for(let i=0;i<4;i++){const X=-20+i*640;cu(x,INK,20,x=>{x.moveTo(X,806);x.quadraticCurveTo(X+320,886+S(T*2+i)*6,X+640,806)});cu(x,'#d8303f',10,x=>{x.moveTo(X,806);x.quadraticCurveTo(X+320,886+S(T*2+i)*6,X+640,806)})}for(let i=0;i<4;i++){const X=-20+i*640;F(x,'#e0ac35',el(X,896,36,11),{dx:8,lw:6});F(x,'#ffcf52',caja(X-9,800,18,96,6),{dx:7,lw:6});P(x,'#ffcf52',circ(X,794,15),6)}
  G(x,856,250+S(T*2)*5,{s:e*.001+e,rot:S(T*1.8)*.03},x=>{})}};

// ---------------------------------------------------------------- COCHE descapotable (va hacia la izquierda; US conduce)
const LA=700; // borde de la carroceria
const CM={izq:{v:1900,R:1650},der:{v:2300,R:1650},turbo:{v:6200,R:1650},viaje:{v:1150,R:1790}};
const bot=(C,o=0)=>{const a=C.arg,T=C.T,k=a=='turbo'?.5:a=='viaje'?1.25:a=='izq'?1:.55;return k*(S(T*9.2+o)*6+S(T*23+o*2)*2.6)-(a=='viaje'?Math.max(0,S(T*2.1))**12*22:0)};
const asientos=C=>{const o={};for(const k in C.e.p)o[k]=C.e.p[k];if(C.arg=='viaje')return{us:[520,198],it:[945,176],es:[1335,172]};const q={};for(const k in o)q[k]=[k=='us'?590:1150,k=='us'?205:196];return q};
const miniCoche=(x,X,Y,s,col,T,C,dir,cara)=>{G(x,X,Y,{s},x=>{x.scale(dir,1);x.fillStyle='rgba(10,6,24,.3)';x.beginPath();x.ellipse(0,4,190,16,0,0,TAU);x.fill();const by=S(T*17+X*.001)*4;x.translate(0,by);
  P(x,'#cfeaff',x=>{x.moveTo(-92,-118);x.quadraticCurveTo(-80,-196,-30,-200);x.lineTo(30,-200);x.quadraticCurveTo(74,-190,100,-118);x.closePath()});
  x.save();x.scale(dir,1);C.bola(x,{c:'gb',x:dir*4,y:-132,r:50,seq:[cara],hat:'-',mira:[dir,0],sem:7,tt:2,dd:2});x.restore();
  F(x,col,x=>{x.moveTo(-176,-34);x.bezierCurveTo(-184,-104,-160,-118,-120,-120);x.lineTo(96,-120);x.bezierCurveTo(150,-112,184,-96,184,-52);x.lineTo(180,-26);x.lineTo(-170,-26);x.closePath()},{dx:16});L(x,'rgba(255,255,255,.55)',8,[-140,-102],[80,-102]);P(x,'#fff3b0',el(168,-76,13,17),6);P(x,'#e8303f',caja(-180,-88,14,28,5),5);P(x,'#dfe3ee',caja(-186,-38,372,16,8),6);L(x,'rgba(20,5,40,.4)',5,[-6,-116],[-6,-44]);
  x.translate(0,-by);for(const a of[-108,112])G(x,a,-26,{rot:T*22},x=>{P(x,'#25212e',circ(0,0,32));P(x,'#dfe3ee',circ(0,0,15),5);L(x,INK,4,[-13,0],[13,0]);L(x,INK,4,[0,-13],[0,13])})})};
const pitido=(x,X,Y,t,s=1,w='BEEP!')=>{const k=t<0||t>.55?0:back(clamp(t/.16))*(1-seg(t,.42,.55));if(k>0)G(x,X,Y,{s:k*s,rot:-.1+S(t*50)*.05},x=>{P(x,'#ffe14f',estr(0,0,112,.72,.2,11));txt(x,w,0,4,50,{fill:'#e8303f',sw:.14,sombra:false})})};
const cactus=(x,s,T)=>G(x,0,0,{s},x=>{x.fillStyle='rgba(60,20,10,.28)';x.beginPath();x.ellipse(10,2,80,13,0,0,TAU);x.fill();const br=(c,w)=>{L(x,c,w,[0,0],[0,-240]);cu(x,c,w*.78,x=>{x.moveTo(0,-90);x.lineTo(-44,-92);x.quadraticCurveTo(-70,-94,-70,-122);x.lineTo(-70,-168)});cu(x,c,w*.78,x=>{x.moveTo(0,-124);x.lineTo(40,-126);x.quadraticCurveTo(66,-128,66,-154);x.lineTo(66,-206)})};br(INK,74);br('#3f9a52',58);x.save();x.translate(-9,0);br('rgba(150,220,130,.45)',14);x.restore();for(let i=0;i<7;i++)L(x,INK,4,[14,-30-i*30],[22,-36-i*30]);P(x,'#ff7fa8',estr(0,-270,20,.5,0,6),6)});
const senal=(x,s,f,h=230)=>G(x,0,0,{s},x=>{L(x,INK,22,[0,0],[0,-h]);L(x,'#c9cede',10,[0,0],[0,-h]);x.translate(0,-h);f(x)});
const cinta=(C,v,sep,n,sd,fn,x,y)=>{const tot=sep*n;for(let i=0;i<n;i++){const X=((i*sep+C.T*v)%tot+tot)%tot-500;if(X>-480&&X<2300)G(x,X,y,{},x=>fn(x,i,X))}};
function paisaje(x,C){const a=C.arg,T=C.T,v=CM[a].v,park=a=='viaje'&&C.p.l.sp=='es'&&C.p.l.cap.length>25;
 const up=a=='izq'?-165:park?-190:0;x.save();x.translate(0,up);
 if(a=='turbo'){let g=x.createLinearGradient(0,0,0,800);g.addColorStop(0,'#3d7bf0');g.addColorStop(.6,'#8fd0ff');g.addColorStop(1,'#e8f8ff');x.fillStyle=g;x.fillRect(-100,-100,2200,1000);const r=rnd(19);for(let i=0;i<70;i++){const y=-20+r()*820,l=300+r()*900,w=6+r()*30,X=((r()*3400+T*(4200+r()*4200))%3600)-1100;x.fillStyle=['rgba(255,255,255,.55)','rgba(60,120,240,.35)','rgba(70,190,120,.5)','rgba(255,255,255,.35)'][y>560?(i%2?2:3):i%2];x.beginPath();x.roundRect(X,y,l,w,w/2);x.fill()}}
 else if(a=='viaje'){let g=x.createLinearGradient(0,560,0,810);g.addColorStop(0,'#e8a25a');g.addColorStop(1,'#d98442');cinta(C,v*.1,760,4,0,(x,i)=>{F(x,['#c9653a','#b9552f'][i%2],x=>{const h=150+(i%2)*60;x.moveTo(-250,40);x.lineTo(-170,-h*.5);x.lineTo(-130,-h*.55);x.lineTo(-110,-h);x.lineTo(110,-h);x.lineTo(136,-h*.55);x.lineTo(190,-h*.45);x.lineTo(270,40);x.closePath()},{dx:40,lw:7});L(x,'rgba(255,200,140,.5)',8,[-100,-130-(i%2)*50],[70,-130-(i%2)*50]);L(x,'rgba(110,30,20,.3)',8,[-150,-60],[120,-60])},x,690);x.fillStyle=g;x.beginPath();x.moveTo(-200,830);for(let i=0;i<=24;i++)x.lineTo(-200+i*100,668+S(i*.9+T*.5)*10+S(i*.37)*12);x.lineTo(2300,830);x.fill();
  if(park){x.fillStyle='#77758a';x.fillRect(-200,690,2500,130);x.fillStyle=INK;x.fillRect(-200,684,2500,8);cinta(C,v*.6,230,12,0,(x,i)=>{L(x,'#fff',9,[0,0],[36,-104]);if(i%4!=3)G(x,150,-20,{s:.62},x=>miniP(x,['#e8303f','#3fae6e','#f0b41e','#8d5fd6','#f4f4f8'][i%5]))},x,806);cinta(C,v*.6,920,3,0,(x,i)=>senal(x,1,x=>{F(x,'#2f6fd6',caja(-52,-88,104,108,16),{dx:10});txt(x,'P',0,-31,88,{sw:0})},420),x,792)}
  else{cinta(C,v*.62,470,6,0,(x,i)=>i==2?senal(x,1.05,x=>{F(x,'#1f9a58',caja(-172,-112,344,140,18),{dx:14});P(x,null,caja(-160,-100,320,116,12),5,'#fff');txt(x,'LOS ANGELES',0,-70,42,{sw:0});txt(x,'1,900 MI',0,-20,54,{sw:0,fill:'#ffe14f'})},360):i==4?G(x,0,6,{},x=>{F(x,'#d8a06a',x=>{x.moveTo(-90,0);x.quadraticCurveTo(-80,-62,-20,-70);x.quadraticCurveTo(50,-76,80,0);x.closePath()},{dx:16})}):cactus(x,[1,1.25,1,.85,1,1.1][i],T),x,800)}}
 else if(a=='izq'){cinta(C,v*.22,340,9,0,(x,i)=>{F(x,['#5aa852','#4b9648','#68b45c'][i%3],el(0,30,230,120+(i%3)*26),{dx:20,lw:7})},x,720);x.fillStyle='#7cbf5a';x.fillRect(-200,742,2500,70);
  cinta(C,v*.6,150,17,0,(x,i)=>{F(x,'#3f8a42',x=>{x.moveTo(-84,10);x.bezierCurveTo(-96,-60,-40,-88,0,-66);x.bezierCurveTo(40,-92,96,-60,84,10);x.closePath()},{dx:14,lw:7});if(i%3==0)for(const[a,b]of[[-30,-30],[18,-44],[44,-14]])P(x,'#ff8fb0',circ(a,b,8),4)},x,800);
  cinta(C,v*.6,1700,2,0,(x,i)=>senal(x,1,x=>{F(x,'#2f6fd6',circ(0,-62,74),{dx:12});P(x,null,circ(0,-62,62),6,'#fff');G(x,0,-62,{rot:-.75},x=>{L(x,'#fff',17,[36,0],[-26,0]);P(x,'#fff',pol([-22,-34],[-52,0],[-22,34]),4,'#fff')})},420),x,800)}
 else{cinta(C,v*.16,300,10,0,(x,i)=>{F(x,['#2f7a4a','#3c8a54','#2a6e44'][i%3],pol([-120,20],[0,-170-(i%3)*40],[120,20]),{dx:22,lw:7});F(x,['#35855','#3c8a54','#2a6e44'][i%3].length<7?'#358552':['','#46965e','#327a4e'][i%3],pol([-90,-60],[0,-230-(i%3)*40],[90,-60]),{dx:18,lw:7})},x,760);x.fillStyle='#6fb255';x.fillRect(-200,752,2500,60);
  cinta(C,v*.7,1900,2,0,(x,i)=>senal(x,1,x=>{F(x,'#fff',circ(0,-70,86),{dx:12});P(x,null,circ(0,-70,74),5,'rgba(23,18,31,.25)');En(x,circ(0,-70,80),x=>{for(let i=-2;i<3;i++)L(x,'#3b3848',8,[-60+i*13,-10+i*13],[60+i*13,-130+i*13])});P(x,null,circ(0,-70,86))},440),x,800);
  // guardarrail
  L(x,INK,34,[-200,770],[2300,770]);L(x,'#c9cede',20,[-200,770],[2300,770]);L(x,'#fff',5,[-200,764],[2300,764]);cinta(C,v*.8,210,12,0,x=>{F(x,'#9aa0b2',caja(-10,-10,20,50,3),{dx:6,lw:6})},x,768)}
 // calzada
 let g=x.createLinearGradient(0,800,0,1100-up);g.addColorStop(0,a=='viaje'?'#6a5f6c':'#565566');g.addColorStop(1,'#403e50');x.fillStyle=g;x.fillRect(-200,800,2600,420-up);x.fillStyle=INK;x.fillRect(-200,796,2600,9);x.fillStyle=a=='viaje'?'#ffce45':'#fff';x.fillRect(-200,818,2600,8);x.restore();
 if(up&&!park)cinta(C,v*.85,330,9,0,x=>P(x,'#fff',pol([0,-7],[150,-7],[142,7],[-10,7]),0),x,792);
 if(park)for(const[y,s,k]of[[700,.66,.66],[792,.84,.82]])cinta(C,v*k,262*s,Math.ceil(2950/(262*s)),0,(x,i)=>{L(x,'rgba(255,255,255,.9)',8,[0,0],[40*s,-86*s]);if((i*7)%5)G(x,138*s,-16,{s},x=>miniP(x,['#e8303f','#3fae6e','#f0b41e','#8d5fd6','#f4f4f8'][(i*3)%5]))},x,y);
 const r=rnd(3);for(let i=0;i<26;i++){const X=((r()*2900+T*v)%2900)-400;x.fillStyle=`rgba(255,255,255,${.1+r()*.16})`;x.beginPath();x.roundRect(X,840+r()*220,a=='turbo'?420:120+r()*120,5,3);x.fill()}
 cinta(C,v,a=='turbo'?620:380,a=='turbo'?5:8,0,x=>{P(x,a=='viaje'?'#ffce45':'#fff',pol([0,-11],[a=='turbo'?480:190,-11],[a=='turbo'?470:180,11],[-12,11]),0)},x,1000)}
const miniP=(x,c)=>{F(x,c,x=>{x.moveTo(-110,0);x.lineTo(-112,-46);x.quadraticCurveTo(-70,-54,-58,-92);x.lineTo(50,-92);x.quadraticCurveTo(66,-54,112,-44);x.lineTo(112,0);x.closePath()},{dx:14});P(x,'#cfeaff',x=>{x.moveTo(-48,-50);x.lineTo(-36,-80);x.lineTo(34,-80);x.lineTo(50,-50);x.closePath()},6);for(const a of[-64,64])P(x,'#25212e',circ(a,2,22),6)};
const llama=(x,T,l,w,sd)=>{for(const[c,k]of[['#ff5a1f',1],['#ffb31f',.68],['#fff3a8',.36]]){const f=x=>{x.moveTo(0,-w*k*.5);for(let i=1;i<=5;i++){const u=i/5;x.quadraticCurveTo(l*k*(u-.1),-w*k*(.62-.4*u)-S(T*40+i*2+sd)*w*.16,l*k*u,-w*k*.12*(1-u)+S(T*34+i+sd)*w*.16)}x.quadraticCurveTo(l*k*.5,w*k*.75,0,w*k*.5);x.closePath()};P(x,c,f,k==1?9:0)}};
const coche={cam(q){const k=q.p.foco||q.p.l.sp,v=q.arg=='viaje';if(v&&k=='es'&&q.p.l.cap.length>25)return{x:1010,y:540,z:1.06};if(q.k=='w')return{x:960,y:540,z:1};return v?{x:k=='us'?735:k=='it'?935:1180,y:525,z:1.27}:{x:k=='us'?735:1055,y:525,z:1.27}},
 mueve(V,C){const A=asientos(C),T=C.T,a=C.arg;let i=0;for(const k of Object.keys(V)){const s=A[k];if(!s)continue;const q=V[k],hb=C.hab(k);q.x=s[0];q.r=s[1];q.y=LA-s[1]*.72+bot(C,i*.9)*1.5-hb*s[1]*.05;q.rot=S(T*3.1+i)*.03;q.sx=1-hb*.03;q.sy=1+hb*.05;
   if(a=='izq'){const e=S(T*5.2+.4);q.rot+=e*.07;q.x+=S(T*58+i)*3;q.mira=k=='us'?[-1,S(T*6)*.3]:C.p.l.sp=='gb'?[-.9,.1]:[-1,0]}
   if(a=='der')q.mira=k=='us'?(C.p.l.sp=='us'&&C.t<C.d*.6?[1,0]:[-.7,0]):[-.6,0];
   if(a=='turbo'){if(k=='us'){q.sx=1.1;q.sy=.95;q.rot=.13+S(T*41)*.018;q.x+=S(T*63)*5;q.hat='-';q.mira=[-.8,0]}else{q.rot=.01;q.x=s[0];q.y=LA-s[1]*.72+S(T*50)*1.2;q.mira=[-.6,0]}}
   if(a=='viaje'){q.mira=k=='us'?[C.p.l.sp=='us'?.5:-.9,0]:k=='it'?[-1,0]:[C.p.l.cap.length>25?.2:-.5,-.1];if(k=='it'&&C.p.l.sp=='it')q.y-=ab(S(T*6))*16}i++}},
 f0(x,C){const T=C.T,a=C.arg,R=CM[a].R,A=asientos(C);paisaje(x,C);
  if(a=='izq'){ // coches de frente que se apartan hacia el carril de atras
   for(let i=0;i<3;i++){const per=1.5,q=((T+i*per/3*1.0)%per)/per,n=Math.floor((T+i*per/3)/per);if(i==2)continue;const X=lerp(-420,2500,Math.pow(q,1.25)),des=eio(seg(X,-300,90)),Y=lerp(905,746,des)-S(des*Math.PI)*40;G(x,X,Y,{rot:-S(des*Math.PI)*.2},x=>miniCoche(x,0,0,lerp(1,.92,des),['#e8c22f','#e0503f','#f2f2f6'][(n+i)%3],T,C,1,'shock'));if(X>-200&&X<900)for(let k=0;k<4;k++)P(x,`rgba(255,255,255,${.55-k*.12})`,circ(X-150-k*34,Y-12-k*5,18+k*4),0);pitido(x,X+150,Y-262,(q-.1)*per,1,i?'HONK!':'BEEP!')}}
  // humo/llamas del escape
  if(a=='turbo'){for(const[y,l,w]of[[800,430,96],[742,330,70]])G(x,R-20,y+bot(C),{},x=>llama(x,T,l,w,y));for(const wx of[330,R-240])G(x,wx+30,905,{},x=>llama(x,T,300,64,wx))}
  else for(let i=0;i<5;i++){const q=(T*2+i/5)%1;P(x,`rgba(240,240,250,${.75*(1-q)})`,circ(R+q*190,832-q*34,12+q*26),q<.6?5:0,`rgba(23,18,31,${.6*(1-q)})`)}
  // equipaje
  G(x,0,bot(C),{},x=>{if(a=='viaje'){const w=(d)=>S(T*6+d)*.03;G(x,1628,690,{rot:w(0)},x=>{F(x,'#a3622f',caja(-112,-96,224,100,14),{dx:16});for(const s of[-62,62])P(x,'#5d3418',caja(s-9,-96,18,100,0),5);P(x,'#ffcf52',caja(-16,-60,32,22,5),5)});G(x,1612,594,{rot:w(1)*1.6},x=>{F(x,'#e8406a',caja(-88,-80,176,80,18),{dx:14});cu(x,INK,18,x=>x.arc(0,-80,26,Math.PI,0));cu(x,'#ff8fae',7,x=>x.arc(0,-80,26,Math.PI,0));P(x,'#ffe14f',estr(-40,-40,18),5)});G(x,1640,514,{rot:w(2)*2},x=>{F(x,'#3fb0e8',circ(0,-44,46),{dx:12});cu(x,'#fff',9,x=>x.ellipse(0,-44,20,44,0,0,TAU));P(x,null,circ(0,-44,46))})}
   // interior y respaldos
   F(x,'#5b2f22',caja(300,640,R-470,130,26),{dx:0});const ks=Object.keys(A);for(const k of ks){const[sx,r]=A[k];F(x,'#f2e3c6',caja(sx+r*.42,LA-r*1.05,r*.86,r*1.5,[44,52,20,20]),{dx:22});L(x,'rgba(90,50,20,.35)',6,[sx+r*1.06,LA-r*.88],[sx+r*1.06,LA]);F(x,'#f2e3c6',caja(sx+r*.62,LA-r*1.42,r*.52,r*.36,20),{dx:12,lw:7})}})},
 f1(x,C){const T=C.T,a=C.arg,R=CM[a].R,A=asientos(C),b=bot(C),us=C.pos('us'),I=us.x-372;const rueda=(X,esp)=>G(x,X,848,{},x=>{P(x,'#25212e',circ(0,0,72),9);P(x,'#f4f4f8',circ(0,0,50),6);P(x,'#c9cede',circ(0,0,39),6);G(x,0,0,{rot:-T*(a=='turbo'?47:a=='viaje'?13:21)},x=>{if(a=='turbo'){x.fillStyle='rgba(23,18,31,.25)';for(let i=0;i<3;i++){x.beginPath();x.moveTo(0,0);x.arc(0,0,34,i*2.1,i*2.1+1);x.fill()}}else for(let i=0;i<5;i++)L(x,INK,8,[0,0],[Co(i*TAU/5)*34,S(i*TAU/5)*34])});P(x,'#2f6fd6',circ(0,0,14),6);P(x,'#fff',estr(0,0,9),0)});
  x.save();x.fillStyle=a=='turbo'?'rgba(255,150,40,.28)':'rgba(8,4,20,.42)';x.beginPath();x.ellipse((I+R)/2,918,(R-I)/2+10,22,0,0,TAU);x.fill();x.restore();
  const inc=a=='turbo'?.012:a=='izq'?S(T*5.2)*.008:0;
  G(x,(I+R)/2,LA+b,{rot:inc},x=>{x.translate(-(I+R)/2,-LA);const pv=us.x-us.r*1.0;
   // parabrisas
   P(x,'rgba(205,236,255,.34)',pol([pv-96,702],[pv-22,452],[pv-2,456],[pv-62,702]),0);L(x,INK,24,[pv-88,702],[pv-16,452]);L(x,'#dfe3ee',10,[pv-88,702],[pv-16,452]);L(x,'rgba(255,255,255,.9)',4,[pv-80,668],[pv-26,480]);
   // volante
   const gi=a=='izq'?S(T*5.2)*.5:a=='turbo'?S(T*50)*.03:S(T*2)*.12;G(x,pv+34,668,{rot:-.3},x=>{L(x,INK,20,[0,0],[-70,56]);x.lineWidth=27;x.strokeStyle=INK;x.beginPath();x.ellipse(0,0,27,78,0,0,TAU);x.stroke();x.lineWidth=12;x.strokeStyle='#4a4658';x.stroke();G(x,0,0,{sx:.34,rot:0},x=>{x.rotate(gi*3);for(const g of[0,2.1,4.2])L(x,'#4a4658',12,[0,0],[Co(g)*70,S(g)*70]);P(x,'#e8303f',circ(0,0,22),7)})});
   const cu_=x=>{x.moveTo(I+10,846);x.bezierCurveTo(I-22,800,I-10,742,I+56,728);x.bezierCurveTo(I+130,712,pv-150,706,pv-96,698);x.bezierCurveTo(pv-30,702,pv+10,LA+12,us.x,LA+14);x.lineTo(R-300,LA+10);x.bezierCurveTo(R-250,LA-4,R-120,LA-12,R-42,LA-34);x.quadraticCurveTo(R-6,LA-38,R+6,LA-22);x.lineTo(R-16,LA+56);x.bezierCurveTo(R+8,LA+70,R+6,LA+120,R-10,846);x.closePath()};
   F(x,'#2f7fe8',cu_,{dx:0});En(x,cu_,x=>{x.fillStyle='rgba(20,5,60,.26)';x.fillRect(I-40,812,R-I+80,60);x.fillStyle='#fff';x.beginPath();x.moveTo(I-30,760);x.bezierCurveTo(I+300,752,R-500,752,R+20,736);x.lineTo(R+20,772);x.bezierCurveTo(R-500,788,I+300,788,I-30,792);x.fill();x.fillStyle='#e8303f';x.beginPath();x.moveTo(I-30,770);x.bezierCurveTo(I+300,763,R-500,763,R+20,748);x.lineTo(R+20,760);x.bezierCurveTo(R-500,776,I+300,776,I-30,781);x.fill();cu(x,'rgba(255,255,255,.55)',9,x=>{x.moveTo(I+40,746);x.bezierCurveTo(I+130,726,pv-150,722,pv-90,716)});L(x,'rgba(255,255,255,.4)',7,[us.x+20,LA+27],[R-320,LA+25])});P(x,null,cu_,9);
   // puertas, tirador, estrella
   const D=Object.keys(A).map(k=>A[k][0]);for(let i=0;i<D.length;i++){const a0=D[i]+A[Object.keys(A)[i]][1]*.98;if(a0<R-280)L(x,'rgba(12,8,40,.55)',6,[a0,LA+18],[a0-8,838]);P(x,'#dfe3ee',caja(a0-78,800,54,15,7),5)}P(x,'#fff',estr(D[0]+10,780,40),7);
   P(x,'#fff6c8',el(I+18,764,17,25,.12),7);P(x,'#fff',el(I+14,757,5,9,.12),0);P(x,'#e8303f',caja(R-32,LA+8,20,42,7),6);F(x,'#dfe3ee',caja(I-34,830,190,30,14),{dx:10,lw:7});F(x,'#dfe3ee',caja(R-150,830,176,30,14),{dx:10,lw:7});
   if(a!='turbo'&&a!='viaje'){const s=x0=>{};}
   // antena con cola
   L(x,INK,6,[R-60,LA-30],[R-30,LA-210+S(T*12)*6]);P(x,'#ff9a1f',x=>{const X=R-30,Y=LA-206+S(T*12)*6;x.moveTo(X,Y-10);x.quadraticCurveTo(X+40,Y-30+S(T*15)*12,X+92,Y+S(T*15+1)*18);x.quadraticCurveTo(X+44,Y+22+S(T*15)*10,X,Y+12);x.closePath()},6)});
  // pasos de rueda
  for(const X of[I+186,R-226]){P(x,'#1b2c56',x=>{x.arc(X,846+b*.6,88,Math.PI,0);x.closePath()},8);rueda(X)}
  const V_=C.e.p;
  if(a=='turbo'){ // mofletes aplastados por el viento y sombrero atado con cordel
   const q=us;enBola(x,q,(x,r)=>{const w=S(T*36)*.06,w2=S(T*36+1.4)*.08,w3=S(T*36+2.6)*.07;const f=x=>{x.moveTo(.86*r,-.46*r);x.bezierCurveTo(1.08*r,(-.5+w)*r,1.3*r,(-.34+w2)*r,1.36*r,(-.16+w2)*r);x.bezierCurveTo(1.38*r,(-.02+w2)*r,1.2*r,(.02+w)*r,1.12*r,(.03+w)*r);x.bezierCurveTo(1.34*r,(.0+w3)*r,1.66*r,(.12+w3)*r,1.64*r,(.34+w3)*r);x.bezierCurveTo(1.58*r,(.58+w3)*r,1.2*r,(.62+w)*r,.8*r,.62*r)};
    x.beginPath();f(x);x.lineTo(.7*r,.6*r);x.lineTo(.8*r,-.44*r);x.closePath();x.save();x.clip();for(let i=0;i<11;i++){x.fillStyle=i%2?'#fff':'#c8203a';x.beginPath();const y0=(-1.05+i*.191)*r,y1=y0+.195*r;x.moveTo(.5*r,y0);x.quadraticCurveTo(1.1*r,y0+w*r,1.8*r,y0+(.1+w3*1.6)*r);x.lineTo(1.8*r,y1+(.1+w3*1.6)*r);x.quadraticCurveTo(1.1*r,y1+w*r,.5*r,y1);x.fill()}x.fillStyle='rgba(20,0,40,.2)';x.beginPath();x.moveTo(.9*r,.36*r);x.quadraticCurveTo(1.3*r,(.5+w)*r,1.7*r,(.3+w3)*r);x.lineTo(1.7*r,r);x.lineTo(.8*r,r);x.fill();x.restore();cu(x,INK,.075*r,f);for(const y of[-.2,.3])cu(x,'rgba(23,18,31,.55)',.035*r,x=>{x.moveTo(.72*r,y*r);x.quadraticCurveTo(.86*r,(y+.06+w*.5)*r,.98*r,(y+.02+w2*.6)*r)});
    for(let i=0;i<4;i++){const z=(T*3+i/4)%1;gota(x,(.2+z*1.3)*r,(.5-.1*i-S(z*3)*.1)*r,10*(1-z*.5),'#a9dcff',-1.4)}});
   const hx=us.x+us.r*1.25+S(T*9)*14,hy=us.y-us.r*1.5+S(T*13)*16;cu(x,INK,7,x=>{x.moveTo(us.x+us.r*.4,us.y-us.r*.86);x.quadraticCurveTo(us.x+us.r*.9,us.y-us.r*1.0+S(T*21)*18,hx-30,hy+30)});G(x,hx,hy,{rot:.5+S(T*16)*.16},x=>{x.translate(0,us.r*.62);hat(x,undefined,'us',us.r*.72,T)});
   // velocimetro desbordado
   G(x,1700,210,{s:pop(C.t,.02,.3),rot:S(T*44)*.03},x=>{F(x,'#fff',circ(0,0,136),{dx:18});P(x,null,circ(0,0,120),5,'rgba(23,18,31,.25)');cu(x,'#e8303f',20,x=>x.arc(0,0,98,-.6,.6));for(let i=0;i<9;i++){const g=Math.PI*.8+i/8*Math.PI*1.4;L(x,INK,7,[Co(g)*92,S(g)*92],[Co(g)*112,S(g)*112])}txt(x,'KM/H',-14,74,28,{sw:0,fill:INK});const g=Math.PI*.8+eo(seg(C.t,.05,.7))*Math.PI*1.45+S(T*60)*.07;L(x,INK,20,[0,0],[Co(g)*98,S(g)*98]);L(x,'#e8303f',9,[0,0],[Co(g)*98,S(g)*98]);P(x,INK,circ(0,0,17),0)})}
  if(a=='izq'){ // y otros que se abren por delante
   for(let i=0;i<1;i++){const per=1.5,q=((T+1.05)%per)/per,n=Math.floor((T+1.05)/per),X=lerp(-460,2600,q),des=eio(seg(X,-380,60)),Y=lerp(920,1068,des);miniCoche(x,X,Y,lerp(.95,.9,des),['#8d5fd6','#3fae6e'][n%2],T,C,1,'scared')}}
  if(a=='viaje'&&C.p.l.sp=='es'&&C.p.l.cap.length>25)cinta(C,1750,430,7,0,(x,i)=>{if(i%3!=1)G(x,0,0,{s:1.5},x=>miniP(x,['#f0b41e','#8d5fd6','#3fae6e','#e8303f'][i%4]))},x,1128);
  if(a=='viaje'){for(let i=0;i<3;i++){const q=(T*.5+i/3)%1;if(C.p.l.sp=='us'){x.save();x.globalAlpha=S(q*Math.PI);nota(x,us.x-us.r*.9-q*60+S(q*7)*16,us.y-us.r*.9-q*170,1.05,['#ffe14f','#fff','#7fe0ff'][i],S(q*6)*.25,i%2);x.restore()}}}
 }};

// ---------------------------------------------------------------- castillo
let PEN=null;const pendon=()=>PEN??=(()=>{const c=createCanvas(900,560),x=c.getContext('2d');x.fillStyle='#b81f35';x.fillRect(0,0,900,560);x.fillStyle='#24397f';x.fillRect(450,0,450,280);x.fillRect(0,280,450,280);const corona=(X,Y)=>G(x,X,Y,{s:1.5},x=>{F(x,'#ffcf3a',x=>{x.moveTo(-76,46);x.lineTo(-88,-34);x.lineTo(-42,4);x.lineTo(0,-58);x.lineTo(42,4);x.lineTo(88,-34);x.lineTo(76,46);x.closePath()},{dx:12,lw:8});P(x,'#ffcf3a',caja(-78,42,156,22,6),8);for(const[a,b]of[[-88,-38],[0,-64],[88,-38]])P(x,'#fff',circ(a,b,11),6);for(const a of[-44,0,44])P(x,a?'#5fb8ff':'#e8303f',circ(a,53,7),4)});
 const torre=(X,Y)=>G(x,X,Y,{s:1.45},x=>{F(x,'#ffcf3a',x=>{x.moveTo(-60,76);x.lineTo(-52,-30);x.lineTo(-66,-30);x.lineTo(-66,-74);x.lineTo(-38,-74);x.lineTo(-38,-52);x.lineTo(-14,-52);x.lineTo(-14,-74);x.lineTo(14,-74);x.lineTo(14,-52);x.lineTo(38,-52);x.lineTo(38,-74);x.lineTo(66,-74);x.lineTo(66,-30);x.lineTo(52,-30);x.lineTo(60,76);x.closePath()},{dx:12,lw:8});P(x,'#24397f',x=>{x.moveTo(-18,76);x.lineTo(-18,40);x.arc(0,40,18,Math.PI,0);x.lineTo(18,76);x.closePath()},6)});
 corona(225,140);torre(675,140);torre(225,420);corona(675,420);L(x,'#ffcf3a',14,[450,0],[450,560]);L(x,'#ffcf3a',14,[0,280],[900,280]);x.lineWidth=40;x.strokeStyle='#ffcf3a';x.strokeRect(0,0,900,560);G(x,790,210,{rot:.2},x=>{P(x,'#9a7fd0',caja(-44,-44,88,88,6),6);x.setLineDash([14,10]);P(x,null,caja(-54,-54,108,108,8),6,'#fff');x.setLineDash([])});return c})();
const bandera={cam:q=>({x:945,y:540,z:1.05}),f1(x,C){const T=C.T,ts=C.ts,X=930,q=back(seg(ts,.02,.4)),iz=eo(seg(ts,.1,.55)),Y=lerp(620,112,iz),W=430,H=206,n=48,des=eo(seg(ts,.2,.7));
  x.fillStyle='rgba(10,6,24,.28)';x.beginPath();x.ellipse(X,858,86,16,0,0,TAU);x.fill();G(x,X,856,{sy:q},x=>{L(x,INK,34,[0,0],[0,-782]);L(x,'#b9783c',19,[0,0],[0,-782]);L(x,'#e8b070',6,[-5,-10],[-5,-770]);F(x,'#ffcf3a',pol([-22,-776],[0,-838],[22,-776]),{dx:8,lw:7});F(x,'#ffcf3a',circ(0,-772,18),{dx:6,lw:7});F(x,'#9a97a8',x=>{x.moveTo(-66,6);x.lineTo(-50,-46);x.lineTo(50,-46);x.lineTo(66,6);x.closePath()},{dx:12})});
  const p=(u,v)=>{const am=u*30*(.6+.4*des),X0=X+12+u*W*lerp(.3,1,des);return[X0+S(u*9-T*7)*u*7,Y+v*H+S(u*7.2-T*7.4)*am+u*u*14*S(T*1.7)+(1-des)*u*120]};
  const c=pendon();for(let i=0;i<n;i++){const u=i/n,u2=(i+1)/n,a=p(u,0),b=p(u2,0),d=p(u,1);const w=b[0]-a[0]+1.2;x.save();x.transform(1,(b[1]-a[1])/Math.max(1,b[0]-a[0]),0,1,a[0],a[1]);x.drawImage(c,u*900,0,900/n,560,0,0,w,d[1]-a[1]);const s=Co(u*7.2-T*7.4);x.fillStyle=s>0?`rgba(20,5,50,${.30*s*(.3+u)})`:`rgba(255,255,255,${-.26*s*(.3+u)})`;x.fillRect(0,0,w,d[1]-a[1]);x.restore()}
  P(x,null,x=>{for(let i=0;i<=n;i++){const a=p(i/n,0);i?x.lineTo(...a):x.moveTo(...a)}for(let i=n;i>=0;i--)x.lineTo(...p(i/n,1));x.closePath()},9);for(const v of[.06,.94]){const a=p(0,v);P(x,'#ffcf3a',el(X,a[1],20,10),6)}
  // novecientos anos de polvo al desplegarse + polilla
  const z=ts-.4;if(z>0&&z<1.3){const r=rnd(17);for(let i=0;i<16;i++){const u=r(),v=r(),a=p(u,v),q=z/1.3,R=(26+r()*34)*(.5+q);P(x,`rgba(226,216,196,${.85*(1-q)})`,circ(a[0]+(r()-.3)*150*q,a[1]+(r()-.2)*190*q,R),0)}}
  for(let i=0;i<2;i++){const g=T*(2.1+i*.6)+i*3,a=p(.86,.35),X=a[0]+Co(g)*(66+i*30),Y=a[1]+S(g*1.6)*60,f=ab(S(T*30+i));G(x,X,Y,{rot:S(g)*.5},x=>{for(const s of[-1,1])P(x,'#e9dfc8',el(s*13*(.35+f*.65),-3,15*(.35+f*.65),11,s*-.4),5);P(x,'#7a6a58',el(0,0,5,12),4)})}}};
const billete=(x,w=150,h=72)=>{F(x,'#7ecb7a',caja(-w/2,-h/2,w,h,7),{dx:9,lw:6});P(x,null,caja(-w/2+10,-h/2+10,w-20,h-20,5),4,'#3a8a4a');P(x,'#c9f0c0',el(0,0,20,22),4,'#3a8a4a');txt(x,'$',0,2,32,{sw:0,fill:'#2c7a3e'})};
const cartera={mueve(V,C){const q=ab(S(C.T*7));if(C.ts>.3){V.us.rot+=.05;V.us.mira=C.t<C.d*.5?[.9,.3]:[.9,-.1]}},
 f1(x,C){const T=C.T,t=C.t,mas=/bridge/i.test(C.p.l.cap),e=pop(t,.02,.34),X=930,Y=812,ab1=eo(seg(t,.3,.52)),g=mas?1.1:.94,lat=1+.045*S(T*9)*(.4+ab1);
  // billetes que salen volando
  const N_=mas?15:8;for(let i=0;i<N_;i++){const q=((t-.4)*(mas?.95:.7)-i/N_);if(q<0)continue;const z=q%1,r=rnd(i+Math.floor(q)*20),gx=(r()-.5)*(mas?520:330),h=430+r()*190;const Xb=X+gx*z,Yb=Y-150-h*S(Math.min(1,z*1.25)*Math.PI*.55)+z*z*(mas?300:200);x.save();x.globalAlpha=clamp((1-z)*5);G(x,Xb,Yb,{rot:S(T*4+i)*.5+gx*.001,s:.62,sx:1,sy:.35+.65*ab(Co(T*5+i*1.3))},x=>billete(x));x.restore()}
  G(x,X,Y,{s:e*g,rot:S(T*6)*.025,sx:lat,sy:2-lat},x=>{x.fillStyle='rgba(10,6,24,.3)';x.beginPath();x.ellipse(0,48,160,18,0,0,TAU);x.fill();
   // hoja trasera abierta
   F(x,'#7a3f1e',x=>{const h=150+ab1*46;x.moveTo(-142,30);x.bezierCurveTo(-158,-h*.6,-150,-h,-122,-h);x.lineTo(122,-h);x.bezierCurveTo(150,-h,158,-h*.6,142,30);x.closePath()},{dx:20});
   for(let i=0;i<9;i++){const a=(i-4),s=S(T*8+i)*5;G(x,a*21,-96-ab1*(96-ab(a)*10)+s,{rot:a*.13*ab1+1.57,s:.98},x=>billete(x,170,76))}
   F(x,'#a85a2a',x=>{x.moveTo(-154,-92);x.bezierCurveTo(-178,-30,-168,46,-128,48);x.lineTo(128,48);x.bezierCurveTo(168,46,178,-30,154,-92);x.bezierCurveTo(80,-74,-80,-74,-154,-92);x.closePath()},{dx:24});x.setLineDash([15,11]);cu(x,'#f0c07a',5,x=>{x.moveTo(-142,-72);x.bezierCurveTo(-160,-20,-150,32,-120,33);x.lineTo(120,33);x.bezierCurveTo(150,32,160,-20,142,-72)});x.setLineDash([]);cu(x,'rgba(255,255,255,.4)',9,x=>{x.moveTo(-128,-62);x.quadraticCurveTo(-142,-20,-126,8)});
   F(x,'#8a4520',caja(-34,-60,68,64,16),{dx:9,lw:7});P(x,'#ffcf3a',circ(0,-22,17),6);P(x,'#fff3b0',circ(-5,-27,5),0);P(x,'#3f7be0',estr(-92,-14,26),6);P(x,'#3f7be0',estr(92,-14,26),6)});
  for(let i=0;i<(mas?6:3);i++){const q=((t-.5)*1.3-i*.17);if(q<0)continue;const z=q%1,s=i%2?1:-1;moneda(x,X+s*(60+z*150),Y-70-S(z*Math.PI*.8)*190+z*z*190,21,T*12+i,'$')}
  if(t>.3&&t<.62)rayos(x,X,Y-90,190,190+80*eo((t-.3)/.32),12,`rgba(255,236,150,${1-(t-.3)/.32})`,.1,11)}};
// vineta del puente
const puente={cam:q=>({x:1046,y:560,z:1.14}),
 mueve(V,C){V.us.oculta=true;if(C.arg=='desierto')V.gb.rot+=.05*S(C.T*1.2);V.gb.x+=50},
 f0(x,C){const T=C.T,t=C.t,des=C.arg=='desierto',e=des?1:pop(t,.02,.36),PX=640,PY=470,W=760,H=520,w=des?eio(seg(t,.0,.42)):0,sell=des?9:t-pal(C,/^nineteen/i,.62);
  for(const[a,b,r,d]of[[1052,640,24,.1],[1080,700,14,.16]])if(pop(t,des?-9:d,.2))P(x,'#fff',circ(a,b+S(T*3+a)*4,r),8);
  const gol=sell>0&&sell<1?Math.exp(-sell*9)*S(sell*60)*12:0;
  G(x,PX+gol,PY+S(T*1.6)*5,{s:e,rot:-.012},x=>{const marco=caja(-W/2,-H/2,W,H,46);P(x,'#fff',caja(-W/2-16,-H/2-16,W+32,H+32,58),9);En(x,marco,x=>{
    const esc=(d)=>{let g=x.createLinearGradient(0,-H/2,0,H/2);if(!d){g.addColorStop(0,'#8d9cb4');g.addColorStop(.7,'#c9d3df');g.addColorStop(1,'#c9d3df');x.fillStyle=g;x.fillRect(-W/2,-H/2,W,H);for(let i=0;i<9;i++){const r=rnd(i+40),a=-W/2+i*94,h=70+r()*120;P(x,'#9aa8bd',caja(a,70-h,74+r()*20,h+40,4),0);P(x,'#9aa8bd',pol([a,71-h],[a+38,40-h-r()*40],[a+76,71-h]),0)}
       for(let j=0;j<3;j++){x.fillStyle='rgba(240,244,250,.5)';for(let i=0;i<5;i++){x.beginPath();x.ellipse(((i*240+T*(16+j*9)+j*90)%1100)-540,-30+j*52,170,24,0,0,TAU);x.fill()}}}
      else{g.addColorStop(0,'#ff8a3c');g.addColorStop(.62,'#ffd27a');g.addColorStop(1,'#ffd27a');x.fillStyle=g;x.fillRect(-W/2,-H/2,W,H);P(x,'#fff2b0',circ(214,-130,50),0);x.save();x.globalAlpha=.3;P(x,'#fff2b0',circ(214,-130,74+S(T*3)*5),0);x.restore();for(const[a,h,b]of[[-290,150,150],[-20,110,120],[270,170,130]])F(x,'#c9603a',pol([a-b,86],[a-b*.7,86-h*.5],[a-b*.5,86-h*.55],[a-b*.42,86-h],[a+b*.42,86-h],[a+b*.55,86-h*.5],[a+b,86]),{dx:26,lw:6})}};
    const sue=d=>{if(!d){x.fillStyle='#5f86a6';x.fillRect(-W/2,96,W,H);for(let i=0;i<16;i++){const r=rnd(i+9),a=((r()*900+T*40)%900)-450,b=120+r()*140;L(x,'rgba(255,255,255,.45)',6,[a,b],[a+44+r()*50,b])}}else{x.fillStyle='#f0b766';x.fillRect(-W/2,86,W,H);for(let i=0;i<12;i++){const r=rnd(i+9),a=-W/2+r()*W,b=120+r()*130;cu(x,'rgba(150,80,30,.4)',5,x=>{x.moveTo(a,b);x.quadraticCurveTo(a+30,b-10,a+66,b)})}}};
    const pu=d=>{ // puente de piedra, cinco arcos
      const arc=[-280,-140,0,140,280],cuer=x=>{x.moveTo(-W/2-10,-20);x.quadraticCurveTo(0,-62,W/2+10,-20);x.lineTo(W/2+10,160);for(const a of[...arc].reverse()){x.lineTo(a+56,160);x.lineTo(a+56,112);x.bezierCurveTo(a+52,34,a-52,34,a-56,112);x.lineTo(a-56,160)}x.lineTo(-W/2-10,160);x.closePath()};F(x,d?'#dcc3a0':'#b9bac6',cuer,{dx:0});En(x,cuer,x=>{for(let j=0;j<9;j++)for(let i=0;i<20;i++){const a=-W/2+i*44+(j%2)*22,b=-36+j*23;L(x,'rgba(50,40,70,.22)',4,[a,b],[a+40,b]);L(x,'rgba(50,40,70,.18)',4,[a,b],[a,b+22])}x.fillStyle='rgba(20,5,40,.16)';x.fillRect(-W/2,110,W,80)});for(const a of arc)cu(x,d?'#b99a74':'#8f91a3',12,x=>{x.moveTo(a-63,118);x.bezierCurveTo(a-58,24,a+58,24,a+63,118)});P(x,null,cuer);for(const a of arc)cu(x,INK,5,x=>{x.moveTo(a-69,112);x.bezierCurveTo(a-64,16,a+64,16,a+69,112)});for(const a of[-210,-70,70,210])F(x,d?'#cdb08a':'#a5a7b6',x=>{x.moveTo(a-17,180);x.lineTo(a-14,70);x.lineTo(a,56);x.lineTo(a+14,70);x.lineTo(a+17,180);x.closePath()},{dx:8,lw:6})
      };
    const baran=d=>{const c=d?'#e8d2b0':'#cfd0da';const y=a=>-41+Math.pow(a/(W/2),2)*21;P(x,c,x=>{x.moveTo(-W/2-10,-44);x.quadraticCurveTo(0,-86,W/2+10,-44);x.lineTo(W/2+10,-20);x.quadraticCurveTo(0,-62,-W/2-10,-20);x.closePath()},7);for(const a of[-250,-84,84,250])G(x,a,y(a)-22,{},x=>{L(x,INK,15,[0,0],[0,-72]);L(x,'#4a4658',6,[0,0],[0,-72]);if(!d){const k=x.createRadialGradient(0,-88,4,0,-88,52);k.addColorStop(0,'rgba(255,236,150,.9)');k.addColorStop(1,'rgba(255,236,150,0)');x.fillStyle=k;x.fillRect(-60,-150,120,120)}F(x,d?'#f7efe0':'#ffe98a',pol([-13,-76],[-17,-104],[17,-104],[13,-76]),{dx:6,lw:6});P(x,'#4a4658',pol([-21,-104],[0,-122],[21,-104]),6)})};
    const trans=(d)=>{esc(d);if(!d){const X=((T*120+300)%1250)-620;G(x,X,-44+Math.pow(clamp(X/380,-1,1),2)*20,{},x=>{F(x,'#d8283a',caja(-58,-104,116,104,12),{dx:12,lw:7});for(const y of[-92,-50])for(let i=0;i<4;i++)P(x,'#cfeaff',caja(-50+i*26,y,20,24,4),4);P(x,'#25212e',circ(-32,0,13),5);P(x,'#25212e',circ(32,0,13),5)})}else{const X=((T*150)%1200)-560;G(x,X,-66-ab(S(T*6))*30,{rot:T*8},x=>{P(x,'rgba(150,104,52,.6)',circ(0,0,26),0);for(let i=0;i<5;i++)cu(x,i%2?'#b9813f':INK,5,x=>x.ellipse(0,0,28,12+i*3,i*1.2,0,5))})}baran(d);sue(d);pu(d);
      if(!d)for(let i=0;i<5;i++){const a=-280+i*140;cu(x,'rgba(255,255,255,.7)',6,x=>{x.moveTo(a-50,164+S(T*3+i)*3);x.quadraticCurveTo(a,172+S(T*3+i+1)*4,a+50,164)})}
      else{G(x,-250,232,{},x=>cactus(x,.92*pop(t,.3,.3)||.001,T));G(x,286,240,{},x=>cactus(x,.7*pop(t,.4,.3)||.001,T));
       // buitre en la farola
       const v=seg(t,.35,.75),q=eo(v);G(x,0+(1-q)*330,-72-(1-q)*130,{s:1.05},x=>{const ala=v<1?S(T*26)*.9:0,ca=S(T*1.6)>.2?1:-1;if(v<1)for(const s of[-1,1])G(x,0,-36,{sx:s,rot:0},x=>{x.rotate(-ala*.6);F(x,'#3d3448',x=>{x.moveTo(6,0);x.quadraticCurveTo(70,-56,124,-20);x.lineTo(100,-8);x.lineTo(92,8);x.lineTo(70,4);x.lineTo(58,18);x.lineTo(6,22);x.closePath()},{dx:8,lw:6})});F(x,'#4a3f58',x=>{x.moveTo(-34,-8);x.bezierCurveTo(-46,-66,-20,-86,0,-84);x.bezierCurveTo(22,-86,44,-66,34,-8);x.quadraticCurveTo(0,8,-34,-8);x.closePath()},{dx:10,lw:7});P(x,'#fff',el(0,-80,26,12),6);G(x,ca*12,-104+S(T*3)*2,{sx:ca},x=>{F(x,'#f09a8c',circ(0,-6,21),{dx:6,lw:6});P(x,'#ffcf3a',x=>{x.moveTo(14,-12);x.quadraticCurveTo(46,-14,40,14);x.quadraticCurveTo(28,2,14,4);x.closePath()},6);P(x,'#fff',circ(4,-11,8),4);P(x,INK,circ(7,-10,3.5),0);L(x,INK,5,[-6,-20],[12,-17])})})}};
    if(!des)trans(0);else{if(w<1)trans(0);if(w>0){x.save();x.beginPath();x.rect(-W/2,-H/2,W*w,H);x.clip();trans(1);x.restore();if(w<1)L(x,'#fff',16,[-W/2+W*w,-H/2],[-W/2+W*w,H/2])}}
   });P(x,null,marco,9);
   if(!des&&sell>0){const k=lerp(2.6,1,eo(clamp(sell/.14)));G(x,30,-168,{rot:-.14,s:k,al:clamp(sell*12)},x=>{P(x,'rgba(255,255,255,.88)',caja(-210,-68,420,136,18),0);P(x,null,caja(-210,-68,420,136,18),13,'#d8283a');txt(x,'SOLD 1968',0,4,68,{sw:0,fill:'#d8283a'})});if(sell<.4)rayos(x,30,-168,230,230+80*eo(sell/.4),14,`rgba(255,255,255,${1-sell/.4})`,0,10)}})}};

// ---------------------------------------------------------------- pub
/** jarra con asa a la derecha; base en (0,0), alto 170 */
const jarra=(x,T,{niv=1,foam=1,sd=0,asa=1}={})=>{const as=x=>{x.moveTo(54,-136);x.bezierCurveTo(122,-146,122,-28,54,-36)};cu(x,INK,37,as);cu(x,niv>0?'#e6f2fa':'#c6dce9',19,as);const f=x=>{x.moveTo(-62,-156);x.lineTo(62,-156);x.lineTo(56,-8);x.quadraticCurveTo(0,8,-56,-8);x.closePath()};P(x,niv>0?'#eaf6fd':'#bcd6e6',f,0);En(x,f,x=>{if(niv>0){const y=-14-128*niv;x.fillStyle='#ffb52e';x.fillRect(-70,y,140,200);x.fillStyle='rgba(255,236,150,.6)';x.fillRect(-52,y,16,200);for(let i=0;i<7;i++){const q=(T*.8+i*.19+sd*.3)%1;P(x,'rgba(255,255,255,.8)',circ(-38+(i*23+sd*7)%80,lerp(-8,y,q),4),0)}}else{x.fillStyle='rgba(255,190,70,.5)';x.fillRect(-70,-22,140,30);cu(x,'rgba(255,255,255,.9)',9,x=>{x.moveTo(-58,-112);x.quadraticCurveTo(-20,-98,0,-112);x.quadraticCurveTo(30,-126,58,-108)})}for(const a of[-22,18])L(x,'rgba(120,80,40,.28)',7,[a,-128],[a,-10]);x.fillStyle=SH;x.fillRect(38,-170,40,190)});L(x,'rgba(255,255,255,.9)',9,[-46,-138],[-42,-40]);P(x,null,f);
 if(niv>0&&foam){const g=x=>{const y=-156;x.moveTo(-70,y+10);x.bezierCurveTo(-88,y-28,-52,y-46,-36,y-32);x.bezierCurveTo(-24,y-62-S(T*3+sd)*4,16,y-62,22,y-36);x.bezierCurveTo(44,y-56,86,y-30,70,y+8);x.bezierCurveTo(62,y+26,50,y+14,44,y+8);x.quadraticCurveTo(0,y+22,-26,y+10);x.bezierCurveTo(-30,y+52,-50,y+52,-50,y+12);x.quadraticCurveTo(-60,y+22,-70,y+10);x.closePath()};F(x,'#fffaf0',g,{dx:12,sh:'rgba(200,150,80,.25)'})}};
const violin=(x,T)=>{F(x,'#8a4a22',caja(-13,-246,26,150,6),{dx:7,lw:7});F(x,'#5d2f14',x=>{x.moveTo(-15,-244);x.bezierCurveTo(-26,-290,26,-296,16,-262);x.lineTo(13,-240);x.closePath()},{dx:6,lw:7});for(const s of[-1,1])for(const y of[-262,-242])P(x,'#2b1d22',el(s*23,y,9,6),4);F(x,'#c8692c',x=>{x.moveTo(0,-118);x.bezierCurveTo(62,-122,78,-62,50,-32);x.bezierCurveTo(36,-16,40,4,54,20);x.bezierCurveTo(98,70,60,124,0,122);x.bezierCurveTo(-60,124,-98,70,-54,20);x.bezierCurveTo(-40,4,-36,-16,-50,-32);x.bezierCurveTo(-78,-62,-62,-122,0,-118);x.closePath()},{dx:20});cu(x,'rgba(255,255,255,.5)',9,x=>{x.moveTo(-46,-76);x.quadraticCurveTo(-40,-100,-16,-104)});for(const s of[-1,1])cu(x,INK,7,x=>{x.moveTo(s*26,-22);x.bezierCurveTo(s*40,-8,s*16,16,s*32,34)});P(x,'#2b1d22',caja(-10,-130,20,126,5),0);P(x,'#e8c27a',caja(-20,22,40,11,3),4);P(x,'#2b1d22',pol([-12,58],[12,58],[7,108],[-7,108]),0);for(const s of[-6,-2,2,6])L(x,'#fff3d8',2,[s,-236],[s,62])};
const PILA=(()=>{const o=[];for(const s of[-1,1])for(let f=0;f<4;f++)for(let i=0;i<4-f;i++)o.push([s,f,i]);const r=rnd(5);return o.map(p=>[r(),p]).sort((a,b)=>a[1][1]-b[1][1]||a[0]-b[0]).map(p=>p[1])})();
const jarras={cam(q){return q.arg=='fiesta'?{x:960,y:540,z:1}:q.arg=='dia'?{x:q.p.l.sp=='us'?830:1060,y:560,z:1.14}:null},
 mueve(V,C){const T=C.T,a=C.arg;if(a=='1'){const q=this.golpe(C);V.us.rot+=q*.07;V.ie.rot-=q*.07;V.us.mira=[1,.15];V.ie.mira=[-1,.15]}
  if(a=='fiesta'){const b=T*8.2;for(const[k,s,o]of[['us',1,0],['ie',-1,Math.PI/2]]){const q=V[k];q.rot=S(b/2+o)*.2;q.x+=S(b/2+o)*40+(k=='us'?-105:95);q.y=850-q.r*.95-ab(S(b/2+o*1.0))*74;const g=ab(S(b/2+o));q.sy=.93+.13*g;q.sx=1.06-.1*g}}
  if(a=='dia'){V.us.hat='-';V.us.rot=.05+S(T*1.3)*.025;if(C.p.l.sp=='ie')V.us.seq=['dead'];V.us.mira=[.5,.3];V.us.y+=4}},
 golpe(C){const q=C.t-.32;if(q<0)return eo(seg(C.t,.05,.3))*-1*(1-seg(C.t,.2,.32))*.8;return Math.exp(-q*4)*S(q*14+1.3)},
 f0(x,C){const T=C.T,a=C.arg;
  if(a=='fiesta'){ // focos y confeti
   x.save();x.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const X=160+i*320,g=S(T*2.6+i*1.7)*.42,w=150;const k=x.createLinearGradient(0,0,0,900);const c=['255,90,120','90,220,120','255,210,70'][i%3];k.addColorStop(0,`rgba(${c},.42)`);k.addColorStop(1,`rgba(${c},0)`);x.fillStyle=k;x.beginPath();pol([X-16,-40],[X+16,-40],[X+Math.tan(g)*900+w,900],[X+Math.tan(g)*900-w,900])(x);x.fill()}x.restore();
   const r=rnd(77);for(let i=0;i<34;i++){const v=170+r()*190,X=r()*2000-40,Y=((r()*1100+T*v)%1100)-60;G(x,X+S(T*3+i)*26,Y,{rot:T*4+i,sy:S(T*7+i)},x=>P(x,['#3fd07a','#ffd42e','#ff6f91','#fff'][i%4],caja(-13,-8,26,16,3),4))}}
  if(a=='dia'){const e=C.ts<.5?eo(seg(C.ts,0,.3)):1;let g=x.createLinearGradient(0,0,0,900);g.addColorStop(0,'rgba(255,226,160,.5)');g.addColorStop(1,'rgba(255,214,140,.12)');x.fillStyle=g;x.fillRect(-200,-200,2400,1400);
   // monton de jarras vacias detras
   const r=rnd(61);const m=[];for(let f=0;f<5;f++)for(let i=0;i<13-f*2;i++)m.push([f,i]);for(const[f,i]of m.reverse()){const n=13-f*2,X=950+(i-(n-1)/2)*142+(r()-.5)*30,Y=862-f*112+(r()-.5)*12,ro=(r()-.5)*.5+(r()>.72?1.5:0);const ti=S(T*2+i+f*2)*.012;G(x,X,Y-(ab(ro)>1?40:0),{s:.84,rot:ro+ti},x=>jarra(x,T,{niv:0}))}}},
 f1(x,C){const T=C.T,t=C.t,a=C.arg;
  if(a=='1'){const g=this.golpe(C),e=pop(t,.0,.24),ch=t-.32;const ac=t<.32?lerp(70,0,eio(seg(t,.16,.32)))+(1-e)*240:ab(S(ch*9))*26*Math.exp(-ch*1.6)+10*ab(S(T*3));const Y=806-S(seg(t,.1,.4)*Math.PI)*36;
   for(const s of[-1,1])G(x,952+s*(74+ac),Y+S(T*4+s)*5,{rot:s*(-.13+(t<.32?.22*seg(t,.05,.2):.05*g)),s:1.06},x=>{x.scale(-s*-1,1);jarra(x,T,{sd:s+2})});
   if(ch>0){if(ch<.5)rayos(x,952,690,70,90+120*eo(ch*2),13,`rgba(255,240,150,${1-ch*2})`,.2,12);for(let i=0;i<16;i++){const r=rnd(i+5),q=ch/.95;if(q>1)break;const gx=(r()-.5)*560,vy=-(430+r()*330),X=952+gx*q,Yy=626+vy*q+980*q*q;i%3?P(x,i%2?'#fffaf0':'#ffd98a',circ(X,Yy,(8+r()*13)*(1-q*.5)),4):gota(x,X,Yy,11,'#ffb52e',gx*.002)}}}
  if(a=='fiesta'){ // las jarras se multiplican en piramide a los lados
   const n=Math.min(PILA.length,Math.floor(2+t/(C.d*.82)*PILA.length));PILA.forEach(([s,f,i],j)=>{const z=t-(j-2)/PILA.length*C.d*.82;if(z<0)return;const k=pop(z,0,.24),X=960+s*(930-i*116-f*58),Y=900-f*128,bo=ab(S(T*8.2+j))*7;G(x,X,Y-bo,{s:.72*k,rot:S(T*8.2+j)*.03},x=>{if(s<0)x.scale(-1,1);jarra(x,T,{sd:j})});if(z<.3)rayos(x,X,Y-70,70,70+50*z/.3,8,`rgba(255,255,255,${1-z/.3})`,0,7)});
   // violin que toca solo
   const v=pop(t,.03,.34),vx=955+S(T*4.1)*14,vy=262+S(T*8.2)*12;G(x,vx,vy,{s:.84*v,rot:.5+S(T*8.2)*.07},x=>{violin(x,T);const q=S(T*12.5)*64;G(x,q,0,{rot:-.12},x=>{L(x,INK,16,[-178,0],[178,-4]);L(x,'#7a4422',7,[-178,0],[178,-4]);L(x,'#fff6e0',5,[-166,13],[166,10]);P(x,'#2b1d22',caja(148,-8,34,25,6),4)})});
   for(let i=0;i<7;i++){const q=(T*.62+i/7)%1,s=i%2?1:-1;x.save();x.globalAlpha=S(Math.min(1,q*3)*Math.PI/2)*(1-q*q);nota(x,vx+s*(120+q*330)+S(q*9+i)*20,270-q*190+S(q*7)*30,1.15,['#ffd42e','#7fe08a','#ff8fae','#fff'][i%4],S(q*8+i)*.3,i%3==0);x.restore()}}
  if(a=='dia'){const us=C.pos('us'),ie=C.pos('ie'),e=C.p.l.sp=='us'?eo(seg(t,.05,.4)):1;
   for(const[X,Y,ro,s]of[[214,906,-1.45,.92],[950,912,0,.9],[1010,902,1.5,.84],[1640,910,.05,.94],[1768,900,-1.5,.88],[85,912,.04,.96]])G(x,X,Y-(ab(ro)>1?44:0),{rot:ro+S(T*2+X)*.02,s},x=>jarra(x,T,{niv:0}));
   // US: jarra de sombrero ladeada goteando, ojeras y mechones
   enBola(x,us,(x,r)=>{const re=S(T*1.6)*.05;G(x,.1*r,-.86*r,{rot:-2.86+re,s:r/190},x=>{x.translate(0,78);jarra(x,T,{niv:0})});for(const s of[-1,1])cu(x,'rgba(70,40,110,.6)',.045*r,x=>{x.moveTo((s*.3-.17)*r,.3*r);x.quadraticCurveTo(s*.3*r,.4*r,(s*.3+.17)*r,.3*r)});const q=(T*.8)%1;gota(x,.42*r,(-.7+q*q*.9)*r,9*(1-q*.3),'#ffb52e')});
   // sombrero sobre las jarras caidas
   G(x,us.x-us.r*1.5,us.y+us.r*1.13,{rot:-.32+S(T*1.2)*.02},x=>hat(x,undefined,'us',us.r*.78,T));
   // moscas / aturdimiento
   for(let i=0;i<3;i++){const g=T*2.2+i*TAU/3;G(x,us.x+Co(g)*us.r*.9,us.y-us.r*1.72+S(g)*us.r*.2,{rot:T*2+i},x=>P(x,'#ffd42e',estr(0,0,21),6))}
   // rayo de sol directo a la cara
   x.save();x.globalCompositeOperation='lighter';x.globalAlpha=e*(.92+.08*S(T*2));let g=x.createLinearGradient(60,-60,us.x,us.y);g.addColorStop(0,'rgba(255,236,150,.75)');g.addColorStop(1,'rgba(255,220,120,.22)');x.fillStyle=g;x.beginPath();pol([-140,-60],[190,-60],[us.x+us.r*.95,us.y+us.r*.9],[us.x-us.r*.9,us.y+us.r*.95])(x);x.fill();x.restore();const r=rnd(23);for(let i=0;i<22;i++){const u=r(),w=r()-.5,X=lerp(30,us.x,u)+w*330+S(T*.9+i)*16,Y=lerp(-40,us.y,u)+S(T*.7+i*2)*22;x.fillStyle=`rgba(255,250,215,${(.35+.5*ab(S(T*1.3+i)))*e})`;x.beginPath();x.arc(X,Y,3+r()*5,0,TAU);x.fill()}
   if(C.p.l.sp=='ie')for(let i=0;i<5;i++)chispa(x,ie.x+[-230,236,-196,210,20][i],ie.y+[-60,-90,120,90,-330][i],40*ab(S(T*3.6+i*1.5)),'#fff')}
 }};
export default {mesa,ticket,piernascruz,tuberia,quesos,spray,papelvuela,pancarta,torre,rotonda,lluvia,paraguas,cola,coche,bandera,cartera,puente,jarras};

export const BOTE=bote;
