// "¿Cuantos paises caben en ESPAÑA?" : hexagonos de 500 km2
import * as E from '../eng.mjs';
const{c,W,H,cl,mix,ss,sm,eo,back,pop,hs,S2,TAU,txt,ic,G,GO,WG,createCanvas,Path2D}=E;const K='#15202e';
export default async T=>{const a=T.a,b=T.b;const D=E.J('fes/geo.json'),A0=506050;const n1=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-zA-Z]/g,'').toLowerCase();
const tw=(k,p)=>{const l=T.l(k),q=n1(p);const i=l.s.split(' ').findIndex(x=>n1(x).startsWith(q));if(i<0)throw new Error(k+' '+p);return l.w[i]};
const nf=v=>Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');const co=(v,d)=>v.toFixed(d).replace('.',',');
const C=D.C;for(const k in C){await E.band(k.toLowerCase());C[k].p=()=>C[k]._p||(C[k]._p=mk(C[k].r))}await E.band('es');for(const n of ['check-mark-button','cross-mark','desert-island','busts-in-silhouette','trophy','bed','custard'])await E.icono(n);
function mk(rs){const p=new Path2D();for(const r of rs){r.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));p.closePath()}return p}
const ESP=mk(D.ES),BG=mk(D.BG);const HH=D.H,NH=HH.length,hr=D.hr;const EX={};for(const[x,y,i]of D.X)(EX[i]??=[]).push([x,y]);
const hx=(p,x,y,r)=>{for(let k=0;k<6;k++){const q=k*TAU/6;k?p.lineTo(x+r*Math.cos(q),y+r*S2(q)):p.moveTo(x+r,y)}p.closePath()};
const GR=new Path2D();for(const[x,y]of HH)hx(GR,x,y,hr);for(const[x,y]of D.X)hx(GR,x,y,hr);
const bx=[-496,-431,642,683];
const sfx=[],s=(t,n,g=-14,p=0)=>sfx.push([+t.toFixed(3),n,g,p]);
// ---------- guion de paises: [codigo, linea, palabra, tipo]  tipo: 0 cabe | [veredicto linea, palabra, linea fin]
const RD=[['a','RONDA 1','LOS VECINOS',[['PT','a1','Portugal'],['AD','a3','Andorra'],['FR','a4','¿Y',['a4','sola','a5']],['MA','a6','Marruecos',['a6','dentro','a6']]]],
['b','RONDA 2','EUROPA',[['DE','b1','Alemania'],['GR','b3','Grecia'],['ME','b3','Montenegro'],['LU','b3','Luxemburgo'],['MT','b4','Malta',['b4','No','']],['LI','b4','Liechtenstein',['b4','Tampoco','b4']],['SM','b5','San'],['MC','b5','Mónaco'],['VA','b5','Vaticano']]],
['c','RONDA 3','AMÉRICA',[['MX','c1','Con',['c2','cabe','c2']],['AR','c3','Y',['c4','cinco','c4']],['EC','c5','Ecuador'],['UY','c5','Uruguay'],['CR','c6','Costa',['c6','no','c6']],['SV','c7','El']]],
['d','RONDA 4','ASIA',[['TH','d1','Tailandia',['d1','no','d1']],['JP','d2','Japón'],['KR','d4','Corea'],['TL','d4','Timor'],['BN','d4','Brunéi'],['SG','d4','Singapur'],['MV','d4','Maldivas']]],
['e','RONDA 5','ÁFRICA',[['KE','e1','Kenia',['e1','grande','e1']],['CM','e2','Camerún'],['GQ','e3','Guinea'],['MU','e5','Mauricio'],['SC','e5','Seychelles']]],
['f','RONDA 6','ORIENTE MEDIO',[['IQ','f1','Irak'],['GE','f2','Georgia',['f2','no','f2']],['AM','f3','Armenia'],['KW','f3','Kuwait'],['QA','f3','Catar'],['BH','f4','Baréin']]],
['g','RONDA 7','OCEANÍA',[['PG','g1','Papúa'],['SB','g3','Islas'],['VU','g3','Vanuatu'],['KI','g3','Kiribati'],['TO','g3','Tonga'],['PW','g3','Palaos'],['TV','g3','Tuvalu'],['NR','g3','Nauru']]],
['h','RONDA 8','LOS GIGANTES',[['US','h1','Estados',['h1','caben','h2']],['CN','h3','China',['h3','diecinueve','']],['RU','h3','Rusia',['h3','treinta','h4']]]],
['x','RONDA 9','LOS MÁS APRETADOS',[['BD','x1','Bangladés'],['KR','x2','Corea'],['NL','x2','Países'],['BE','x2','Bélgica'],['RW','x3','Ruanda'],['BI','x3','Burundi'],['HT','x3','Haití'],['SV','x3','El'],['IL','x3','Israel'],['LB','x3','Líbano'],['SG','x3','Singapur']]],
['j','RONDA FINAL','EL MÁXIMO POSIBLE',[['VA','j1','Vaticano'],['MC','j1','Mónaco'],['NR','j1','Nauru'],['TV','j1','Tuvalu'],['SM','j1','Marino'],['LI','j1','Liechtenstein'],['MH','j1','Marshall'],['KN','j1','Cristóbal'],['MV','j1','Maldivas'],['MT','j1','Malta'],['GD','j3','Granada'],['VC','j3','Vicente'],['BB','j3','Barbados'],['AG','j3','Antigua'],['PW','j3','Palaos'],['SC','j3','Seychelles'],['AD','j3','Andorra'],['LC','j3','Lucía'],['FM','j3','Micronesia'],['SG','j3','Singapur'],['TO','j3','Tonga'],['DM','j3','Dominica'],['BH','j4','Baréin'],['KI','j4','Kiribati'],['ST','j4','Tomé'],['KM','j4','Comoras'],['MU','j4','Mauricio'],['LU','j4','Luxemburgo'],['WS','j4','Samoa'],['CV','j4','Cabo'],['TT','j6','Trinidad'],['BN','j6','Brunéi'],['PS','j6','Palestina'],['CY','j6','Chipre'],['LB','j7','Líbano'],['GM','j7','Gambia'],['JM','j8','Jamaica'],['QA','j9','Catar'],['VU','j9','Vanuatu'],['ME','j9','Montenegro'],['BS','j9','Bahamas'],['TL','j10','Timor'],['SZ','j10','Esuatini'],['KW','j11','Kuwait'],['FJ','j11','Fiyi'],['SI','j11','Eslovenia'],['SV','j12','El'],['IL','j13','Israel'],['BZ','j13','Belice'],['DJ','j13','Yibuti'],['MK','j15','Macedonia'],['RW','j15','Ruanda'],['HT','j16','Haití'],['BI','j16','Burundi'],['GQ','j16','Guinea'],['AL','j17','Albania'],['SB','j18','Islas'],['AM','j19','Armenia',['j20','No','j20']]]]];
const FINJ=a('k1')-.1,VOZ={PT:'pt',FR:'fr',MX:'mx',AR:'ar',JP:'jp',US:'us'},ORI={PT:[-410,45,1],FR:[430,-720,1],MA:[-360,900,1]};
const EV=[];const RO=RD.map((r,i)=>{const t=a(r[0]+'0')-.55;return{i,k:r[0],t,ti:r[1],su:r[2]}});RO.forEach((r,i)=>r.t1=i+1<RO.length?RO[i+1].t:1e9);
RD.forEach((r,i)=>{let sum=0,n=0;r[3].forEach(([k,l,p,v])=>EV.push({k,r:i,C:C[k],t:tw(l,p)-.32,v,idx:EV.length}))});
EV.forEach((e,i)=>{const nx=EV[i+1]&&EV[i+1].r==e.r?EV[i+1].t:RO[e.r].t1<1e9?RO[e.r].t1:FINJ;const big=e.C.a>40000?1:e.C.a>8000?.6:.25;const q=e.v;
 if(q){e.nf=tw(q[0],q[1])-.05;e.t1=q[2]?Math.max(b(q[2]),e.nf+1.1)+.05:nx-.02;e.t1=Math.min(e.t1,nx+.05);}
 else{const dt=nx-e.t;e.tp=e.t+Math.min(mix(.34,1.15,big),dt*.5);if(VOZ[e.k]){const l=T.L.find(l=>l.q==VOZ[e.k]);e.tp=Math.max(e.tp,l.b-.35)}e.te=Math.min(e.tp+mix(.28,1.9,big),Math.max(nx+.22,e.tp+.28));if(e.te<e.tp+.2)e.te=e.tp+.2}
 // camara y escenario
 const w=e.C.w,h=e.C.h;e.s=Math.min(.8,1700/(w+1138),850/Math.max(h,1090));if(e.s>.7)e.s=.8;e.cx=642-890/e.s;e.cy=126-36/e.s;const px=(30+1850-1138*e.s-40)/2;e.sx=(px-960)/e.s+e.cx;e.sy=e.cy+(-20)/e.s;
 const m=Math.max(w,h)*e.s;e.z=1;if(m<110){for(const z of [2,3,5,10,20,50,100,200,500])if(m*z<=300)e.z=z}
 e.fl=mix(.36,.62,hs(i*3.1));const an=[2.6,3.5,3.14,2.2,4.1][i%5];const R0=1500/e.s;e.o=ORI[e.k]&&e.r==0?ORI[e.k]:[e.sx+Math.cos(an)*R0,e.sy-S2(an)*R0*.8,e.z];e.sp=(hs(i*5)-.5)*1.6});
for(const r of RO){let q=0,n=0;const f=1/500;for(const e of EV.filter(e=>e.r==r.i)){if(!e.v){e.s0=q*f;q+=e.C.a;n++;e.s1=q*f;e.i0=Math.max(0,Math.ceil(e.s0-.5));e.i1=Math.min(NH,Math.max(e.i0,Math.ceil(e.s1-.5)))}e.sum=q;e.n=n;e.pct=q/A0*100;if(e.v)e.sob=e.C.a-(A0-q)}r.E=EV.filter(e=>e.r==r.i);if(q>A0)throw new Error('pasa '+r.k);if(process.env.V)console.log(r.k,n,co(q/A0*100,3),A0-q,r.E.filter(e=>e.v).map(e=>e.k+' '+nf(e.sob)).join(' '))}
// ---------- sonidos
for(const r of RO){s(r.t,'whoosh_fast',-17);s(a(r.k+'0'),'impact_punch',-19)}
let ul=-9;for(const e of EV){const big=e.C.a>40000;if(e.t-ul>.25){s(e.t,big?'whoosh_passby':'whoosh_fast',big?-20:-27,-.4);ul=e.t}if(e.v){s(e.nf,'boing',-15);s(e.nf+.05,'impact_punch',-20);s(e.t1-.05,'whoosh_fast',-19,-.5)}else{const n=Math.min(9,Math.max(1,Math.round((e.te-e.tp)/.2)));for(let i=0;i<n;i++)s(e.tp+(e.te-e.tp)*i/n,'gota',-25+2*hs(i+e.idx),.3);s(e.te-.03,big?'campana':'tic',big?-19:-22,.3)}}
s(a('i1'),'whoosh_passby',-18);s(a('i2')-.3,'whoosh_fast',-18);s(tw('i2','hexágono'),'campana',-18);s(a('k1')-.1,'crowd_cheer',-15);s(tw('k1','cincuenta'),'impact_punch',-14);s(a('k3')-.2,'whoosh_fast',-18);[tw('k4','Portugal'),tw('k4','Suiza'),tw('k4','Andorra')].forEach(t=>s(t,'campana',-19));s(a('k5')-.2,'whoosh_fast',-17);
// ---------- camara
const BASE=[642-890/.8,126-45,.8];const KC=[[0,70,60,.45],[.01,70,-25,.7]];KC.push([a('i2')-.5,...BASE]);
for(const e of EV)KC.push([e.t-(e.s<.8?.35:.1),e.cx,e.cy,e.s]);for(const r of RO)KC.push([r.t,...BASE]);KC.push([a('k1')-.3,...BASE]);KC.push([a('k5')-.35,70,90,.72]);KC.sort((p,q)=>p[0]-q[0]);
const KK=[KC[0]];for(const k of KC.slice(1)){const q=KK[KK.length-1];if(Math.abs(q[3]-k[3])>.004||Math.abs(q[1]-k[1])>5)KK.push(k)}
const cam=t=>{let v=KK[0].slice(1);for(let i=1;i<KK.length;i++){const k=KK[i];if(t<k[0])break;const u=sm((t-k[0])/(k[0]<.1?3.2:.75));const l=Math.exp(mix(Math.log(v[2]),Math.log(k[3]),u));
 // ancla: interpola en pantalla
 v=[mix(v[0],k[1],u),mix(v[1],k[2],u),l]}const z=v[2]*(1+.007*S2(t*.45));return{x:v[0]+S2(t*.31)*5/z,y:v[1]+S2(t*.23+1)*4/z,s:z}};
const X=(q,x)=>(x-q.x)*q.s+960,Y=(q,y)=>(y-q.y)*q.s+540;
// ---------- pintar bandera cubriendo caja
const cub=(g,k,x,y,w,h)=>{const m=E.img('f_'+k.toLowerCase()),z=Math.max(w/4,h/3);g.drawImage(m,x+w/2-2*z,y+h/2-1.5*z,4*z,3*z)};
const own=(e,n)=>{const p=new Path2D();for(let i=e.i0;i<e.i0+n;i++){hx(p,HH[i][0],HH[i][1],hr*1.02);for(const q of EX[i]||[])hx(p,q[0],q[1],hr*1.02)}return p};
const obx=e=>{if(!e.bb){let q=[1e9,1e9,-1e9,-1e9];const N=HH.slice(e.i0,e.i1);for(const[x,y]of N)q=[Math.min(q[0],x),Math.min(q[1],y),Math.max(q[2],x),Math.max(q[3],y)];e.bb=[q[0]-hr*1.6,q[1]-hr*1.6,q[2]+hr*1.6,q[3]+hr*1.6]}return e.bb};
const mini=(g,e,k)=>{const j=cl(Math.floor(e.s0),0,NH-1),f=hr*Math.max(.3,Math.sqrt(e.C.a/500))*k,x=HH[j][0]+(hs(e.idx)-.5)*hr*.7,y=HH[j][1]+(hs(e.idx+50)-.5)*hr*.7;const p=new Path2D();hx(p,x,y,f);g.save();g.clip(p);cub(g,e.k,x-f,y-f,2*f,2*f);g.restore();g.lineWidth=1.4;g.strokeStyle=K;g.stroke(p)};
// capa de España ya rellena (cache)
const LS=1.7,LX=bx[0]-20,LY=bx[1]-20;const lay=createCanvas(Math.ceil(1180*LS),Math.ceil(1160*LS)),lc=lay.getContext('2d');let LK='';
const capa=(r,done)=>{const key=r+':'+done.length;if(key==LK)return;LK=key;lc.setTransform(1,0,0,1,0,0);lc.clearRect(0,0,lay.width,lay.height);lc.setTransform(LS,0,0,LS,-LX*LS,-LY*LS);lc.save();lc.clip(ESP);const g=lc.createLinearGradient(0,-431,0,683);g.addColorStop(0,'#76d65f');g.addColorStop(1,'#43ab44');lc.fillStyle=g;lc.fillRect(LX,LY,1180,1160);
 for(const e of done)if(e.i1>e.i0){const q=obx(e);lc.save();lc.clip(own(e,e.i1-e.i0));cub(lc,e.k,q[0],q[1],q[2]-q[0],q[3]-q[1]);lc.restore()}for(const e of done)if(e.i1<=e.i0)mini(lc,e,1);
 lc.lineWidth=.9;lc.strokeStyle='rgba(10,40,15,.34)';lc.stroke(GR);lc.restore();
 lc.lineWidth=1.6;lc.strokeStyle='rgba(20,32,46,.8)';for(const e of done)if(e.i1-e.i0>1){}
 lc.lineJoin='round';lc.lineWidth=5.5;lc.strokeStyle='#fff';lc.stroke(ESP);lc.lineWidth=2.6;lc.strokeStyle='#1d5a22';lc.stroke(ESP)};
// ---------- estado
const est=t=>{let r=null;for(const x of RO)if(t>=x.t)r=x;if(!r)return{r:null,E:[],pct:0,n:0,fil:0,cur:null,free:A0};const L=r.E.filter(e=>t>=e.t);let pct=0,n=0,fil=0,sum=0,cur=null;for(const e of L){if(!e.v&&t>=e.tp){const u=cl((t-e.tp)/(e.te-e.tp));sum+=e.C.a*u;n=e.n;fil=e.i0+Math.floor((e.i1-e.i0)*u)}cur=e}return{r,E:L,pct:sum/A0*100,n,fil,cur,free:A0-sum}};
// ---------- pais en escena
const pos=(e,t)=>{const u=cl((t-e.t)/e.fl),k=e.idx%3==1?back(u):eo(u);let x=mix(e.o[0],e.sx,k),y=mix(e.o[1],e.sy,k)-S2(Math.PI*u)*90*(e.idx%2?1:-.6)/e.s*.8,z=mix(e.o[2]||e.z,e.z,eo(u)),ro=e.sp*(1-k),al=1;
 y+=S2(t*2.1+e.idx)*7/e.s;ro+=S2(t*1.5+e.idx)*.018;
 if(e.v){const v=e.nf;if(t>v-.45&&t<v){const q=ss((t-v+.45)/.45);x+=q*150/e.s}else if(t>=v){const q=cl((t-v)/.5);x+=(150*(1-back(q))+S2((t-v)*46)*16*Math.exp(-(t-v)*5))/e.s}if(t>e.t1-.42){const q=cl((t-e.t1+.42)/.5);x-=q*q*2600/e.s*(e.s<.4?.7:1);y-=S2(q*Math.PI)*160/e.s;ro-=q*1.5}}
 else{if(t>e.tp-.16&&t<e.tp){z*=1+.09*S2((t-e.tp+.16)/.16*Math.PI)}if(t>e.tp){const q=cl((t-e.tp)/(e.te-e.tp));al=1-ss(q,.55,1);z*=1-.35*q}}
 return{x,y,z,ro,al}};
const area=r=>{let q=0;for(let i=0,j=r.length-1;i<r.length;j=i++)q+=r[j][0]*r[i][1]-r[i][0]*r[j][1];return Math.abs(q/2)};
const polo=C_=>{if(C_.q)return C_.q;const r=C_.r.reduce((m,x)=>area(x)>area(m)?x:m),X_=r.map(p=>p[0]),Y_=r.map(p=>p[1]),x0=Math.min(...X_),x1=Math.max(...X_),y0=Math.min(...Y_),y1=Math.max(...Y_);const dn=(x,y)=>{let k=false,d=1e9;for(let i=0,j=r.length-1;i<r.length;j=i++){const[a,b]=r[i],[e,f]=r[j];if((b>y)!=(f>y)&&x<(e-a)*(y-b)/(f-b)+a)k=!k;const L=(e-a)**2+(f-b)**2||1e-9,u=cl(((x-a)*(e-a)+(y-b)*(f-b))/L);d=Math.min(d,Math.hypot(x-a-u*(e-a),y-b-u*(f-b)))}return k?d:-d};let m=[0,0,-1e9];for(let i=1;i<24;i++)for(let j=1;j<24;j++){const x=mix(x0,x1,i/24),y=mix(y0,y1,j/24),d=dn(x,y);if(d>m[2])m=[x,y,d]}return C_.q=[m[0],m[1],Math.max(m[2],1e-4),x0,y0,x1,y1]};
const pais=(q,e,t)=>{const fin=e.v?e.t1+.1:e.te;if(t>fin||t<e.t)return;const p=pos(e,t),S=q.s*p.z;if(p.al<=0)return;const x=X(q,p.x),y=Y(q,p.y);const path=e.C.p();c.save();c.globalAlpha=p.al;c.translate(x,y);c.rotate(p.ro);
 c.save();c.translate(9,13);c.scale(S,S);c.fillStyle='rgba(8,20,40,.3)';c.fill(path);c.restore();
 c.save();c.scale(S,S);c.lineJoin='round';c.lineWidth=12/S;c.strokeStyle='#fff';c.stroke(path);c.lineWidth=5/S;c.strokeStyle=K;c.stroke(path);c.save();c.clip(path);cub(c,e.k,-e.C.w/2,-e.C.h/2,e.C.w,e.C.h);if(e.k=='US'){const z=polo(e.C);cub(c,'US',z[3],z[4],z[5]-z[3],z[6]-z[4])}if(e.v&&t>e.nf){c.fillStyle=`rgba(226,30,40,${.28+.14*S2(t*11)})`;c.fillRect(-e.C.w/2,-e.C.h/2,e.C.w,e.C.h)}
 c.restore();c.restore();const m=Math.min(e.C.w,e.C.h)*S,pl=polo(e.C),fx=pl[0]*S,fy=pl[1]*S,r=cl(pl[2]*S*1.05,24,125);const vz=VOZ[e.k],h=vz?T.hab(vz,t):{talk:0,l:null};
 if(m>34)E.cara(fx,fy,r,t,e.k.toLowerCase(),{m:e.v&&t>e.nf?(e.idx%2?'triste':'enojo'):h.l?'feliz':e.v&&t>e.nf-.6?'miedo':'feliz',talk:h.talk,look:[.8,0]});c.restore();
 if(e.z>1&&t>e.t+e.fl*.8&&(e.v||t<e.tp)){txt('LUPA ×'+e.z,x,y+e.C.h*S/2+40,34,{f:'#ffd23f'})}
 if(h.l)BO.push(()=>T.boc(vz,t,x+fx+r*.5,y+fy-r*.8,{mw:520,z:44}))};
let BO=[];
const vuelan=(q,e,t)=>{if(e.v||t<e.tp-.05||t>e.te+.05)return;const n=Math.max(1,e.i1-e.i0),d=e.te-e.tp,hT=Math.min(.42,d*.6),z=e.z,st=Math.max(1,Math.floor(n/420));const m=E.img('f_'+e.k.toLowerCase());for(let j=0;j<n;j+=st){const tj=e.tp+(d-hT)*(j/n)*1,u=(t-tj)/hT;if(u<=0||u>=1)continue;const i=cl(e.i0+j,0,NH-1),h1=hs(j*1.7+e.idx),h2=hs(j*2.3+e.idx*7);const x0=e.sx+(h1-.5)*e.C.w*z*.7,y0=e.sy+(h2-.5)*e.C.h*z*.7,k=ss(u);const x=mix(x0,HH[i][0],k),y=mix(y0,HH[i][1],k)-S2(Math.PI*u)*(60+130*h1)/q.s*.8;const r=hr*q.s*mix(1.5,1,u);const p=new Path2D();hx(p,X(q,x),Y(q,y),r);c.save();c.clip(p);c.drawImage(m,h1*760,h2*560,200,170,X(q,x)-r,Y(q,y)-r,2*r,2*r);c.restore();c.lineWidth=1.6;c.strokeStyle=K;c.stroke(p)}};
// ---------- mundo
const mundo=(t,q,o={})=>{const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#58b4ea');g.addColorStop(1,'#3a8ed2');c.fillStyle=g;c.fillRect(0,0,W,H);
 c.lineWidth=4;c.lineCap='round';c.strokeStyle='rgba(255,255,255,.17)';for(let i=0;i<46;i++){const x=((hs(i)*2300+t*14*(.6+hs(i+9)))%2300)-190,y=hs(i+77)*H+S2(t+i)*5;c.beginPath();c.arc(x,y,13,Math.PI*1.15,Math.PI*1.85);c.arc(x+25,y,13,Math.PI*1.15,Math.PI*1.85);c.stroke()}
 c.save();c.translate(960,540);c.scale(q.s,q.s);c.translate(-q.x,-q.y);c.lineJoin='round';c.lineWidth=13/q.s;c.strokeStyle='rgba(255,255,255,.28)';c.stroke(BG);c.fillStyle='#f4ead0';c.fill(BG);c.lineWidth=2/q.s;c.strokeStyle='#bfae86';c.stroke(BG);
 // recuadro Canarias
 c.lineWidth=4/q.s;c.fillStyle='rgba(63,150,214,.96)';c.strokeStyle='#fff';c.beginPath();c.roundRect(-428,482,512,218,18);c.fill();c.stroke();
 const st=est(t);const gu=ss(t,a('i2')-.2,a('i2')+1.1);
 c.save();c.translate(7/q.s,11/q.s);c.fillStyle='rgba(8,20,40,.28)';c.fill(ESP);c.restore();
 // vaciado entre rondas
 const r=st.r;const dn=st.E.filter(e=>!e.v&&t>=e.te);const vac=r&&r.i>0?cl((t-r.t)/.6):1;
 capa(r?r.i:-1,dn);const pinta=()=>c.drawImage(lay,LX,LY,lay.width/LS,lay.height/LS);
 if(vac<1){const P=RO[r.i-1],pd=P.E.filter(e=>!e.v);capa(P.i,pd);pinta();c.save();const wx=mix(bx[0]-60,bx[2]+60,ss(vac));c.beginPath();c.moveTo(bx[0]-80,-600);c.lineTo(wx+80,-600);c.lineTo(wx-80,900);c.lineTo(bx[0]-80,900);c.closePath();c.clip();capa(r.i,dn);pinta();c.restore()}else pinta();
 for(const e of st.E)if(!e.v&&t>=e.tp&&t<e.te){const n=e.i1-e.i0,v=Math.floor(n*cl((t-e.tp-.12)/(e.te-e.tp-.12)));if(v>0){const z=obx(e);c.save();c.clip(ESP);c.clip(own(e,v));cub(c,e.k,z[0],z[1],z[2]-z[0],z[3]-z[1]);c.lineWidth=.9;c.strokeStyle='rgba(10,40,15,.34)';c.stroke(GR);c.restore()}else if(n<=0)mini(c,e,back(cl((t-e.tp)/(e.te-e.tp))))}
 if(gu<1){c.save();const R=gu*1500;c.beginPath();c.rect(-3000,-3000,6000,6000);c.arc(bx[0],0,R,0,TAU,true);c.clip('evenodd');c.save();c.clip(ESP);cub(c,'ES',-496,-470,1138,911);cub(c,'ES',-410,495,480,190);c.restore();c.lineWidth=7;c.strokeStyle='#fff';c.stroke(ESP);c.lineWidth=3;c.strokeStyle=K;c.stroke(ESP);c.restore()}
 // brillo al llenarse
 for(const e of st.E)if(!e.v&&e.C.a>8000&&t>=e.te&&t<e.te+.5){c.save();c.clip(ESP);c.globalAlpha=.45*(1-(t-e.te)/.5);c.fillStyle='#fff';c.fill(own(e,e.i1-e.i0));c.restore()}
 c.restore();return st};
const carES=(t,q,st)=>{const h=T.hab('es',t);const u=st.pct/100,nf_=st.cur&&st.cur.v&&t>st.cur.nf-.5&&t<st.cur.t1;let fx=mix(20,330,ss(u,0,.55));fx=mix(fx,20,ss(u,.62,.85));const fy=mix(10,-20,u);fx+=210*(1-ss(t,a('i2'),a('i2')+1));const sc=q.s*(q.s<.6?1.1:1);const r=105*sc/.8*mix(1,.86,u);const x=X(q,fx),y=Y(q,fy);const ln=h.l?h.l.id:'';
 const m=ln=='h4'?'miedo':ln=='j14'?'miedo':ln=='x5'||ln=='g2'||ln=='j5'?'sorpresa':h.l?'feliz':nf_?'sorpresa':u>.9?'orgullo':u>.6?'duda':'feliz';
 c.save();if(u>.05){c.globalAlpha=.93}E.cara(x,y,r,t,'es',{m,talk:h.talk,look:[-.8,.1]});c.restore();if(h.l)BO.push(()=>T.boc('es',t,x,y-r*.75,{mw:560,z:46}))};
// ---------- HUD
const flag=(k,x,y,w,al=1)=>{const h=w*.68;c.save();c.globalAlpha*=al;E.rr(x,y,w,h,7);c.fillStyle='#fff';c.fill();c.save();c.clip();const m=E.img('f_'+k.toLowerCase());c.drawImage(m,0,30,1024,708,x,y,w,h);c.restore();c.lineWidth=4;c.strokeStyle=K;c.stroke();c.restore()};
const hud=(t,st)=>{const r=st.r;if(!r||t>FINJ+.2&&t>a('k3')-.2)return;const o=ss(t,RO[0].t,RO[0].t+.4);c.save();c.globalAlpha=o;const u0=t-r.t;
 // ronda
 if(u0>1.7){const k=back(cl((u0-1.7)/.35));c.save();c.translate(34,34);c.scale(k,k);c.font='34px Lil';const w1=c.measureText(r.ti).width+36,w2=c.measureText(r.su).width+40;E.caja(0,0,w1+w2,66,{r:16,f:'#fff',lw:5,sh:6});E.rr(0,0,w1,66,[16,0,0,16]);c.fillStyle='#e8323c';c.fill();c.lineWidth=5;c.strokeStyle=K;c.stroke();txt(r.ti,w1/2,34,34,{lw:0});txt(r.su,w1+w2/2,34,34,{lw:0,f:K});c.restore()}
 // contador
 const nof=st.cur&&st.cur.v&&t>st.cur.nf&&t<st.cur.t1;const pct=st.pct;const pl=st.cur&&!st.cur.v&&t>=st.cur.tp?Math.exp(-(t-st.cur.tp)*7):0;c.save();c.translate(1510,28);E.caja(0,0,376,146,{r:20,f:'#fff',lw:5,sh:7});flag('ES',18,20,62);txt('DENTRO',92,42,34,{al:'left',lw:0,f:K});txt(String(st.n),350,48,72+16*pl,{al:'right',lw:0,f:'#1f8f36'});
 E.rr(18,76,340,34,10);c.fillStyle='#dfe5ec';c.fill();c.save();c.clip();c.fillStyle=nof?'#e8323c':pct>90?'#ff8a1e':'#43c04c';c.fillRect(18,76,340*Math.min(1,pct/100),34);c.restore();c.lineWidth=4;c.strokeStyle=K;c.stroke();txt((pct>99.9&&pct<99.999?co(Math.floor(pct*100)/100,2):co(pct,pct<10?2:1))+' %',188,95,27,{lw:0,f:K});txt(nf(st.free)+' km² libres',188,129,24,{lw:0,f:'#51606f'});c.restore();
 // pais actual
 const e=st.cur;if(e&&t<(e.v?e.t1:Math.max(e.te+1.4,e.t+1.6))){const k=back(cl((t-e.t)/.28));c.save();c.translate(34,1046);c.scale(k,k);c.font='46px Lil';const nm=e.C.n.toUpperCase(),w=Math.max(c.measureText(nm).width,190)+230;const ok=!e.v;E.caja(0,-112,w,112,{r:20,f:ok?'#fff6d6':'#ffdcdc',lw:5,sh:7});flag(e.k,18,-92,104);txt(nm,142,-72,46,{al:'left',lw:0,f:K});txt((e.C.a<10?co(e.C.a,2):nf(e.C.a))+' km²',142,-30,30,{al:'left',lw:0,f:'#51606f'});if(ok?t>e.tp:t>e.nf)ic(ok?'check-mark-button':'cross-mark',w-48,-56,66,{k:back(cl((t-(ok?e.tp:e.nf))/.25))});c.restore()}
 // siguen
 const Q=r.E.filter(e=>e.t>t).slice(0,4);if(Q.length&&u0>1.7){const w=128+Q.length*74;c.save();c.translate(1886-w,968);E.caja(0,0,w,78,{r:18,f:'#fff',lw:5,sh:6});txt('SIGUEN',66,40,26,{lw:0,f:'#51606f'});Q.forEach((e,i)=>flag(e.k,122+i*74,18,62,1-i*.17));c.restore()}
 c.restore();
 // no cabe
 if(nof){const e=st.cur,k=pop(t-e.nf,e.t1-e.nf,.25,.18);const s2=e.r==0&&e.k=='MA'?'FALTAN '+nf(e.sob)+' km²':'SOBRAN '+nf(e.sob)+' km²';c.save();c.translate(520,820);c.rotate(-.06);c.scale(k,k);E.caja(-265,-66,530,128,{r:18,f:'#e8323c',lw:7,sh:9});txt('¡NO CABE!',0,-20,74,{});txt(s2,0,36,36,{lw:.16,f:'#ffe37a'});c.restore()}
 // los que ya estan dentro
 const ce=st.cur,li=ce?(ce.v?ce.t1:ce.te)+.05:1e9;const Lq=st.E.filter(e=>!e.v&&t>=e.te);if(Lq.length&&t>li&&u0>1.8&&t<r.t1-.1&&r.k!='h'&&t<FINJ){const n=Lq.length,co_=n<=4?2:n<=6?3:n<=12?4:n<=30?6:8,w=Math.min(230,780/co_-16),ro=Math.ceil(n/co_),pv=r.E.find(e=>e.t>t);const al=ss(t,li,li+.2)*(pv?1-ss(t,pv.t-.18,pv.t):1);c.save();c.globalAlpha*=al;txt(r.k=='j'?'YA VAN '+n:'DENTRO: '+n,470,470-ro*w*.41-54,58,{g:WG});Lq.forEach((e,i)=>{const cc=i%co_,f=Math.floor(i/co_),en=Math.min(co_,n-f*co_);const x=470+(cc-(en-1)/2)*(w+18),y=490+(f-(ro-1)/2)*(w*.68+16)+S2(t*3+i)*4;const k=back(cl((t-li-i*.012)/.28));flag(e.k,x-w*k/2,y-w*.34*k,w*k)});c.restore()}
 if(r.k=='j'){const t0=tw('j0','del'),k=pop(t-t0,a('j1')-.35-t0,.3,.2);if(k>0){c.save();c.translate(470,480);c.scale(k,k);E.caja(-400,-210,800,420,{r:28,f:'#fff',lw:7,sh:11});txt('DEL MÁS PEQUEÑO',0,-150,56,{lw:0,f:K});txt('AL MÁS GRANDE',0,150,64,{lw:0,f:'#e8323c'});['VA','NR','SM','MT','AD','LU','JM'].forEach((q,i)=>{const w=44+i*15,u=back(cl((t-t0-.25-i*.12)/.28));const x=[-350,-285,-208,-117,-10,112,250][i]+w/2-10;flag(q,x-w*u/2,-w*.34*u+S2(t*4+i)*5,w*u)});c.restore()}}
 // titulo de ronda
 const k=pop(u0-.1,1.75,.3,.2);if(k>0){c.save();c.translate(470,470);c.scale(k,k);c.rotate(-.035);txt(r.ti,0,-62,r.ti.length>8?104:128,{g:GO});txt(r.su,0,54,r.su.length>13?66:88,{g:WG});c.restore()}};
const LLA=[['a7',0,'2 PAÍSES · 18 % LLENO','#ffd23f'],['b6',0,'¡7 PAÍSES! · 99,99 %','#7be07b'],['c7',2.2,'3 PAÍSES · 95 %','#ffd23f'],['d5',0,'6 PAÍSES · 98,8 %','#7be07b'],['e5',2.4,'4 PAÍSES · QUEDAN 58 km²','#7be07b'],['f4',3.2,'5 PAÍSES','#ffd23f'],['g3',5.8,'¡8 PAÍSES!','#7be07b'],['h1',2.2,'EE. UU. = 19,4 ESPAÑAS','#ffd23f'],['h3',1.6,'CHINA = 19 ESPAÑAS','#ffd23f'],['h3',tw('h3','treinta')-a('h3'),'RUSIA = 33,8 ESPAÑAS','#ffd23f'],['x1',1.4,'175 MILLONES','#ffd23f',1],['x2',3.6,'257 MILLONES','#ffd23f',1],['x4',1,'¡325 MILLONES DE PERSONAS!','#ff9a6b',1],['j2',0,'10 PAÍSES · MENOS DEL 1 %','#ffd23f'],['j4',4.6,'¡30 PAÍSES!','#ffd23f'],['j9',2.8,'41 PAÍSES','#ffd23f'],['j13',2.6,'50 PAÍSES','#ffd23f'],['j18',3,'¡57 PAÍSES! · 99,8 %','#ff9a6b']];
for(const l of LLA)s(a(l[0])+l[1],'pop_in',-20);
const llam=t=>{for(let i=0;i<LLA.length;i++){const[k0,d,tx,f,p]=LLA[i],t0=a(k0)+d,k=pop(t-t0,2.5,.28,.2);if(k<=0)continue;c.font='46px Lil';const w=c.measureText(tx).width+(p?120:64);c.save();c.translate(1000,96);c.rotate(-.02);c.scale(k,k);E.caja(-w/2,-42,w,84,{r:18,f,lw:6,sh:8});if(p)ic('busts-in-silhouette',-w/2+52,0,62);txt(tx,p?34:0,3,46,{lw:0,f:K});c.restore()}};
// ---------- intro
const RND=['PT','DE','JP','UY','GR','CM','IQ','EC','AL','SV'];
const intro=(t,q)=>{const e1=a('i2')-.35;if(t<e1){for(let i=0;i<RND.length;i++){const k=RND[i],C_=C[k],an=i/RND.length*TAU+t*.22,u=eo((t-.15*i*.6)/.7),X0=(i%2?1680:240)+(Math.floor(i/2)%2?-70:70)*(i%2?-1:1),Y0=300+Math.floor(i/2)*165;const S=cl(190/Math.max(C_.w,C_.h),.05,1)*u*(1-ss(t,e1-.35,e1));if(S<=.01)continue;c.save();c.translate(X0,Y0+S2(t*2.4+i)*12);c.rotate(S2(t*1.3+i)*.1);c.scale(S,S);const p=C_.p();c.lineJoin='round';c.lineWidth=11/S;c.strokeStyle='#fff';c.stroke(p);c.lineWidth=4/S;c.strokeStyle=K;c.stroke(p);c.save();c.clip(p);cub(c,k,-C_.w/2,-C_.h/2,C_.w,C_.h);c.restore();c.restore();c.save();c.globalAlpha=u*(1-ss(t,e1-.35,e1));E.cara(X0,Y0+S2(t*2.4+i)*12,30,t,k.toLowerCase(),{m:i%3?'feliz':'risa'});c.restore()}
  const k=pop(t+.35,e1+.35,.35,.25);c.save();c.translate(960,130);c.scale(k,k);txt('¿CUÁNTOS PAÍSES CABEN',0,-38,104,{g:WG});txt('EN ESPAÑA?',0,72,138,{g:GO});c.restore();const tn=tw('i1','número');if(t>tn-.1){const k2=pop(t-tn+.1,e1-tn,.3,.2);c.save();c.translate(960,930);c.scale(k2,k2);E.caja(-230,-62,460,124,{r:24,f:'#fff',lw:7,sh:9});const v=Math.floor(hs(Math.floor(t*9))*90)+5;txt('¿ '+v+' ?',0,4,96,{lw:0,f:'#e8323c'});c.restore()}}
 // datos
 const d0=tw('i2','mide'),d1=tw('i2','hexágono'),d2=tw('i2','mil',1),dz=a('i4')-.3;const D3=[[d0,'506.050 km²','LO QUE MIDE ESPAÑA'],[d1,'1 ⬢ = 500 km²',''],[tw('i2','O'),null,'HEXÁGONOS']];
 D3.forEach(([t0,x,y],i)=>{const k=pop(t-t0,dz-t0-i*.05,.3,.2);if(k<=0)return;c.save();c.translate(470,300+i*190);c.scale(k,k);E.caja(-330,-78,660,156,{r:24,f:i==2?'#ffd23f':'#fff',lw:7,sh:9});if(i==1){const p=new Path2D();hx(p,-175,0,52);c.fillStyle='#5cc850';c.fill(p);c.lineWidth=6;c.strokeStyle=K;c.stroke(p);txt('=  500 km²',62,3,76,{lw:0,f:K})}else{txt(x||nf(1012*eo((t-t0)/1.1)),0,-18,84,{lw:0,f:K});txt(y,0,46,34,{lw:0,f:'#51606f'})}c.restore()});
 // regla
 const r0=tw('i4','cabe'),r1=tw('i4','Si'),fz=RO[0].t;[[r0,'check-mark-button','CABE','SE QUEDA','#d9f7d3'],[r1,'cross-mark','NO CABE','¡A LA CALLE!','#ffdcdc']].forEach(([t0,i_,x,y,f],i)=>{const k=pop(t-t0+.1,fz-t0+.1,.3,.2);if(k<=0)return;c.save();c.translate(470,380+i*260);c.rotate(i?.02:-.02);c.scale(k,k);E.caja(-340,-100,680,200,{r:28,f,lw:7,sh:10});ic(i_,-230,0,140);txt(x,90,-34,76,{lw:0,f:K});txt(y,90,46,58,{lw:0,f:i?'#d3222e':'#1f8f36'});c.restore()})};
// ---------- final
const L57=RO[9].E.filter(e=>!e.v).map(e=>e.k);const ISL=new Set('NR TV MH KN MV MT GD VC BB AG PW SC LC FM SG TO DM BH KI ST KM MU WS CV TT CY JM VU BS FJ SB'.split(' '));
const VC=[['PT','Portugal','×5,5'],['CH','Suiza','×12'],['AD','Andorra','×1.081']];
const fin=(t,q)=>{const t1=a('k1')-.05;if(t<t1)return;const k3=a('k3')-.25,k4=a('k4')-.25,k5=a('k5')-.3;
 if(t<k3){for(let i=0;i<57;i++){const u=(t-t1-.02*i)/2.6;if(u<=0||u>=1.6)continue;const x=470+(hs(i)-.5)*1500*u*.7,y=560-900*u*(.7+.5*hs(i+3))+1250*u*u;c.save();c.translate(x,y);c.rotate((hs(i+9)-.5)*7*u);flag(L57[i],-42,-29,84);c.restore()}
  const k=pop(t-t1,k3-t1,.35,.25);c.save();c.translate(470,500);c.scale(k,k);c.rotate(-.03);const z=1+.03*S2(t*5);txt('57',0,-40,400*z,{g:GO,lw:.12});txt('PAÍSES CABEN EN ESPAÑA',0,190,62,{g:WG});c.restore()}
 else if(t<k4){const o=ss(t,k3,k3+.25)*(1-ss(t,k4-.2,k4));c.save();c.globalAlpha=o;c.fillStyle='rgba(12,26,48,.72)';c.fillRect(0,0,W,H);const nI=L57.filter(k=>ISL.has(k)).length;const tm=tw('k3','islas');ic('desert-island',330,120,130);txt('31 DE LOS 57 SON ISLAS',1010,122,92,{g:GO,k:back(cl((t-tm)/.3))});
  L57.forEach((k,i)=>{const C0=12,x=150+(i%C0)*136,y=240+Math.floor(i/C0)*150;const u=back(cl((t-k3-.012*i)/.3));const is=ISL.has(k),h=ss(t,tm,tm+.4);const w=112*u*(is?1+.06*h*(1+S2(t*6+i)):1-.12*h);flag(k,x+56-w/2,y+38-w*.34+(is?-h*8*Math.abs(S2(t*3+i)):0),w,is?1:1-.72*h)});c.restore()}
 else if(t<k5){const o=ss(t,k4,k4+.25)*(1-ss(t,k5-.2,k5));c.save();c.globalAlpha=o;c.fillStyle='rgba(12,26,48,.66)';c.fillRect(0,0,W,H);txt('¿CUÁNTAS VECES CABE?',960,120,96,{g:WG});VC.forEach(([k,n,x],i)=>{const t0=tw('k4',n)-.1,u=back(cl((t-t0)/.35));if(t<t0)return;const cx=360+i*600;c.save();c.translate(cx,590);c.scale(u,u);E.caja(-265,-340,530,700,{r:32,f:'#fff6d6',lw:8,sh:12});const C_=C[k],S=300/Math.max(C_.w,C_.h);c.save();c.translate(0,-120+S2(t*2+i)*8);c.scale(S,S);const p=C_.p();c.lineJoin='round';c.lineWidth=6/S;c.strokeStyle=K;c.stroke(p);c.save();c.clip(p);cub(c,k,-C_.w/2,-C_.h/2,C_.w,C_.h);c.restore();c.restore();E.cara(0,-120+S2(t*2+i)*8,44,t,k.toLowerCase(),{m:'feliz'});txt(n.toUpperCase(),0,90,58,{lw:0,f:K});txt(x,0,230,i==2?132:158,{g:GO});c.restore()});c.restore()}
 else{const k=back(cl((t-k5)/.35));c.save();c.translate(960,170);c.scale(k,k);txt('¿QUÉ PAÍS',0,-46,110,{g:WG});txt('RELLENAMOS AHORA?',0,74,132,{g:GO});c.restore();if(t>tw('k5','Ponlo')-.1)txt('¡PONLO EN LOS COMENTARIOS!',960,1000,64,{k:back(cl((t-tw('k5','Ponlo')+.1)/.3))*(1+.02*S2(t*8)),g:WG})}};
const draw=t=>{c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;BO=[];const q=cam(t),st=mundo(t,q);carES(t,q,st);for(const e of st.E)vuelan(q,e,t);for(const e of st.E)pais(q,e,t);intro(t,q);hud(t,st);llam(t);fin(t,q);for(const f of BO)f()};
const mini_=n=>{c.setTransform(1,0,0,1,0,0);const t=n==2?a('j19')+.2:a('b1')+.3;const q=n==2?{x:60,y:-65,s:1.0}:{x:-300,y:-85,s:.9};mundo(t,q);
 if(n==2){E.cara(X(q,70),Y(q,20),185,t+1.2,'es',{m:'miedo',look:[-.5,-.3]});[['AM',-700,-90,1.3,-.2],['FR',760,-60,.42,.12],['DE',-660,290,.48,.2]].forEach(([k,x,y,z,ro])=>{const C_=C[k],p=C_.p(),S=q.s*z;c.save();c.translate(X(q,x),Y(q,y));c.rotate(ro);c.scale(S,S);c.lineJoin='round';c.lineWidth=20/S;c.strokeStyle='#fff';c.stroke(p);c.lineWidth=9/S;c.strokeStyle='#000';c.stroke(p);c.save();c.clip(p);cub(c,k,-C_.w/2,-C_.h/2,C_.w,C_.h);c.restore();const l=polo(C_);c.restore();c.save();c.translate(X(q,x),Y(q,y));c.rotate(ro);E.cara(l[0]*S,l[1]*S,Math.max(42,l[2]*S),t+.5,k.toLowerCase(),{m:'enojo'});c.restore()})}
 else{E.cara(X(q,20),Y(q,30),190,t+1.2,'es',{m:'miedo',look:[-1,0]});const C_=C.DE,p=C_.p(),S=q.s*.98;c.save();c.translate(420,660);c.rotate(-.05);c.scale(S,S);c.lineJoin='round';c.lineWidth=24/S;c.strokeStyle='#fff';c.stroke(p);c.lineWidth=11/S;c.strokeStyle='#000';c.stroke(p);c.save();c.clip(p);cub(c,'DE',-C_.w/2,-C_.h/2,C_.w,C_.h);c.restore();c.restore();E.cara(405,690,150,t+.4,'de',{m:'enojo',look:[1,0]})}};
return{draw,sfx,mini:mini_}};
