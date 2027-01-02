import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';import E1 from './esc1.mjs';import E2 from './esc2.mjs';import {escenaA,REG} from './esc3.mjs';
import {N,W,H,TAU,clamp,lerp,seg,eo,eio,mod,mitades,titulo,panel,CR,YEL,pum,icon,sn} from './lib.mjs';const D=path.dirname(fileURLToPath(import.meta.url))+'/';
export const CFG=JSON.parse(fs.readFileSync(D+'cfg.json'));const E={...E1,...E2};
const ICO=Object.keys(JSON.parse(fs.readFileSync(D+'iconos.json')).icons);
export async function precarga(k){const c=CFG[k];for(const i of ICO)await N.cargaIcono(i);for(const b of c.t=='A'?[...REG[c.reg].ch,...REG[c.reg].ot]:[c.A,c.B])await N.cargaBola(b)}
/** quien empuja: -1..1, periodico y 0 en t=0; 4-5 adelantamientos */
const MOD={mxar:[2,3,5],cove:[1,3,4],clpe:[2,4,5],arbr:[1,4,6],boec:[2,3,4],gtsv:[3,2,5],inus:[1,3,5],idin:[3,1,4],defr:[2,5,3],plit:[1,2,5],itde:[3,4,2]},MAX={mxar:92,cove:71,clpe:58,arbr:96,boec:47,gtsv:63,inus:97,idin:88,defr:76,plit:54,itde:83};
const empuje=(t,L,d,k)=>{const a=TAU*t/L,m=MOD[k];return clamp(d*(.62*Math.sin(m[0]*a)+.5*Math.sin(m[1]*a)+.24*Math.sin(m[2]*a)),-1,1)};
export function estado(k,t){const c=CFG[k],L=c.L,q={k,t,L,beat:t*2,es:c.or_=='es',cu:c.cu};
 if(c.t=='B'){const s=E[c.e],cu=c.cu;Object.assign(q,{A:c.A,B:c.B,pu:empuje(t,L,c.dir,k),cA:CR[c.A],cB:CR[c.B]});q.fx=540+q.pu*150;
  const g=s.golpes,nb=L*2;const de=l=>g.filter((b,i)=>{const s=(g.length==14?(i%2==0?1:-1):Math.sign(empuje(mod(b,nb)/2+.12,L,c.dir,k))||1);return s==l});q._A??=de(1);q._B??=de(-1);q.hit=l=>{let m=9;for(const b of l>0?q._A:q._B){const u=mod(t*2-b,nb)/2;if(u<m)m=u}return m};
  q.hab=l=>l>0?(t>cu.n1&&t<cu.n2-.05?1:0):(t>cu.n2&&t<cu.f-.05?1:0);
  const f=Math.pow(clamp(t/6.5),1.5)*MAX[k]*1000,baja=t>6.5?1-eio((t-6.5)/.5):1;q.vA=Math.max(0,f*(1+.16*q.pu)+(t<6.5?120*t:780))*baja;q.vB=Math.max(0,f*(1-.16*q.pu)+(t<6.5?120*t:780))*baja}
 return q}
export function pinta(x,k,t,esc=1){t=mod(t,CFG[k].L);const c=CFG[k],q=estado(k,t),u=c.t=='A'?(q.beat%1)*.5:Math.min(q.hit(1),q.hit(-1));x.save();x.setTransform(esc,0,0,esc,0,0);x.beginPath();x.rect(0,0,W,H);x.clip();
 // camara viva
 const z=1.045+.018*sn(q,2)+.022*Math.exp(-u*9),sh=Math.exp(-u*11)*9;x.save();x.translate(540+Math.sin(u*70)*sh,1100+Math.cos(u*83)*sh);x.rotate(.009*sn(q,c.L==5?2:3,.1));x.scale(z,z);x.translate(-540,-1100);
 if(c.t=='A'){const tar=escenaA(x,q,c);x.restore();tar();titulo(x,q,[{t:0,a:c.ti[0][0],b:c.ti[0][1]},{t:c.cu.t2,a:c.ti[1][0],b:c.ti[1][1]}],236)}
 else{mitades(x,q,q.cA,q.cB);E[c.e].pinta(x,q);x.restore();const cu=c.cu,es=q.es;panel(x,q,'like',262,560,q.A,q.vA,q.pu,t-cu.like);panel(x,q,'com',818,560,q.B,q.vB,-q.pu,t-cu.com);
  titulo(x,q,[{t:0,a:es?'¿QUÉ PAÍS':'WHICH COUNTRY',b:es?'ES MEJOR?':'IS BETTER?'},{t:cu.n1,a:c.NA,b:es?'¡DALE LIKE!':'HIT LIKE!',cb:'#7fd0ff'},{t:cu.n2,a:c.NB,b:es?'¡COMENTA!':'COMMENT!',cb:'#ff9fb0'},{t:cu.f,a:c.f[0],b:c.f[1]}],226);
  if(t>6.42&&t<6.9)pum(x,540,560,t-6.5,1.7,['#ffd42e','#fff'],3)}
 x.restore()}
/** golpes para el audio */
export function golpes(k){const c=CFG[k];if(c.t=='A')return{e:'A',h:[...Array(10)].map((_,i)=>[i*.5,1])};const q=estado(k,0);return{e:c.e,h:[...q._A.map(b=>[b/2,1]),...q._B.map(b=>[b/2,-1])].sort((a,b)=>a[0]-b[0]),cu:c.cu}}
if(process.argv[2]=='golpes')console.log(JSON.stringify(Object.fromEntries(Object.keys(CFG).map(k=>[k,golpes(k)]))));
