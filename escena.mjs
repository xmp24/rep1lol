// ESCENA v2: puesta en escena con posiciones fijas, encuadres calculados y caras actuadas
import fs from 'fs';import path from 'path';import {fileURLToPath,pathToFileURL} from 'url';
import * as N from './nucleo.mjs';import {LIN,ESC} from './guion.mjs';import {actua,pintaCara} from './cara.mjs';
const{clamp,lerp,seg,eo,eio,back,rnd,INK}=N;const D=path.dirname(fileURLToPath(import.meta.url))+'/';N.setCara(pintaCara);
export const AN={},FX={};
for(const f of fs.readdirSync(D+'anim').filter(f=>f.endsWith('.mjs')).sort()){try{const m=await import(pathToFileURL(D+'anim/'+f).href);Object.assign(AN,m.default)}catch(e){console.error('ERR',f,e.message);if(process.env.ESTRICTO)throw e}}
{const m=await import('./efectos.mjs');Object.assign(FX,m.FX||m.default);const g=await import('./gorros.mjs');N.setHats((x,h,c,R,t)=>g.hat(x,h,c,R,t))}
// camaras de mapa
const c=(lo,la,z,o)=>({p:N.LL(lo,la),z,o}),u=(lo,la,z,o)=>({p:N.usP(lo,la,1),z,o}),h=(lo,la,z,o)=>({p:N.usP(lo,la,0),z,o:{k:0,...o}});
export const CAM={usa:u(-96,38,24),usasnow:u(-96,38,24,{nieve:.85}),iber:c(-9,42.5,38),eu:c(9,49.5,27),euempty:c(9,49.5,25),eusnow:c(6,49.5,27,{nieve:.9}),eubye:c(5,48.5,26,{k:0}),atlwide:c(-45,41,11.5),carolina:u(-76.3,35.6,75),boston:u(-69.6,41.9,85),maine:u(-68.6,45.6,62),nyc:u(-71.2,40.2,70),florida:u(-79.6,27,62),alaska:c(-152,64.5,24),hole:h(-96,39.5,21,{k:null}),holesea:h(-85,38,30,{k:null,sea:'#4f8fd0'}),azores:c(-28,38.6,55,{k:0}),gulf:c(-34,46,15),homez:h(-96,39,25),usahome:h(-94,39.5,25),final:c(5,30,5.4,{k:0})};
// ---- tiempos
let LT=null;if(fs.existsSync(D+'linea.json')&&!process.env.SINAUDIO)LT=JSON.parse(fs.readFileSync(D+'linea.json'));
if(!LT){let t=.2;const L=LIN.map(l=>{const w=/[a-z]/i.test(l.cap)?l.cap.split(/\s+/):[],n=w.length,d=n?.35+n*.31:1.1,s0=t-.2,t0=t;t+=d+.2;return{id:l.id,t0,t1:t0+d,s0,s1:t-.2,w:w.map((z,i)=>[z,t0+i*d/n,t0+(i+1)*d/n])}});LT={dur:t,L}}
export const DUR=LT.dur,LINEA=LT;const GL=JSON.parse(fs.existsSync(D+'ajustes.json')?fs.readFileSync(D+'ajustes.json'):'{}');
// ---- planos
const parse=s=>{const P={k:'w',z:0,foco:null,f:{},m:{},hat:{},in:{},out:{},an:[],fx:[]};for(let q of s.split(';')){q=q.trim();if(!q)continue;let m;
 if(q=='w'||q=='2'||q=='c')P.k=q;else if(q=='z')P.z=1;else if(m=q.match(/^c:(\w\w)$/)){P.k='c';P.foco=m[1]}
 else if(q[0]=='*'){m=q.match(/^\*(\w+)(?::([\w.]+))?/);P.an.push({n:m[1],arg:m[2]||''})}else if(q[0]=='~')P.fx.push(q.slice(1));
 else if(m=q.match(/^(\w\w)<(\w)$/))P.in[m[1]]=m[2];else if(m=q.match(/^(\w\w)>([lru])$/))P.out[m[1]]=m[2];else if(m=q.match(/^(\w\w)\^(\S+)$/))P.hat[m[1]]=m[2];
 else if(m=q.match(/^(\w\w)(?::([\w>]+))?(?:!([\w!]+))?$/)){if(m[2])P.f[m[1]]=m[2].split('>');if(m[3])P.m[m[1]]=m[3].split('!')}
 else throw Error('plano? '+q+' en '+s)}return P};
export const PL=[];for(const l of LIN){const T=LT.L[l.id],n=l.sh.length,co=[T.s0];for(let i=1;i<n;i++)co.push(lerp(T.s0,Math.min(T.s1,T.t1+.5),i/n));co.push(T.s1);l.sh.forEach((s,i)=>PL.push({...parse(GL[l.id+'.'+i]||s),l,T,i,e:ESC[l.e],t0:co[i],t1:co[i+1]}))}
PL.at(-1).t1=DUR;
// estado heredado: cara final, visibilidad, tiempos de animacion
for(const e of ESC){const q=PL.filter(p=>p.e==e),ca={},vis={},an={};for(const k in e.p){ca[k]=[e.p[k].e];vis[k]=!q.some(p=>p.in[k])}let prev=null;e.pl=q;
 q.forEach((p,i)=>{p.vis={};p.cara={};p.ent={};for(const k in e.p){if(p.in[k]){vis[k]=true;p.ent[k]=p.in[k]}p.vis[k]=vis[k];if(p.f[k]){p.rap??={},p.rap[k]=p.f[k].length<2,p.cara[k]=p.f[k].length>1?p.f[k]:[...new Set([ca[k].at(-1),...p.f[k]])].slice(-2);if(p.cara[k].length<2)p.cara[k]=p.f[k];ca[k]=p.f[k]}else p.cara[k]=[ca[k].at(-1)];if(p.out[k])p.sale=true}
  for(const a of p.an){const z=an[a.n];a.s0=z&&prev&&prev.an.some(b=>b.n==a.n)?z.s0:p.t0;a.a0=z&&z.arg==a.arg&&a.s0==z.s0?z.a0:p.t0;a.prev=z&&a.a0==p.t0&&a.s0!=p.t0?z.arg:null;an[a.n]={s0:a.s0,a0:a.a0,arg:a.arg}}
  // interlocutor
  const sp=p.l.sp,ot=Object.keys(e.p).filter(k=>k!=sp&&p.vis[k]);let o=null;for(let j=i-1;j>=0&&!o;j--)if(ot.includes(q[j].l.sp))o=q[j].l.sp;for(let j=i+1;j<q.length&&!o;j++)if(ot.includes(q[j].l.sp))o=q[j].l.sp;p.otro=o||ot[0]||null;for(const k in e.p)if(p.out[k])vis[k]=false;prev=p})}
PL.forEach((p,i)=>{p.n=i});
// ---- letreros
const CAP=[];for(const l of LIN){const T=LT.L[l.id],w=T.w.filter(z=>z[0].replace(/[.…]+/g,''));let g=[];const fin=()=>{if(g.length)CAP.push({l,s:g.map(z=>z[0].replace(/^\.\.\.\s*/,'')).join(' ').toUpperCase(),a:g[0][1],b:g.at(-1)[2]});g=[]};for(let i=0;i<w.length;i++){g.push(w[i]);const len=g.map(z=>z[0]).join(' ').length,nx=w[i+1]?w[i+1][0].length:0;if(/[.!?,:]$/.test(w[i][0])||g.length>=4||len+nx>19)fin()}fin()}
CAP.forEach((q,i)=>{const n=CAP[i+1];q.e=Math.min(n?n.a:DUR,LT.L[q.l.id].s1,q.b+.45)});
export const hab=(l,t)=>{const T=LT.L[l.id];for(const w of T.w)if(t>=w[1]&&t<w[2]+.05)return Math.sin(Math.PI*clamp((t-w[1])/Math.max(.09,w[2]-w[1])));return 0};
// ---- fondos
const FO={};const PAL={};export async function precarga(ps){const B=new Set(['us']);for(const p of ps){for(const k in p.e.p)B.add(k);if(p.e.bg.startsWith('bg:')){const n=p.e.bg.slice(3);if(!(n in FO)){const f=['jpg','png','webp'].map(x=>D+'fondos/'+n+'.'+x).find(f=>fs.existsSync(f));FO[n]=f?await N.loadImage(fs.readFileSync(f)):null}}for(const a of p.an){const A=AN[a.n];if(A){for(const b of A.bolas||[])B.add(b);for(const i of A.iconos||[])await N.cargaIcono(i);if(A.carga&&!A._c){A._c=1;await A.carga()}}}}for(const b of B)await N.cargaBola(b)}
function fondoProv(x,n){let s=0;for(const ch of n)s=(s*31+ch.charCodeAt(0))>>>0;const r=rnd(s),H=Math.floor(r()*360),no=/night|tavern|vegas|stage|pub|cellar/.test(n),L=no?30:72;let g=x.createLinearGradient(0,0,0,780);g.addColorStop(0,`hsl(${H} 45% ${L}%)`);g.addColorStop(1,`hsl(${(H+28)%360} 55% ${L+14}%)`);x.fillStyle=g;x.fillRect(-400,-300,2720,1100);for(let i=0;i<14;i++){const w=110+r()*190,h=130+r()*330,a=-200+i*170;x.fillStyle=`hsl(${(H+r()*50)%360} 38% ${L-10-r()*9}%)`;x.fillRect(a,780-h,w,h)}g=x.createLinearGradient(0,770,0,1200);g.addColorStop(0,`hsl(${(H+40)%360} 32% ${L-16}%)`);g.addColorStop(1,`hsl(${(H+40)%360} 32% ${L-28}%)`);x.fillStyle=g;x.fillRect(-400,770,2720,800)}
// ---- encuadre: mundo 1920x1080 -> {x,y,z} centro y zoom
export const SUELO=850;const Yb=(b,mapa)=>(mapa?SUELO-6-(250-b.r)*.42:SUELO)-b.r*.95;
export function encuadre(p,t){const e=p.e,mp=e.bg[0]=='m',d=p.t1-p.t0,uu=clamp(t/d),sp=p.foco||(e.p[p.l.sp]?p.l.sp:null),V=Object.keys(e.p).filter(k=>p.vis[k]);let X=960,Y=540,z=1;
 const A=p.an.map(a=>AN[a.n]).find(a=>a&&a.cam);const q=A&&A.cam({p,e,k:p.k,arg:p.an.find(a=>AN[a.n]==A).arg,pos:k=>e.p[k]&&{x:e.p[k].x,y:Yb(e.p[k],mp),r:e.p[k].r}});
 if(q){X=q.x??960;Y=q.y??540;z=q.z??1}
 else if(p.k=='c'&&sp){const b=e.p[sp],by=Yb(b,mp),rs=p.an.length?255:Object.keys(e.p).length>4?258:290;z=clamp(rs/b.r,1,2.15);X=b.x+(b.x<930?1:b.x>990?-1:0)*(p.an.length?330:170)/z*.9;Y=by+b.r*.95-372/z}
 else if(p.k=='2'&&sp&&p.otro&&V.length>1){const a=e.p[sp],b=e.p[p.otro],x0=Math.min(a.x-a.r*1.5,b.x-b.r*1.5),x1=Math.max(a.x+a.r*1.5,b.x+b.r*1.5);z=clamp(1780/(x1-x0),1,1.32);X=(x0+x1)/2;Y=Math.max(Yb(a,mp)+a.r*.95,Yb(b,mp)+b.r*.95)-352/z}
 else if(p.k=='w'&&V.length&&!e.todo){const x0=Math.min(...V.map(k=>e.p[k].x-e.p[k].r*1.6)),x1=Math.max(...V.map(k=>e.p[k].x+e.p[k].r*1.6));z=clamp(1860/(x1-x0),1,V.length==1?1.12:1.1);X=z>1?(x0+x1)/2:960;Y=540+(z-1)*300;
  // con mucha gente, la camara se va hacia quien habla
  if(V.length>3&&sp&&p.vis[sp]){const b=e.p[sp],q=eio(seg(t,.05,.6)),Z=clamp(215/b.r,1.12,1.34);z=lerp(z,Z,q);X=lerp(X,b.x+(960-b.x)*.5,q);Y=lerp(Y,Yb(b,mp)+b.r*.95-360/Z,q)}}
 const en=1-eo(seg(t,0,.22));z*=1+.028*en+(p.z?.2*eio(uu):.035*uu);
 const m=960/z,n=540/z;if(!mp||z>1.001){X=clamp(X,m-(mp?400:0),1920-m+(mp?400:0));Y=clamp(Y,n-(mp?300:0),1080-n+(mp?120:0))}return{x:X,y:Y,z}}
// ---- forma de moverse de cada pais: [balanceo, vel, bote al hablar, rebote]
const PERS={us:[.03,1.5,.085,.02],pt:[.022,1.1,.06,.012],es:[.04,1.9,.08,.02],fr:[.03,.8,.03,.008],gb:[.01,.9,.032,.006],de:[.006,.7,.026,.004],it:[.055,2.3,.095,.022],ie:[.05,2,.09,.025],ma:[.02,1,.045,.01],ca:[.03,1.3,.07,.018],mx:[.045,1.7,.085,.02],gr:[.015,.6,.03,.006],nl:[.03,1.6,.07,.014],au:[.045,1.8,.09,.022],li:[.01,.7,.02,.004],ak:[.02,.9,.04,.008],lu:[.05,2.6,.1,.03]};
function bolaDe(p,k,T,t,d){const b=p.e.p[k],mp=p.e.bg[0]=='m',[sw,ve,bo,re]=PERS[k]||PERS.us,ph=(k.charCodeAt(0)*7+k.charCodeAt(1)*3)%6.28,esS=p.l.sp==k,hb=esS?hab(p.l,T):0;let X=b.x,y=Yb(b,mp),sx=1,sy=1,rot=Math.sin(T*ve+ph)*sw;const r=b.r,dorm=p.cara[k].at(-1)=='sleep';
 if(dorm){const q=Math.sin(T*1.7+ph);sy+=.022*q;sx-=.012*q;rot=.035+.012*q}else{const q=Math.sin(T*2.2*ve*.8+ph);y-=Math.max(0,q)*r*re;sy+=q*.010}
 if(hb){y-=hb*r*bo;sy+=hb*bo*.75;sx-=hb*bo*.4;rot+=Math.sin(T*5.3+ph)*bo*.35}
 // pequeño salto al cambiar de cara
 const n=p.cara[k].length;for(let i=1;i<n;i++){const q=(t-(p.rap?.[k]?.1:Math.max(.5,d)*(.12+.76*i/n)))/.24;if(q>0&&q<1){const s=Math.sin(q*Math.PI);sy+=.07*s*(q<.35?-1:1);sx-=.05*s*(q<.35?-1:1);if(['shock','scared','laugh'].includes(p.cara[k][i]))y-=s*r*.11}}
 const en=p.ent[k];if(en){const q=seg(t,.02,.46);if(en=='l')X=lerp(-r*2-300,X,back(q)),rot+=(1-q)*-.4;if(en=='r')X=lerp(1920+r*2+300,X,back(q)),rot+=(1-q)*.4;if(en=='u')y=lerp(1080+r*3,y,back(q))}
 const ou=p.out[k];if(ou){const q=seg(t,d*.45,d*.98);X+=(ou=='l'?-1:1)*q*q*(r*2+1500);rot+=(ou=='l'?-.25:.25)*q}
 let cen=false;for(const a of p.m[k]||[]){if(a=='hop'){const q=Math.abs(Math.sin(T*7.4+ph));y-=q*r*.24;sy*=.92+.12*q;sx*=1.07-.1*q}if(a=='shake'){X+=Math.sin(T*58+ph)*r*.024;y+=Math.cos(T*49)*r*.014}if(a=='shiver')X+=Math.sin(T*64+ph)*r*.014;if(a=='lean')rot+=.16*eio(seg(t,.12,.5))*(b.x<960?1:-1);if(a=='look'){const q=Math.sin(t*3);X+=q*r*.12;rot+=q*.1}if(a=='spin'){rot+=t*9;cen=true}if(a=='jump'){const q=seg(t,.05,.5);y-=Math.sin(q*Math.PI)*r*.6;sy*=1+.12*Math.sin(q*Math.PI)}if(a=='nod')rot+=Math.sin(t*9)*.07;if(a=='faint'){const q=eio(seg(t,d*.45,d*.45+.5));rot+=1.5*q*(b.x<960?-1:1);X-=(b.x<960?-1:1)*q*r*.55;y-=q*r*.9}}
 return{c:k,x:X,y,r,rot,sx,sy,t:T,cen,hat:p.hat[k],hb}}
/** lo usan las animaciones: posicion viva de una bola en el mundo */
let VIVAS={};
export function pinta(x,T,esc){const p=PL.find(q=>T<q.t1)||PL.at(-1),t=T-p.t0,d=p.t1-p.t0,e=p.e,mp=e.bg[0]=='m',cm=encuadre(p,t);
 let sx=0,sy=0;const sh=(p.fx.includes('thud')?20*Math.exp(-t*6):0)+(p.fx.includes('burst')?8*Math.exp(-t*2.6):0);if(sh){sx=Math.sin(T*71)*sh;sy=Math.cos(T*83)*sh}
 const V=Object.keys(e.p).filter(k=>p.vis[k]);VIVAS={};const ses=x=>{x.setTransform(esc,0,0,esc,sx*esc,sy*esc)};
 const mundo=(x,k=1)=>{const z=1+(cm.z-1)*k,X=lerp(960,cm.x,k==1?1:k),Y=lerp(540,cm.y,k==1?1:k);x.setTransform(esc*z,0,0,esc*z,esc*(960-X*z+sx),esc*(540-Y*z+sy))};
 const C={t,d,u:clamp(t/d),T,p,e,cm,N,esc,SUELO,vis:p.vis,pos:k=>VIVAS[k]||(e.p[k]&&{x:e.p[k].x,y:Yb(e.p[k],mp),r:e.p[k].r}),hab:k=>p.l.sp==k?hab(p.l,T):0,bola:(x,o)=>N.bola(x,{t:T,...o,cara:actua(o.seq||[o.e||'neutral'],o.tt??t,o.dd??d,T,o.hab||0,o.mira||null,o.sem??(o.c.charCodeAt(0)+Math.round(o.x)))})};
 let cam=null,o={};
 if(mp){const q=CAM[e.bg.slice(4)]||CAM.eu;const k=.55,z=1+(cm.z-1)*k;cam={x:q.p[0]+((cm.x-960)*k)/q.z/z*1,y:q.p[1]+((cm.y-540)*k)/q.z/z*1,z:q.z*z};o={k:1,...(q.o||{})};if(e.ac>=13){if(['usahome'].includes(e.bg.slice(4)))o.off={pt:[-59.2,-3.4]};else o.oculta=['pt']}
  C.cam=cam;for(const a of p.an){const A=AN[a.n];if(A?.mapa){const m=A.mapa({...C,arg:a.arg,prev:a.prev,ts:T-a.s0,ta:T-a.a0});if(m){if(m.cam)cam=m.cam;for(const w in m)if(w!='cam')o[w]=m[w]}}}C.cam=cam;C.o=o;N.setBase([esc,0,0,esc,esc*sx,esc*sy]);ses(x);N.mapa(x,cam,o)}
 else{const n=e.bg.slice(3),im=FO[n];mundo(x,.86);if(im){const k=Math.max(1980/im.width,1114/im.height);x.drawImage(im,960-im.width*k/2,540-im.height*k/2,im.width*k,im.height*k)}else fondoProv(x,n)}
 C.scr=w=>N.pr(cam,w);
 ses(x);let v=x.createRadialGradient(960,520,460,960,540,1200);v.addColorStop(0,'rgba(12,8,40,0)');v.addColorStop(1,mp?'rgba(12,8,40,.40)':'rgba(12,8,40,.26)');x.fillStyle=v;x.fillRect(-60,-60,2040,1200);
 const FXS=e.ac==11&&e.bg.includes('snow')&&!p.fx.includes('snow')?[...p.fx,'snow']:p.fx;const fx=z=>{for(const n of FXS){const F=FX[n];if(F&&F.z==z){x.save();ses(x);F.f(x,{t,d,u:C.u,T,f:Math.round(T*60),cam:cam||{x:0,y:0,z:20}});x.restore()}}};
 const capa=m=>{for(const a of p.an){const A=AN[a.n];if(!A){continue}const f=A[m];if(f){x.save();if(m=='fs')ses(x);else mundo(x);f.call(A,x,{...C,arg:a.arg,prev:a.prev,ts:T-a.s0,ta:T-a.a0});x.restore()}}};
 fx('fondo');capa('f0');
 const sp=e.p[p.l.sp]?p.l.sp:null;const B=V.map(k=>{const q=bolaDe(p,k,T,t,d);VIVAS[k]=q;return q});
 for(const a of p.an){const A=AN[a.n];if(A?.mueve)A.mueve(VIVAS,{...C,arg:a.arg,prev:a.prev,ts:T-a.s0,ta:T-a.a0})}
 B.sort((a,b)=>a.r-b.r);for(const q of B){if(q.oculta)continue;const k=q.c,ob=k==sp?p.otro:sp;let mi=null;if(ob&&e.p[ob]&&VIVAS[ob]){const o2=VIVAS[ob];mi=[clamp((o2.x-q.x)/500,-1,1),clamp((o2.y-q.y)/420,-.6,.6)]}if(q.mira)mi=q.mira;
  q.cara=actua(q.seq||p.cara[k],t,d,T,q.hb,mi,k.charCodeAt(0)*3+k.charCodeAt(1),p.rap?.[k]);mundo(x);if(AN[q.skin]?.bola)AN[q.skin].bola(x,q,C);else if(k=='li'&&AN.estatua?.bola)AN.estatua.bola(x,q,C);else N.bola(x,q)}
 mundo(x);capa('f1');fx('frente');capa('fs');
 // letrero
 const q=CAP.find(q=>T>=q.a-.02&&T<q.e);if(q&&!p.an.some(a=>a.n=='final')){const nar=q.l.sp=='N',gr=/shout|scream|heroic/.test(q.l.tx);let z=nar?62:gr?96:72;const k=lerp(.82,1,back(seg(T,q.a-.02,q.a+.12)));x.setTransform(esc,0,0,esc,esc*sx*.4,esc*sy*.4);x.font=`${z}px M9`;const w=x.measureText(q.s).width;if(w>1700)z*=1700/w;N.txt(x,q.s,960,gr?975:1000,z*k,{sw:.24,rot:gr?-.03:0,fill:nar?'#fff':'#fff'})}}
