// MUNDIAL DE SHORTS: pinta(x,T,V). El cuadro sale de torneo.json (resultados incluidos)
import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';import * as L from './lib.mjs';import {PART} from './partidos.mjs';
const{createCanvas,clamp,lerp,seg,eo,eio,back,rnd,INK,txt,YEL,rr,icon,bola,cara}=L;const D_=path.dirname(fileURLToPath(import.meta.url))+'/';
const TO=JSON.parse(fs.readFileSync(D_+'torneo.json'));const CX=495,R0=74,ORO='#ffd42e';const PI2=6.28319;
const ease=(t,a,d)=>eio(seg(t,a,a+d));
/** hueco de cada pais del cuadro (octavos) */
const filaY=(m,k)=>452+m*302+k*150;
export async function carga(id){const P=PART[id],C=TO[P.t],J=JSON.parse(fs.readFileSync(D_+'lineas/'+id+'.json')),S={};const orden=[];
 C.izq.forEach((n,m)=>C.cruces[n-1].forEach((c,k)=>{S[c]={x:116,y:filaY(m,k),l:0,m,k,n}}));C.der.forEach((n,m)=>C.cruces[n-1].forEach((c,k)=>{S[c]={x:874,y:filaY(m,k),l:1,m,k,n}}));
 const cs=Object.keys(S);cs.sort((a,b)=>S[a].m*2+S[a].k-(S[b].m*2+S[b].k)||S[a].l-S[b].l);cs.forEach((c,i)=>{S[c].i=i});
 // ronda del partido: octavos por defecto; en cuartos/semis/final los rivales salen del nodo que ganaron
 const ro=P.r||'octavos',RO=['octavos','cuartos','semis','final'],ri=RO.indexOf(ro),RE=C.resultados;const nodoDe=(rr_,n)=>{if(rr_=='octavos'){const l=C.der.includes(n)?1:0,m=(l?C.der:C.izq).indexOf(n);return[l?874-196:116+196,(filaY(m,0)+filaY(m,1))/2]}if(rr_=='cuartos'){const l=n>2?1:0,h=(n-1)%2,y=i=>(filaY(i,0)+filaY(i,1))/2;return[l?874-258:116+258,(y(h*2)+y(h*2+1))/2]}if(rr_=='semis')return[n==2?874-258:116+258,980];return[CX,980]};
 const sitio=c=>{if(!ri)return[S[c].x,S[c].y];const e=Object.entries(RE[RO[ri-1]]).find(z=>z[1]==c);if(!e)throw Error('torneo.json: falta '+c+' en resultados.'+RO[ri-1]);return nodoDe(RO[ri-1],+e[0])};const caido=c=>RO.slice(0,ri).some((q,k)=>{const n=k==0?S[c].n:null;return k==0?RE.octavos[n]&&RE.octavos[n]!=c:Object.values(RE[RO[k-1]]).includes(c)&&Object.keys(RE[q]).length>=[4,2,1][k-1]&&!Object.values(RE[q]).includes(c)});
 const pa=sitio(P.a),pb=sitio(P.b),meta=nodoDe(ro,P.n);
 // anillo inicial alrededor de la copa: cada uno sale del lado donde acaba
 const iz=cs.filter(c=>!S[c].l).sort((a,b)=>S[a].y-S[b].y),de=cs.filter(c=>S[c].l).sort((a,b)=>S[a].y-S[b].y);iz.forEach((c,i)=>{const a=-Math.PI/2-(i+.5)/8*Math.PI;S[c].rx=CX+Math.cos(a)*368;S[c].ry=960+Math.sin(a)*478});de.forEach((c,i)=>{const a=-Math.PI/2+(i+.5)/8*Math.PI;S[c].rx=CX+Math.cos(a)*368;S[c].ry=960+Math.sin(a)*478});
 for(const c of new Set([...cs,P.a,P.b]))await L.cargaBola(c);for(const i of[P.obj,'trophy','red-heart','alarm-clock','musical-note','fire','collision','backhand-index-pointing-up'])await L.cargaIcono(i);
 // fondo del cuadro: mapa oscurecido, una sola vez
 const fo=createCanvas(1080,1920),q=fo.getContext('2d');const cam=P.t=='latam'?{x:-76,y:17,z:15.5}:{x:40,y:-22,z:7.2};L.mapaV(q,cam,{sea:'#2a3f9c',apaga:.45});q.fillStyle='rgba(28,18,96,.62)';q.fillRect(0,0,1080,1920);
 const V={id,P,C,S,cs,ro,ri,pa,pb,meta,caido:Object.fromEntries(cs.map(c=>[c,caido(c)])),D:J.dur,L:J.L,hab:J.hab,fo,duelo:null};
 const d=createCanvas(1240,2080),w=d.getContext('2d');w.translate(80,80);L.mapaV(w,{x:P.cam[0],y:P.cam[1],z:P.cam[2]},{hi:{[P.a]:'#ffc928',[P.b]:'#ff6b4a'},sea:'#2f86cf',apaga:.35});V.duelo=d;return V}
const habla=(V,T,i)=>T>=V.L[i][0]-.03&&T<=V.L[i][1]?V.hab[clamp(Math.floor(T*60),0,V.hab.length-1)|0]||0:0;
// ---------- cuadro
function linea(x,p,on,t){x.beginPath();p.forEach(([a,b],i)=>x[i?'lineTo':'moveTo'](a,b));x.lineJoin=x.lineCap='round';x.lineWidth=24;x.strokeStyle=INK;x.stroke();x.lineWidth=11;x.strokeStyle=on?ORO:'#e9ecff';x.stroke()}
function nodo(x,a,b,r,o={}){x.save();x.translate(a,b);const k=o.late?1+.12*Math.sin(o.t*9):1;x.scale(k,k);if(o.late){x.shadowColor='#ffe27a';x.shadowBlur=40}x.beginPath();x.arc(0,0,r,0,7);x.fillStyle=o.late?ORO:'#3b46b8';x.fill();x.shadowColor='transparent';x.lineWidth=9;x.strokeStyle=INK;x.stroke();txt(x,'?',0,4,r*1.35,{fill:'#fff',sw:.26});x.restore()}
function cuadro(x,V,T,o){if(o.u<.03)return;const{C,S}=V,R=C.resultados,u=o.u;// u 0..1: lineas dibujadas
 const gana=(r,n)=>R[r]?.[n];const pts={};
 for(const l of[0,1]){const sg=l?-1:1,ax=l?874:116,ord=l?C.der:C.izq;const q1=[],q=(a,b)=>lerp(a,b,u);
  ord.forEach((n,m)=>{const y0=filaY(m,0),y1=filaY(m,1),ym=(y0+y1)/2,X=ax+sg*96,Q=ax+sg*196;const on=!V.ri&&n==V.P.n&&o.hoy;linea(x,[[ax,y0],[q(ax,X),y0],[q(ax,X),q(y0,ym)]],on);linea(x,[[ax,y1],[q(ax,X),y1],[q(ax,X),q(y1,ym)]],on);if(u>.5)linea(x,[[X,ym],[lerp(X,Q,u*2-1),ym]],on);q1.push([Q,ym,n])});
  const s1=[];for(const h of[0,1]){const a=q1[h*2],b=q1[h*2+1],ym=(a[1]+b[1])/2,X=ax+sg*258;if(u>.6){linea(x,[[a[0],a[1]],[X,a[1]],[X,lerp(a[1],ym,clamp(u*2.5-1.5))]]);linea(x,[[b[0],b[1]],[X,b[1]],[X,lerp(b[1],ym,clamp(u*2.5-1.5))]])}s1.push([X,ym])}
  if(u>.8){linea(x,[s1[0],[s1[0][0],lerp(s1[0][1],980,clamp(u*5-4))]]);linea(x,[s1[1],[s1[1][0],lerp(s1[1][1],980,clamp(u*5-4))]])}
  const kn=eo(seg(u,.5,1));if(kn>0){q1.forEach(([a,b,n])=>{const g=gana('octavos',n);if(g)bola(x,{c:g,x:a,y:b,r:44*kn,hat:'-',t:T,cen:1,cara:cara(['smug'],T,3,T,0,null,n)});else nodo(x,a,b,40*kn,{late:V.ro=='octavos'&&n==V.P.n&&o.late,t:T})});
   s1.forEach(([a,b],h)=>{const g=gana('cuartos',(l?2:0)+h+1);if(g)bola(x,{c:g,x:a,y:b,r:50*kn,hat:'-',t:T,cen:1,cara:cara(['happy'],T,3,T,0,null,h+20)});else nodo(x,a,b,34*kn,{late:V.ro=='cuartos'&&(l?2:0)+h+1==V.P.n&&o.late,t:T})});const f=gana('semis',l+1);if(!f&&V.ro=='semis')nodo(x,s1[0][0],980,44*kn,{late:l+1==V.P.n&&o.late,t:T});if(f)bola(x,{c:f,x:s1[0][0],y:980,r:60*kn,hat:'-',t:T,cen:1,cara:cara(['angry'],T,3,T,0,null,l+30)})}}}
function confeti(x,T,D){const r=rnd(5);for(let i=0;i<46;i++){const X=-40+r()*1160,n=2+Math.floor(r()*2),Y=((r()+T/D*n)%1)*2100-90,w=14+r()*12,f=r()*6.28,c=['#ffd42e','#ff5a6e','#5ad0ff','#7be07a','#fff'][i%5],g=Math.cos(T/D*PI2*(6+i%5)+f);x.save();x.translate(X+Math.sin(T/D*PI2*3+f)*30,Y);x.rotate(f+T/D*PI2*(i%2?2:-2));x.scale(1,Math.abs(g)*.9+.1);x.fillStyle=c;x.globalAlpha=.85;x.fillRect(-w/2,-w*.8,w,w*1.6);x.restore()}}
function titulo(x,V,T,t,k){if(k<=0)return;const P=V.P,C=V.C,s2=P.sub||(P.n==1?C.grande:C.partido+' '+P.n),b=1+.025*Math.sin(T*PI2*Math.round(V.D*1.8)/V.D);x.save();x.translate(CX,252);x.scale(k*b,k*b);x.rotate(-.025);let z=L.ajusta(x,C.titulo,880,112);txt(x,C.titulo,0,-60,z,{sw:.24});z=L.ajusta(x,s2,840,156);txt(x,s2,0,66,z,{fill:YEL,sw:.22});x.restore()}
// ---------- objeto en disputa: devuelve {o:[x,y,rot,tam,sx], A:{dx,dy,rot,sx,sy}, B:{...}, pre, post}
const AX=262,BX=728,BY=1110,BR=176;
function gag(V,T){const P=V.P,t0=V.L[1][0]+.42,a=V.L[2][0]-.04,b=V.L[3][0]-.04,fin=V.L[4][0],s=T,g=P.gag;let A={dx:0,dy:0,rot:0,sx:1,sy:1},B={dx:0,dy:0,rot:0,sx:1,sy:1};
 // caida inicial: el objeto cae entre los dos y rebota
 const q=seg(T,t0,t0+.3),caeY=T<t0+.3?lerp(-300,800,q*q):800-Math.abs(Math.sin((T-t0-.3)*7))*150*Math.exp(-(T-t0-.3)*2.2);const HAx=AX+40,HBx=BX-40,top=BY-BR-92;
 const pa=back(seg(T,a,a+.26)),pb=back(seg(T,b,b+.3)),ten=T>b+.3?Math.sin((T-b)*11):0;
 let ox=CX,oy=caeY,or=Math.sin(T*3)*.15,oz=250,osx=1;
 const salto=(t,d,h)=>t>0&&t<d?-Math.sin(t/d*Math.PI)*h:0;
 if(T<a){A.dy=salto(T-t0-.15,.34,60);B.dy=salto(T-t0-.25,.34,60);return{o:[ox,oy,or+(1-q)*4,oz,1],A,B}}
 if(g=='tira'||g=='sorbe'||g=='lazo'){const k=T<b?pa*-1:lerp(-1,.15+ten*.35,pb);ox=CX+k*190;oy=lerp(caeY,T<b?top+2:800,T<b?pa:pb)+ten*6;or=k*.25;osx=1+(T>b+.3?.28+.12*ten:0);if(T<b){A.dy=salto(T-a,.3,90);A.rot=-.1*pa+Math.sin(T*14)*.05;B.dx=-30*pa;B.rot=-.12*pa}else{A.rot=-.22-.07*ten;A.dx=-18+ten*14;B.rot=.22-.07*ten;B.dx=18+ten*14;A.sx=B.sx=1+.05*ten;B.dy=salto(T-b,.3,110)}}
 else if(g=='disco'||g=='quema'||g=='cabeza'){const per=g=='quema'?.42:.56,alt=g=='cabeza'?300:g=='quema'?230:170;if(T<b){const w=(T-a)/per,f=w%1;ox=lerp(CX,HAx,clamp(w*2.2));oy=top-10-Math.abs(Math.sin(f*Math.PI))*alt*.8;const tc=Math.min(f,1-f)*per;A.dy=-Math.max(0,1-tc/.1)*46;A.sy=1-.1*Math.max(0,1-tc/.08);A.rot=Math.sin(T*9)*.08;B.rot=-.12;B.dx=-24*Math.abs(Math.sin(T*6))}else{const w=(T-b)/per,n=Math.floor(w),f=w%1,d=n%2;const x0=n==0?HAx:d?HBx:HAx,x1=d?HAx:HBx;ox=lerp(x0,x1,f);oy=top-10-Math.sin(f*Math.PI)*alt;const ia=(d?f:1-f)*per,ib=(d?1-f:f)*per;A.dy=-Math.max(0,1-ia/.11)*60;B.dy=-Math.max(0,1-ib/.11)*60;A.sy=1+.1*Math.max(0,1-ia/.1);B.sy=1+.1*Math.max(0,1-ib/.1);A.rot=.1*Math.sin(T*8);B.rot=-.1*Math.sin(T*8+1)}or=g=='disco'?T*9:g=='cabeza'?T*7:Math.sin(T*16)*.5;if(g=='disco'){osx=1}}
 else if(g=='cuelga'){const am=T<b?.55:.95;const an=Math.sin((T-a)*6.4)*am;ox=CX+Math.sin(an)*430;oy=300+Math.cos(an)*430;or=-an;const ja=Math.max(0,-Math.sin(an)),jb=Math.max(0,Math.sin(an));A.dy=-Math.pow(ja,2)*190;B.dy=-(T<b?.4:1)*Math.pow(jb,2)*210;A.rot=.18*ja;B.rot=-.18*jb;A.sy=1+.1*ja;B.sy=1+.1*jb}
 else if(g=='canta'){const k=T<b?-1:lerp(-1,1,pb);ox=CX+k*92;oy=BY+34-Math.abs(Math.sin(T*6))*30-(T>b&&T<b+.3?Math.sin(pb*Math.PI)*180:0);or=k<0?-.9:.9;or+=Math.sin(T*9)*.15;oz=240;const qa=T<b;A.rot=qa?Math.sin(T*10)*.2:-.1;B.rot=qa?.1:Math.sin(T*10)*.2;A.dy=qa?-Math.abs(Math.sin(T*10))*46:0;B.dy=qa?0:-Math.abs(Math.sin(T*10))*46}
 return{o:[ox,oy,or,oz,osx],A,B}}
function bocadillo(x,ls,bx,by,t,d,px,py,izq){if(t<0||t>d)return;const k=back(seg(t,0,.2))*(t>d-.12?clamp((d-t)/.12):1);if(k<=.02)return;const w=560,h=250;x.save();x.translate(px,py);x.scale(k,k);x.rotate((izq?-.03:.03)+Math.sin(t*16)*.012*Math.exp(-t*2));x.translate(-px,-py);
 const f=()=>{x.beginPath();const n=11;for(let i=0;i<n*2;i++){const a=i/(n*2)*PI2,z=i%2?1:1.14;x.lineTo(bx+Math.cos(a)*w*.56*z,by+Math.sin(a)*h*.62*z)}x.closePath()};
 const cola=()=>{x.beginPath();x.moveTo(bx-46,by+h*.42);x.lineTo(px,py);x.lineTo(bx+46,by+h*.42);x.closePath()};x.lineJoin='round';x.lineWidth=20;x.strokeStyle=INK;cola();x.stroke();f();x.stroke();x.fillStyle='#fff';f();x.fill();cola();x.fill();
 let z=Math.min(...ls.map(s=>L.ajusta(x,s,w*.86,98)));ls.forEach((s,i)=>txt(x,s,bx,by+(i-.5)*z*.98,z,{fill:i?'#ff4b3a':'#ff4b3a',sw:.17,sombra:false}));x.restore()}
function extras(x,V,T,g){const P=V.P,a=V.L[2][0],b=V.L[3][0],[ox,oy]=g.o;if(T<a)return;
 if(P.gag=='cuelga'){x.beginPath();x.moveTo(CX,-60);x.lineTo(CX,300);x.lineTo(ox,oy-100);x.lineJoin='round';x.lineWidth=20;x.strokeStyle=INK;x.stroke();x.lineWidth=10;x.strokeStyle='#5fb04a';x.stroke()}
 if(P.gag=='lazo'&&T>b-.1){const p=eo(seg(T,b-.1,b+.16)),hx=BX+g.B.dx-40,hy=BY+g.B.dy-30,ex=lerp(hx,ox,p),ey=lerp(hy,oy,p);for(const[w,c]of[[22,INK],[11,'#e0a552']]){x.lineWidth=w;x.strokeStyle=c;x.beginPath();x.moveTo(hx,hy);x.quadraticCurveTo((hx+ex)/2,Math.max(hy,ey)+70*(1-p),ex,ey);x.stroke();if(p>.9){x.beginPath();x.ellipse(ox,oy+14,140,46,.1,0,7);x.stroke()}}}
 if(P.gag=='sorbe'){for(const[q,px,py,on]of[[-1,AX+g.A.dx+28,BY+g.A.dy+70,1],[1,BX+g.B.dx-28,BY+g.B.dy+70,T>b]])if(on){for(const[w,c]of[[22,INK],[11,'#d7dde8']]){x.lineWidth=w;x.lineCap='round';x.strokeStyle=c;x.beginPath();x.moveTo(ox+q*20,oy-40);x.quadraticCurveTo(ox+q*120,oy-110,px,py);x.stroke()}for(let i=0;i<4;i++){const f=(T*2+i/4)%1,u=1-f,X=u*u*(ox+q*20)+2*u*f*(ox+q*120)+f*f*px,Y=u*u*(oy-40)+2*u*f*(oy-110)+f*f*py;x.fillStyle='#8fd14a';x.beginPath();x.arc(X,Y,9,0,7);x.fill()}}}
 if(P.gag=='tira'&&T>b+.2)for(let i=0;i<5;i++){const f=(T*1.6+i/5)%1;x.save();x.globalAlpha=(1-f)*.8;x.fillStyle='#fff';x.beginPath();x.arc(ox-90+i*45+Math.sin(f*6+i)*16,oy-60-f*190,14+f*30,0,7);x.fill();x.restore()}
 if(P.gag=='canta'){const si=T<b?-1:1,px=si<0?AX:BX;for(let i=0;i<7;i++){const f=(T*1.1+i/7)%1,an=-Math.PI/2+(i-3)*.28;x.save();x.globalAlpha=clamp((1-f)*2);icon(x,'musical-note',px+Math.cos(an)*f*520,BY-170+Math.sin(an)*f*560,90,Math.sin(T*5+i)*.4);x.restore()}}}
function encima(x,V,T,g){const P=V.P,[ox,oy]=g.o,b=V.L[3][0];if(P.gag=='quema'&&T>V.L[2][0])for(let i=0;i<3;i++)icon(x,'fire',ox+(i-1)*62,oy-95-Math.abs(Math.sin(T*9+i*2))*34,120+20*Math.sin(T*13+i),Math.sin(T*7+i)*.15)}
// publico: los otros 14 saltando abajo
function grada(x,V,T,dy=0){const P=V.P,o=V.cs.filter(c=>c!=P.a&&c!=P.b);for(const f of[1,0])for(let i=0;i<7;i++){const c=o[f*7+i],ph=i*1.7+f*2.3,w=Math.abs(Math.sin(T*(5.2+(i%3)*.7)+ph));bola(x,{c,x:72+i*156+(f?0:0),y:(f?1645:1815)-w*44+dy,r:f?78:88,hat:'-',t:T,rot:Math.sin(T*4+ph)*.1,sy:.95+.1*w,cara:cara([['laugh','happy','shock','love'][(i+f)%4]],T,3,T,0,[(i<3?.4:i>3?-.4:0),-.6],i+f*9)})}}
function tarjeta(x,V,T,c,nom,y,col,izq,t0){const k=back(seg(T,t0,t0+.3));if(T<t0)return;const w=900,h=300,X=CX+(1-k)*(izq?-1100:1100),t=T-t0;const tt=V.L[4][0]+(V.L[4][1]-V.L[4][0])*.55;const lucha=Math.sin(T*8.5)*(izq?1:-1);const em=T>tt?1+.045*lucha:1;
 x.save();x.translate(X,y);x.scale(em,em);x.rotate((izq?-.02:.02)+Math.sin(T*5+izq)*.008);x.fillStyle='rgba(10,6,30,.4)';x.beginPath();x.roundRect(-w/2+10,-h/2+18,w,h,60);x.fill();x.beginPath();x.moveTo(-w/2+90,h/2-20);x.lineTo(-w/2+60,h/2+62);x.lineTo(-w/2+190,h/2-20);x.closePath();x.fillStyle=col;x.lineJoin='round';x.lineWidth=28;x.strokeStyle=INK;x.stroke();x.fill();rr(x,-w/2,-h/2,w,h,60,'#fff',INK,14);x.save();x.beginPath();x.roundRect(-w/2+7,-h/2+7,w-14,h-14,54);x.clip();x.fillStyle=col;x.fillRect(-w/2,-h/2,285,h);x.restore();
 txt(x,nom,-20+55,-62,L.ajusta(x,nom,430,104),{fill:INK,sw:0});
 // barra de likes que pelea
 const ll=clamp(seg(T,tt-.5,V.L[5][0])*.82+.1+.07*lucha);rr(x,-196,24,470,70,35,'#e6e8f4',INK,10);x.save();x.beginPath();x.roundRect(-191,29,460,60,30);x.clip();x.fillStyle='#ff3d5a';x.fillRect(-196,24,470*ll,70);x.fillStyle='rgba(255,255,255,.35)';x.fillRect(-196,32,470*ll,16);x.restore();
 const la=1+.2*Math.max(0,Math.sin(T*13+(izq?0:2)));icon(x,'red-heart',352,10,150*la,.05*Math.sin(T*9));x.restore();
 // corazones que suben
 if(t>.4)for(let i=0;i<6;i++){const f=(t*1.25+i/6)%1,s=rnd(i*7+(izq?1:50)+Math.floor(t*1.25+i/6));x.save();x.globalAlpha=clamp((1-f)*2.2);icon(x,'red-heart',X+352+(s()-.5)*190+Math.sin(f*7+i)*16,y-20-f*330,50+s()*46,(s()-.5)*.6);x.restore()}
 bola(x,{c,x:X-w/2+140,y:y+Math.sin(T*7+(izq?0:2))*10+12,r:104,hat:'-',t:T,rot:Math.sin(T*6+(izq?0:1))*.08,cara:cara(T>tt?['furious']:['smug','angry'],t,2,T,0,[.6,izq?.6:-.6],izq?3:8)})}
export function pinta(x,T,V,esc){const{P,L:LN,D,S}=V;T=Math.min(T,D-1e-4);x.setTransform(esc,0,0,esc,0,0);
 const z0=LN[1][0]-.1,tD=z0+.4,tC=LN[4][0]-.08,tF=LN[5][0]-.1,tR=D-.42;// fases
 const enCuadro=T<tD+.1||T>=tF;
 if(enCuadro){const fin=T>=tF,cx=V.ri?(V.pa[0]+V.pb[0])/2:V.pa[0]+(S[P.a].l?-60:60),cy=(V.pa[1]+V.pb[1])/2;
  // camara: zoom al partido y vuelta
  const kz=fin?1-eio(seg(T,tF+.22,tF+.95)):Math.pow(seg(T,z0,tD),2.2);const Z=1+kz*(fin?.75:1.7)+(fin?.045*(1-eio(seg(T,tR-.9,tR))):.045*eio(seg(T,1.3,z0))),mx=lerp(CX+45,cx,clamp(kz*1.2)),my=lerp(960,cy,clamp(kz*1.2));x.save();x.translate(540,960);x.scale(Z,Z);x.translate(-mx,-my);if(Z==1){}
  x.drawImage(V.fo,-250,-445,1580,2810);L.rayos(x,CX,980,T/D*PI2/18*2,18,'rgba(255,214,90,.16)',2200);L.luz(x,CX,980,40,760,[0,'rgba(255,225,120,.55)'],[1,'rgba(255,190,60,0)']);
  confeti(x,T,D);// suelto: 1 en el anillo, 0 en su hueco
  const u=fin?1-seg(T,tR,D):eo(seg(T,.35,1.35));cuadro(x,V,T,{u:fin?1-eio(seg(T,tR,D-.1)):u,hoy:T>1.5,late:fin||T>1.5});
  const lat=1+.05*Math.sin(T*PI2*Math.round(D*1.8)/D),kT=fin?eio(seg(T,tR,D)):1-eio(seg(T,.1,1.0));icon(x,'trophy',CX,lerp(980,950,kT),lerp(250,520,kT)*lat,.05*Math.sin(T*PI2*Math.round(D*.7)/D));
  // bolas
  const B=V.cs.map(c=>{const s=S[c],t0=.03+s.i*.055;let k,X,Y,rot=0,sy=1,sx=1;if(fin){const q=eio(seg(T,tR+s.i*.008,D-.06+s.i*.0035));k=q;X=lerp(s.x,s.rx,q);Y=lerp(s.y,s.ry,q)-Math.sin(q*Math.PI)*120;rot=q<1?q*PI2*(s.l?1:-1):0}else{const q=seg(T,t0,t0+.5);k=1-q;const h=Math.sin(q*Math.PI)*260;X=lerp(s.rx,s.x,eio(q));Y=lerp(s.ry,s.y,q*q)-h;rot=q<1?q*PI2*(s.l?1:-1):0;const ta=T-t0-.5;if(ta>0&&ta<.35){const e=Math.exp(-ta*9)*Math.cos(ta*26);sy=1-.28*e;sx=1+.22*e}}
   const idle=Math.sin(T*PI2*Math.round(D*(.9+(s.i%4)*.22))/D+s.i);if(k<=0){rot=idle*.07;Y-=Math.max(0,idle)*6}else if(k>=1)rot=idle*.06;const hoy=c==P.a||c==P.b;return{c,x:X,y:Y,r:lerp(R0,78,k),rot,sx,sy,hoy,k,al:V.caido[c]?.38:1}});
  if(!fin&&T>1.5||fin&&T<tR)for(const[px,py]of[V.pa,V.pb]){const w=1+.06*Math.sin(T*12);x.beginPath();x.arc(px,py,(V.ri?[0,56,62,72][V.ri]:86)*w,0,7);x.lineWidth=20;x.strokeStyle=INK;x.stroke();x.lineWidth=11;x.strokeStyle=ORO;x.stroke()}
  B.sort((a,b)=>a.hoy-b.hoy);for(const q of B)bola(x,{...q,hat:'-',t:T,cen:Math.abs(q.rot)>.2?1:0,cara:cara(q.hoy?['angry']:q.k>0&&q.k<1?['shock']:[['happy','smug','angry','laugh'][S[q.c].i%4]],T,D,T,0,[S[q.c].l?-.4:.4,0],S[q.c].i*5+2)});
  if(!fin)for(const c of V.cs){const s=S[c];L.chispas(x,s.x,s.y+30,T-(.03+s.i*.055+.5),9,110,['#fff','#ffd42e'],s.i)}
  if(T>1.5&&!fin||fin&&T<tR){txt(x,'VS',V.ri?cx:V.pa[0]+(S[P.a].l?-1:1)*104,cy+(V.ro=='final'?-170:0),56+5*Math.sin(T*12),{fill:'#ff5a46',sw:.3})}
  x.restore();const kt=fin?eo(seg(T,tR,D-.05)):1-eo(seg(T,z0,z0+.2));titulo(x,V,T,T,kt);
  if(fin){const t=T-tF-.05;const k=back(seg(t,0,.25))*(1-eo(seg(T,tR,tR+.18)));if(k>.01){x.save();x.translate(CX,265);x.scale(k,k);const r=Math.sin(T*40)*.06*(Math.sin(T*7)>0?1:.3);icon(x,'alarm-clock',-285,0,250,r);txt(x,'24 H',105,8,250,{fill:YEL,sw:.2});x.restore()}}}
 if(T>=z0+.28&&T<tF+.3){// ---- duelo: entra como circulo desde el cruce y se cierra en el cruce
  const en=eo(seg(T,z0+.28,z0+.62)),sa=T>=tF?1-eio(seg(T,tF,tF+.3)):1,k=Math.min(en,sa);x.save();x.setTransform(esc,0,0,esc,0,0);
  if(k<1){x.beginPath();x.arc(lerp(540,540,k),lerp(960,960,k),Math.max(1,k*1180),0,7);x.clip()}
  const g=gag(V,T),t=T-z0-.28,sh=Math.exp(-Math.max(0,T-LN[1][0]-.72)*7)*(T>LN[1][0]+.72?16:0);x.save();x.translate(Math.sin(T*70)*sh,Math.cos(T*83)*sh);
  const zo=1.0+.06*Math.sin(T*.9)+.02*t;x.save();x.translate(540,900);x.scale(zo,zo);x.rotate(Math.sin(T*.7)*.012);x.drawImage(V.duelo,-620,-980,1240,2080);x.restore();
  const tc=T>=tC;if(!tc||T<tC+.3){L.rayos(x,CX,800,T*.5,14,'rgba(255,255,255,.10)');}
  x.fillStyle='rgba(18,10,60,.28)';x.beginPath();x.ellipse(540,1700,900,330,0,0,7);x.fill();
  if(!tc||T<tC+.3)extras(x,V,T,g);
  // luchadores
  if(T<tC+.28){const sal=eio(seg(T,tC,tC+.26)),hA=habla(V,T,2),hB=habla(V,T,3),a0=LN[2][0],b0=LN[3][0];
   const ent=(d)=>back(seg(t,d,d+.38));const ea=ent(.02),eb=ent(.12);
   const mk=(c,X,lado,q,g1,h,ca,d)=>{const z=BR*lerp(.4,1,q)*lerp(1,.6,sal),bo=Math.sin(T*6.2+d*9)*8;return{c,x:lerp(lado<0?-260:1340,X,q)+g1.dx,y:BY+bo+g1.dy-h*34-Math.abs(Math.sin(q*6.3))*(1-q)*300+sal*-250,r:z*(1+h*.06),rot:g1.rot+(1-q)*lado*-3+Math.sin(T*4+d*7)*.03,sx:g1.sx-h*.05,sy:g1.sy+h*.07,cara:cara(ca,T-(T<b0?a0:b0),1.6,T,h,[lado<0?.8:-.8,-.25],d*50|0),t:T,cen:q<1?1:0}};
   const ca=T<a0?['smug','angry']:T<b0?['laugh']:['shock','furious'],cb=T<a0?['angry']:T<b0?['shock','angry']:['furious'];
   bola(x,mk(P.a,AX,-1,ea,g.A,hA,ca,.02));bola(x,mk(P.b,BX,1,eb,g.B,hB,cb,.12));}
  if(T<tC+.2){const[ox,oy,or,oz,sx]=g.o;const k2=1-eio(seg(T,tC,tC+.2));x.save();x.translate(ox,oy);x.rotate(or);x.scale(sx*k2,(2-sx)*k2);icon(x,P.obj,0,0,oz);x.restore();encima(x,V,T,g);
   const nt=T-LN[1][0];const nA=nt-.02,nB=nt-(LN[1][1]-LN[1][0])*.6;const sale=LN[4][0]-LN[1][0];L.golpe(x,P.A,AX-6,1375,104,nA,{w:430,fill:'#ffe14a',sale:sale-.1});L.golpe(x,P.B,BX-2,1375,104,nB,{w:430,fill:'#ff8a66',sale:sale-.1-(nB-nt)*-1});
   L.golpe(x,'VS',CX,470,300,nt-.3,{fill:'#fff',rot:-.08,sale:LN[2][0]-LN[1][0]-.45});
   L.chispas(x,CX,830,T-LN[1][0]-.72,22,380);L.onda(x,CX,830,T-LN[1][0]-.72);L.chispas(x,g.o[0],g.o[1],T-LN[3][0]-.12,20,300,['#fff','#ff6b4a','#ffd42e'],11);
   bocadillo(x,P.da,385,350,T-LN[2][0]+.05,LN[3][0]-LN[2][0]-.02,AX+30,BY-BR-130,1);bocadillo(x,P.db,605,350,T-LN[3][0]+.03,LN[4][0]-LN[3][0]-.06,BX-30,BY-BR-130,0)}
  if(!tc||T<tC+9)grada(x,V,T,(1-eo(seg(t,.1,.5)))*420);
  if(tc){x.fillStyle=`rgba(14,8,54,${.5*seg(T,tC,tC+.25)})`;x.fillRect(-60,-60,1200,1560);tarjeta(x,V,T,P.a,P.A,560,'#ffc928',true,tC+.02);tarjeta(x,V,T,P.b,P.B,1100,'#ff6b4a',false,tC+.16);L.golpe(x,'VS',CX,830,150,T-tC-.4,{fill:'#fff',rot:-.06});{const t=T-tC-.55;if(t>0){const n=Math.floor(t/.42),f=(t/.42)%1,ya=n%2?1100:560,yb=n%2?560:1100,y=lerp(yb,ya,eio(clamp(f*2.2)))+150,to=f>.5?Math.sin((f-.5)*2*Math.PI):0;icon(x,'backhand-index-pointing-up',CX+372,y+40-to*34,190*(1-.1*to)*back(seg(t,0,.2)),-.25);L.onda(x,CX+352,ya,(f-.72)*.42,150,'#ff8aa0')}}}
  x.restore();x.restore()}}
