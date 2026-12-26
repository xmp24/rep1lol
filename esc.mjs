// "¿Cuántos países caben en X?" POR GENTE. Un hexágono = UN personas; cada país mide según su población
import * as E from './eng.mjs';
const{c,W,H,cl,mix,ss,sm,eo,back,pop,hs,S2,TAU,txt,ic,GO,WG,createCanvas,Path2D}=E;const K='#15202e';
export default V=>async T=>{const a=T.a,b=T.b;const D=E.J(V+'/geo.json'),CF=E.J(V+'/conf.json'),Q=(await import('./'+V+'/tx.mjs')).default,A0=D.pob,UN=D.un,HK=CF.H,hk=HK.toLowerCase();
const n1=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-zA-Z0-9]/g,'').toLowerCase();
const tw=(k,p,n=0)=>{const l=T.l(k),q=n1(p);const i=l.s.split(' ').findIndex(x=>n1(x).startsWith(q));if(i<0)throw new Error(k+' '+p);return l.w[Math.min(i+n,l.w.length-1)]};
const sep=Q.es?'.':',',dec=Q.es?',':'.';const nf=v=>Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g,sep);const co=(v,d)=>v.toFixed(d).replace('.',dec);
const gente=v=>v>=1e9?(Q.es?nf(v/1e6)+' millones':co(v/1e9,2)+' billion'):v>=1e6?co(v/1e6,v<99.95e6?1:0)+(Q.es?' millones':' million'):nf(v);
const C=D.C;const usados=new Set([HK]);for(const r of CF.R)for(const e of r.E)for(const k of e[0])usados.add(k);for(const k of Q.demo||[])usados.add(k);
for(const k of usados)await E.band(k.toLowerCase());for(const l of T.L)if(l.q!='nar'&&l.q!=hk)await E.bola(l.q);
for(const n of['check-mark-button','cross-mark','trophy','busts-in-silhouette',...CF.K.map(k=>k[3])])await E.icono(n);
function mk(rs){const p=new Path2D();for(const r of rs){r.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));p.closePath()}return p}
for(const k in C)C[k].p=()=>C[k]._p||(C[k]._p=mk(C[k].r));
const ESP=mk(D.HO),BG=mk(D.BG);const HH=D.H,NH=HH.length,hr=D.hr;const EX={};for(const[x,y,i]of D.X)(EX[i]??=[]).push([x,y]);
const hx=(p,x,y,r)=>{for(let k=0;k<6;k++){const q=k*TAU/6;k?p.lineTo(x+r*Math.cos(q),y+r*S2(q)):p.moveTo(x+r,y)}p.closePath()};
const per=(p,x,y,r)=>{p.moveTo(x+r*.3,y-r*.4);p.arc(x,y-r*.4,r*.3,0,TAU);p.moveTo(x-r*.5,y+r*.68);p.lineTo(x-r*.5,y+r*.36);p.bezierCurveTo(x-r*.5,y-r*.08,x+r*.5,y-r*.08,x+r*.5,y+r*.36);p.lineTo(x+r*.5,y+r*.68);p.closePath()};
const GR=new Path2D();for(const[x,y]of HH)hx(GR,x,y,hr);for(const[x,y]of D.X)hx(GR,x,y,hr);
const PV=new Path2D();for(const[x,y]of HH)per(PV,x,y,hr*.92);
const bx=D.HB,HW=bx[2]-bx[0],HA=bx[3]-bx[1];
const sfx=[],s=(t,n,g=-14,p=0)=>sfx.push([+Math.max(0,t).toFixed(3),n,g,p]);
// ---------- rondas y entradas
const EV=[];let nr=0;const RO=[];
for(const r of CF.R){if(r.k=='r')continue;const j=RO.length;const ti=r.k=='i'||r.k=='u'?null:r.k=='z'?Q.final:Q.ronda+' '+(++nr);RO.push({i:j,k:r.k,t:r.k=='i'?-1:r.k=='u'?a('i6')-.45:a(r.k+'0')-.55,ti,su:r.su})}
const FINJ=a('r1')-.1;RO.forEach((r,i)=>r.t1=i+1<RO.length?RO[i+1].t:1e9);
RO.forEach((r,ri)=>{const g=CF.R.find(x=>x.k==r.k).E.map(e=>({c:e[0],t:tw(e[1],e[2],e[3])-.32,li:e[1],f:e[4]}));g.forEach((e,i)=>{const nx=i+1<g.length?g[i+1].t:r.t1<1e9?r.t1:FINJ;const fi=Math.min(nx,b(e.li)+.15);e.c.forEach((k,j)=>EV.push({k,r:ri,C:C[k],t:e.t+(fi-e.t)*j/e.c.length*.94,v:e.f,idx:EV.length,gr:e.c.length>1}))})});
if(!EV[0].v)EV[0].t=-.4;EV.forEach((e,i)=>{const nx=EV[i+1]&&EV[i+1].r==e.r?EV[i+1].t:RO[e.r].t1<1e9?RO[e.r].t1:FINJ;const fr=e.C.a/A0,big=fr>.12?1:fr>.02?.6:.25;const q=e.v,kk=e.k.toLowerCase();const hb=T.L.find(l=>l.q==kk&&l.a>e.t&&l.a<nx+.3);
 if(q){e.nf=tw(q[0],q[1],q[2])-.05;e.t1=q[3]?Math.max(b(q[3]),e.nf+1.1)+.05:nx-.02;if(q[3]&&T.l(q[3]).q==kk)e.t1+=.45;e.t1=Math.min(e.t1,Math.max(nx+.05,e.nf+.5));e.ra=e.idx==0?[.62,1.55,e.nf]:e.nf-e.t>2.6?[(e.t+e.nf)/2+.2,e.nf]:[e.nf]}
 else{const dt=Math.max(.12,nx-e.t);e.tp=e.t+Math.min(mix(.34,1.0,big),dt*.5);if(i==0)e.tp=.35;if(hb)e.tp=Math.max(e.tp,Math.min(hb.b-.35,nx-.4));e.te=Math.min(e.tp+mix(.3,2.1,big),Math.max(nx+.25,e.tp+.3))}
 const w=e.C.w,h=e.C.h;e.s=Math.min(.8,1700/(w+HW),850/(HA+60),790/h);if(e.s>.72)e.s=.8;if(!q&&dtq(e,nx)<.9)e.s=.8;e.cx=bx[2]-890/e.s;e.cy=-(e.s<.8?20:40)/e.s;const px=(30+1850-HW*e.s-40)/2;e.sx=(px-960)/e.s+e.cx;e.sy=e.cy+(-10)/e.s;if(nx-e.t<.55){e.sx+=(hs(e.idx*3.3)-.5)*420/e.s;e.sy+=(hs(e.idx*5.1)-.5)*330/e.s}
 const m=Math.max(w,h)*e.s;e.z=1;if(m<110){for(const z of[1.5,2,3,5,10,20,50])if(m*z<=230)e.z=z}
 e.fl=Math.min(mix(.36,.62,hs(i*3.1)),Math.max(.16,(nx-e.t)*1.1));const an=[2.6,3.5,3.14,2.2,4.1][i%5];const R0=1500/e.s;e.o=[e.sx+Math.cos(an)*R0,e.sy-S2(an)*R0*.8,e.z];e.sp=(hs(i*5)-.5)*1.6});
function dtq(e,nx){return nx-e.t}
for(const r of RO){let q=0,n=0;for(const e of EV.filter(e=>e.r==r.i)){if(!e.v){e.s0=q/UN;q+=e.C.a;n++;e.s1=q/UN;e.i0=Math.max(0,Math.ceil(e.s0-.5));e.i1=Math.min(NH,Math.max(e.i0,Math.ceil(e.s1-.5)))}e.sum=q;e.n=n;e.pct=q/A0*100;if(e.v)e.sob=e.C.a-(A0-q)}r.E=EV.filter(e=>e.r==r.i);r.n=n;if(q>A0)throw new Error('pasa '+r.k)}
// ---------- sonidos
for(const r of RO)if(r.ti){s(r.t,'whoosh_fast',-17);s(a(r.k+'0'),'impact_punch',-19)}
let ul=-9;for(const e of EV){const big=e.C.a/A0>.12;if(e.t-ul>.25){s(e.t,big?'whoosh_passby':'whoosh_fast',big?-20:-27,-.4);ul=e.t}if(e.v){s(e.nf,'boing',-15);s(e.nf+.05,'impact_punch',-18);s(e.t1-.05,'whoosh_fast',-19,-.5)}else{const n=Math.min(9,Math.max(1,Math.round((e.te-e.tp)/.2)));for(let i=0;i<n;i++)s(e.tp+(e.te-e.tp)*i/n,'gota',-25+2*hs(i+e.idx),.3);s(e.te-.03,big?'campana':'tic',big?-19:-22,.3)}}
s(a('i4'),'whoosh_passby',-18);s(a('i6')-.3,'whoosh_fast',-18);s(a('r1')-.1,'crowd_cheer',-15);s(a('r1')+.3,'impact_punch',-14);s(a('r2')-.2,'whoosh_fast',-18);for(const q of Q.veces)s(tw('r2',q[1]),'campana',-19);s(a('r3')-.2,'whoosh_fast',-17);
// ---------- camara
const BASE=[bx[2]-890/.8,-40/.8,.8],CEN=[(bx[0]+bx[2])/2,-70/.76,.76];const KC=[[-2,...(EV[0]?[EV[0].cx,EV[0].cy,EV[0].s]:BASE)]];
for(const e of EV)KC.push([e.t-(e.s<.8?.35:.1),e.cx,e.cy,e.s]);for(const r of RO)if(r.k!='i')KC.push([r.t,...BASE]);KC.push([a('i4')-.3,...CEN]);KC.push([a('r1')-.3,...BASE]);KC.push([a('r3')-.35,...CEN]);KC.sort((p,q)=>p[0]-q[0]);
const KK=[KC[0]];for(const k of KC.slice(1)){const q=KK[KK.length-1];if(Math.abs(q[3]-k[3])>.004||Math.abs(q[1]-k[1])>5)KK.push(k)}
const golpe=EV.filter(e=>e.v).flatMap(e=>e.ra);for(const e of EV)if(e.v)for(const v of e.ra)if(v!=e.nf)s(v,'impact_punch',-17);
const cam=t=>{let v=KK[0].slice(1);for(let i=1;i<KK.length;i++){const k=KK[i];if(t<k[0])break;const u=sm((t-k[0])/.75);const l=Math.exp(mix(Math.log(v[2]),Math.log(k[3]),u));v=[mix(v[0],k[1],u),mix(v[1],k[2],u),l]}const z=v[2]*(1+.007*S2(t*.45));let j=0;for(const g of golpe)if(t>g&&t<g+.5)j=Math.exp(-(t-g)*8);return{x:v[0]+S2(t*.31)*5/z+S2(t*71)*j*9/z,y:v[1]+S2(t*.23+1)*4/z+S2(t*57)*j*7/z,s:z}};
const X=(q,x)=>(x-q.x)*q.s+960,Y=(q,y)=>(y-q.y)*q.s+540;
// ---------- banderas
const IQ=usados.has('IQ')?createCanvas(1024,768):null;if(IQ){const g=IQ.getContext('2d');g.drawImage(E.img('f_iq'),0,0)}
const cub=(g,k,x,y,w,h)=>{const m=E.img('f_'+k.toLowerCase()),z=Math.max(w/4,h/3);g.drawImage(m,x+w/2-2*z,y+h/2-1.5*z,4*z,3*z)};
const own=(e,n)=>{const p=new Path2D();for(let i=e.i0;i<e.i0+n;i++){hx(p,HH[i][0],HH[i][1],hr*1.02);for(const q of EX[i]||[])hx(p,q[0],q[1],hr*1.02)}return p};
const obx=e=>{if(!e.bb){let q=[1e9,1e9,-1e9,-1e9];const N=HH.slice(e.i0,e.i1);for(const[x,y]of N)q=[Math.min(q[0],x),Math.min(q[1],y),Math.max(q[2],x),Math.max(q[3],y)];e.bb=[q[0]-hr*1.3,q[1]-hr*1.3,q[2]+hr*1.3,q[3]+hr*1.3]}return e.bb};
const mini=(g,e,k)=>{const j=cl(Math.floor(e.s0),0,NH-1),f=hr*Math.max(.34,Math.sqrt(e.C.a/UN))*k,x=HH[j][0]+(hs(e.idx)-.5)*hr*.7,y=HH[j][1]+(hs(e.idx+50)-.5)*hr*.7;const p=new Path2D();hx(p,x,y,f);g.save();g.clip(p);cub(g,e.k,x-f,y-f,2*f,2*f);g.restore();g.lineWidth=1.2;g.strokeStyle=K;g.stroke(p)};
const gentes=(g,i0,i1)=>{const p=new Path2D();for(let i=i0;i<i1;i++)per(p,HH[i][0],HH[i][1],hr*.92);g.lineJoin='round';g.lineWidth=1.5;g.strokeStyle='rgba(14,22,36,.42)';g.stroke(p);g.fillStyle='rgba(255,255,255,.4)';g.fill(p)};
const LS=1.7,LX=bx[0]-20,LY=bx[1]-20,LW=HW+40,LH=HA+40;const lay=createCanvas(Math.ceil(LW*LS),Math.ceil(LH*LS)),lc=lay.getContext('2d');let LK='';
const capa=(r,done)=>{const key=r+':'+done.length;if(key==LK)return;LK=key;lc.setTransform(1,0,0,1,0,0);lc.clearRect(0,0,lay.width,lay.height);lc.setTransform(LS,0,0,LS,-LX*LS,-LY*LS);lc.save();lc.clip(ESP);const g=lc.createLinearGradient(0,bx[1],0,bx[3]);g.addColorStop(0,'#6fd0a0');g.addColorStop(1,'#2f9c74');lc.fillStyle=g;lc.fillRect(LX,LY,LW,LH);lc.fillStyle='rgba(6,60,44,.28)';lc.fill(PV);
 for(const e of done)if(e.i1>e.i0){const q=obx(e);lc.save();lc.clip(own(e,e.i1-e.i0));cub(lc,e.k,q[0],q[1],q[2]-q[0],q[3]-q[1]);lc.restore()}
 lc.lineWidth=.9;lc.strokeStyle='rgba(8,30,30,.4)';lc.stroke(GR);const m=done.reduce((q,e)=>Math.max(q,e.i1),0);if(m)gentes(lc,0,m);for(const e of done)if(e.i1<=e.i0)mini(lc,e,1);lc.restore();
 lc.lineJoin='round';lc.lineWidth=6;lc.strokeStyle='#fff';lc.stroke(ESP);lc.lineWidth=2.8;lc.strokeStyle='#134a3a';lc.stroke(ESP)};
// ---------- estado
const est=t=>{let r=null;for(const x of RO)if(t>=x.t)r=x;const L=r.E.filter(e=>t>=e.t);let n=0,sum=0,cur=null;for(const e of L){if(!e.v&&t>=e.tp){const u=cl((t-e.tp)/(e.te-e.tp));sum+=e.C.a*u;n=e.n}cur=e}return{r,E:L,pct:sum/A0*100,n,cur,free:A0-sum}};
const pos=(e,t)=>{const u=cl((t-e.t)/e.fl),k=e.idx%3==1?back(u):eo(u);let x=mix(e.o[0],e.sx,k),y=mix(e.o[1],e.sy,k)-S2(Math.PI*u)*90*(e.idx%2?1:-.6)/e.s*.8,z=e.z,ro=e.sp*(1-k),al=1;
 y+=S2(t*2.1+e.idx)*7/e.s;ro+=S2(t*1.5+e.idx)*.018;
 if(e.v){const Rm=Math.max(170/e.s,bx[0]+.34*HW-(e.sx+e.C.w*e.z/2));for(const v of e.ra)if(t>v-.38&&t<v){const q=cl((t-v+.38)/.38);x+=q*q*Rm;ro+=q*.05}else if(t>=v&&t<v+.55){const q=cl((t-v)/.55);x+=Rm*(1-back(q));z*=1-.07*Math.exp(-(t-v)*9)*Math.cos((t-v)*30)}if(t>e.nf)x+=S2((t-e.nf)*46)*16*Math.exp(-(t-e.nf)*5)/e.s;if(t>e.t1-.42){const q=cl((t-e.t1+.42)/.5);x-=q*q*2600/e.s*(e.s<.4?.7:1);y-=S2(q*Math.PI)*160/e.s;ro-=q*1.5}}
 else{if(t>e.tp-.16&&t<e.tp){z*=1+.09*S2((t-e.tp+.16)/.16*Math.PI)}if(t>e.tp){const q=cl((t-e.tp)/(e.te-e.tp));al=1-ss(q,.55,1);z*=1-.35*q}}
 return{x,y,z,ro,al}};
const area=r=>{let q=0;for(let i=0,j=r.length-1;i<r.length;j=i++)q+=r[j][0]*r[i][1]-r[i][0]*r[j][1];return Math.abs(q/2)};
const polo=C_=>{if(C_.q)return C_.q;const r=C_.r.reduce((m,x)=>area(x)>area(m)?x:m),X_=r.map(p=>p[0]),Y_=r.map(p=>p[1]),x0=Math.min(...X_),x1=Math.max(...X_),y0=Math.min(...Y_),y1=Math.max(...Y_);const dn=(x,y)=>{let k=false,d=1e9;for(let i=0,j=r.length-1;i<r.length;j=i++){const[a,b]=r[i],[e,f]=r[j];if((b>y)!=(f>y)&&x<(e-a)*(y-b)/(f-b)+a)k=!k;const L=(e-a)**2+(f-b)**2||1e-9,u=cl(((x-a)*(e-a)+(y-b)*(f-b))/L);d=Math.min(d,Math.hypot(x-a-u*(e-a),y-b-u*(f-b)))}return k?d:-d};let m=[0,0,-1e9];for(let i=1;i<24;i++)for(let j=1;j<24;j++){const x=mix(x0,x1,i/24),y=mix(y0,y1,j/24),d=dn(x,y);if(d>m[2])m=[x,y,d]}return C_.q=[m[0],m[1],Math.max(m[2],1e-4),x0,y0,x1,y1]};
const PH=polo({r:D.HO});
// silueta suelta: k pais, x,y pantalla, S escala
const sil=(k,x,y,S,t,o={})=>{const C_=C[k],path=C_.p();c.save();c.globalAlpha*=o.al??1;c.translate(x,y);if(o.ro)c.rotate(o.ro);c.save();c.translate(9,13);c.scale(S,S);c.fillStyle='rgba(8,20,40,.3)';c.fill(path);c.restore();c.save();c.scale(S,S);c.lineJoin='round';c.lineWidth=12/S;c.strokeStyle='#fff';c.stroke(path);c.lineWidth=5/S;c.strokeStyle=K;c.stroke(path);c.save();c.clip(path);const z=polo(C_),qx=z[3],qy=z[4],qw=z[5]-z[3],qh=z[6]-z[4];cub(c,k,-C_.w/2,-C_.h/2,C_.w,C_.h);if(qw*qh>C_.w*C_.h*.25)cub(c,k,qx,qy,qw,qh);if(o.rojo){c.fillStyle=`rgba(226,30,40,${o.rojo})`;c.fillRect(-C_.w/2,-C_.h/2,C_.w,C_.h)}c.restore();c.restore();
 const m=Math.min(C_.w,C_.h)*S,fx=z[0]*S,fy=z[1]*S,r=cl(z[2]*S*1.05,22,130);if(m>34&&!o.sincara)E.cara(fx,fy,r,t,k.toLowerCase(),{m:o.m||'feliz',talk:o.talk||0,look:o.look||[.8,0]});c.restore();return[x+fx,y+fy,r]};
let BO=[];const hablado=new Set();
const pais=(q,e,t)=>{const fin=e.v?e.t1+.1:e.te;if(t>fin||t<e.t)return;const p=pos(e,t),S=q.s*p.z;if(p.al<=0)return;const x=X(q,p.x),y=Y(q,p.y),id=e.k.toLowerCase(),h=T.hab(id,t);if(h.l)hablado.add(id);
 const F=sil(e.k,x,y,S,t,{al:p.al,ro:p.ro,rojo:e.v&&t>e.nf?.28+.14*S2(t*11):0,m:e.v&&t>e.nf?(e.idx%2?'triste':'enojo'):h.l?'feliz':e.v&&t>e.nf-.6?'miedo':'feliz',talk:h.talk});
 if(e.z>1&&t>e.t+e.fl*.8&&(e.v||t<e.tp)&&e.te-e.t>.7)txt(Q.lupa+' ×'+co(e.z,e.z%1?1:0),x,y+e.C.h*S/2+40,34,{f:'#ffd23f'});
 if(h.l)BO.push(()=>T.boc(id,t,F[0]+F[2]*.5,F[1]-F[2]*.8,{mw:520,z:44}))};
const vuelan=(q,e,t)=>{if(e.v||t<e.tp-.05||t>e.te+.05)return;const n=Math.max(1,e.i1-e.i0),d=e.te-e.tp,hT=Math.min(.55,d*.65),z=e.z,st=Math.max(1,Math.floor(n/360));const m=E.img('f_'+e.k.toLowerCase());for(let j=0;j<n;j+=st){const tj=e.tp+(d-hT)*(j/n),u=(t-tj)/hT;if(u<=0||u>=1)continue;const i=cl(e.i0+j,0,NH-1),h1=hs(j*1.7+e.idx),h2=hs(j*2.3+e.idx*7);const x0=e.sx+(h1-.5)*e.C.w*z*.7,y0=e.sy+(h2-.5)*e.C.h*z*.7,k=ss(u);const x=mix(x0,HH[i][0],k),y=mix(y0,HH[i][1],k)-S2(Math.PI*u)*(60+130*h1)/q.s*.8-Math.abs(S2(u*14+j))*10/q.s;const r=hr*q.s*mix(2.3,1.05,u);const p=new Path2D();per(p,X(q,x),Y(q,y),r);c.lineJoin='round';c.lineWidth=5;c.strokeStyle=K;c.stroke(p);c.save();c.clip(p);c.drawImage(m,h1*640,h2*440,380,320,X(q,x)-r,Y(q,y)-r,2*r,2*r);c.restore();c.lineWidth=1.6;c.strokeStyle='#fff';c.stroke(p)}};
// ---------- mundo
const fondo=(g,z)=>{g.lineJoin='round';g.lineWidth=13/z;g.strokeStyle='rgba(255,255,255,.28)';g.stroke(BG);g.fillStyle='#f4ead0';g.fill(BG);g.lineWidth=2/z;g.strokeStyle='#bfae86';g.stroke(BG)};
const bX=bx[2]-890/.8-960/.8-60,BW=Math.ceil(1920/.76+260+700),BHh=1560;const BL=createCanvas(BW,BHh);{const g=BL.getContext('2d');g.translate(-bX,BHh/2+50);fondo(g,.8)}
const mundo=(t,q)=>{const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#58b4ea');g.addColorStop(1,'#3a8ed2');c.fillStyle=g;c.fillRect(0,0,W,H);
 c.lineWidth=4;c.lineCap='round';c.strokeStyle='rgba(255,255,255,.17)';for(let i=0;i<46;i++){const x=((hs(i)*2300+t*14*(.6+hs(i+9)))%2300)-190,y=hs(i+77)*H+S2(t+i)*5;c.beginPath();c.arc(x,y,13,Math.PI*1.15,Math.PI*1.85);c.arc(x+25,y,13,Math.PI*1.15,Math.PI*1.85);c.stroke()}
 c.save();c.translate(960,540);c.scale(q.s,q.s);c.translate(-q.x,-q.y);if(q.x-962/q.s>bX&&q.x+962/q.s<bX+BW&&q.y-542/q.s>-(BHh/2+50)&&q.y+542/q.s<BHh/2-50)c.drawImage(BL,bX,-(BHh/2+50),BW,BHh);else fondo(c,q.s);
 const st=est(t);c.save();c.translate(7/q.s,11/q.s);c.fillStyle='rgba(8,20,40,.28)';c.fill(ESP);c.restore();
 const r=st.r;const dn=st.E.filter(e=>!e.v&&t>=e.te);const vac=r.i>0?cl((t-r.t)/.6):1;
 capa(r.i,dn);const pinta=()=>c.drawImage(lay,LX,LY,lay.width/LS,lay.height/LS);
 if(vac<1){const P=RO[r.i-1],pd=P.E.filter(e=>!e.v);capa(P.i,pd);pinta();c.save();const wx=mix(bx[0]-60,bx[2]+60,ss(vac));c.beginPath();c.moveTo(bx[0]-80,-900);c.lineTo(wx+80,-900);c.lineTo(wx-80,900);c.lineTo(bx[0]-80,900);c.closePath();c.clip();capa(r.i,dn);pinta();c.restore()}else pinta();
 for(const e of st.E)if(!e.v&&t>=e.tp&&t<e.te){const n=e.i1-e.i0,v=Math.floor(n*cl((t-e.tp-.12)/Math.max(.05,e.te-e.tp-.12)));if(v>0){const z=obx(e);c.save();c.clip(ESP);c.save();c.clip(own(e,v));cub(c,e.k,z[0],z[1],z[2]-z[0],z[3]-z[1]);c.lineWidth=.9;c.strokeStyle='rgba(8,30,30,.4)';c.stroke(GR);c.restore();gentes(c,e.i0,e.i0+v);c.restore()}else if(n<=0)mini(c,e,back(cl((t-e.tp)/(e.te-e.tp))))}
 // bandera propia al presentar la regla
 const f0=a('i4')-.2,f1=a('i6')+.2;if(t>f0&&t<f1+1.1){const o=ss(t,f0,f0+.5),gu=ss(t,f1,f1+1.1);c.save();c.globalAlpha=o;c.beginPath();c.rect(-4000,-4000,8000,8000);c.arc(bx[0],0,gu*1600,0,TAU,true);c.clip('evenodd');c.save();c.clip(ESP);cub(c,HK,bx[0],bx[1],HW,HA);c.restore();c.lineJoin='round';c.lineWidth=7;c.strokeStyle='#fff';c.stroke(ESP);c.lineWidth=3;c.strokeStyle=K;c.stroke(ESP);c.restore()}
 for(const e of st.E)if(!e.v&&e.C.a/A0>.02&&t>=e.te&&t<e.te+.5){c.save();c.clip(ESP);c.globalAlpha=.45*(1-(t-e.te)/.5);c.fillStyle='#fff';c.fill(own(e,e.i1-e.i0));c.restore()}
 c.restore();return st};
const carES=(t,q,st)=>{const h=T.hab(hk,t);const u=st.pct/100,no=st.cur&&st.cur.v&&t>st.cur.nf-.5&&t<st.cur.t1;const ho=h.l?0:cl(Math.max(...[0,...golpe.map(g=>t>g&&t<g+.6?1-(t-g)/.6:0)]));const r=cl(PH[2]*.98,70,150)*q.s*(h.l?1.12:1)*(1+.05*ho);const x=X(q,PH[0]),y=Y(q,PH[1]);const m=h.l?(u>.9?'miedo':'feliz'):no?'sorpresa':u>.93?'miedo':u>.6?'duda':u>.35?'orgullo':'feliz';
 c.save();E.cara(x,y,r,t,hk,{m,talk:h.talk,look:[-.8,.1]});c.restore();if(u>.9&&!h.l||m=='miedo')for(let i=0;i<3;i++){const z=(t*1.1+i/3)%1;c.save();c.globalAlpha=1-z;c.fillStyle='#8fd8ff';c.strokeStyle=K;c.lineWidth=2.5;c.beginPath();c.ellipse(x+(i-1)*r*1.05,y-r*.75+z*r*.9,r*.07,r*.11,0,0,TAU);c.fill();c.stroke();c.restore()}
 if(h.l)BO.push(()=>T.boc(hk,t,x,y-r*.75,{mw:560,z:46}))};
// países que hablan y ya están dentro: asoman abajo
const asoma=t=>{for(const l of T.L){if(l.q=='nar'||l.q==hk||t<l.a-.2||t>l.b+.35||hablado.has(l.q))continue;const k=pop(t-l.a+.2,l.b-l.a+.55,.26,.18);if(k<=0)continue;const h=T.hab(l.q,t);E.ball(l.q,330,770+(1-k)*300,125,t,{m:'feliz',talk:h.talk});BO.push(()=>T.boc(l.q,t,400,650,{mw:560,z:46}))}};
// ---------- HUD
const flag=(k,x,y,w,al=1)=>{const h=w*.68;c.save();c.globalAlpha*=al;E.rr(x,y,w,h,Math.min(7,w*.12));c.fillStyle='#fff';c.fill();c.save();c.clip();const m=E.img('f_'+k.toLowerCase());c.drawImage(m,0,30,1024,708,x,y,w,h);c.restore();c.lineWidth=w<60?3:4;c.strokeStyle=K;c.stroke();c.restore()};
const pctx=p=>p>99.9&&p<99.9999?co(Math.floor(p*100)/100,2):p>0&&p<1?co(p,2):co(Math.floor(p*10)/10,1);
const nocabe=(t,e)=>{const k=pop(t-e.nf,e.t1-e.nf,.22,.18);if(k<=0)return;c.save();c.translate(500,830);c.rotate(-.06);c.scale(k,k);const s2=e.sob<1e6?Q.por(nf(e.sob)):Q.sobran(gente(e.sob>1e8?Math.floor(e.sob/1e6)*1e6:e.sob));c.font='38px Lil';const w=Math.max(560,c.measureText(s2).width+70);E.caja(-w/2,-70,w,136,{r:18,f:'#e8323c',lw:7,sh:9});txt(Q.no,0,-22,78,{});txt(s2,0,37,38,{lw:.16,f:'#ffe37a'});c.restore()};
const hud=(t,st)=>{const r=st.r;if(st.cur&&st.cur.v&&t>st.cur.nf&&t<st.cur.t1)nocabe(t,st.cur);if(!r.ti||t>FINJ+.2)return;const o=ss(t,r.t,r.t+.35)*1;c.save();const u0=t-r.t;
 if(u0>1.7){const k=back(cl((u0-1.7)/.35));c.save();c.translate(34,34);c.scale(k,k);c.font='34px Lil';const w1=c.measureText(r.ti).width+36,w2=c.measureText(r.su).width+40;E.caja(0,0,w1+w2,66,{r:16,f:'#fff',lw:5,sh:6});E.rr(0,0,w1,66,[16,0,0,16]);c.fillStyle='#e8323c';c.fill();c.lineWidth=5;c.strokeStyle=K;c.stroke();txt(r.ti,w1/2,34,34,{lw:0});txt(r.su,w1+w2/2,34,34,{lw:0,f:K});c.restore()}
 const nof=st.cur&&st.cur.v&&t>st.cur.nf&&t<st.cur.t1;const pct=st.pct;const pl=st.cur&&!st.cur.v&&t>=st.cur.tp?Math.exp(-(t-st.cur.tp)*7):0;c.save();if(r.i==2)c.globalAlpha=o;c.translate(1490,28);E.caja(0,0,396,146,{r:20,f:'#fff',lw:5,sh:7});flag(HK,18,20,62);txt(Q.dentro,92,42,32,{al:'left',lw:0,f:K});txt(String(st.n),376,48,(st.n>99?64:72)+16*pl,{al:'right',lw:0,f:'#1f8f36'});
 E.rr(18,76,360,34,10);c.fillStyle='#dfe5ec';c.fill();c.save();c.clip();c.fillStyle=nof?'#e8323c':pct>90?'#ff8a1e':'#43c04c';c.fillRect(18,76,360*Math.min(1,pct/100),34);c.restore();c.lineWidth=4;c.strokeStyle=K;c.stroke();txt(pctx(pct)+' %',198,95,27,{lw:0,f:K});txt(Q.libres(gente(st.free)),198,129,23,{lw:0,f:'#51606f'});c.restore();
 const e=st.cur;if(e&&t<(e.v?e.t1:Math.max(e.te+1.4,e.t+1.6))){const k=back(cl((t-e.t)/.22));c.save();c.translate(34,1046);c.scale(k,k);c.font='46px Lil';const nm=(Q.es?e.C.n:e.C.e).toUpperCase(),pp=gente(e.C.a)+(e.C.a<1e6?Q.per:'');let w=c.measureText(nm).width;c.font='32px Lil';w=Math.max(w,c.measureText(pp).width,190)+230;const ok=!e.v;E.caja(0,-112,w,112,{r:20,f:ok?'#fff6d6':'#ffdcdc',lw:5,sh:7});flag(e.k,18,-92,104);txt(nm,142,-72,46,{al:'left',lw:0,f:K});txt(pp,142,-29,32,{al:'left',lw:0,f:'#c8372d'});if(ok?t>e.tp:t>e.nf)ic(ok?'check-mark-button':'cross-mark',w-48,-56,66,{k:back(cl((t-(ok?e.tp:e.nf))/.25))});c.restore()}
 const Z=r.E.filter(e=>e.t>t).slice(0,4);if(Z.length&&u0>1.7){const w=128+Z.length*74;c.save();c.translate(1886-w,968);E.caja(0,0,w,78,{r:18,f:'#fff',lw:5,sh:6});txt(Q.siguen,66,40,26,{lw:0,f:'#51606f'});Z.forEach((e,i)=>flag(e.k,122+i*74,18,62,1-i*.17));c.restore()}
 c.restore();
 const li=e?(e.v?e.t1:e.te)+.05:1e9;const Lq=st.E.filter(e=>!e.v&&t>=e.te);if(Lq.length&&t>li&&u0>1.8&&t<r.t1-.1&&t<FINJ&&!T.L.some(l=>l.q!='nar'&&l.q!=hk&&t>l.a-.25&&t<l.b+.4)){const n=Lq.length,co_=n<=4?2:n<=6?3:n<=12?4:n<=30?6:n<=60?8:n<=100?11:14,ga=n>60?9:16,w=Math.min(230,800/co_-ga),ro=Math.ceil(n/co_),pv=r.E.find(e=>e.t>t);const al=ss(t,li,li+.2)*(pv?1-ss(t,pv.t-.18,pv.t):1);c.save();c.globalAlpha*=al;txt((r.k=='z'?Q.van:Q.dentro+':')+' '+n,470,500-ro*(w*.34+ga/2)-58,58,{g:WG});Lq.forEach((e,i)=>{const cc=i%co_,f=Math.floor(i/co_),en=Math.min(co_,n-f*co_);const x=470+(cc-(en-1)/2)*(w+ga),y=510+(f-(ro-1)/2)*(w*.68+ga)+S2(t*3+i)*3;const k=back(cl((t-li-Math.min(.6,i*.012))/.28));if(k>0)flag(e.k,x-w*k/2,y-w*.34*k,w*k)});c.restore()}
 const k=pop(u0-.1,1.75,.3,.2);if(k>0){c.save();c.translate(470,470);c.scale(k,k);c.rotate(-.035);txt(r.ti,0,-62,r.ti.length>8?108:128,{g:GO});let z=88;while(E.an(r.su,z)>860)z-=3;txt(r.su,0,54,z,{g:WG});c.restore()}};
const LLA=CF.B.map(([k,p,n,tx])=>[tw(k,p,n)-.1,tx]);for(const l of LLA)s(l[0],'pop_in',-20);
const llam=t=>{for(const[t0,tx]of LLA){const k=pop(t-t0,2.6,.28,.2);if(k<=0)continue;c.font='46px Lil';const w=c.measureText(tx).width+64;c.save();c.translate(980,100);c.rotate(-.02);c.scale(k,k);E.caja(-w/2,-42,w,84,{r:18,f:/9[0-9]|¡|!/.test(tx)?'#7be07b':'#ffd23f',lw:6,sh:8});txt(tx,0,3,46,{lw:0,f:K});c.restore()}};
const DA=CF.K.map(([k,p,n,i,tx])=>({t:tw(k,p,n)-.12,i,tx})).sort((p,q)=>p.t-q.t);for(const d of DA)s(d.t,'pop_in',-19);
const dato=t=>{let d=null;for(const x of DA)if(t>=x.t&&t<x.t+2.5)d=x;if(!d)return;const nx=DA.find(x=>x.t>d.t),D_=Math.min(2.5,nx?nx.t-d.t:9);const e=est(t).cur;if(e&&e.v&&t>e.nf&&t<e.t1&&d.t<e.nf-.4)return;const no=e&&e.v&&t>e.nf-.2&&t<e.t1+.2||T.L.some(l=>l.q!='nar'&&l.q!=hk&&t>l.a-.3&&t<l.b+.4);const k=pop(t-d.t,D_,.26,.16);if(k<=0)return;c.font='42px Lil';const w=c.measureText(d.tx).width+150;c.save();c.translate(470,no?225:850);c.rotate(.025);c.scale(k,k);E.caja(-w/2,-50,w,100,{r:22,f:'#fff',lw:6,sh:9});ic(d.i,-w/2+62,0,88,{rot:S2(t*5)*.12});txt(d.tx,48,3,42,{lw:0,f:K});c.restore()};
// ---------- intro
const RND=Q.ronda0;
const intro=(t,q)=>{const e1=a('i6')-.4;
 {const k=pop(t+.4,a('i4')-.3+.4,.3,.22);if(k>0){c.save();c.translate(480,118);c.scale(k,k);c.rotate(-.03);txt(Q.t0[0],0,-34,78,{g:WG});txt(Q.t0[1],0,58,104,{g:GO});c.restore()}}
 {const t0=a('i4')-.1,k=pop(t-t0,e1-t0,.35,.25);if(k>0){c.save();c.translate(960,140);c.scale(k,k);txt(Q.t1[0],0,-42,104,{g:WG});txt(Q.t1[1],0,72,138,{g:GO});c.restore();
  for(let i=0;i<RND.length;i++){const C_=C[RND[i]],u=eo((t-t0-.05*i)/.6)*(1-ss(t,e1-.35,e1)),X0=(i%2?1700:220)+(Math.floor(i/2)%2?-70:70)*(i%2?-1:1),Y0=330+Math.floor(i/2)*165;const S=190/Math.max(C_.w,C_.h)*u;if(u>.02)sil(RND[i],X0,Y0+S2(t*2.4+i)*12,S,t,{ro:S2(t*1.3+i)*.1,m:i%3?'feliz':'risa',look:[i%2?-.8:.8,0]})}
  const tp=tw('i4',Q.pobw[0],Q.pobw[1])-.1,k3=pop(t-tp,a('i5')-tp-.05,.3,.2);if(k3>0){c.save();c.translate(960,950);c.scale(k3,k3);E.caja(-430,-78,860,150,{r:26,f:'#fff',lw:7,sh:10});txt(nf(A0*eo((t-tp)/1.1)),0,-20,96,{lw:0,f:'#e8323c'});txt(Q.vivos,0,46,36,{lw:0,f:K});c.restore()}
  const tn=tw('i5',Q.numw)-.1,k2=pop(t-tn,e1-tn,.3,.2);if(k2>0){c.save();c.translate(960,950);c.scale(k2,k2);E.caja(-280,-66,560,132,{r:24,f:'#fff',lw:7,sh:9});const v=Math.floor(hs(Math.floor(t*9))*Q.max)+5;txt('¿'.repeat(Q.es?1:0)+' '+v+' ?',0,4,100,{lw:0,f:'#e8323c'});c.restore()}}}
 // regla
 const d1=tw('i6',Q.rw[0]),d2=tw('i6',Q.rw[1]),dz=a('i7')-.25;[[d1,0],[d2,1]].forEach(([t0,i])=>{const k=pop(t-t0+.1,dz-t0+.1,.3,.2);if(k<=0)return;c.save();c.translate(470,380+i*230);c.scale(k,k);E.caja(-350,-92,700,184,{r:26,f:i?'#ffd23f':'#fff',lw:7,sh:9});if(!i){const p=new Path2D(),h=new Path2D();hx(p,-225,0,70);per(h,-225,0,62);c.fillStyle='#3fae84';c.fill(p);c.lineWidth=6;c.strokeStyle=K;c.stroke(p);c.fillStyle='#fff';c.fill(h);c.lineWidth=4;c.stroke(h);txt('= '+nf(UN),85,-18,84,{lw:0,f:K});txt(Q.personas,85,46,40,{lw:0,f:'#51606f'})}else{txt(nf(Math.round(A0/UN)*eo((t-t0)/1.1)),0,-20,100,{lw:0,f:K});txt(Q.hexs,0,52,38,{lw:0,f:'#51606f'})}c.restore()});
 // demo: tamaño por gente
 const g0=a('i7')-.1,g1=a('i8')-.1;if(t>g0&&t<g1+.3){const o=1-ss(t,g1,g1+.3);[['CA',tw('i7',Q.dw[0])-.2,tw('i7',Q.dw[1])-.05,900,330],['BD',tw('i7',Q.dw[2])-.2,tw('i7',Q.dw[3])-.1,0,770]].forEach(([k,t0,ta,L,y0],i)=>{const u=back(cl((t-t0)/.35));if(t<t0)return;const C_=C[k],m=ss(t,ta,ta+.8),mx=Math.max(C_.w,C_.h),S1=i?340/mx:820/(mx*C_.z),z=mix(C_.z,1,m),y=i?y0:mix(400,270,m);sil(k,480,y,S1*z*u,t,{al:o,m:m>.1&&m<.95?'sorpresa':i?'orgullo':'triste'});c.save();c.globalAlpha=o*u;const yb=y+(i?205:mix(330,170,m));txt((Q.es?C_.n:C_.e).toUpperCase(),480,yb,52,{g:WG});txt(m<.5?Q.mapa:Q.gente,480,yb+48,36,{f:m<.5?'#cfe8ff':'#ffd23f'});c.restore()})}
};
// ---------- final
const LF=RO.find(r=>r.k=='z').E.filter(e=>!e.v).map(e=>e.k),NF=LF.length;
const fin=(t,q)=>{const t1=a('r1')-.05;if(t<t1)return;const k4=a('r2')-.25,k5=a('r3')-.3;
 if(t<k4){for(let i=0;i<Math.min(90,NF);i++){const u=(t-t1-.015*i)/2.6;if(u<=0||u>=1.6)continue;const x=470+(hs(i)-.5)*1500*u*.7,y=560-900*u*(.7+.5*hs(i+3))+1250*u*u;c.save();c.translate(x,y);c.rotate((hs(i+9)-.5)*7*u);flag(LF[i],-42,-29,84);c.restore()}
  const k=pop(t-t1,k4-t1,.35,.25);c.save();c.translate(470,500);c.scale(k,k);c.rotate(-.03);const z=1+.03*S2(t*5);txt(String(NF),0,-40,(NF>99?350:400)*z,{g:GO,lw:.12});txt(Q.fin,0,190,62,{g:WG});c.restore()}
 else if(t<k5){const o=ss(t,k4,k4+.25)*(1-ss(t,k5-.2,k5));c.save();c.globalAlpha=o;c.fillStyle='rgba(12,26,48,.72)';c.fillRect(0,0,W,H);txt(Q.cuantas,960,92,84,{g:WG});const n=Q.veces.length,co_=3;Q.veces.forEach(([k,p,x],i)=>{const t0=tw('r2',p)-.12,u=back(cl((t-t0)/.35));if(t<t0)return;const f=Math.floor(i/co_),en=Math.min(co_,n-f*co_);const cx=960+(i%co_-(en-1)/2)*600,cy=370+f*440;c.save();c.translate(cx,cy);c.scale(u,u);E.caja(-270,-205,540,410,{r:30,f:'#fff6d6',lw:8,sh:12});const C_=C[k];c.restore();sil(k,cx-120*u,cy-52,230/Math.max(C_.w,C_.h)*u,t,{al:o,m:'feliz',ro:S2(t*2+i)*.04});c.save();c.translate(cx,cy);c.scale(u,u);txt((Q.es?C_.n:C_.e).toUpperCase(),0,158,44,{lw:0,f:K});let z=x.length>4?88:124;txt(x,125,-50,z,{g:GO});c.restore()});c.restore()}
 else{const k=back(cl((t-k5)/.3));c.save();c.translate(960,130);c.scale(k,k);txt(Q.q[0],0,-40,100,{g:WG});txt(Q.q[1],0,72,124,{g:GO});c.restore();txt(Q.com,960,1010,60,{k:back(cl((t-k5-.35)/.3))*(1+.02*S2(t*8)),g:WG})}};
E.bocad.top=118;const draw=t=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;BO=[];hablado.clear();const q=cam(t),st=mundo(t,q);carES(t,q,st);for(const e of st.E)vuelan(q,e,t);for(const e of st.E)pais(q,e,t);intro(t,q);hud(t,st);asoma(t);llam(t);dato(t);fin(t,q);for(const f of BO)f()};
return{draw,sfx}};
