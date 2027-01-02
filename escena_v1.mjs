import fs from 'fs';import path from 'path';import {fileURLToPath,pathToFileURL} from 'url';
import * as N from './nucleo.mjs';import {LIN} from './guion.mjs';const{clamp,lerp,seg,eo,eio,back,rnd,INK,W,H,YEL}=N;
const D=path.dirname(fileURLToPath(import.meta.url))+'/';
const imp=async f=>{try{return fs.existsSync(D+f)?await import(pathToFileURL(D+f).href):null}catch(e){console.error('ERR',f,e.message);if(process.env.ESTRICTO)throw e;return null}};
export const ESP={},FX={};for(const f of['esc_a.mjs','esc_b.mjs','esc_c.mjs']){const m=await imp(f);if(m)Object.assign(ESP,m.default)}{const m=await imp('efectos.mjs');if(m)Object.assign(FX,m.FX||m.default);const g=await imp('gorros.mjs');if(g)N.setHats((x,h,c,R,t)=>g.hat(x,h,c,R,t))}
// ---- camaras [lon,lat,z] ; u: punto de USA movida ; o: opciones de mapa
const c=(lo,la,z,o)=>({p:N.LL(lo,la),z,o}),u=(lo,la,z,o)=>({p:N.usP(lo,la,1),z,o}),h=(lo,la,z,o)=>({p:N.usP(lo,la,0),z,o:{k:0,...o}});
export const CAM={usa:u(-96,38,24),pt:c(-8.2,39.7,95),ptbeach:c(-10.6,39.2,80),fr:c(2.4,46.6,68),gb:c(-3.2,54.2,62),atl:c(-28,40,9.5),atlwide:c(-45,38,11.5),atlwide2:c(-48,42,11),iber:c(-9,41,40),nyc:u(-71.5,40.6,70),boston:u(-68.8,43.2,62),florida:u(-79,28,58),alaska:c(-152,64.5,24),alaskawide:c(-150,60,11),hole:h(-96,39.5,21,{k:null}),holesea:h(-85,38,30,{k:null,sea:'#4f8fd0'}),ca:c(-97,56,24,{k:null}),cabeach:c(-98,50.4,42,{k:null}),mx:c(-102,24.5,42,{k:null}),eu:c(12,49.5,27),euempty:c(12,49.5,24),eusnow:c(8,49.5,27,{nieve:.9}),eubye:c(8,49.5,27,{k:0}),it:c(12.4,42.6,62),es:c(-3.6,40.1,72),de:c(10.3,51.2,78),azores:c(-28,38.6,55,{k:0}),illinois:u(-89.5,40,85),sizecmp:c(-6,44,17),texas:u(-99,31.4,75),lu:c(6.1,49.75,260),be:c(4.7,50.6,130),cafe:c(2.4,47.6,80),fi:c(26,64.5,40),gr:c(22.5,39.3,95),ontario:c(-86,47.5,40,{k:null}),tr:c(35,39,55),frbeach:c(5.2,43.2,130),gulf:c(-38,44,14.5),lat:c(-52,53,13.5),ch:c(8.2,46.8,190),home:h(-96,42,17),homez:h(-96,39,25),usahome:h(-94,39.5,25),eshole:c(-6.6,40,75,{k:0,oculta:['pt']}),final:c(5,30,5.4,{k:0})};
// ---- parser
const POS={C:[960,628,300],L:[530,640,250],R:[1390,640,250],BC:[960,640,395]};
const DEF={k:null};
function parse(s){const P={cam:'eu',b:[],ic:[],tx:[],es:[],fx:[],cap:null};for(let q of s.split(';')){q=q.trim();if(!q)continue;let m;
 if(m=q.match(/^cam:(\w+)/))P.cam=m[1];
 else if(q[0]=='!')P.fx.push(q.slice(1));
 else if(m=q.match(/^"(.*?)"@(\d+),(\d+),(\d+),(\w)/))P.tx.push({s:m[1],x:+m[2],y:+m[3],z:+m[4],k:m[5]});
 else if(m=q.match(/^\+(\w+)@([\d.,]+)(.*)$/)){const a=m[2].split(',').map(Number);if(a[2]>1)P.ic.push({n:m[1],x:a[0],y:a[1],s:a[2]*1.3,...fl(m[3])})}
 else if(q[0]=='*'){m=q.match(/^\*(\w+)(?::([^@]*))?(?:@([\d.,]+))?/);P.es.push({n:m[1],arg:(m[2]||'').trim(),at:(m[3]||'').split(',').filter(Boolean).map(Number)})}
 else if(m=q.match(/^(\w\w)@([\w.,]+)(?::(\w+))?(.*)$/)){const p=POS[m[2]]||m[2].split(',').map(Number);P.b.push({c:m[1],x:p[0],y:p[1],r:p[2],e:m[3]||'flat',...fl(m[4])})}
 else throw Error('plano? '+q)}return P}
function fl(s){const o={};for(const w of(s||'').trim().split(/\s+/)){if(!w)continue;const[k,v]=w.split('=');o[k]=v??true}return o}
// ---- tiempos
let LT=null;if(fs.existsSync(D+'linea.json'))LT=JSON.parse(fs.readFileSync(D+'linea.json'));
if(!LT||process.env.SINAUDIO){let t=.2;const L=LIN.map(l=>{const n=l.cap.split(/\s+/),d=.35+n.length*.31,s0=t-.2,t0=t;t+=d+.2;return{id:l.id,t0,t1:t0+d,s0,s1:t-.2,w:n.map((w,i)=>[w,t0+i*d/n.length,t0+(i+1)*d/n.length])}});LT={dur:t,L}}
export const DUR=LT.dur;const GL=JSON.parse(fs.existsSync(D+'ajustes.json')?fs.readFileSync(D+'ajustes.json'):'{}');
export const PL=[];for(const l of LIN){const T=LT.L[l.id],n=l.sh.length,ac=l.id==0||LIN[l.id-1].ac!=l.ac;const co=[T.s0];for(let i=1;i<n;i++){const tg=lerp(T.s0,Math.min(T.s1,T.t1+.35),i/n);let b=[.55,tg];T.w.forEach((w,j)=>{if(!j||w[1]<co.at(-1)+.5||w[1]>T.s1-.5*(n-i))return;const pv=T.w[j-1][0],c=Math.abs(w[1]-tg)-(/[.?!]$/.test(pv)?.75:/[,;:]$/.test(pv)?.35:0);if(c<b[0])b=[c,w[1]-.05]});co.push(b[1])}co.push(T.s1);l.sh.forEach((s,i)=>{const P=parse(GL[l.id+'.'+i]||s);PL.push({...P,l,T,i,ac:ac&&i==0,t0:co[i],t1:co[i+1]})})}
PL.at(-1).t1=DUR;PL.forEach((p,i)=>{p.n=i;p.C={d:p.t1-p.t0,plano:p,linea:p.l,cam:null}});
// letreros: trozos de 2-4 palabras
const CAP=[];for(const l of LIN){const T=LT.L[l.id],w=T.w.filter(z=>z[0].replace(/[.…]+/g,''));let g=[];const fin=()=>{if(g.length)CAP.push({l,s:g.map(z=>z[0].replace(/^\.\.\.\s*/,'')).join(' ').toUpperCase(),a:g[0][1],b:g.at(-1)[2],pr:g});g=[]};for(let i=0;i<w.length;i++){g.push(w[i]);const len=g.map(z=>z[0]).join(' ').length,nx=w[i+1]?w[i+1][0].length:0;if(/[.!?,:]$/.test(w[i][0])||g.length>=4||len+nx>19)fin()}fin()}
CAP.forEach((q,i)=>{const n=CAP[i+1];q.e=Math.min(n?n.a:DUR,LT.L[q.l.id].s1+.0,q.b+.45);if(n&&n.a<q.e)q.e=n.a});
export async function precarga(ps){const I=new Set(),B=new Set();for(const p of ps){p.ic.forEach(i=>I.add(i.n));p.b.forEach(b=>B.add(b.c));for(const e of p.es){const E=ESP[e.n];if(E){(E.iconos||[]).forEach(i=>I.add(i));(E.bolas||[]).forEach(b=>B.add(b))}}}for(const i of I)await N.cargaIcono(i);for(const b of B)await N.cargaBola(b);for(const e of new Set(ps.flatMap(p=>p.es.map(e=>e.n))))if(ESP[e]?.carga)await ESP[e].carga()}
const hab=(l,t)=>{// 0..1 boca/bote segun palabra
 const T=LT.L[l.id];for(const w of T.w)if(t>=w[1]&&t<w[2]+.05){const q=(t-w[1])/Math.max(.09,w[2]-w[1]);return Math.sin(Math.PI*clamp(q))}return 0};
function camara(p,t){const C=CAM[p.cam]||CAM.eu,q=clamp((t-p.t0)/(p.t1-p.t0)),r=rnd(p.n*7+3),ang=r()*6.28;let z=C.z*lerp(1,p.b.length?1.07:1.17,q),dx=Math.cos(ang)*26*(q-.5)/C.z,dy=Math.sin(ang)*18*(q-.5)/C.z;if(p.fx.includes('zoomin'))z=C.z*lerp(1,1.32,eio(q));if(p.fx.includes('zoomout'))z=C.z*lerp(2.6,1,eo(q));return{x:C.p[0]+dx,y:C.p[1]+dy,z}}
export function pinta(x,T,esc){const p=PL.find(q=>T<q.t1)||PL.at(-1),t=T-p.t0,d=p.t1-p.t0,u=clamp(t/d);const f=Math.round(T*60);
 // golpe de camara: entrada elastica + sacudidas
 const en=1-eo(seg(t,0,.2));let g=1+.045*en,sx=0,sy=0;if(!p.es.length&&!p.tx.length&&p.ic.length<3&&d>2.2&&p.b.length<3&&!p.fx.includes('zoomin')&&u>.5){g*=p.b.some(b=>b.r>380)?1.08:1.15;const q=t-d*.5;g*=1+.03*Math.max(0,1-q/.15)}const sh=(p.fx.includes('thud')?18*Math.exp(-t*6):0)+(p.b.some(b=>b.act=='shake'&&b.e!='x')&&/scream|shout/.test(p.l.tx)?5:0)+(p.fx.includes('burst')?7*Math.exp(-t*2.5):0);if(sh){sx=Math.sin(T*71)*sh;sy=Math.cos(T*83)*sh}
 const base=[esc*g,0,0,esc*g,esc*(960*(1-g)+sx),esc*(540*(1-g)+sy)];N.setBase(base);x.setTransform(...base);
 let cam=camara(p,t),o={k:1,...((CAM[p.cam]||{}).o||{})};const C={...p.C,t,u,d,T,f,cam};
 const id=p.l.id;if(id>=228&&o.k==1)o.k=0;const frio=id>=190&&id<=226;if(frio&&!['illinois'].includes(p.cam))o.nieve=.82;if(id>=242){if(['usahome','final'].includes(p.cam)){o.off={pt:[-59.2,-3.4]}}else o.oculta=['pt']}
 for(const e of p.es){const E=ESP[e.n];if(E?.mapa){const m=E.mapa({...C,arg:e.arg,at:e.at});if(m){if(m.cam)cam=m.cam;for(const k in m)if(k!='cam')o[k]=m[k]}}}C.cam=cam;C.o=o;
 if(p.fx.includes('snow')&&!o.nieve)o.nieve=.85;N.mapa(x,cam,o);
 // viñeta
 let v=x.createRadialGradient(960,520,420,960,540,1180);v.addColorStop(0,'rgba(12,8,40,0)');v.addColorStop(1,'rgba(12,8,40,.42)');x.fillStyle=v;x.fillRect(-100,-100,2120,1280);
 const FXS=frio&&!p.fx.includes('snow')?[...p.fx,'snow']:p.fx;const fx=z=>{for(const n of FXS){const F=FX[n];if(F&&F.z==z){x.save();F.f(x,C);x.restore()}}};fx('fondo');
 const capa=(z)=>{for(const e of p.es){const E=ESP[e.n];if(!E)continue;const Q={...C,arg:e.arg,at:e.at},fn=z?(E.f1||(E.z==1?E.f:null)):(E.f0||(E.z!=1&&!E.f1?E.f:null));if(fn){x.save();fn.call(E,x,Q);x.restore()}}};
 const s=1+.03*u;x.save();x.translate(960,560);x.scale(s,s);x.translate(-960,-560);
 capa(0);
 const pi=(q,i)=>{const r=rnd(p.n*31+i*7),ph=r()*6.28,dl=q.in?.0:.0;let y=q.y,X=q.x,k=1,rot=Math.sin(T*1.9+ph)*.05,al=q.ghost?.45:1;const a=seg(t,dl,dl+.3);if(q.in=='pop')k=Math.max(.01,back(a));else if(q.in=='l')X=lerp(-300,X,eo(seg(t,0,.45)));else if(q.in=='r')X=lerp(2220,X,eo(seg(t,0,.45)));else if(q.in=='up')y=lerp(1400,y,back(seg(t,0,.42)));else k=lerp(.9,1,back(a));
  if(q.act=='hop')y-=Math.abs(Math.sin(T*8+ph))*q.s*.16;if(q.act=='spin')rot=T*7;if(q.act=='roll'){rot=T*4;X+=Math.sin(T*1.6)*60}if(q.act=='shiver')X+=Math.sin(T*60)*5;if(q.act=='poke')X+=Math.max(0,Math.sin(T*9))*50;if(q.act=='drive'){X=lerp(-200,2100,u);y+=Math.sin(T*22)*4;rot=0}y+=Math.sin(T*1.5+ph)*q.s*.018;
  if(q.n.startsWith('zzz')){y-=(t%1.6)*40}N.icon(x,q.n,X,y,q.s*k,rot,!!q.flip,al)};
 p.ic.forEach((q,i)=>q.fr||pi(q,i));
 const orden=p.b.map((b,i)=>[b,i]).sort((a,b)=>a[0].r-b[0].r);
 for(const[b,i]of orden){const r=rnd(p.n*13+i*5+1),ph=r()*6.28,tk=p.l.sp==b.c&&!p.b.slice(0,i).some(q=>q.c==b.c)?hab(p.l,T):0;let X=b.x,y=b.y,sx=1,sy=1,rot=Math.sin(T*2.1+ph)*.022,bl=0;
  y+=Math.sin(T*2.4+ph)*b.r*.012;sy+=Math.sin(T*2.4+ph)*.012;
  if(b.in=='l')X=lerp(-b.r*1.4,X,back(seg(t,0,.4)));else if(b.in=='r')X=lerp(1920+b.r*1.4,X,back(seg(t,0,.4)));else if(b.in=='up')y=lerp(1080+b.r*1.4,y,back(seg(t,0,.4)));else if(b.in=='pop'){const k=Math.max(.02,back(seg(t,.08,.4)));sx*=k;sy*=k}else{const q=seg(t,0,.26),z=Math.sin(q*Math.PI)*(1-q);sx+=z*.07;sy-=z*.09}
  if(tk){y-=tk*b.r*.055;sy+=tk*.055;sx-=tk*.03;rot+=Math.sin(T*6+ph)*.03*tk}
  if(b.act=='hop'){const q=Math.abs(Math.sin(T*7.5+ph));y-=q*b.r*.22;sy*=.93+.1*q;sx*=1.06-.08*q}if(b.act=='shake'){X+=Math.sin(T*58+ph)*b.r*.022;y+=Math.cos(T*49)*b.r*.014}if(b.act=='shiver')X+=Math.sin(T*66+ph)*b.r*.014;
  if(b.act=='tilt')rot+=.17*eio(seg(t,.15,.55));if(b.act=='look'){X+=Math.sin(t*2.6)*b.r*.16;rot+=Math.sin(t*2.6)*.09}if(b.act=='poke')X-=Math.max(0,Math.sin(T*9))*0,rot+=Math.max(0,Math.sin(T*9))*.07;if(b.act=='spin')rot+=t*5;if(b.act=='peek'){y+=b.r*.5*eio(seg(t,.1,.6));rot+=.12}if(b.act=='faint'){const q=eio(seg(t,.3,.8));rot+=1.45*q;X+=q*b.r*.3}
  if(b.e=='melt'){sy*=lerp(.95,.72,u);sx*=lerp(1.02,1.2,u)}if(b.e=='squash'){sx*=.74+.03*Math.sin(T*40);sy*=1.1}
  const bp=(T*.37+ph)%1;if(bp<.045)bl=1;if(b.blink){bl=0;for(const q of[.3,.62])if(u>q&&u<q+.12)bl=1}
  N.bola(x,{c:b.c,x:X,y,r:b.r,e:b.act=='faint'&&t>.7?'sleep':b.e,hat:b.hat,rot,sx,sy,bl,t:T,al:b.ghost?.45:1,cen:b.act=='spin',frio:p.fx.includes('frost')})}
 p.ic.forEach((q,i)=>q.fr&&pi(q,i));capa(1);
 for(const q of p.tx){const k=Math.max(.01,back(seg(t,.12,.42)));N.txt(x,q.s,q.x,q.y+Math.sin(T*2)*3,q.z*k,{fill:q.k=='y'?YEL:'#fff',sw:.19,rot:-.02})}
 x.restore();fx('frente');
 // letrero
 const e=CAP.find(q=>T>=q.a-.02&&T<q.e);if(e&&p.cam!='final'){const N_=e.l.sp=='N',gr=/shout|scream|furious heroic/.test(e.l.tx)||p.fx.includes('burst');let z=N_?60:gr?98:72;const k=lerp(.82,1,back(seg(T,e.a-.02,e.a+.12)));x.setTransform(esc,0,0,esc,esc*sx*.4,esc*sy*.4);x.font=`${z}px M9`;const w=x.measureText(e.s).width;if(w>1700)z*=1700/w;N.txt(x,e.s,960,gr?965:990,z*k,{sw:.24,rot:gr?-.035:0})}
 // entrada de acto: barrido
 if(p.ac&&p.l.id>0&&t<.16){x.setTransform(esc,0,0,esc,0,0);x.fillStyle=`rgba(255,255,255,${.5*(1-t/.16)})`;x.fillRect(0,0,1920,1080)}}
