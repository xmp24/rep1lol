import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
import * as N from './nucleo.mjs';import * as E from './esfera.mjs';import {actua,pintaCara} from './cara.mjs';import * as GH from './gorros2.mjs';import {prepara,pintaMundo,fondoDe} from './mundo.mjs';import {G,SU} from './gags.mjs';
const{clamp,lerp,seg,eo,eio,back,rnd,INK}=N;const D=path.dirname(fileURLToPath(import.meta.url))+'/';N.setCara(pintaCara);N.setHats(GH.hat);
Object.assign(N.PIEL,{ru:'#2a4fb0',va:'#d8b820',br:'#2f9a4f',in:'#d08a3a',cn:'#c0202c',ar:'#7fb0da',co:'#d8b01e',eg:'#b83040',ng:'#1f8f5a',id:'#c8303a',jp:'#c8b8c8',cl:'#a83038',mg:'#b85040',mc:'#c8303a',nr:'#2a3f90'});
const J=JSON.parse(fs.readFileSync(D+'lin.json')),LIN=J.L,LT=JSON.parse(fs.readFileSync(D+'linea.json'));export const DUR=LT.dur,ESC=J.S;export const LINEA=LT;
export const ORD=J.S.flatMap(s=>s.l);const sc=i=>LT.SC[i];
// ---- letreros
const CAP=[];for(const i of ORD){const T=LT.L[i];if(!T.w.length)continue;let g=[];const fin=()=>{if(g.length)CAP.push({i,s:g.map(z=>z[0]).join(' ').toUpperCase(),a:g[0][1],b:g.at(-1)[2]});g=[]};T.w.forEach((w,k)=>{g.push(w);const len=g.map(z=>z[0]).join(' ').length,nx=T.w[k+1]?T.w[k+1][0].length:0;if(/[.!?,:]$/.test(w[0])&&len>5||g.length>=5||len+nx>22)fin()});fin()}
CAP.forEach((q,k)=>{const n=CAP[k+1];q.e=Math.min(n?n.a:DUR,LT.L[q.i].s1,q.b+.5)});
export const hab=(i,t)=>{for(const w of LT.L[i].w)if(t>=w[1]&&t<w[2]+.05)return Math.sin(Math.PI*clamp((t-w[1])/Math.max(.09,w[2]-w[1])));return 0};
const FO={};const Zs={};const K={FO,hab,LT,esc:1};
async function fondo(n){if(FO[n])return;const im=await N.loadImage(fs.readFileSync(D+'fondos/'+n+'.jpg'));FO[n]=im}
export async function precarga(a,b){for(let i=0;i<J.S.length;i++){const s=J.S[i],q=sc(i);if(q.t1<a-.1||q.t0>b+.1)continue;if(s.k=='mundo'){if(!Zs[s.id]){Zs[s.id]=await prepara(s,LIN,LT)}await fondo(fondoDe(s.id));for(const c of Zs[s.id].bolas)await N.cargaBola(c);if(s.id=='t1'||s.arg.startsWith('earth'))K.tierra=await E.pack('tierra');if(s.id=='z1'){const P=await E.pack('s_mars'),L=P.P.map(c=>({k:c.k,c,t1:-9,out:1e9,a:1,sp:0,f:.1}));K.marteLleno={pk:'s_mars',P,lands:L,by:Object.fromEntries(L.map(l=>[l.k,l])),tc:1e9}}}
 else{await fondo(s.arg);for(const k in s.p)await N.cargaBola(k)}}}
// ---- escenas de suelo
const PERS={us:[.03,1.5,.085],es:[.04,1.9,.08],fr:[.03,.8,.04],gb:[.01,.9,.035],ru:[.02,.8,.05],ca:[.03,1.3,.07],mx:[.045,1.7,.085],br:[.06,2.3,.1],in:[.03,1.4,.07],cn:[.015,.8,.04],va:[.05,2.6,.1]};
const ENT={};
function suelo(x,s,q,T,esc){const L=s.l;let n=0;while(n<L.length-1&&T>=LT.L[L[n]].s1)n++;const i=L[n],l={...LIN[i],...LT.L[i]},t=T-l.s0,tv=T-l.t0,d=l.s1-l.s0;const hb=hab(i,T),sp=l.c.toLowerCase();
 // gags activos con su historia
 const A=l.fx.filter(f=>f[0]=='*').map(f=>{const[g,a='']=f.slice(1).split(':');let ts=l.s0,ta=l.s0,ts2=0;for(let k=n-1;k>=0;k--){const p=LIN[L[k]].fx.find(z=>z.slice(1).split(':')[0]==g);if(!p)break;ts=LT.L[L[k]].s0;if((p.split(':')[1]||'')==a&&ta==LT.L[L[k+1]].s0)ta=LT.L[L[k]].s0;ts2=1}return{g,a,ts:T-ts,ta:T-ta,ts2}});
 const V={};let prevF={};for(let k=0;k<=n;k++)for(const p in s.p){const z=LIN[L[k]];if(z.c.toLowerCase()==p)prevF[p]=z.f}
 const VEC={ca:'happy',va:'look',gb:'flat',us:'neutral',ru:'look',es:'happy',fr:'flat',br:'happy',cn:'smug',in:'happy',mx:'happy'};let j=0;for(const k in s.p){const[X,R]=s.p[k],pe=PERS[k]||PERS.us,ph=(k.charCodeAt(0)*7+k.charCodeAt(1))%6.28,h=k==sp?hb:0;const e0=back(seg(T,q.t0+.02+j*.08,q.t0+.34+j*.08));V[k]={c:k,x:X,y:SU-R*.95-h*R*pe[2]-Math.max(0,Math.sin(T*2.2*pe[1]+ph))*R*.02+(1-e0)*0,r:R,rot:Math.sin(T*pe[1]+ph)*pe[0]+Math.sin(T*5.3+ph)*h*.03,sx:(1-h*.03)*(1+(1-e0)*.25),sy:(1+h*.06)*(.3+.7*e0),t:T,hab:h,seq:k==sp?[l.f]:[prevF[k]=='squash'?'sad':prevF[k]||VEC[k]||'neutral']};j++}
 const C0={T,t,d,N,l,hb,esc,V,S1:q.t1};for(const a of A){const g=G[a.g];if(!g){console.error('gag?',a.g);continue}if(g.mueve)g.mueve(V,{...C0,...a,arg:a.a})}
 // camara
 let X=960,Y=540,z=1;const b=V[sp];const tipo=n==0||l.c=='N'||A.some(a=>['orbita','pantalla','corte','ciento','volcan','caen','vuelo','salto','cohetes','muro','saltan','alas'].includes(a.g)||(a.g=='grieta'&&a.a=='2')||(a.g=='siesta'&&a.a=='fuego')||(a.g=='patatas'&&a.a=='3')||(a.g=='luz'&&a.a=='2')||(a.g=='tarta'&&a.a=='muerde'))?'w':'c';
 if(tipo=='c'&&b&&!b.oculta){const s0=s.p[sp];z=clamp(232/s0[1],1.15,1.62);X=s0[0]+(960-s0[0])*.34;Y=(A.some(a=>a.g=='buceo')?SU-250-90:SU-s0[1]*.95)+s0[1]*.5-100}
 const en=1-eo(seg(t,0,.2));z*=1+.03*en+.045*clamp(t/Math.max(1,d));const mx=960/z,my=540/z;X=clamp(X,mx,1920-mx);Y=clamp(Y,my,1080-my);
 let sh=0;if(A.some(a=>a.g=='cohetes'&&a.a=='fuego'))sh=9;if(A.some(a=>a.g=='grieta'&&a.a=='2')&&t>.9)sh=26*Math.exp(-(t-.9)*6);if(A.some(a=>a.g=='muro'&&a.a=='2'))sh=6;if(A.some(a=>a.g=='vuelo'&&a.a=='choque')&&tv>l.d*.8+.3)sh=30*Math.exp(-(tv-l.d*.8-.3)*7);
 const SX=Math.sin(T*71)*sh,SY=Math.cos(T*83)*sh;const mundo=(k=1)=>{const Z=1+(z-1)*k,a=lerp(960,X,k),c=lerp(540,Y,k);x.setTransform(esc*Z,0,0,esc*Z,esc*(960-a*Z+SX),esc*(540-c*Z+SY))};
 mundo(.9);const im=FO[s.arg];{const k=Math.max(1980/im.width,1120/im.height);if(s.arg=='jupiter_caida'){x.save();x.translate(960,540);x.rotate(.15*Math.sin((T-q.t0)*1.25+.5));const e=1.36+.42*(((T-q.t0)/(q.t1-q.t0)));x.scale(e,e);x.drawImage(im,-im.width*k/2,-im.height*k/2,im.width*k,im.height*k);x.restore()}else if(s.arg=='titan_cielo'){const u=(T-q.t0)*26;x.drawImage(im,960-im.width*k*1.12/2-u,540-im.height*k*1.12/2,im.width*k*1.12,im.height*k*1.12)}else x.drawImage(im,960-im.width*k/2,540-im.height*k/2,im.width*k,im.height*k)}
 const capa=m=>{for(const a of A){const g=G[a.g];if(g&&g[m]){x.save();if(m=='fs')x.setTransform(esc,0,0,esc,esc*SX*.3,esc*SY*.3);else mundo();g[m](x,{...C0,...a,arg:a.a});x.restore()}}};
 capa('f0');mundo();const B=Object.values(V).sort((a,b)=>(a.top||0)-(b.top||0)||a.r-b.r);for(const v of B){if(v.oculta)continue;let mi=null;const o=v.c==sp?Object.values(V).find(w=>w!=v):b;if(o)mi=[clamp((o.x-v.x)/500,-1,1),clamp((o.y-v.y)/420,-.6,.6)];v.cara=actua(v.seq,v.c==sp?Math.max(0,tv):1,d,T,v.hbf||v.hab,mi,v.c.charCodeAt(0)*3+v.c.charCodeAt(1));N.bola(x,v);if(v.sucio){x.save();x.translate(v.x,v.y);x.scale(v.sx,v.sy);N.forma(x,v.r);x.clip();x.fillStyle='rgba(184,98,46,.45)';x.fillRect(-v.r*1.2,-v.r*1.2,v.r*2.4,v.r*2.4);x.restore();x.save();x.translate(v.x,v.y);pintaCara(x,v.r,v.cara,{piel:'#a8592a'});x.restore()}}
 capa('f1');capa('fs')}
export function pinta(x,T,esc){K.esc=esc;let i=0;while(i<J.S.length-1&&T>=sc(i).t1)i++;const s=J.S[i],q=sc(i);x.setTransform(esc,0,0,esc,0,0);x.fillStyle='#141b3c';x.fillRect(0,0,1920,1080);
 if(s.k=='mundo')pintaMundo(x,Zs[s.id],T,esc,K);else suelo(x,s,q,T,esc);
 // barrido entre escenas: estrella de color que cruza (sin negro)
 const nx=sc(i+1),B=.17;const tr=(u,c)=>{x.setTransform(esc,0,0,esc,0,0);const X=lerp(-900,2900,u);x.beginPath();x.moveTo(X-760,-60);x.lineTo(X+260,-60);x.lineTo(X+30,1140);x.lineTo(X-1000,1140);x.closePath();x.fillStyle=c;x.fill();x.lineWidth=14;x.strokeStyle=INK;x.stroke();x.beginPath();x.moveTo(X-480,-60);x.lineTo(X-380,-60);x.lineTo(X-610,1140);x.lineTo(X-710,1140);x.closePath();x.fillStyle='rgba(255,255,255,.45)';x.fill()};
 const col=k=>['#ffd42e','#ff6a5a','#4fc3f0','#8f7bff','#4fd67c'][k%5];
 if(nx&&T>q.t1-B)tr(.5*seg(T,q.t1-B,q.t1),col(i));if(i&&T<q.t0+B)tr(.5+.5*seg(T,q.t0,q.t0+B),col(i-1));
 const c=CAP.find(c=>T>=c.a-.03&&T<c.e);if(c&&!LIN[c.i].fx.includes('pregunta')){const l=LIN[c.i],gr=/shout|scream|goal/.test(l.t)&&l.c!='N';let Z=l.c=='N'?64:gr?92:74;x.setTransform(esc,0,0,esc,0,0);x.font=`${Z}px M9`;const w=x.measureText(c.s).width;if(w>1640)Z*=1640/w;N.txt(x,c.s,960,gr?985:1002,Z*lerp(.84,1,back(seg(T,c.a-.03,c.a+.11))),{sw:.25,rot:gr?-.02:0})}}
