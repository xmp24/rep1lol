import {createCanvas,loadImage,Path2D,INK,YEL,clamp,lerp,seg,eo,eio,back,rnd,txt,rr,icon,cargaIcono,ojos} from './nucleo.mjs';import fs from 'fs';import {V} from './versiones.mjs';
const D=new URL('.',import.meta.url).pathname,T=11.25,TAU=Math.PI*2;export {T};
const HIT=4.4,RET=2.35,BUS=5.15,CU=[5.95,6.85,7.75],FIN=8.45,SAL=T-.42;
const star=(q,a,b,r,g0=0)=>{q.beginPath();for(let i=0;i<10;i++){const g=g0-Math.PI/2+i*Math.PI/5,z=i%2?r*.382:r;q.lineTo(a+Math.cos(g)*z,b+Math.sin(g)*z)}q.closePath();q.fill()};
const fr=(q,x,y,w,h,L)=>{let s=0,t=L.reduce((a,b)=>a+b[1],0);for(const[c,k]of L){q.fillStyle=c;q.fillRect(x,y+h*s/t-.5,w,h*k/t+1);s+=k}};
const INV={ee:(q,x,y,w,h)=>fr(q,x,y,w,h,[['#000',1],['#1791ff',1],['#fff',1]]),hu:(q,x,y,w,h)=>fr(q,x,y,w,h,[['#388d00',1],['#fff',1],['#d43516',1]]),
 mm:(q,x,y,w,h)=>{fr(q,x,y,w,h,[['#ea2839',1],['#34b233',1],['#fecb00',1]]);q.fillStyle='#fff';star(q,x+w/2,y+h*.53,Math.min(w,h)*.36)},
 la:(q,x,y,w,h)=>{fr(q,x,y,w,h,[['#002868',1],['#ce1126',2],['#002868',1]]);q.fillStyle='#fff';q.beginPath();q.arc(x+w/2,y+h/2,Math.min(w,h)*.2,0,7);q.fill()}};
const PROPIA={vn:(q,x,y,w,h)=>{q.fillStyle='#ec0015';q.fillRect(x,y,w,h);q.fillStyle='#ff0';star(q,x+w*.42,y+h*.17,w*.2)},
 mm:(q,x,y,w,h)=>{fr(q,x,y,w,h,[['#fecb00',1],['#34b233',1],['#ea2839',1]]);q.fillStyle='#fff';star(q,x+w/2,y+h*.53,Math.min(w,h)*.36)},
 la:(q,x,y,w,h)=>{fr(q,x,y,w,h,[['#ce1126',1],['#002868',2],['#ce1126',1]]);q.fillStyle='#fff';q.beginPath();q.arc(x+w/2,y+h/2,Math.min(w,h)*.2,0,7);q.fill()}};
const MAR=[['#3aa0e8','#1f6fc4'],['#35b4de','#1877b8'],['#3f93e6','#2459b4']];
const SUR=createCanvas(8,8).getContext('2d');
export async function crea(id,limpio=false){
 const v=V[id],d=JSON.parse(fs.readFileSync(D+`datos/${v.r}.json`)),z=d.z,Q=2.2,IM={};
 const fl=async(c,a)=>IM[c+a]??=await loadImage(Buffer.from(fs.readFileSync(D+`fl/${c}_${a}.svg`,'utf8').replace('<svg ',`<svg width="${a=='4'?960:720}" height="720" `)));
 await cargaIcono('speech-balloon');
 const sx=x=>540+(x-d.cx)*z,sy=y=>d.sy+(y-d.cy)*z; // pantalla con camara neutra
 const nom=c=>!limpio&&v.dif.t=='swap'?(c==v.dif.a?v.dif.b:c==v.dif.b?v.dif.a:c):c;
 const pinta=async(q,c,x,y,w,h)=>{const f=nom(c);if(!limpio&&v.dif.t=='inv'&&v.dif.a==c)return INV[c](q,x,y,w,h);if(PROPIA[f])return PROPIA[f](q,x,y,w,h);
  if(f=='cl'){fr(q,x,y,w,h,[['#fff',1],['#d52b1e',1]]);q.fillStyle='#0039a6';q.fillRect(x,y,w*.62,h/2);q.fillStyle='#fff';star(q,x+w*.4,y+h*.13,w*.15);return}
 if(f=='ru'&&v.r=='as')return fr(q,x,y,w,h,[['#fff',70],['#0036a7',20],['#d62718',18]]);
  if(f=='jp'){q.fillStyle='#fff';q.fillRect(x,y,w,h);q.fillStyle='#bc002d';q.beginPath();q.arc(x+w*.64,y+h*.52,h*.11,0,7);q.fill();return}
  if(f=='cn'){q.fillStyle='#ee1c25';q.fillRect(x,y,w,h);q.fillStyle='#ff0';star(q,x+w*.17,y+h*.5,w*.085);for(const[a,b,g]of[[.30,.42,.4],[.36,.49,.1],[.36,.59,-.2],[.30,.67,.3]])star(q,x+w*a,y+h*b,w*.03,g);return}
  q.drawImage(await fl(f,w/h>1.12?'4':'1'),x,y,w,h)};
 const pas=(R,ox,oy,k)=>{const p=new Path2D();for(const r of R){for(let i=0;i<r.length;i+=2)p[i?'lineTo':'moveTo']((sx(r[i])-ox)*k,(sy(r[i+1])-oy)*k);p.closePath()}return p};
 const P=[];const LP=d.P.flatMap(o=>o.c==v.giro&&o.g.length>1&&!limpio?[{...o,g:[o.g[0]],b:o.g[0].b},{...o,resto:1,r:0,g:o.g.slice(1),b:o.g.slice(1).reduce((a,g)=>[Math.min(a[0],g.b[0]),Math.min(a[1],g.b[1]),Math.max(a[2],g.b[2]),Math.max(a[3],g.b[3])],[999,999,-999,-999])}]:[o]);
 for(const o of LP){if(!limpio&&o.c==v.falta)continue;const M=14,mini=d.mini.includes(o.c),s={c:o.c,mini};
  if(mini){s.rad=id&&v.r=='as'?12:11;const a=s.rad+M;s.x0=sx(o.p[0])-a;s.y0=sy(o.p[1])-a;s.w=s.h=2*a}else{s.x0=sx(o.b[0])-M;s.y0=sy(o.b[1])-M;s.w=(o.b[2]-o.b[0])*z+2*M;s.h=(o.b[3]-o.b[1])*z+2*M}
  const cv=createCanvas(Math.ceil(s.w*Q),Math.ceil(s.h*Q)),q=cv.getContext('2d'),bs=createCanvas(cv.width,cv.height),b=bs.getContext('2d');q.lineJoin=b.lineJoin='round';
  if(mini){const a=s.w/2*Q,r=s.rad*Q;q.save();q.beginPath();q.arc(a,a,r,0,7);q.clip();q.fillStyle='#fff';q.fillRect(0,0,9e3,9e3);await pinta(q,o.c,a-r,a-r,2*r,2*r);q.restore();q.beginPath();q.arc(a,a,r,0,7);q.lineWidth=2.6*Q;q.strokeStyle=INK;q.stroke();b.fillStyle=INK;b.beginPath();b.arc(a,a,r+1.3*Q,0,7);b.fill()}
  else for(const g of o.g){const p=pas(g.R,s.x0,s.y0,Q),x=(sx(g.b[0])-s.x0)*Q,y=(sy(g.b[1])-s.y0)*Q,w=(g.b[2]-g.b[0])*z*Q,h=(g.b[3]-g.b[1])*z*Q;
   b.fillStyle=b.strokeStyle=INK;b.lineWidth=3*Q;b.fill(p,'evenodd');b.stroke(p);
   q.save();q.clip(p,'evenodd');q.fillStyle='#fff';q.fillRect(x,y,w,h);await pinta(q,o.c,x-1,y-1,w+2,h+2);
   // bisel: luz arriba, sombra abajo
   q.lineWidth=5*Q;q.save();q.translate(0,2.2*Q);q.strokeStyle='rgba(255,255,255,.38)';q.stroke(p);q.restore();q.save();q.translate(0,-2*Q);q.strokeStyle='rgba(10,5,40,.20)';q.stroke(p);q.restore();q.restore();
   q.lineWidth=2.5*Q;q.strokeStyle=INK;q.stroke(p)}
  s.cv=cv;s.bs=bs;s.cx=s.x0+s.w/2;s.cy=s.y0+s.h/2;s.area=o.c=='cl'?1:s.w*s.h;const EO={es:[62,18],in:[2,-62],br:[95,-62],cn:[30,25]}[o.c]||[0,0];s.ex=sx(o.p[0])+EO[0];s.ey=sy(o.p[1])+EO[1];s.er=o.r*z;
  if(!limpio&&o.c==v.giro&&!o.resto){const g=o.giro;s.rev=1;s.gx=sx(g[0]);s.gy=sy(g[1]);s.dx=g[2]*z;s.dy=g[3]*z}
  P.push(s)}
 const G=P.find(p=>p.rev);if(G)for(const c of v.con){const p=P.find(p=>p.c==c);Object.assign(p,{rev:1,gx:G.gx,gy:G.gy,dx:G.dx,dy:G.dy})}
 P.sort((a,b)=>a.mini-b.mini||b.area-a.area);
 const r=rnd(id.length*77+id.charCodeAt(0)+id.charCodeAt(id.length-1)*7),N=P.length,or=P.map((_,i)=>i).sort(()=>r()-.5);
 const cols=6,fil=Math.ceil(N/cols);P.forEach((p,i)=>{const j=or[i];p.qx=70+(j%cols+.5+(r()-.5)*.7)*940/cols;p.qy=430+(Math.floor(j/cols)+.5+(r()-.5)*.7)*1180/fil;p.qr=(r()-.5)*2.6;const m=Math.max(p.w,p.h);p.qs=m>420?.75:m>200?1.25:m>90?1.9:2.6;p.t0=.03+.44*(or[i]/N);p.du=.42+.05*r();p.ph=r();p.fijo=p.cx<0&&v.r=='as';p.sal=r()*.08});
 const ojo=P.filter(p=>!p.mini&&p.er>19&&!(v.r=='as'&&p.c=='ru')&&!['mx','es','ec','ve','py','bo','kz','kg','af','pk','pt','rs','kh','ca'].includes(p.c)&&![v.dif.a,v.dif.b].includes(p.c)&&(p.ex>-40&&p.ex<1120));
 // tierra gris y mar en una capa grande
 const k0=1.25,GX=620,GY=520,fo=createCanvas((1080+2*GX)*k0,(1920+2*GY)*k0);{const q=fo.getContext('2d');q.scale(k0,k0);q.translate(GX,GY);const g=q.createLinearGradient(0,-200,0,2100);g.addColorStop(0,MAR[v.sea][0]);g.addColorStop(1,MAR[v.sea][1]);q.fillStyle=g;q.fillRect(-GX,-GY,4000,4000);
  const pg=pas(d.gris,0,0,1);q.lineJoin='round';q.save();q.translate(0,7);q.fillStyle=q.strokeStyle='rgba(8,24,70,.35)';q.lineWidth=3;q.fill(pg,'evenodd');q.stroke(pg);q.restore();q.fillStyle='#9fb0c2';q.fill(pg,'evenodd');q.lineWidth=1.6;q.strokeStyle='#8497ac';q.stroke(pg);
  // huella suave de la costa bajo las piezas
  q.fillStyle='rgba(255,255,255,.0)'}
 const lag=d.lagos.length?pas(d.lagos,0,0,1):null;
 const est=(p,t)=>{let k=1,im=0;if(p.fijo)return{x:p.cx,y:p.cy,a:0,s:1,f:0};if(t<1.3){const u=seg(t,p.t0,p.t0+p.du);k=Math.pow(u,1.9);im=t-(p.t0+p.du)}if(t>SAL){k=1-eo(seg(t,SAL+p.sal,T-.005));im=9}
  const ri=seg(t,RET,RET+.25)*(1-seg(t,HIT-.1,HIT+.1)),on=Math.exp(-Math.pow((t-1.35-(p.cx+p.cy)/3200*.9)/.13,2)),on2=Math.exp(-Math.pow((t-8.75-(1400-p.cy)/2600)/.13,2)),sa=t>HIT&&t<HIT+.5?Math.sin((t-HIT)/.5*Math.PI)*(1-(t-HIT)/.5):0,fi=p.mini?.5:Math.min(1,160/Math.max(p.w,p.h));
  const f=1-k,mv=ri*Math.abs(Math.sin(t*13+p.ph*6))*13*fi+(on+on2)*20*fi+sa*34*fi,gi=ri*Math.sin(t*13+p.ph*6)*.045*fi,bo=k==1&&im>=0&&im<.3?Math.sin(im/.3*Math.PI)*.07*(1-im/.3):0;
  return{x:lerp(p.qx,p.cx,k),y:lerp(p.qy,p.cy,k)-Math.sin(k*Math.PI)*60-mv,a:p.qr*f+gi,s:lerp(p.qs,1,k)*(1+bo),f}};
 const T1=(x,p,e)=>{x.translate(e.x,e.y);x.rotate(e.a);x.scale(e.s,e.s);x.translate(-p.cx,-p.cy);if(p.rev){x.translate(p.gx+p.dx,p.gy+p.dy);x.rotate(Math.PI);x.translate(-p.gx,-p.gy)}};
 const late=t=>{const a=[1,HIT,...CU].map(h=>t>=h?Math.exp(-(t-h)*9)*Math.sin(Math.min(1,(t-h)*20)*Math.PI/2):0);return a[0]*1+a[1]*1+(a[2]+a[3]+a[4])*.35};
 function mapa(x,t,o={}){x.drawImage(fo,-GX,-GY,1080+2*GX,1920+2*GY);
  // olas
  x.lineWidth=3;x.strokeStyle='#fff';x.lineCap='round';for(let i=-2;i<9;i++)for(let j=-2;j<15;j++){const a=i*170+(j&1)*85+Math.sin(t/T*TAU*2+j)*9,b=j*150;x.globalAlpha=.10+.07*Math.sin(t/T*TAU*3+i*2+j);x.beginPath();x.arc(a,b-7,12,.5,2.64);x.stroke();x.beginPath();x.arc(a+21,b-7,12,.5,2.64);x.stroke()}x.globalAlpha=1;
  const E=P.map(p=>est(p,t));
  const lay=(cond)=>{P.forEach((p,i)=>{const e=E[i];if(!cond(e))return;const g=e.f;x.save();x.globalAlpha=.30*(1-g*.4);x.translate(5+g*26,11+g*52);T1(x,p,e);x.drawImage(p.bs,p.x0,p.y0,p.w,p.h);x.restore()});
   P.forEach((p,i)=>{const e=E[i];if(!cond(e))return;x.save();x.translate(0,6);T1(x,p,e);x.drawImage(p.bs,p.x0,p.y0,p.w,p.h);x.restore()})
   P.forEach((p,i)=>{const e=E[i];if(!cond(e))return;x.save();T1(x,p,e);x.drawImage(p.cv,p.x0,p.y0,p.w,p.h);x.restore()})};
  lay(e=>e.f<.002);
  if(lag&&t>.9&&t<SAL){x.fillStyle=MAR[v.sea][0];x.fill(lag);x.lineWidth=.7;x.strokeStyle='rgba(20,20,50,.45)';x.stroke(lag)}
  lay(e=>e.f>=.002);
  if(!o.sinojos){const j=t<2.3||t>T-.5?'big':t<HIT?'happy':t<BUS?'big':t<FIN?'smug':'happy',lx=Math.sin(t/T*TAU*4)*.05,ly=Math.cos(t/T*TAU*3)*.03;
   for(const p of ojo){const e=est(p,t),R=Math.min(105,p.er*1.45),b=(t+p.ph*2.1)%2.25,bl=b<.13?1:0,ab=j=='big'?1+.10*Math.sin(t/T*TAU*9+p.ph*6):1;x.save();T1(x,p,e);x.translate(p.ex+lx*R,p.ey+ly*R+Math.sin(t/T*TAU*6+p.ph*6)*R*.02);x.scale(ab,ab);ojos(x,R,j,bl,t);x.restore()}}}
 function cam(t){const b=eio(seg(t,BUS,BUS+1))*(1-eio(seg(t,FIN-.5,FIN+.3))),w=t/T*TAU,zz=1+.022*(1-Math.cos(w*2))+.085*b+late(t)*.045;const s=late(t)*9;
  return{z:zz,x:14*Math.sin(w*2)+b*52*Math.sin((t-BUS)*2.1)+Math.sin(t*91)*s,y:12*Math.sin(w)+b*58*Math.cos((t-BUS)*1.7+.4)+Math.cos(t*83)*s,a:.008*Math.sin(w*2)}}
 const apl=(x,c)=>{x.translate(540+c.x,d.sy+c.y);x.rotate(c.a);x.scale(c.z,c.z);x.translate(-540,-d.sy)};
 // texto que siempre cabe
 const caben={};const tx=(x,s,X,Y,size,max,o={})=>{const k=s+size;if(!caben[k]){SUR.font=`${size}px M9`;caben[k]=Math.min(size,size*max/(SUR.measureText(s).width+size*.2))}const esc=o.esc??1;x.save();x.translate(X,Y);x.rotate(o.rot||0);x.scale(esc,esc);txt(x,s,0,0,caben[k],o);x.restore()};
 const pop=(t,a,d=.16)=>t<a?0:lerp(.5,1,back(seg(t,a,a+d)));
 function hud(x,t){const X=v.tx,lat=1+.02*Math.sin(t/T*TAU*8);
  if(t<RET||t>T-.24){const e=t>T-.24?pop(t,T-.24,.235):1-eo(seg(t,RET-.07,RET))*.6,h=t>=1&&t<1.25?1+.14*(1-seg(t,1,1.25)):1;if(!(t>T-.24&&e<=0)){tx(x,X[0],540,184,96,960,{esc:e});tx(x,X[1],540,332,172,980,{fill:YEL,esc:e*h*lat,rot:-.03+.012*Math.sin(t/T*TAU*8)})}}
  else if(t<HIT){tx(x,X[2],540,262,170,960,{fill:'#ff5a4d',esc:pop(t,RET)*lat,rot:.035*Math.sin(t*16)*(1-seg(t,RET,RET+.8))})}
  else if(t<BUS){const e=pop(t,HIT,.14);tx(x,X[3],540,262,190,990,{fill:YEL,esc:lerp(1.7,1,eo(seg(t,HIT,HIT+.16)))*lat,rot:-.03})}
  else if(t<FIN){tx(x,X[4],540,200,128,900,{esc:pop(t,BUS)*lat});for(let i=0;i<3;i++){const e=pop(t,BUS+.08+i*.08),b=1+.05*Math.sin(t*7+i*1.3);x.save();x.translate(540+(i-1)*150,338+Math.sin(t*5+i)*5);x.scale(e*b,e*b);x.rotate(.05*Math.sin(t*4+i*2));rr(x,-56,-56,112,112,26,YEL,INK,10);txt(x,'?',0,5,92,{sw:.18});x.restore()}}
  else{const o=1-eo(seg(t,T-.42,T-.24))*1,e=pop(t,FIN)*o;if(o>.02){tx(x,X[5],540,232,168,980,{fill:YEL,esc:e*lat,rot:-.025});
   // tarjetas 0-1-2-3
   for(let i=0;i<4;i++){const q=pop(t,FIN+.3+i*.1)*o;if(q<=0)continue;const on=Math.floor(t*4.27)%4==i,s=q*(on?1.17:1);x.save();x.translate(540+(i-1.5)*190,1310+(on?-16:0));x.rotate((i-1.5)*.03);x.scale(s,s);rr(x,-78,-84,156,176,30,INK,INK,10);rr(x,-78,-90,156,168,30,on?YEL:'#fff',INK,10);txt(x,String(i),0,-2,128,{fill:on?'#fff':INK,sw:on?.16:0});x.restore()}
   const s=pop(t,FIN+1.15)*o;if(s>0){tx(x,X[6],500,1484,128,760,{esc:s*(1+.04*Math.sin(t*12))});icon(x,'speech-balloon',960-30,1470,120*s,.1*Math.sin(t*9))}}}
  // cuenta atras
  if(t>CU[0]-.12&&t<FIN){const[a,b]=v.r=='la'?[250,1290]:[540,1470],e=pop(t,CU[0]-.12)*(1-eo(seg(t,FIN-.12,FIN))),n=t<CU[1]?3:t<CU[2]?2:1,h=CU[3-n],u=seg(t,CU[0],FIN-.1),s=1+.35*Math.exp(-(t-h)*9);x.save();x.translate(a,b);x.scale(e,e);x.beginPath();x.arc(0,8,104,0,7);x.fillStyle='rgba(8,8,30,.4)';x.fill();x.beginPath();x.arc(0,0,100,0,7);x.fillStyle='#2b2140';x.fill();x.lineWidth=12;x.strokeStyle=INK;x.stroke();x.lineWidth=20;x.lineCap='round';x.strokeStyle=n==1?'#ff4b3e':YEL;x.beginPath();x.arc(0,0,82,-Math.PI/2,-Math.PI/2+TAU*(1-u)+.001);x.stroke();txt(x,String(n),0,5,118*Math.max(.8,Math.min(1.35,t>=h?s:1)),{fill:n==1?'#ff6a5c':'#fff'});x.restore()}}
 const PS=(()=>{const q=rnd(5);return Array.from({length:46},()=>({a:q()*TAU,v:420+q()*760,r:6+q()*13,c:['#fff',YEL,'#bfe6ff'][q()*3|0]}))})();
 function golpe(x,t,h,fu){const u=(t-h)/.55;if(u<0||u>=1)return;const k=eo(u);x.save();x.globalAlpha=(1-u)*.9*fu;x.lineWidth=34*(1-u)+3;x.strokeStyle='#fff';x.beginPath();x.ellipse(540,d.sy,760*k,860*k,0,0,7);x.stroke();for(const p of PS){x.globalAlpha=(1-u)*fu;x.fillStyle=p.c;x.beginPath();x.arc(540+Math.cos(p.a)*(260+p.v*k),d.sy+Math.sin(p.a)*(300+p.v*k),p.r*(1-u*.7),0,7);x.fill()}x.globalAlpha=Math.max(0,1-u*4)*.35*fu;x.fillStyle='#fff';x.fillRect(0,0,1080,1920);x.restore()}
 function lupa(x,t){const u=seg(t,BUS+.1,FIN-.05);if(u<=0||u>=1)return;const en=eio(seg(u,0,.14)),sa=eio(seg(u,.88,1)),w=u*TAU,px=lerp(lerp(1400,(v.r=='la'?lerp(420,760,seg(u,.1,.75))+150*Math.sin(w*1.5+.6):540+300*Math.sin(w*1.5+.6)),en),-340,sa),py=lerp(430,1290,u)+50*Math.sin(w*2.3),R=158,zz=1.75;
  x.save();x.translate(px,py);x.rotate(.75+.06*Math.sin(w*3));x.fillStyle='rgba(8,8,40,.28)';x.beginPath();x.roundRect(R+8,-12,190,54,24);x.fill();rr(x,R+2,-25,188,50,22,'#c8502c',INK,10);rr(x,R+2,-20,34,40,6,'#ffd42e',INK,8);x.restore();
  x.save();x.beginPath();x.arc(px,py,R,0,7);x.clip();x.translate(px,py);x.scale(zz,zz);x.translate(-px,-py);x.save();apl(x,cam(t));mapa(x,t);x.restore();x.restore();
  x.save();x.beginPath();x.arc(px,py,R,0,7);x.lineWidth=36;x.strokeStyle=INK;x.stroke();x.lineWidth=18;x.strokeStyle='#ffd42e';x.stroke();x.globalAlpha=.55;x.lineWidth=12;x.lineCap='round';x.strokeStyle='#fff';x.beginPath();x.arc(px,py,R-34,3.5,4.4);x.stroke();x.restore()}
 const vig=createCanvas(108,192);{const q=vig.getContext('2d'),g=q.createRadialGradient(54,96,60,54,96,118);g.addColorStop(0,'rgba(8,6,50,0)');g.addColorStop(1,'rgba(8,6,50,.42)');q.fillStyle=g;q.fillRect(0,0,108,192)}
 return{dibuja(x,t){x.save();apl(x,cam(t));mapa(x,t);x.restore();golpe(x,t,1,1);golpe(x,t,HIT,.9);lupa(x,t);x.drawImage(vig,0,0,1080,1920);hud(x,t)},
  solucion(x){x.save();mapa(x,2.3,{sinojos:1});x.restore();const di={};for(const o of d.P)di[o.c]=o;const c1=P.find(p=>p.rev),mk=(X,Y,r,n,col)=>{x.beginPath();x.arc(X,Y,r,0,7);x.lineWidth=16;x.strokeStyle=INK;x.stroke();x.lineWidth=9;x.strokeStyle=col;x.stroke();x.beginPath();x.arc(X+r*.72,Y-r*.72,28,0,7);x.fillStyle=INK;x.fill();txt(x,String(n),X+r*.72,Y-r*.72+2,38,{fill:col})};
   mk(c1.gx+c1.dx,c1.gy+c1.dy,Math.max(c1.w,c1.h)*.5,1,'#ff4b3e');const f=di[v.falta],rr_=o=>Math.max(38,Math.max((o.g[0].b[2]-o.g[0].b[0]),(o.g[0].b[3]-o.g[0].b[1]))*z*.5+14);mk(sx((f.g[0].b[0]+f.g[0].b[2])/2),sy((f.g[0].b[1]+f.g[0].b[3])/2),rr_(f),2,YEL);for(const c of[v.dif.a,v.dif.b])if(c){const o=di[c],g=o.g[0].b;mk(sx((g[0]+g[2])/2),sy((g[1]+g[3])/2),rr_(o),3,'#7dff6a')}}}}
