// ESCENA de papel: fondos recortados, bolas con manos, India deformable
import fs from 'fs';import path from 'path';import {fileURLToPath,pathToFileURL} from 'url';
import * as N from './nucleo.mjs';import * as P from './papel.mjs';import {F,goma,islas,TR,band} from './formas.mjs';import {LIN,ESC} from './guion.mjs';import {actua,pintaCara} from './cara.mjs';import {hat} from './gorros.mjs';
const{clamp,lerp,seg,eo,eio,back,rnd,INK}=N;const D=path.dirname(fileURLToPath(import.meta.url))+'/';
export const AN={};
Object.assign(N.PIEL,{in:'#ff9f45',pk:'#2b8a55',bd:'#1f8f60',np:'#d8405c',lk:'#e6a52e',bt:'#f29a2e',br:'#35a853',jp:'#f4f4f8',mg:'#e8606a',eg:'#d8404a',er:'#ff9db5',an:'#ffe09a',mx:'#3a9a66'});
let LT=null;if(fs.existsSync(D+'linea.json')&&!process.env.SINAUDIO)LT=JSON.parse(fs.readFileSync(D+'linea.json'));
if(!LT){let t=.2;const L=LIN.map(l=>{const w=l.cap.split(/\s+/),n=w.length,d=.35+n*.31,s0=t-.2,t0=t;t+=d+.2;return{id:l.id,t0,t1:t0+d,s0,s1:t-.2,w:w.map((z,i)=>[z,t0+i*d/n,t0+(i+1)*d/n])}});LT={dur:t,L}}
export const DUR=LT.dur,LINEA=LT;
const parse=s=>{const P={k:'w',z:0,foco:null,f:{},m:{},in:{},an:[],fx:[],fo:null};for(let q of s.split(';')){q=q.trim();if(!q)continue;let m;
 if(q=='w'||q=='2'||q=='c')P.k=q;else if(q=='z')P.z=1;else if(m=q.match(/^c:(\w\w)$/)){P.k='c';P.foco=m[1]}else if(m=q.match(/^in=(\w+)$/))P.fo=m[1];
 else if(q[0]=='*'){m=q.match(/^\*(\w+)(?::([\w.]+))?/);P.an.push({n:m[1],arg:m[2]||''})}else if(q[0]=='~')P.fx.push(q.slice(1));
 else if(m=q.match(/^(\w\w)<(\w)$/))P.in[m[1]]=m[2];
 else if(m=q.match(/^(\w\w)(?::([\w>]+))?(?:!([\w!]+))?$/)){if(m[2])P.f[m[1]]=m[2].split('>');if(m[3])P.m[m[1]]=m[3].split('!')}
 else throw Error('plano? '+q+' en '+s)}return P};
export const PL=[];for(const l of LIN){const T=LT.L[l.id],n=l.sh.length,co=[T.s0];for(let i=1;i<n;i++)co.push(lerp(T.s0,Math.min(T.s1,T.t1+.3),i/n));co.push(T.s1);l.sh.forEach((s,i)=>PL.push({...parse(s),l,T,i,e:ESC[l.e],t0:co[i],t1:co[i+1]}))}
PL.at(-1).t1=DUR;{let fo='bola',t=-9;for(const p of PL){p.foA=fo;if(p.fo&&p.fo!=fo){fo=p.fo;t=p.t0;p.puf=!/^(cone2|cone3|pizzam|tablas|nada)$/.test(fo)&&fo!='cone'||p.fo=='cone'&&!/cone/.test(p.foA);if(fo=='pizzam'||p.foA==fo)p.puf=false}p.fo=fo;p.tf=t}
 for(const p of PL)if(p.l.id>=5&&p.l.id<LIN.find(l=>/Where is India/.test(l.cap)).id){p.fo='bola';p.puf=false}}
for(const e of ESC){const q=PL.filter(p=>p.e==e),ca={},vis={},an={};for(const k in e.p){ca[k]=[e.p[k].e];vis[k]=!q.some(p=>p.in[k])}let prev=null;e.pl=q;e.t0=q[0].t0;
 q.forEach((p,i)=>{p.vis={};p.cara={};p.ent={};p.rap={};for(const k in e.p){if(p.in[k]){vis[k]=true;p.ent[k]=p.in[k]}p.vis[k]=vis[k];if(p.f[k]){p.rap[k]=p.f[k].length<2;p.cara[k]=p.f[k].length>1?p.f[k]:[...new Set([ca[k].at(-1),...p.f[k]])].slice(-2);ca[k]=p.f[k]}else p.cara[k]=[ca[k].at(-1)]}
  for(const a of p.an){const z=an[a.n],sig=z&&prev&&prev.an.some(b=>b.n==a.n);a.s0=sig?z.s0:p.t0;a.a0=sig&&z.arg==a.arg?z.a0:p.t0;a.prev=sig&&z.arg!=a.arg?z.arg:null;an[a.n]={s0:a.s0,a0:a.a0,arg:a.arg};let f=p.t1;for(let j=i+1;j<q.length&&q[j].an.some(b=>b.n==a.n&&b.arg==a.arg);j++)f=q[j].t1;a.a1=f}
  const sp=p.l.sp,ot=Object.keys(e.p).filter(k=>k!=sp&&p.vis[k]);let o=null;for(let j=i-1;j>=0&&!o;j--)if(ot.includes(q[j].l.sp))o=q[j].l.sp;for(let j=i+1;j<q.length&&!o;j++)if(ot.includes(q[j].l.sp))o=q[j].l.sp;p.otro=o||(ot.includes('in')?'in':ot[0])||null;prev=p})}
PL.forEach((p,i)=>{p.n=i});
const CAP=[];for(const l of LIN){const T=LT.L[l.id],w=T.w.filter(z=>z[0].replace(/[.…]+/g,''));let g=[];const fin=()=>{if(g.length)CAP.push({l,s:g.map(z=>z[0].replace(/^\.\.\.\s*/,'')).join(' ').toUpperCase(),a:g[0][1],b:g.at(-1)[2]});g=[]};for(let i=0;i<w.length;i++){g.push(w[i]);const len=g.map(z=>z[0]).join(' ').length,nx=w[i+1]?w[i+1][0].length:0;if(/[.!?,:]$/.test(w[i][0])||g.length>=5||len+nx>22)fin()}fin()}
CAP.forEach((q,i)=>{const n=CAP[i+1];q.e=Math.min(n?n.a:DUR,LT.L[q.l.id].s1,q.b+.45)});
export const hab=(l,t)=>{const T=LT.L[l.id];for(const w of T.w)if(t>=w[1]&&t<w[2]+.05)return Math.sin(Math.PI*clamp((t-w[1])/Math.max(.09,w[2]-w[1])));return 0};
// ---- bolas
const BOL={};export const SUELO=850;
const XH={jp(x,r,T){x.fillStyle='#fff';const p=P.suave([[-.97,-.5],[0,-.72],[.97,-.5],[.99,-.3],[0,-.52],[-.99,-.3]],true,5);P.pol(x,p.map(a=>[a[0]*r,a[1]*r]),'#fff',{lw:r*.06});P.pol(x,P.elip(0,-.62*r,.11*r,.11*r,14),'#e8404a',{lw:0});for(const a of[0,.28])P.linea(x,[[.95*r,-.42*r],[(1.25+a*.2+Math.sin(T*5+a)*.05)*r,(-.55+a)*r]],{w:r*.1,c:INK}),P.linea(x,[[.95*r,-.42*r],[(1.25+a*.2+Math.sin(T*5+a)*.05)*r,(-.55+a)*r]],{w:r*.05,c:'#fff'})},
 np(x,r){const p=P.suave([[-.62,-.66],[-.5,-1.18],[.1,-1.34],[.6,-1.1],[.66,-.66],[0,-.86]],true,5).map(a=>[a[0]*r,a[1]*r]);P.pol(x,p,'#e8808f',{lw:r*.065});x.save();x.clip(P.pth(p));for(let i=0;i<7;i++)for(let j=0;j<4;j++)P.pol(x,[[-.6+i*.2,-1.2+j*.16],[-.52+i*.2,-1.28+j*.16],[-.44+i*.2,-1.2+j*.16],[-.52+i*.2,-1.12+j*.16]].map(a=>[a[0]*r,a[1]*r]),(i+j)%2?'#fff3dc':'#4b5fb5',{lw:0});x.restore()},
 pk(x,r){gorra(x,r,'#fffdf4','#2b8a55')},br(x,r){gorra(x,r,'#ffd83a','#2f6fc0')},
 bd(x,r){const p=P.suave([[-.95,-.5],[0,-.78],[.95,-.5],[.9,-.3],[0,-.56],[-.9,-.3]],true,5).map(a=>[a[0]*r,a[1]*r]);P.pol(x,p,'#e8505b',{lw:r*.06});for(let i=-3;i<4;i++)P.linea(x,[[i*.24*r,(-.74+Math.abs(i)*.05)*r],[i*.25*r,(-.54+Math.abs(i)*.045)*r]],{w:r*.035,c:'#fff'})},
 lk(x,r){P.pol(x,P.elip(0,-.72*r,1.0*r,.2*r,30),'#fffdf4',{lw:r*.06});P.pol(x,P.suave([[-.6,-.74],[-.5,-1.16],[0,-1.26],[.5,-1.16],[.6,-.74],[0,-.64]],true,5).map(a=>[a[0]*r,a[1]*r]),'#fffdf4',{lw:r*.06});P.linea(x,[[-.57*r,-.84*r],[0,-.76*r],[.57*r,-.84*r]],{w:r*.1,c:'#33489a'})},
 bt(x,r){P.pol(x,P.suave([[-.1,-.85],[-.34,-1.15],[-.1,-1.28],[0,-1.05],[.1,-1.28],[.34,-1.15],[.1,-.85]],true,5).map(a=>[a[0]*r,a[1]*r]),'#ffd23f',{lw:r*.06})},
 mg(x,r){hat(x,'paja','mg',r,0)},
 eg(x,r){for(const L of[-1,1])P.pol(x,[[L*.55,-.86],[L*1.12,-.3],[L*1.2,.5],[L*.86,.52],[L*.8,-.2]].map(a=>[a[0]*r,a[1]*r]),'#3f63b8',{lw:r*.06});const p=P.suave([[-.95,-.42],[-.7,-.98],[0,-1.16],[.7,-.98],[.95,-.42],[0,-.64]],true,5).map(a=>[a[0]*r,a[1]*r]);P.pol(x,p,'#ffd23f',{lw:r*.065});x.save();x.clip(P.pth(p));for(let i=-4;i<5;i++)P.linea(x,[[i*.22*r,-1.2*r],[i*.3*r,-.3*r]],{w:r*.085,c:'#3f63b8'});x.restore();P.linea(x,p,{w:r*.065,cerr:true})}};
function gorra(x,r,c,v){P.pol(x,P.suave([[-.78,-.55],[-.66,-1.05],[0,-1.24],[.66,-1.05],[.78,-.55],[0,-.72]],true,5).map(a=>[a[0]*r,a[1]*r]),c,{lw:r*.065});P.pol(x,P.suave([[.1,-.7],[.78,-.6],[1.3,-.5],[1.22,-.36],[.7,-.44],[.1,-.56]],true,5).map(a=>[a[0]*r,a[1]*r]),v,{lw:r*.06});P.pol(x,P.elip(0,-1.22*r,.08*r,.06*r,10),v,{lw:r*.04})}
export const altura=(k,f)=>k=='in'&&F[f]?F[f].al||1.05:k=='er'?1.4:1.12;
const PAPB={};
/** dibuja cualquier personaje. q={c,x,y,r,rot,sx,sy,forma,cara(actuada),hat,talla,seq,mv,hb,sinmanos,piv:'centro',al,som} */
export function pers(x,q,T,t=9,d=9){const r=q.r,b=P.boil(T+q.x*.01);x.save();x.globalAlpha*=q.al??1;x.translate(q.x,q.y);if(q.som!==false&&!(q.c=='in'&&q.forma=='nada')){x.save();x.globalAlpha*=.24;x.fillStyle='#2a1a55';x.beginPath();x.ellipse(r*.07,r*.95,r*.98*(q.sx||1)*(q.c=='er'?.85:1),r*.14,0,0,7);x.fill();x.restore()}
 if(q.cen){x.rotate(q.rot||0);x.scale(q.sx||1,q.sy||1)}else{x.translate(0,r*.95);x.rotate(q.rot||0);x.scale(q.sx||1,q.sy||1);x.translate(0,-r*.95)}
 const ca=(a,bb,z)=>{x.save();x.translate(a,bb);pintaCara(x,z,q.cara,{piel:N.PIEL[q.c],fino:z<60});x.restore()};
 const f=q.c=='in'&&q.forma&&q.forma!='bola'?F[q.forma]:null;
 if(f){f.f(x,r,{T,b,cara:ca,tf:q.tf,...(q.op||{})});if(f.manos&&!q.sinmanos)P.manos(x,q,t,d,T,N.PIEL.in,q.rap)}
 else if(q.c=='er'){goma(x,r,{T,b,cara:ca,talla:q.talla??1,ceja:clamp(q.cara.bt,-1,1)});if((q.talla??1)>.5&&!q.sinmanos){x.save();x.scale(.82,1);P.manos(x,q,t,d,T,N.PIEL.er,q.rap);x.restore()}}
 else if(q.c=='an'){islas(x,r,{T,b,cara:ca,mar:q.mar})}
 else{const c=BOL[q.c];if(c){const k=r/c.R;x.drawImage(c,-c.S/2*k,-c.S/2*k,c.S*k,c.S*k);x.save();N.forma(x,r*.96);x.clip();P.raya(x,[-r,-r,r,r],'#ffffff',{s:b+3,paso:r*.1,al:.20,w:r*.026});P.raya(x,[-r,-r,r,r],'#3a2460',{s:b+9,paso:r*.17,al:.07,w:r*.03});x.restore();if(q.rojo){x.save();N.forma(x,r*.97);x.clip();x.globalAlpha*=q.rojo*.75;x.fillStyle='#ff2a1f';x.fillRect(-r*1.2,r-(2*r)*q.rojo*1.1,r*2.4,r*3);x.restore()}}ca(0,0,r);if(q.hat!='-'){if(XH[q.c]&&!q.hat)XH[q.c](x,r,T);else hat(x,q.hat,q.c,r,T)}if(!q.sinmanos)P.manos(x,q,t,d,T,N.PIEL[q.c]||'#ddd',q.rap)}
 x.restore()}
export async function precarga(ps){const B=new Set(['in','us','gb','it','fr','de']);for(const p of ps){for(const k in p.e.p)if(k!='er'&&k!='an')B.add(k);for(const a of p.an)for(const b of AN[a.n]?.bolas||[])B.add(b)}for(const b of B)if(!BOL[b])BOL[b]=await N.cargaBola(b)}
// ---- encuadre
const Yb=b=>SUELO-b.r*.95;
export function encuadre(p,t){const e=p.e,d=p.t1-p.t0,uu=clamp(t/d),sp=p.foco||(e.p[p.l.sp]?p.l.sp:null),V=Object.keys(e.p).filter(k=>p.vis[k]);let X=960,Y=540,z=1;const al=k=>altura(k,p.fo);
 const A=p.an.map(a=>AN[a.n]).find(a=>a&&a.cam);const q=A&&A.cam({p,e,k:p.k,t,d,u:uu,arg:p.an.find(a=>AN[a.n]==A).arg,pos:k=>e.p[k]&&{x:e.p[k].x,y:Yb(e.p[k]),r:e.p[k].r}});
 if(q){X=q.x??960;Y=q.y??540;z=q.z??1}
 else if(p.k=='c'&&sp){const b=e.p[sp],rs=(p.an.length?250:288)*2.05/(al(sp)+.95);z=clamp(rs/b.r,1,2.3);X=b.x+(b.x<930?1:b.x>990?-1:0)*(p.an.length?330:170)/z*.9;Y=SUELO-372/z}
 else if(p.k=='2'&&sp&&p.otro&&V.length>1){const a=e.p[sp],b=e.p[p.otro],x0=Math.min(a.x-a.r*1.6,b.x-b.r*1.6),x1=Math.max(a.x+a.r*1.6,b.x+b.r*1.6);z=clamp(1780/(x1-x0),1,1.3);X=(x0+x1)/2;Y=SUELO-352/z}
 else if(p.k=='w'&&V.length){const x0=Math.min(...V.map(k=>e.p[k].x-e.p[k].r*1.6)),x1=Math.max(...V.map(k=>e.p[k].x+e.p[k].r*1.6));z=clamp(1860/(x1-x0),1,V.length==1?1.1:1.08);X=z>1?(x0+x1)/2:960;Y=540+(z-1)*300;
  if(V.length>3&&sp&&p.vis[sp]&&!p.an.length){const b=e.p[sp],q=eio(seg(t,.05,.6)),Z=clamp(215/b.r,1.12,1.3);z=lerp(z,Z,q);X=lerp(X,b.x+(960-b.x)*.5,q);Y=lerp(Y,SUELO-360/Z,q)}}
 if(q?.fija)return{x:X,y:Y,z};
 const en=1-eo(seg(t,0,.22));z*=1+.03*en+(p.z?.2*eio(uu):.045*uu);X+=Math.sin(p.t0*3+t*.8)*6;Y+=Math.cos(p.t0*2+t*.95)*4;
 const m=960/z,n=540/z;X=clamp(X,m-190,2110-m);Y=clamp(Y,n-120,1200-n);return{x:X,y:Y,z}}
const PERS={us:[.03,1.5,.085,.02],it:[.055,2.3,.095,.022],fr:[.03,.8,.03,.008],gb:[.01,.9,.032,.006],de:[.006,.7,.026,.004],ca:[.03,1.3,.07,.018],mx:[.045,1.7,.085,.02],au:[.03,1.3,.07,.016],br:[.06,2.5,.1,.03],jp:[.008,.8,.03,.006],ch:[.01,.7,.03,.006],er:[.012,.7,.04,.004],an:[.03,2.4,.09,.03],in:[.035,1.6,.09,.02],pk:[.035,1.6,.08,.02],bd:[.04,1.8,.08,.02],np:[.02,1.2,.05,.01],bt:[.04,2,.08,.025],lk:[.03,1.4,.06,.014]};
const TALLA=p=>p.e.ac>=8||p.an.some(a=>a.n=='ermini')?.3:1;
function bolaDe(p,k,T,t,d){const b=p.e.p[k],[sw,ve,bo,re]=PERS[k]||PERS.us,ph=(k.charCodeAt(0)*7+k.charCodeAt(1)*3)%6.28,hb=p.l.sp==k?hab(p.l,T):0;let X=b.x,y=Yb(b),sx=1,sy=1,rot=Math.sin(T*ve+ph)*sw;const r=b.r,ul=p.cara[k].at(-1);
 if(ul=='sleep'){const q=Math.sin(T*1.7+ph);sy+=.022*q;sx-=.012*q;rot=.035+.012*q}else{const q=Math.sin(T*2.2*ve*.8+ph);y-=Math.max(0,q)*r*re;sy+=q*.012}
 if(hb){y-=hb*r*bo;sy+=hb*bo*.75;sx-=hb*bo*.4;rot+=Math.sin(T*5.3+ph)*bo*.35}
 const n=p.cara[k].length;for(let i=1;i<n;i++){const q=(t-(p.rap[k]?.1:Math.max(.5,d)*(.12+.76*i/n)))/.24;if(q>0&&q<1){const s=Math.sin(q*Math.PI);sy+=.07*s*(q<.35?-1:1);sx-=.05*s*(q<.35?-1:1);if(['shock','scared','laugh'].includes(p.cara[k][i]))y-=s*r*.11}}
 const en=p.ent[k];if(en){const q=seg(t,.02,.46);if(en=='l')X=lerp(-r*2-300,X,back(q)),rot+=(1-q)*-.4;if(en=='r')X=lerp(1920+r*2+300,X,back(q)),rot+=(1-q)*.4;if(en=='u')y=lerp(1080+r*3,y,back(q))}
 if(t<.4&&p==p.e.pl[0]&&!en){const q=back(seg(t,.03,.33));sy*=.8+.2*q;sx*=1.1-.1*q}
 let cen=false;for(const a of p.m[k]||[]){if(a=='hop'){const q=Math.abs(Math.sin(T*7.4+ph));y-=q*r*.24;sy*=.92+.12*q;sx*=1.07-.1*q}if(a=='shake'){X+=Math.sin(T*58+ph)*r*.024;y+=Math.cos(T*49)*r*.014}if(a=='shiver')X+=Math.sin(T*64+ph)*r*.014;if(a=='look'){const q=Math.sin(t*3);X+=q*r*.12;rot+=q*.1}if(a=='jump'){const q=seg(t,.05,.5);y-=Math.sin(q*Math.PI)*r*.6}if(a=='nod')rot+=Math.sin(t*6)*.13*Math.max(0,1-t*.3)}
 const q={c:k,x:X,y,r,rot,sx,sy,cen,hb,ph,forma:p.fo,tf:T-p.tf,talla:k=='er'?TALLA(p):1,mv:p.m[k]||[],seq:p.cara[k],rap:p.rap[k]};const o=p.e.p[k==p.l.sp?p.otro:(p.e.p[p.l.sp]?p.l.sp:p.otro)];q.lado=o&&o.x<b.x?-1:1;
 if(k=='in'&&p.puf){const z=seg(t,.1,.42),e=.2+.8*back(z);q.sx*=e;q.sy*=e;if(z<=0)q.forma=p.foA}
 return q}
function puf(x,a,b,r,t,sem=1){if(t>.75)return;const q=eo(seg(t,0,.3)),f=1-seg(t,.28,.72),R=rnd(sem);x.save();x.globalAlpha*=f;for(let i=0;i<13;i++){const g=i/13*6.28+R()*.3,l=r*(.35+.95*q)*(.8+R()*.35),z=r*(.3+R()*.24)*(.5+.6*q);P.pol(x,P.elip(a+Math.cos(g)*l,b+Math.sin(g)*l*.85,z,z,14),['#fffdf6','#ffe9c9','#e3edfb'][i%3],{s:i,lw:7,paso:20})}P.pol(x,P.elip(a,b,r*.95*q,r*.85*q,20),'#fffdf6',{lw:0});x.restore();x.save();x.globalAlpha*=f;for(let i=0;i<16;i++){const g=R()*6.28,l=r*(1+1.7*eo(seg(t,0,.6))*(.5+R()*.6));P.linea(x,[[a+Math.cos(g)*l,b+Math.sin(g)*l],[a+Math.cos(g)*(l+24),b+Math.sin(g)*(l+24)]],{w:11,c:[P.C.ro,P.C.am,P.C.az,P.C.ve,P.C.na][i%5]})}x.restore();const z=back(seg(t,.05,.25));if(t<.7)P.escrito(x,'POOF!',a+r*.95,b-r*1.15,r*.62*z,{c:P.C.am,bor:INK,rot:-.13,al:'center'})}
// ---- mesa
const MESA={};const TROZ=(key,mk)=>MESA[key]??=(()=>{const m=mk(),w=m.width,h=m.height,cv=createC(2560,420),x=cv.getContext('2d');for(let j=0;j<420;j++){const q=j/419,W=lerp(1500,2420,q),sy=Math.pow(q,1.12)*(h-2);x.drawImage(m,0,sy,w,Math.max(1,h/420*1.3),1280-W/2,j,W,1.6)}return cv})();const createC=(w,h)=>N.createCanvas(w,h);
export const MCAM={x:80,y:-9,z:13};
function mesaMapa(roto){return TROZ('m'+!!roto,()=>{const m=createC(1700,720),x=m.getContext('2d');x.drawImage(P.mapaPapel(1700,720,MCAM,{}),0,0);if(roto)P.hueco(x,1700,720,MCAM,{});x.lineWidth=18;x.strokeStyle='#fffdf6';x.strokeRect(9,9,1682,702);return m})}
const CU={};function aula(x){P.hojaLineas(x,-320,-240,2560,1700,{base:'#8fd0c4',li:'rgba(255,255,255,.25)',margen:false});P.raya(x,[-320,-240,2240,900],'#fff',{s:3,paso:30,al:.18,w:10});
 P.pol(x,P.rect(560,90,800,400,10),'#b57b42',{s:2,som:1,lw:9});P.pol(x,P.rect(590,118,740,344),'#3d6b57',{s:5,lw:7,luz:.1,paso:26});const t={w:7,c:'rgba(255,255,255,.75)'};P.linea(x,P.elip(760,290,90),{...t,cerr:true});P.linea(x,P.elip(760,290,90,30),{...t,cerr:true});P.linea(x,P.elip(760,290,34,90),{...t,cerr:true});P.escrito(x,'MAP DAY',1090,210,76,{c:'#ffe9a6'});P.escrito(x,'do not touch!',1090,310,48,{c:'#ffffff'});P.linea(x,[[930,370],[1000,350],[1080,380],[1160,350],[1250,372]],{...t,c:'#ff9eb0'});
 P.pol(x,P.rect(60,110,330,24,4),P.C.ma,{lw:7});let a=78;for(const[w,h,c]of[[38,150,P.C.ro],[30,128,P.C.am],[46,160,P.C.az],[34,140,P.C.ve],[40,152,P.C.mo],[30,120,P.C.na],[40,146,P.C.rs]]){P.pol(x,P.rect(a,110-h*.6,w,h*.6),c,{s:a,lw:6});a+=w+2}P.pol(x,P.rect(70,250,300,330,8),'#fffdf6',{lw:8,som:1});for(const[q,c]of[[0,P.C.ce],[1,'#d5f0ff']])P.pol(x,P.rect(84+q*142,264,130,302),c,{s:q+3,lw:6});P.pol(x,P.elip(290,330,30,30,16),P.C.am,{lw:5});
 P.pol(x,P.elip(1640,250,110,110,30),'#fff',{lw:10,som:1});for(let i=0;i<12;i++){const g=i*Math.PI/6;P.linea(x,[[1640+Math.cos(g)*86,250+Math.sin(g)*86],[1640+Math.cos(g)*98,250+Math.sin(g)*98]],{w:7})}for(let i=0;i<13;i++){const u=-300+i*200;P.pol(x,[[u,-40],[u+150,-40],[u+75,62]],[P.C.ro,P.C.am,P.C.az,P.C.ve,P.C.rs][i%5],{s:i,lw:6})}P.capa(x,[[-320,640],[2240,640]],1500,'#e7bd85',{s:3,ras:3})}
function fondo(x,p,T,cm,esc,ses){const[tipo,n]=p.e.bg.split(':');const mundo=(k,f)=>{const z=1+(cm.z-1)*k,X=lerp(960,cm.x,k),Y=lerp(540,cm.y,k);x.setTransform(esc*z,0,0,esc*z,esc*(960-X*z)+ses[0]*esc,esc*(540-Y*z)+ses[1]*esc);f()};
 if(tipo=='mapa')return;const fs=tipo=='mesa'?[[.7,aula]]:[[.45,P.FON[n].c],[.7,P.FON[n].m],[1,P.FON[n].s]];const key=p.e.bg.replace(/mesa:.*/,'mesa')+esc.toFixed(2);if(!CU[key]){const ks=Object.keys(CU);if(ks.length>1)delete CU[ks[0]];CU[key]=fs.map(([k,f],i)=>{const e=Math.max(.34,esc*.95),cv=createC(Math.round(2560*e),Math.round(1640*e)),c=cv.getContext('2d');c.setTransform(e,0,0,e,320*e,240*e);f(c);return cv})}
 const v=p.an.some(a=>/^(sol|nevera)$/.test(a.n))?null:P.FON[n]?.v;fs.forEach(([k,f],i)=>{mundo(k,()=>{x.drawImage(CU[key][i],-320,-240,2560,1640);if(i==0){if(v&&tipo!='mesa'){x.save();v(x,T);x.restore()}if(tipo=='mesa'){const s=T*6;for(const[g,l,w]of[[T*.1-1.2,52,11],[Math.floor(T)*Math.PI/30-Math.PI/2,78,7]])P.linea(x,[[1640,250],[1640+Math.cos(g)*l,250+Math.sin(g)*l]],{w,c:w<9?P.C.ro:INK})}}})});mundo(1,()=>{})}
// ---- pintar
let VIVAS={};export const PIN={};
export function pinta(x,T,esc){const p=PL.find(q=>T<q.t1)||PL.at(-1),t=T-p.t0,d=p.t1-p.t0,e=p.e,[tipo,sub]=e.bg.split(':'),cm=encuadre(p,t);
 let sx=0,sy=0;const sh=p.fx.includes('burst')?16*Math.exp(-t*4.5):p.puf?9*Math.exp(-t*5):0;if(sh){sx=Math.sin(T*71)*sh;sy=Math.cos(T*83)*sh}
 const ses=()=>x.setTransform(esc,0,0,esc,sx*esc,sy*esc),mundo=(k=1)=>{const z=1+(cm.z-1)*k,X=lerp(960,cm.x,k),Y=lerp(540,cm.y,k);x.setTransform(esc*z,0,0,esc*z,esc*(960-X*z+sx),esc*(540-Y*z+sy))};
 const V=Object.keys(e.p).filter(k=>p.vis[k]);VIVAS={};
 const act=(o)=>actua(o.seq||[o.e||'neutral'],o.tt??t,o.dd??d,T,o.hab||0,o.mira||null,o.sem??(o.c.charCodeAt(0)+Math.round(o.sx0??o.r)),o.rap);
 const C={t,d,u:clamp(t/d),T,p,e,cm,N,P,esc,SUELO,hb:p.l.sp&&hab(p.l,T),pos:k=>VIVAS[k]||(e.p[k]&&{x:e.p[k].x,y:Yb(e.p[k]),r:e.p[k].r}),bola:(x,o)=>pers(x,{seq:[o.e||'neutral'],hb:o.hab||0,ph:o.x*.01,...o,cara:act(o)},T,o.tt??t,o.dd??d),puf:(a,b,r,tt,s)=>puf(x,a,b,r,tt,s),mesaMapa,ses,mundo};
 x.setTransform(1,0,0,1,0,0);x.fillStyle='#fdfaf0';x.fillRect(0,0,1920*esc+2,1080*esc+2);fondo(x,p,T,cm,esc,[sx,sy]);
 const capa=m=>{for(const a of p.an){const A=AN[a.n];if(!A){if(process.env.ESTRICTO)throw Error('falta '+a.n);continue}const f=A[m];if(f){x.save();m=='fs'?ses():mundo();f.call(A,x,{...C,arg:a.arg,prev:a.prev,ts:T-a.s0,ta:T-a.a0,da:a.a1-a.a0});x.restore()}}};
 capa('f0');const sp=e.p[p.l.sp]?p.l.sp:null;const B=V.map(k=>{const q=bolaDe(p,k,T,t,d);VIVAS[k]=q;return q});
 for(const a of p.an){const A=AN[a.n];if(A?.mueve)A.mueve(VIVAS,{...C,arg:a.arg,prev:a.prev,ts:T-a.s0,ta:T-a.a0,da:a.a1-a.a0})}
 if(VIVAS.in&&VIVAS.in.forma=='nada')VIVAS.in.z=-1;B.sort((a,b)=>(a.z||0)-(b.z||0)||a.r-b.r);const soloAn=p.an.some(a=>AN[a.n]?.tapa&&AN[a.n].tapa(a.arg));
 if(!soloAn)for(const q of B){if(q.oculta)continue;const k=q.c,ob=k==sp?p.otro:sp;let mi=null;if(ob&&VIVAS[ob]){const o2=VIVAS[ob];mi=[clamp((o2.x-q.x)/500,-1,1),clamp((o2.y-q.y)/420,-.6,.6)]}if(q.mira)mi=q.mira;q.cara=actua(q.seq2||p.cara[k],t,d,T,q.hb,mi,k.charCodeAt(0)*3+k.charCodeAt(1),p.rap[k]);mundo();pers(x,q,T,t,d)}
 if(p.puf&&VIVAS.in&&!soloAn){mundo();puf(x,VIVAS.in.x,VIVAS.in.y,VIVAS.in.r,t,p.n)}
 if(tipo=='mesa'&&!soloAn){mundo();const m=mesaMapa(sub=='roto'||p.an.some(a=>a.n=='barrido'&&/sentado|fin/.test(a.arg)));x.save();x.shadowColor='rgba(40,20,60,.35)';x.shadowBlur=24;x.shadowOffsetY=-6;x.fillStyle='#b57b42';x.fillRect(-400,792,2720,500);x.restore();P.raya(x,[-400,800,2320,1290],'#5c3510',{s:5,ang:.01,paso:34,al:.3,w:6});P.linea(x,[[-400,792],[2320,792]],{w:9});x.drawImage(m,-340,806,2600,330)}
 mundo();capa('f1');
 if(p.fx.includes('speed')){ses();x.save();x.globalAlpha=.5;const r=rnd(Math.floor(T*24));for(let i=0;i<20;i++){const g=r()*6.28,l=640+r()*240;P.linea(x,[[960+Math.cos(g)*l*1.25,540+Math.sin(g)*l],[960+Math.cos(g)*l*1.9,540+Math.sin(g)*l*1.6]],{w:6+r()*9,c:'#ffffff',tem:0})}x.restore()}
 if(p.fx.includes('dark')){ses();const v=x.createRadialGradient(960,520,300,960,540,1100);v.addColorStop(0,'rgba(20,12,60,0)');v.addColorStop(1,'rgba(20,12,60,.55)');x.save();x.globalAlpha=eo(seg(t,0,.5));x.fillStyle=v;x.fillRect(-60,-60,2040,1200);x.restore()}
 ses();capa('fs');
 // pasar pagina al cambiar de escena
 const te=T-e.t0;if(te<.3&&e.n>0){ses();const q=eio(seg(te,-.03,.3));x.save();x.translate(-q*2300,-q*90);x.rotate(-q*.09);x.shadowColor='rgba(30,18,60,.5)';x.shadowBlur=50;x.shadowOffsetX=18;P.hojaLineas(x,-120,-160,2200,1420,{base:['#fff6d8','#e6f4ff','#ffe9ee','#eafbe4'][e.n%4]});x.restore();for(let i=0;i<9;i++){x.fillStyle='rgba(60,50,90,.25)';x.beginPath();x.arc(2040-q*2300,60+i*125,17,0,7);x.fill()}}
 const q=CAP.find(q=>T>=q.a-.02&&T<q.e);if(q){const nar=q.l.sp=='N',gr=/shout|scream|violent|trailer|triumph/.test(q.l.tx);let z=nar?64:gr?92:70;const k=lerp(.82,1,back(seg(T,q.a-.02,q.a+.12)));x.setTransform(esc,0,0,esc,esc*sx*.4,esc*sy*.4);x.font=`${z}px M9`;const w=x.measureText(q.s).width;if(w>1700)z*=1700/w;N.txt(x,q.s,960,gr?985:1005,z*k,{sw:.25,rot:gr?-.025:0,fill:nar?'#ffd93b':'#fff'})}}
for(const f of fs.readdirSync(D+'anim').filter(f=>f.endsWith('.mjs')).sort()){const m=await import(pathToFileURL(D+'anim/'+f).href);Object.assign(AN,m.default)}
