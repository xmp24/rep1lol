// ESCENAS DE PLANETA: reparto de países sobre la esfera, cámara, rebotes, rótulos
import * as N from './nucleo.mjs';import * as E from './esfera.mjs';import {actua,pintaCara,EX} from './cara.mjs';
const{clamp,lerp,seg,eo,eio,back,rnd,INK,txt,YEL,rr}=N;const{ll,dot,nor,mira,pro,SIL,RK}=E;
const NOM={moon:'THE MOON',pluto:'PLUTO',europa:'EUROPA',mercury:'MERCURY',titan:'TITAN',mars:'MARS',venus:'VENUS',earth:'EARTH'};
const BG={h1:'espacio_azul',h2:'espacio_azul',h4:'espacio_azul',p1:'espacio_rojo',e1:'espacio_azul',m1:'espacio_verde',y1:'espacio_rojo',t1:'espacio_verde',v1:'espacio_rojo',a1:'espacio_azul',a3:'espacio_azul',z1:'espacio_azul'};
const GIG=['RU','CA','CN','US','BR','AU'];const areaP=m=>4*Math.PI*RK[m]**2;
const h32=s=>{let a=7;for(const c of s)a=Math.imul(a,31)+c.charCodeAt(0)|0;return a>>>0};
const sph=(a,b,k)=>nor([0,1,2].map(i=>lerp(a[i],b[i],k)));
const R0=404,CY=505;
// ---------- construccion de la escena (una vez)
export const fondoDe=s=>BG[s];
export async function prepara(S,LIN,LT){const sc=LT.SC.find(q=>q.id==S.id),EV=LT.EV.filter(e=>e.s==S.id).map((e,i)=>({...e,o:i})).sort((a,b)=>a.t-b.t||a.o-b.o);const[pl,pk0]=S.arg.split(':');
 const Z={id:S.id,pl,t0:sc.t0,t1:sc.t1,ins:[],ev:EV,lin:S.l.map(i=>({...LIN[i],...LT.L[i]})),tierra:pl=='earth'};
 const nueva=(pk,t)=>{const q={pk,t0:t,tc:1e9,lands:[],by:{}};if(Z.ins.length)Z.ins.at(-1).t1=Math.max(t,Z.ins.at(-1).t0);Z.ins.push(q);return q};
 let cur=nueva(pk0=='-'?null:pk0,sc.t0);const DES=['y3','h'];const P=async q=>q.P??=q.pk?await E.pack(q.pk):null;
 const mete=async(ks,a,b,pot=1.55)=>{const n=ks.length;ks.forEach((k,i)=>{const u=(i+1)/n;const t1=a+(b-a)*(.05+.95*(n>100?Math.pow(u,1.7):n>12?Math.pow(u,1.35):u));cur.lands.push({k,t1,f:n>60?.5:.6})})};
 const ord=(P,f)=>{const s=DES.includes(P.n)?-1:1;return P.P.filter(f).sort((a,b)=>s*(a.area-b.area)).map(c=>c.k)};
 Z.fx=[];
 for(const e of EV){const p=await P(cur);
  if(e.f=='lleno'){for(const c of p.P)cur.lands.push({k:c.k,t1:-99,f:.1})}
  else if(e.f=='pack'){if(cur.tc>1e8&&cur.lands.length)cur.tc=e.t-.6;cur=nueva(e.a[0],e.t);await P(cur)}
  else if(e.f=='vacia')cur.tc=e.t;
  else if(e.f=='etapa')await mete(ord(p,c=>c.j==+e.a[0]),e.t,e.fin);
  else if(e.f=='llena')await mete(ord(p,()=>1).slice(+e.a[0],+e.a[1]),e.t,e.fin);
  else if(e.f=='todos'){const g=[0,1,2].map(j=>{const k=ord(p,c=>c.j==j);return k.map((c,i)=>[c,(i+1)/k.length])}).flat().sort((a,b)=>a[1]-b[1]).map(a=>a[0]);await mete(g,e.t,e.fin)}
  else if(e.f=='cae')cur.lands.push({k:e.a[0],t1:e.t1,f:Z.id=='h1'&&e.a[0]=='RU'?1.55:e.t1-e.t>1?1.0:.75,big:1,i:e.i});
  else Z.fx.push(e)}
 cur.t1=sc.t1+1;
 for(const q of Z.ins){q.lands.sort((a,b)=>a.t1-b.t1);q.lands.forEach((l,i)=>{l.c=q.P.by[l.k];q.by[l.k]=l;l.out=q.tc+(Z.tierra?2.0:.42)*rnd(h32(l.k)%997)();const r=rnd(h32(l.k+q.pk)%9973);l.a=r()*6.283;l.sp=(r()-.5)*5});let s=0;for(const l of q.lands)l.ac=s+=l.c.area}
 // --- lineas: quien habla y como
 for(const l of Z.lin){l.k=l.c;const k=l.c;l.cara=(k=='EA'&&pl=='earth')||(k=='LN'&&pl=='moon')||(k=='PL'&&pl=='pluto')||k=='EA';if(k=='N'||l.cara)continue;
  const q=ins(Z,l.t0+.2),L=q.by[k];const reb=Z.fx.find(e=>e.f=='rebota'&&e.a[0]==k&&Math.abs(e.i-l.i)<1),sil=Z.fx.find(e=>e.f=='seis'&&(e.i==l.i));
  const cae=q.lands.find(z=>z.big&&z.k==k&&z.i==l.i);
  if(reb)l.modo='reb';else if(cae)l.modo='cae';else if(sil)l.modo='seis';else if(Z.fx.some(e=>e.i==l.i&&['solo'].includes(e.f)))l.modo='cima';else if(Z.fx.some(e=>e.i==l.i&&e.f=='marte'))l.modo='marte';
  else if(!Z.tierra&&L&&L.t1<l.t0-.05&&q.tc>l.t1&&L.c.rc*R0>44)l.modo='reg';else l.modo='bola'}
 // --- rotulos con duracion
 Z.num=[];for(const e of Z.fx){const l=Z.lin.find(z=>z.i==e.i),v=j=>e.a[j]!==undefined?+e.a[j]:0;const nx=Z.lin[Z.lin.indexOf(l)+1];if(['num','record'].includes(e.f)){const a=l.t0+(e.f=='num'?v(2):v(1)),b=Math.min(Math.max(l.t0+l.d+.1,a+1.7),(nx&&['bola','reb'].includes(nx.modo)?Math.max(nx.t0+.02,a+.9):1e9),sc.t1);Z.num.push({a,b,t:e.a[0].replace(/_/g,' '),s:e.f=='record'?'COUNTRIES. NEW RECORD!':(e.a[1]||'').replace(/_/g,' '),rec:e.f=='record'})}
  if(e.f=='total')Z.num.push({a:l.t0+.9,b:l.t0+l.d+.2,t:'195/195',s:'EVERYONE FITS!',rec:1})}
 // --- camara simulada a 60 fps
 const n=Math.ceil((sc.t1-sc.t0)*60)+4;const l0=Z.ins[0].lands.find(a=>a.big);let d=l0?l0.c.ca:ll(Z.tierra?10:0,Z.tierra?18:6),z=1,cx=960,roll=0;const C=Z.cam=new Float32Array(n*5);let tor=0;const spin={};
 for(let f=0;f<n;f++){const t=sc.t0+f/60,q=ins(Z,t),l=lin(Z,t);let T=null,zt=1,cxt=960,kd=.045;const peq=q.pk&&q.pk[0]=='s';
  const dentro=q.lands.length?q.lands.filter(a=>a.t1<t).length:0;
  const pr=q.lands.filter(a=>a.t1>t-.15&&a.t1<t+.75);
  if(pr.length&&q.tc>t){let s=[0,0,0];const top=pr.slice().sort((a,b)=>b.c.area-a.c.area).slice(0,6);for(const a of top){const w=Math.sqrt(a.c.area);s=s.map((v,i)=>v+a.c.ca[i]*w)}if(Math.hypot(...s)>1){T=nor(s);T=nor([T[0],T[1],clamp(T[2],-.5,.5)])}kd=peq?.02:.03}
  let w=8;if(l){const k=l.k;if((l.modo=='reg'&&q.by[k])||(l.modo=='cae'&&q.by[k]&&q.by[k].t1<t+.5)){const c=q.by[k].c;T=c.ca;zt=clamp(112/(c.rc*R0),1,2.5);if(l.modo=='cae')zt=Math.min(zt,1.12);kd=.085}
   const cm=Z.fx.find(e=>e.f=='cam'&&e.i==l.i);if(cm&&cm.a[0]!='libre'&&cm.a[0]!='hueco'){const c=q.P.by[cm.a[0]];T=c.ca;zt=+(cm.a[1]||1);kd=.05}if(cm&&cm.a[0]=='libre'){const c=q.P.by.RU.ca;T=nor([-c[0],-c[1],.12]);kd=.13}
   if((cm&&cm.a[0]=='hueco')||Z.fx.some(e=>e.f=='hueco'&&e.i==l.i)){const c=q.P.by.RU;T=c.ca;kd=.05}
   if(Z.fx.some(e=>e.f=='giro'&&e.i==l.i))w=150;
   if(Z.fx.some(e=>e.f=='foto'&&e.i==l.i))zt=Math.max(zt,1.15);
   if(['bola','reb','seis'].includes(l.modo))cxt=690;const nx=Z.lin[Z.lin.indexOf(l)+1];if(nx&&['bola','reb','seis'].includes(nx.modo)&&t>nx.t0-.25)cxt=690;
   if(Z.fx.some(e=>['rebota','seis','regla'].includes(e.f)&&e.i==l.i))cxt=Z.fx.some(e=>e.f=='regla'&&e.i==l.i)?590:690;if(l.cara)w=Z.tierra?0:3}
  if(Z.num.some(m=>t>m.a-.2&&t<m.b))cxt=690;
  if(Z.tierra)w=l&&l.cara?0:5;
  if(!T)d=nor([d[0]*Math.cos(w/60*.01745)-d[1]*Math.sin(w/60*.01745),d[0]*Math.sin(w/60*.01745)+d[1]*Math.cos(w/60*.01745),d[2]*.995+(.06)*.005]);else{const mx=w>20?0:1;d=sph(d,T,kd*mx)}
  if(w>20){const g=w/60*.01745;d=nor([d[0]*Math.cos(g)-d[1]*Math.sin(g),d[0]*Math.sin(g)+d[1]*Math.cos(g),d[2]])}
  z+=(zt-z)*.07;cx+=(cxt-cx)*.10;if(f==0)cx=cxt;C.set([d[0],d[1],d[2],z,cx],f*5)}
 // bolas que salen: precarga
 Z.bolas=new Set();for(const l of Z.lin)if(l.k!='N'&&!l.cara)Z.bolas.add(l.k.toLowerCase());for(const k of['va','mc','nr'])if(pl=='pluto')Z.bolas.add(k);Z.bolas.delete('ea');
 for(const k of GIG)await E.bandera(k);if(pl=='earth'||pl=='pluto')await E.bandera('GB');return Z}
const ins=(Z,t)=>{let q=Z.ins[0];for(const a of Z.ins)if(t>=a.t0)q=a;return q};const lin=(Z,t)=>{for(const l of Z.lin)if(t<l.s1)return l;return Z.lin.at(-1)};
// ---------- dibujo
const sombraTxt=(x,s,X,Y,z,o)=>txt(x,s,X,Y,z,{sw:.22,...o});
function carita(x,X,Y,r,c,piel,o={}){x.save();x.translate(X,Y);if(o.q){x.rotate(o.q[0]);x.scale(o.q[1],1);x.rotate(-o.q[0])}pintaCara(x,r,c,{piel,fino:r<60});x.restore()}
function confeti(x,t,s=1,n=90){const r=rnd(33+s);for(let i=0;i<n;i++){const X0=r()*1920,v=420+r()*420,a=r()*6.28,y=-80-r()*700+t*v;const c=['#ffd42e','#ff5a6e','#3fc27a','#4aa3ff','#ff9a3c','#fff'][i%6];if(y>1120||y<-60)continue;x.save();x.translate(X0+Math.sin(t*3+a)*46,y);x.rotate(a+t*(3+r()*5));x.scale(1,Math.cos(t*7+a));x.fillStyle=c;x.fillRect(-11,-7,22,14);x.lineWidth=3;x.strokeStyle=INK;x.strokeRect(-11,-7,22,14);x.restore()}}
export function gafasSol(x,X,Y,r,k=1){x.save();x.translate(X,Y);x.scale(r,r);x.lineWidth=.05;x.strokeStyle=INK;x.lineJoin='round';for(const q of[-1,1]){x.beginPath();x.roundRect(q*.34-.27,-.24,.54,.4,[.08,.08,.2,.2]);x.fillStyle='#241d3a';x.fill();x.stroke();x.fillStyle='rgba(255,255,255,.35)';x.beginPath();x.moveTo(q*.34-.18,-.2);x.lineTo(q*.34-.02,-.2);x.lineTo(q*.34-.14,.06);x.lineTo(q*.34-.22,.04);x.fill()}x.beginPath();x.moveTo(-.1,-.14);x.quadraticCurveTo(0,-.2,.1,-.14);x.lineWidth=.07;x.stroke();x.restore()}
function coctel(x,X,Y,s,t){x.save();x.translate(X,Y);x.rotate(.1+Math.sin(t*2)*.05);x.scale(s,s);x.lineWidth=7;x.strokeStyle=INK;x.lineJoin=x.lineCap='round';x.beginPath();x.moveTo(20,-100);x.lineTo(70,-230);x.lineWidth=16;x.stroke();x.lineWidth=8;x.strokeStyle='#ff5a6e';x.stroke();x.strokeStyle=INK;x.lineWidth=7;x.beginPath();x.moveTo(-80,-120);x.lineTo(80,-120);x.lineTo(54,90);x.quadraticCurveTo(0,112,-54,90);x.closePath();x.fillStyle='#ffe9c2';x.fill();x.save();x.clip();x.fillStyle='#ff9a3c';x.fillRect(-90,-80,180,90);x.fillStyle='#ff5a6e';x.fillRect(-90,0,180,120);x.restore();x.stroke();x.beginPath();x.arc(-70,-130,40,0,7);x.fillStyle='#ffd42e';x.fill();x.stroke();x.beginPath();for(let i=0;i<6;i++){x.moveTo(-70,-130);x.lineTo(-70+Math.cos(i*1.047)*34,-130+Math.sin(i*1.047)*34)}x.lineWidth=4;x.stroke();x.restore()}
function estrellitas(x,X,Y,r,t){for(let i=0;i<5;i++){const a=t*5+i*1.257,px=X+Math.cos(a)*r,py=Y+Math.sin(a)*r*.32;x.save();x.translate(px,py);x.rotate(a);x.beginPath();for(let j=0;j<10;j++){const z=j%2?9:22,g=j*.628;x.lineTo(Math.cos(g)*z,Math.sin(g)*z)}x.closePath();x.fillStyle=YEL;x.fill();x.lineWidth=5;x.strokeStyle=INK;x.stroke();x.restore()}}
const ojosRed=(sem,t,T,base)=>actua([base],1,2,T,0,null,sem);
export function bolaVoz(x,l,T,X,Y,r,o={}){const k=l.k.toLowerCase(),t=T-l.t0,hb=o.hb??0,seq=[l.f];const ph=h32(k)%7;const B=Math.sin(T*2.1+ph);N.bola(x,{c:k,x:X,y:Y+B*9-hb*r*.07,r,rot:Math.sin(T*1.7+ph)*.035+(o.rot||0)+Math.sin(T*6+ph)*hb*.03,sx:(1-hb*.035)*(o.sx||1),sy:(1+hb*.06)*(o.sy||1),sk:o.sk,sinS:true,t:T,hat:o.hat,cara:actua(seq,Math.max(0,t),l.d,T,hb,o.mira||[-.7,-.2],h32(k)%99)})}
/** dibuja una instancia completa en V */
function dibIns(x,Z,q,T,V,o={}){const pl=o.pl||Z.pl,P=q.P,st=new Array(256);const vu=[],sal=[];let area=0,n=0,bump=0;const a0=areaP(pl);
 for(const l of q.lands){if(T<l.t1){if(T>l.t1-l.f)vu.push(l);continue}if(T<l.out){const u=T-l.t1,big=l.c.rad>.35;st[l.c.id]={r:u>(big?.3:.18)?9:Math.max(.02,u/(big?.3:.18)*Math.min(3,l.c.rad*2.4)),f:Math.max(0,.85*Math.exp(-u*7))+(o.glow&&o.glow==l.k?.22+.16*Math.sin(T*7):0)};area+=l.c.area;n++;if(u<.5)bump+=Math.min(1,l.c.rad*1.6)*Math.exp(-u*9)*Math.cos(u*34)}else if(T<l.out+.75)sal.push(l)}
 V={...V};const jx=bump*16;V.cy+=jx;V.R*=1+bump*.012;
 // detras del planeta
 const dest=l=>pro(V,l.c.ca);const vuela=(l,b)=>{const[X,Y,z]=dest(l);if((z<-.05&&!l.big)!=b)return;const u=clamp(1-(l.t1-T)/l.f),px=clamp(camL(l.k)/RK[pl]*V.R*Math.max(.62,Math.abs(z)),l.big?170:44,l.big?760:620),q_=eio(u*.999)*.35+u*u*.65;
  const ang=l.big?-2.1:Math.atan2(Y-V.cy,X-V.cx)+(l.a-3.14)*.28,D=Z.id=='h1'&&l.k=='RU'?760:1350,x0=X+Math.cos(ang)*D,y0=Y+Math.sin(ang)*D*.8-120;const xx=lerp(x0,X,q_),yy=lerp(y0,Y,q_)-Math.sin(q_*3.14)*60;const s=l.big?lerp(1.25,1,q_):lerp(1.5,1,q_);x.save();
  if(px>70||l.big){x.globalAlpha=.5;for(let i=1;i<4;i++){const w=clamp(q_-i*.05),tx=lerp(x0,X,w),ty=lerp(y0,Y,w)-Math.sin(w*3.14)*60;x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.arc(tx,ty,Math.max(5,px*.10*(1-i*.2)),0,7);x.fill()}x.globalAlpha=1}
  x.translate(xx,yy);x.rotate(l.sp*(1-q_)*(l.big?.12:.5));const f=E.silueta(x,l.k,px*s,V.esc);const r=Math.max(f.r*1.5,l.big?60:0);if(r>11){const hb=o.voz&&o.voz.k==l.k?o.hb:0;carita(x,f.x,f.y,Math.min(150,r),actua([l.big&&o.voz&&o.voz.k==l.k?o.voz.f:'laugh'],1,2,T,hb,[0,.5],h32(l.k)%50),E.pielDe(l.k))}x.restore()};
 for(const l of vu)vuela(l,true);
 x.save();x.shadowColor='rgba(0,0,0,0)';E.planeta(x,V,pl,{t:T});x.restore();const hue=o.hue||(pl=='earth'?[122,190,98]:null);if(P)E.paises(x,V,P,st,{hueco:hue,borde:pl=='earth'?2.3:3.2});E.luz(x,V,pl);
 // golpes: aro y polvo
 for(const l of q.lands){const u=T-l.t1;if(u<0||u>.42||l.c.rad*V.R<16)continue;const[X,Y,z]=dest(l);if(z<.05)continue;const k=u/.42,r=Math.min(260,l.c.rad*V.R)*(.7+k*.8);x.save();x.globalAlpha=(1-k);x.lineWidth=(1-k)*14+2;x.strokeStyle='#fff';x.beginPath();x.ellipse(X,Y,r,r*Math.max(.35,z),Math.atan2(Y-V.cy,X-V.cx)+1.57,0,7);x.stroke();if(l.c.rad*V.R>60){const g=rnd(h32(l.k));for(let i=0;i<9;i++){const a=i*.7+g(),R=r*(1+k*.5),s=(14+g()*16)*(1-k);x.beginPath();x.arc(X+Math.cos(a)*R,Y+Math.sin(a)*R*.8,s,0,7);x.fillStyle='#fff6e0';x.fill();x.lineWidth=3;x.strokeStyle=INK;x.stroke()}}x.restore()}
 // caras en los paises
 const cs=[];for(const l of q.lands){if(T<l.t1+.1||T>l.out)continue;const c=l.c;let rr_=Math.min(V.R*.62,c.rc*V.R*1.4);if(rr_<(Z.tierra?24:15)||o.sinCaras)continue;const[X,Y,z]=pro(V,c.ca);if(z<.3)continue;if(Math.hypot(X-V.cx,Y-V.cy)+rr_*.5*z>V.R*1.0)continue;cs.push([l,X,Y,z,rr_])}
 cs.sort((a,b)=>a[4]-b[4]);for(const[l,X,Y,z,r0]of cs){const hab=o.voz&&o.voz.k==l.k&&(o.voz.modo=='reg'||o.voz.modo=='cae'||o.voz.modo=='marte');const r=Math.min(hab?250:Z.id=='h1'?170:125,r0)*eo(seg(T,l.t1+.08,l.t1+.25)),s=h32(l.k);const ex=hab?o.voz.f:(['happy','neutral','smug','happy','look','squash','laugh','sleepy'][s%8]);const t=hab?T-o.voz.t0:1;carita(x,X,Y-(hab?o.hb*6:0),r,actua([ex],t,2,T,hab?o.hb:0,o.mira||null,s%97),E.pielDe(l.k),{q:[Math.atan2(Y-V.cy,X-V.cx),clamp(z*1.12,.35,1)]})}
 for(const l of vu)vuela(l,false);
 // despegan
 for(const l of sal){const[X,Y,z]=dest(l);if(z<-.3)continue;const u=(T-l.out)/.75,a=Math.atan2(Y-V.cy,X-V.cx)+(l.a-3.14)*.1,k=u*u*1500+u*260,px=clamp(camL(l.k)/RK[pl]*V.R,34,620)*(1+u*.6);x.save();x.translate(X+Math.cos(a)*k,Y+Math.sin(a)*k-u*80);x.rotate(l.sp*u*1.2);const f=E.silueta(x,l.k,px,V.esc);if(f.r*1.5>13)carita(x,f.x,f.y,Math.min(130,f.r*1.5),actua(['scared'],1,2,T,0,null,h32(l.k)%50),E.pielDe(l.k));x.restore()}
 return{area:area/a0,n,V}}
const LC={};const camL=k=>LC[k]??=(()=>{const r=SIL[k].r;let a=1e9,b=-1e9,c=1e9,d=-1e9;for(const q of r)for(let i=0;i<q.length;i+=2){a=Math.min(a,q[i]);b=Math.max(b,q[i]);c=Math.min(c,q[i+1]);d=Math.max(d,q[i+1])}return Math.max(b-a,d-c)})();
export function pintaMundo(x,Z,T,esc,K){const l=lin(Z,T),t=T-l.t0,hb=K.hab(l.i,T),q=ins(Z,T);const f=clamp(Math.floor((T-Z.t0)*60),0,Z.cam.length/5-2),c=Z.cam.subarray(f*5,f*5+5);const fxl=n=>Z.fx.find(e=>e.f==n&&e.i==l.i),fxa=n=>Z.fx.filter(e=>e.f==n&&e.t<=T).at(-1);
 let cx=c[4],cy=CY,sh=0;const vst=fxa('meanwhile'),mn=fxa('main');const meanw=vst&&(!mn||mn.t<vst.t);
 if(fxl('tiembla'))sh=9*(t<l.d?1:0);const ul=q.lands.filter(a=>a.big&&a.t1<=T&&T-a.t1<.6).at(-1);if(ul)sh=Math.max(sh,(ul.c.rad>.5?34:22)*Math.exp(-(T-ul.t1)*7));const X=Math.sin(T*73)*sh,Y=Math.cos(T*61)*sh;
 // fondo
 const bg=K.FO[BG[Z.id]];x.setTransform(esc,0,0,esc,0,0);if(bg){const k=Math.max(1920/bg.width,1080/bg.height)*1.12,dx=Math.sin(T*.11+Z.t0)*50,dy=Math.cos(T*.09)*22;x.drawImage(bg,960-bg.width*k/2+dx+X*.4,540-bg.height*k/2+dy+Y*.4,bg.width*k,bg.height*k)}
 x.fillStyle='rgba(8,6,34,.18)';x.fillRect(0,0,1920,1080);
 const ent=Z.id=='h1'?1:back(seg(T,Z.t0,Z.t0+.45));const z=c[3];const V={cx:cx+X,cy:cy+Y+(1-ent)*260,R:R0*z*lerp(.25,1,ent)*(1+.018*Math.sin(T*1.3)*(z<1.05?1:0)),M:mira([c[0],c[1],c[2]]),esc};
 const o={voz:l.k!='N'&&!l.cara?l:null,hb,sinCaras:l.cara&&(Z.tierra||q.lands.filter(a=>a.t1<T).length>20)};
 // --- planos alternativos
 if(fxl('astros')||fxl('pregunta')){alinea(x,Z,T,l,!!fxl('pregunta'),K);return}
 if(fxl('versus')){const A=Z.ins.find(a=>a.pk=='y3'),B=Z.ins.find(a=>a.pk=='s_mercury');const u=back(seg(t,0,.4)),d=sec=>mira(ll(sec*26,8));const g={...o,voz:null};const all=q=>({...q,tc:1e9,lands:q.lands.map(a=>({...a,t1:-9,out:1e9}))});for(const[I,X0,n,s]of[[A,500,'10','GIANTS'],[B,1420,'189','SMALL ONES']]){const e=back(seg(t,X0>900?.9:0,(X0>900?.9:0)+.35));dibIns(x,Z,all(I),T,{cx:X0,cy:lerp(1500,430,e),R:300,M:d(t+(X0>900?1:3)),esc},g);if(e>.5){sombraTxt(x,n,X0,790,120*e,{fill:YEL});sombraTxt(x,s,X0,880,54*e)}}sombraTxt(x,'=',960,430,170*back(seg(t,1.9,2.2)),{fill:'#fff'});return}
 let r={area:0,n:0,V};
 if(meanw){const Pq={pk:null,P:K.tierra,lands:[],by:{},tc:1e9};r=dibIns(x,Z,Pq,T,{...V,cx:960,R:R0*1.02,M:mira(ll(15+T*2%360,15))},{pl:'earth'});Z.vt=1;txt(x,'MEANWHILE, ON EARTH...',960,70,62,{fill:YEL})}
 else if(fxl('marte')){const I=K.marteLleno;const c0=I.P.by.RU.ca;dibIns(x,Z,I,T,{...V,cx:960,R:R0*1.25,cy:540,M:mira(nor([c0[0],c0[1],c0[2]]))},{...o,pl:'mars'})}
 else{const hu=fxl('hueco')||(fxl('cam')&&fxl('cam').a[0]=='hueco')||(l.modo=='bola'&&Z.id=='a3'&&l.k=='RU'&&q.by.RU&&q.by.RU.t1>T);if(hu){const k=.5+.5*Math.sin(T*6);o.hue=[lerp(255,255,k),lerp(150,226,k),lerp(70,120,k)]}if(l.modo=='reg')o.glow=null;r=dibIns(x,Z,q,T,V,o)}
 const VV=r.V;
 // --- cara del planeta
 const seca=(l.cara&&!fxl('vacio'));const libre=r.n==0&&!meanw&&!fxl('marte');
 if((l.cara||libre||meanw)&&!fxl('marte')){const cm=fxl('cam');let R=R0*(r.n>20&&!Z.tierra?.74:.56);let ex=l.cara?l.f:(q.lands.some(a=>a.t1>T&&a.t1-T<1.1)?'shock':Z.tierra&&(fxa('gafas')||meanw)?'happy':Z.id=='v1'?'smug':'happy');if(l.k=='N'&&Z.id=='p1'&&fxa('sello')&&T-fxa('sello').t<4)ex='sad';const mi=l.modo=='bola'||l.modo=='reb'?[.8,.1]:l.modo=='cae'||q.lands.some(a=>a.t1>T&&a.t1-T<1.1)?[-.5,-.8]:null;
  const gx=VV.cx,gy=VV.cy+(l.cara?-hb*10:0);carita(x,gx,gy,R*(VV.R/R0>1.3?1.2:1),actua([ex],l.cara?t:1,2,T,l.cara?hb:0,mi,11),({earth:'#2561b0',moon:'#a9adc2',pluto:'#b98d63',europa:'#9fc3d8',mercury:'#856a58',titan:'#c0721c',mars:'#a63f25',venus:'#c48e2c'})[meanw?'earth':Z.pl]);
  if(Z.tierra&&fxa('gafas')||meanw){gafasSol(x,gx,gy-R*.06,R*1.06);coctel(x,gx+R0*.98,gy+R0*.62,1.15,T)}}
 if(fxl('tiembla')){x.save();for(let i=0;i<6;i++){const u=(T*1.8+i/6)%1,s=i%2?1:-1;x.globalAlpha=1-u;x.fillStyle='#fff';x.strokeStyle=INK;x.lineWidth=5;x.beginPath();x.arc(VV.cx+s*(VV.R*.85+u*190),VV.cy-VV.R*.72-u*130,26+u*40,0,7);x.fill();x.stroke()}x.restore()}
 // --- cimas: bolas encima del planeta
 if(fxl('solo')||fxl('trio')){const so=fxl('solo');const L=so?[['va',0,92]]:[['va',-.52,88],['mc',0,88],['nr',.52,88]];L.forEach(([k,a,R],i)=>{const e=back(seg(t,so?0:.05+i*.62-(i?.0:.4),(so?0:.05+i*.62-(i?0:.4))+.3));if(e<=0)return;const px=VV.cx+Math.sin(a)*(VV.R+R*.86),py=VV.cy-Math.cos(a)*(VV.R+R*.86)+30-(so?Math.abs(Math.sin(T*8))*46:Math.abs(Math.sin(T*6+i))*10)-(1-e)*400;const S=so?{k:'VA',t0:l.t0,d:l.d,f:'laugh'}:{k:k.toUpperCase(),t0:l.t0,d:l.d,f:['proud','smug','happy'][i]=='proud'?'smug':'happy'};bolaVoz(x,S,T,px,py,R,{hb:so?hb:0,mira:[0,0],rot:a*.8});if(!so)sombraTxt(x,['VATICAN','MONACO','NAURU'][i],VV.cx+Math.sin(a)*(VV.R-60)*1.5,VV.cy-Math.cos(a)*(VV.R-70)+40,46*e,{fill:YEL})})}
 // --- rebotes
 for(const e of Z.fx)if(e.f=='rebota'){const le=Z.lin.find(w=>w.i==e.i),nx=Z.lin[Z.lin.indexOf(le)+1];const n2=Z.lin[Z.lin.indexOf(le)+2];const fin=nx&&nx.k=='N'&&n2&&n2.k==e.a[0]?nx.s1:le.s1;if(T<e.t1-.55||T>fin+.35)continue;const k=e.a[0],px=clamp(camL(k)/RK[Z.pl]*R0,230,640),hX=VV.cx+VV.R*.86+px*.30,hY=VV.cy-VV.R*.34;let X1,Y1,ro,sx=1,sy=1,cara='laugh';if(T<e.t1){const u=seg(T,e.t1-.55,e.t1);X1=lerp(2350,hX,u*u);Y1=lerp(120,hY,u*u);ro=(1-u)*.9}else{const u=T-e.t1,w=Math.exp(-u*3);X1=hX+(1510-hX)*eo(clamp(u/.7))+Math.sin(u*2)*14;Y1=hY+(440-hY)*eo(clamp(u/.7))-Math.sin(clamp(u/.7)*3.14)*150+Math.sin(u*2.4)*12;ro=Math.sin(u*8)*w*.9+eo(clamp(u/.8))*6.283*(u<.8?1:0);const s=Math.exp(-u*12);sx=1-.35*s;sy=1+.25*s;cara=u<.35?'squash':(le.k==k?le.f:'sad')}
   if(T>fin){const u=(T-fin)/.35;X1+=u*u*900}x.save();x.translate(X1,Y1);x.rotate(ro);x.scale(sx,sy);const g=E.silueta(x,k,Math.min(px,520),esc);carita(x,g.x,g.y,clamp(g.r*1.5,80,150),actua([cara],1,2,T,le.k==k?hb:0,[-.6,0],5),E.pielDe(k));x.restore();
   const u=T-e.t1;if(u>0&&u<.5){x.save();x.globalAlpha=1-u/.5;x.translate(hX-px*.25,hY);x.fillStyle=YEL;x.strokeStyle=INK;x.lineWidth=8;x.beginPath();for(let i=0;i<20;i++){const a=i*.314,z_=(i%2?70:140)*(1+u);x.lineTo(Math.cos(a)*z_,Math.sin(a)*z_)}x.closePath();x.fill();x.stroke();x.restore()}if(u>.2&&u<1.6)estrellitas(x,X1,Y1-px*.28-60,110,T)}
 // --- seis gigantes
 const se=fxl('seis')||(Z.lin.indexOf(l)>0&&0);if(se){const vip=se.a[0]=='vip';GIG.forEach((k,i)=>{const e=back(seg(t,vip?-1:i*.28,(vip?-1:i*.28)+.3));if(e<=0)return;const gx=1290+(i%2)*360,gy=225+(i/2|0)*265,px=[330,290,270,260,230,220][i];x.save();x.translate(gx+(1-e)*700,gy+Math.sin(T*2+i)*9);x.rotate(Math.sin(T*1.6+i*2)*.05);const g=E.silueta(x,k,px,esc),hh=l.k==k&&l.modo=='seis';const r=clamp(g.r*1.55,62,110);carita(x,g.x,g.y-(hh?hb*8:0),r,actua([vip?'smug':'happy'],1,2,T,hh?hb:0,null,i),E.pielDe(k));if(vip)gafasSol(x,g.x,g.y-r*.04,r*1.02);x.restore()});if(vip){for(const X0 of[1110,1470,1830]){x.fillStyle='#ffcf33';x.strokeStyle=INK;x.lineWidth=7;rr(x,X0-9,800,18,110,6,'#ffcf33',INK,7);x.beginPath();x.arc(X0,792,20,0,7);x.fillStyle='#ffcf33';x.fill();x.stroke()}for(const X0 of[1110,1470]){x.beginPath();x.moveTo(X0+12,812);x.quadraticCurveTo(X0+180,900,X0+348,812);x.lineWidth=26;x.strokeStyle=INK;x.stroke();x.lineWidth=13;x.strokeStyle='#d8283a';x.stroke()}sombraTxt(x,'V.I.P.',1470,68,84,{fill:YEL})}}
 // --- altavoz: bola grande
 const il=Z.lin.indexOf(l);if(l.modo=='bola'){const pv=Z.lin[il-1],nx=Z.lin[il+1];const a=pv&&pv.modo=='bola'&&pv.k==l.k?1:back(seg(T,l.s0-.02,l.s0+.3)),b=nx&&nx.modo=='bola'&&nx.k==l.k?0:seg(T,l.s1-.16,l.s1);const X0=1470+(1-a)*760+b*b*760,Y0=610;let eb={};if(fxl('dobla')&&t>l.d-.1){const u=t-l.d+.1;eb={sk:Math.sin(u*9)*.75*Math.exp(-u*1.2),sy:1-.18*Math.sin(u*9)**2}}if(l.f=='squash')eb={sx:1-.2+.03*Math.sin(T*14),sy:1.14};
  bolaVoz(x,l,T,X0,Y0,205,{hb,...eb});
  if(fxl('piramide')){const e=back(seg(t,.25,.6));x.save();x.translate(X0-330,Y0+215-Math.abs(Math.sin(T*5))*6);x.scale(e,e);x.lineWidth=8;x.strokeStyle=INK;x.lineJoin='round';for(const X1 of[-80,80]){x.beginPath();x.arc(X1,28,22,0,7);x.fillStyle='#4a4654';x.fill();x.stroke()}rr(x,-130,-16,260,28,8,'#c0392b',INK,8);x.beginPath();x.moveTo(-120,-18);x.lineTo(0,-210);x.lineTo(120,-18);x.closePath();x.fillStyle='#f0c560';x.fill();x.stroke();x.beginPath();x.moveTo(0,-210);x.lineTo(40,-18);x.lineTo(120,-18);x.closePath();x.fillStyle='#cf9d3c';x.fill();x.stroke();x.lineWidth=4;for(const y of[-70,-120]){x.beginPath();x.moveTo(-120*(-y/192)*0-(120*(1-(-y-18)/192)),y);x.lineTo(120*(1-(-y-18)/192),y);x.stroke()}rr(x,-46,-60,76,40,6,'#fff',INK,5);N.txt(x,'12 kg',-8,-39,24,{fill:INK,sw:0});x.restore()}}
 // --- anillos de Venus
 if(fxl('tres')){const ks=Object.keys(SIL).filter(k=>E.FLAGS[k]).slice(0,60);for(let a=0;a<3;a++){const e=back(seg(t,2.0+a*.35,2.35+a*.35));if(e<=0)continue;const n=18;for(let i=0;i<n;i++){const g=i/n*6.283+T*(.5-a*.12)+a,R=VV.R*(1.2+a*.17)*e,X1=VV.cx+Math.cos(g)*R,Y1=VV.cy+Math.sin(g)*R*.36*(a%2?-1:1)+Math.cos(g)*R*(a-1)*.3;if(Math.sin(g)*(a%2?-1:1)<-.1&&Math.hypot(X1-VV.cx,Y1-VV.cy)<VV.R)continue;const k=ks[(i+a*n)%ks.length];x.save();x.translate(X1,Y1);const f=E.silueta(x,k,96,esc);carita(x,f.x,f.y,Math.max(22,f.r*1.3),actua(['laugh'],1,2,T,0,null,i),E.pielDe(k));x.restore()}}}
 // --- rotulos
 for(const m of Z.num)if(T>=m.a&&T<m.b){const u=T-m.a,e=back(seg(u,0,.28))*(1-.0),o_=seg(T,m.b-.1,m.b);x.save();x.globalAlpha=1-o_;const tam=m.t.length>6?150:m.t.length>4?170:215;const ladoX=l.modo=='bola'?1470:1470,yy=l.modo=='bola'||l.modo=='reb'?190:400;sombraTxt(x,m.t,ladoX,yy,tam*e,{fill:m.rec?'#7dff9a':YEL,rot:-.03});if(m.s){const w=m.s.length>17?50:62;sombraTxt(x,m.s,ladoX,yy+tam*.72,w*back(seg(u,.1,.36)),{})}x.restore();if(m.rec)confeti(x,u,m.t.length,70)}
 const sl=Z.fx.filter(e=>e.f=='sello'&&T>=e.t+(+(e.a[1]||0))&&T<Z.lin.find(w=>w.i==e.i).s1+.5).at(-1);if(sl){const u=T-sl.t-(+(sl.a[1]||0));const s=lerp(2.4,1,eo(seg(u,0,.16)));const s_=sl.a[0].replace(/_/g,' ');x.save();x.translate(VV.cx,VV.cy+(Z.id=='p1'&&sl.a[0][0]=='D'?225:0));x.rotate(-.13);x.scale(s,s);x.font='128px M9';const w=Math.min(900,s_.length*92+90);rr(x,-w/2,-92,w,184,26,'#d8283a',INK,13);rr(x,-w/2+16,-76,w-32,152,16,null,'#fff',6);N.txt(x,s_,0,6,s_.length>8?100:132,{sw:.16,sombra:false});x.restore()}
 const ti=fxl('titulo');if(ti&&t<2.7){const u=back(seg(t,.12,.42)),o_=seg(t,2.45,2.7);x.save();x.globalAlpha=1-o_;const n=ti.a[0].replace(/_/g,' ');sombraTxt(x,n,960,118,lerp(40,168,u),{fill:YEL,sw:.2});x.restore()}
 const rg=fxl('regla')||null;if(rg){const e=back(seg(t,.05,.35));x.save();x.translate(1480+(1-e)*900,430);x.rotate(.02);rr(x,-350,-290,700,600,40,'#fff4d8',INK,12);x.beginPath();x.arc(-350+20,-290+20,78,0,7);x.fillStyle='#d8283a';x.fill();x.lineWidth=12;x.strokeStyle=INK;x.stroke();N.txt(x,rg.a[0],-330,-264,104,{sw:.1,sombra:false});N.txt(x,rg.a[1].replace(/_/g,' '),40,-205,rg.a[1].length>10?64:76,{fill:'#3b2f5e',sw:0});
  if(rg.a[0]=='1'){x.save();x.translate(10,-10);const f=E.silueta(x,'RU',560,esc);carita(x,f.x,f.y,92,actua(['smug'],1,2,T,0,null,3),E.pielDe('RU'));x.restore();x.save();x.translate(0,0);x.beginPath();x.arc(-215,190,34,0,7);x.restore();x.lineWidth=9;x.strokeStyle=INK;x.beginPath();x.moveTo(-270,165);x.lineTo(290,165);x.moveTo(-270,140);x.lineTo(-270,190);x.moveTo(290,140);x.lineTo(290,190);x.stroke();N.txt(x,'17,100,000 km²',10,225,60,{fill:'#d8283a',sw:0})}
  else{const w=Math.sin(t*4)*.45*seg(t,.4,1);x.save();x.translate(-20,45);x.transform(1,w*.25,w,1,0,0);x.scale(1+Math.abs(w)*.1,1);const f=E.silueta(x,'FR',400,esc);carita(x,f.x,f.y,120,actua(['squash','shock'],t,3,T,0,null,3),E.pielDe('FR'));x.restore();if(t>2){N.txt(x,'SAME AREA',0,268,58*back(seg(t,2,2.3)),{fill:'#1f9a55',sw:0})}}x.restore()}
 if(fxl('foto')){const u=t-l.d*.62;if(u>0){x.save();const e=eo(seg(u,0,.3));x.globalAlpha=Math.max(0,1-u/.35);x.fillStyle='#fff';x.fillRect(0,0,1920,1080);x.globalAlpha=e;x.translate(VV.cx,VV.cy-10);x.rotate(-.05);x.lineWidth=60;x.strokeStyle='#fff';x.strokeRect(-430,-380,860,720);x.fillStyle='#fff';x.fillRect(-460,330,920,110);x.lineWidth=9;x.strokeStyle=INK;x.strokeRect(-463,-413,926,856);x.strokeRect(-400,-350,800,680);N.txt(x,'I FIT!',0,392,76,{fill:'#d8283a',sw:0});x.restore()}}
 if(fxl('hueco')){const a=back(seg(t,.3,.6)),b=back(seg(t,2.6,2.9));sombraTxt(x,'28M km² FREE',960,86,84*a,{fill:YEL});if(b>0)sombraTxt(x,'RUSSIA: 17M',960,176,66*b)}
 if(fxl('confeti'))confeti(x,t,7,140);
 // --- marcador
 if(!meanw&&!fxl('marte')&&!fxl('tres')&&!Z.tierra&&Z.id!='v1'&&Z.id!='h1'&&!(ti&&t<2.7)&&!fxl('foto')&&!fxl('hueco')){const n=r.n,pc=r.area;x.save();txt(x,NOM[Z.pl],56,62,62,{align:'left',fill:'#fff'});rr(x,54,102,330,52,24,'rgba(12,8,34,.8)',INK,7);if(pc>.004){x.save();x.beginPath();x.roundRect(59,107,320,42,20);x.clip();x.fillStyle=pc>.9?'#ff5a5a':pc>.6?'#ffb02e':'#4fd67c';x.fillRect(59,107,320*Math.min(1,pc),42);x.fillStyle='rgba(255,255,255,.35)';x.fillRect(59,110,320*Math.min(1,pc),9);x.restore()}txt(x,Math.min(100,Math.round(pc*100))+'%',219,130,40,{fill:'#fff'});txt(x,n+(n==1?' COUNTRY':' COUNTRIES'),56,196,52,{align:'left',fill:YEL});x.restore()}
}
function alinea(x,Z,T,l,preg,K){const t=T-l.t0;const W=['pluto','europa','moon','mercury','titan','mars'];const e0=i=>back(seg(t,.05+i*.16,.4+i*.16));const Rs=W.map(w=>50+RK[w]/3389.5*112);let tot=Rs.reduce((a,b)=>a+2*b,0)+5*44,X=960-tot/2;W.forEach((w,i)=>{const R=Rs[i],cx=X+R,e=e0(i);X+=2*R+44;if(e<=0)return;const V={cx,cy:(preg?640:585)+(1-e)*600+Math.sin(T*2.2+i)*10,R,M:mira(ll(T*9+i*40+(w=='pluto'?170-T*9:0),8)),esc:K.esc};E.planeta(x,V,w,{t:T});E.luz(x,V,w);carita(x,V.cx,V.cy,R*.62,actua([['love','happy','sleepy','smug','happy','laugh'][i]],1,2,T,0,null,i*3),({moon:'#a9adc2',pluto:'#b98d63',europa:'#9fc3d8',mercury:'#856a58',titan:'#c0721c',mars:'#a63f25'})[w]);sombraTxt(x,w.toUpperCase(),V.cx,V.cy+R+52,40*Math.min(1,e))});
 if(preg){sombraTxt(x,'WHICH WORLD WOULD',960,170,110*back(seg(t,.1,.35)),{});sombraTxt(x,'YOUR COUNTRY PICK?',960,300,142*back(seg(t,.5,.8)),{fill:YEL})}else sombraTxt(x,'195 COUNTRIES. 1 WORLD?',960,160,112*back(seg(t,.3,.6)),{fill:YEL})}
