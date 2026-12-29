import * as A from './per.mjs';import * as D from './sets.mjs';import * as Q from './set2.mjs';import {pista} from './eng.mjs';
const{c,cl,mix,ss,sm,eo,back,pop,hs,S2,TAU,ic,W,H,INK,ORO,ORO2,CHA,NOC,ROS,TUR,VIN,P,IDS,NUM,CAM,per,rota,brillo,TX,ancho,rot}=A;const{SET,asiento,cen,uva,confeti,papeles,llave,calzon,rrrF,olla,silla,dial}=D;const{muneco,hallaca,llamas}=Q;
export default function(TL){
const L=TL.L,by=Object.fromEntries(L.map(l=>[l.id,l])),a=k=>{if(!by[k])throw new Error('linea '+k);return by[k].a},b=k=>by[k].b,pal=(k,i)=>by[k].w[i],TOT=TL.total,M=TL.M;
// ---- escenas
const LEAD={b8:1.5,c5:2.45,c20:2.2,d15:3.0,e8:1.5,f10:1.7,f7:1.2,g9:1.35,k1:1.7,l13:1.7,m10:1.35,r15:1.35,t1:2.3,u1:1.7,u3:2.0,u4:2.4,h1:1.3,n19:1.7,d2:1.1,d18:.8,c0:1.3,f1:.8,c29:.9,l11:.75,h12:.8,f19:.9,e1:1.0,u5:.7,b10:.5,f2:.6};
const E=[];L.forEach((l,i)=>{if(!i||l.sc!=L[i-1].sc)E.push({k:l.id,sc:l.sc,l:[l]});else E.at(-1).l.push(l)});E.forEach((e,i)=>{const pb=i?E[i-1].l.at(-1).b:0,g=e.l[0].a-pb;e.a=i?Math.max(pb+.08,e.l[0].a-(LEAD[e.k]??Math.min(.6,g*.55))):0});E.forEach((e,i)=>{e.b=i+1<E.length?E[i+1].a:TOT;e.i=i});
const esc=t=>{let i=0;while(i+1<E.length&&t>=E[i+1].a)i++;return E[i]};
// ---- cuando se rompe cada bola
const RV={it:'b10',co:'c10',ec:'c24',dk:'c40',jp:'d17',pe:'e18',br:'f18',cl:'g12',ar:'h11',mx:'l10',ve:'m13',x:'r7'},TB={es:-9,bb:-9};for(const k in RV)TB[k]=b(RV[k])+(k=='x'?1.25:.12);
const orden=Object.keys(RV).sort((p,q)=>TB[p]-TB[q]);const cub=(id,t)=>t<TB[id];
// ---- cuenta atras en pantalla (segundos que faltan)
const HU=[[0,722],[a('a2'),718],[a('d22')-.3,420],[a('l13')+.15,420],[a('l14')+.1,124],[a('m11'),62],[a('s6'),10.4],[M,0],[TOT,0]];
const falta=t=>{for(let i=1;i<HU.length;i++)if(t<HU[i][0]){const[p,q]=HU[i-1],[r,s]=HU[i];return i==4?mix(q,s,ss(t,p,r)):q+(s-q)*(t-p)/(r-p)}return 0};
const hora=t=>{const m=60-falta(t)/60;return m>=60?[12,0]:[23,m]};
// ---- voz y animo
const hab=(id,t)=>{const l=L.find(l=>l.q==id&&t>=l.a-.1&&t<l.b+.1);if(!l||t<l.a||t>=l.b)return 0;const e=TL.env[Math.floor(t*50)]||0;return e<.1?0:Math.min(1,e*1.2)};
const SUSTO=new Set('a2 a8 a12 c14 c16 c19 e4 f3 f5 g11 k3 l14 m11 h2 h6'.split(' '));
const AN={};for(const id of[...IDS,'bb']){const v=[[-9,'n']];L.forEach((l,i)=>{const pr=L[i-1];let m;if(l.q==id)m=l.m;else if(id=='x'&&SUSTO.has(l.id)&&t0ok(l))m='m';else if(l.m=='s'||l.m=='m')m=l.a>M-20?'n':'s';else if(l.m=='e')m=pr&&pr.q==id?'m':(hs(i+P[id].n)>.4?'d':'e');else if(l.m=='f'||l.m=='r')m=hs(i*3+P[id].n)>.35?'f':'n';else if(l.m=='t')m='t';else m=hs(i*5+P[id].n)>.65?'d':'n';v.push([l.a-(l.q==id?.16:-.12-.25*hs(i+P[id].n*3)),m])});if(TB[id]>0){v.push([TB[id]+.02,id=='x'?'t':'r']);if(id!='x')v.push([TB[id]+1.5,'f'])}if(id=='x'){v.push([b('u3')+.2,'f'])}v.sort((p,q)=>p[0]-q[0]);AN[id]=v}
function t0ok(l){return l.a<TB.x}
const animo=(id,t)=>{const v=AN[id];let i=0;while(i+1<v.length&&v[i+1][0]<=t)i++;return{m0:i?v[i-1][1]:'n',m1:v[i][1],u:(t-v[i][0])/.18}};
const linea=t=>{let r=null;for(const l of L){if(l.a-.12<=t)r=l;else break}return r};
// ---- accesorios
const w=(p,q,t)=>t>=p&&t<q;
const blanco=(r)=>{c.save();c.beginPath();c.arc(0,0,r*.985,0,TAU);c.clip();c.fillStyle='#fff';c.beginPath();c.moveTo(-r,r*.72);for(let i=0;i<=10;i++)c.quadraticCurveTo(-r+(i-.5)*r*.2,r*(.62-(i%2)*.05),-r+i*r*.2,r*.72);c.lineTo(r,r*1.1);c.lineTo(-r,r*1.1);c.closePath();c.fill();c.lineWidth=r*.05;c.strokeStyle=INK;c.stroke();c.restore()};
const flor=(r)=>ic('hibiscus',r*.62,-r*.72,r*.62);
const calz=(col)=>(r)=>calzon(0,r*1.0,r/118,col);
const escoba=(r,t)=>{c.save();c.rotate(S2(t*7)*.16);c.lineWidth=r*.12;c.strokeStyle=INK;c.lineCap='round';c.beginPath();c.moveTo(0,-r*.9);c.lineTo(0,r*.5);c.stroke();c.lineWidth=r*.065;c.strokeStyle='#c98240';c.stroke();c.fillStyle='#f2c14e';c.beginPath();c.moveTo(-r*.14,r*.42);c.lineTo(r*.14,r*.42);c.lineTo(r*.3,r*.9);c.lineTo(-r*.3,r*.9);c.closePath();c.fill();c.lineWidth=r*.055;c.strokeStyle=INK;c.stroke();c.lineWidth=r*.03;for(let i=-2;i<=2;i++){c.beginPath();c.moveTo(i*r*.05,r*.48);c.lineTo(i*r*.12,r*.86);c.stroke()}c.restore()};
const recog=(r)=>{c.fillStyle='#d9483a';c.strokeStyle=INK;c.lineWidth=r*.055;c.lineJoin='round';c.beginPath();c.moveTo(-r*.36,r*.2);c.lineTo(r*.36,r*.2);c.lineTo(r*.28,-r*.24);c.lineTo(-r*.28,-r*.24);c.closePath();c.fill();c.stroke();c.beginPath();c.roundRect(-r*.07,-r*.62,r*.14,r*.4,r*.04);c.fill();c.stroke()};
const platoM=r=>{c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=r*.05;c.beginPath();c.ellipse(0,-r*.1,r*.42,r*.38,0,0,TAU);c.fill();c.stroke();c.strokeStyle='#3f86e0';c.lineWidth=r*.04;c.beginPath();c.ellipse(0,-r*.1,r*.27,r*.24,0,0,TAU);c.stroke()};
const uvasM=n=>r=>{for(let i=0;i<n;i++)uva((i%4-1.5)*r*.17,-r*.12-(i/4|0)*r*.15,r*.095)};
const mano=(id,t,e)=>{const o={};if(id=='co'){if(w(a('c2')-.6,b('d1'),t)&&e.sc!='p_co')o.mano=['luggage',1.35,0]}
 if(id=='dk'&&e.sc=='puerta'&&t<b('c41')+9)o.mano=[platoM,1,0];
 if(id=='mx'){if(e.sc=='mesa'&&w(a('k4')-.6,b('l10')+1,t)||e.sc=='p_mx')o.mano=[escoba,1,0];if(w(a('k6'),b('l10')+1,t)&&e.sc=='mesa')o.mano2=[recog,1,.2];if(e.sc=='p_mx')o.mano2=[(r)=>{c.save();c.scale(r/105,r/105);c.translate(0,20);llave();c.restore();brillo(20,-r*.8,r*.3*(.6+.4*S2(t*6)))},1,.2]}
 if(id=='ve'){if(e.sc=='mesa'&&w(a('m2')-.3,a('m8')-.35,t))o.mano=[r=>{c.fillStyle='#7fb84e';c.strokeStyle=INK;c.lineWidth=r*.05;c.beginPath();c.moveTo(-r*.5,r*.25);c.quadraticCurveTo(-r*.6,-r*.4,0,-r*.62);c.quadraticCurveTo(r*.6,-r*.4,r*.5,r*.25);c.closePath();c.fill();c.stroke();c.fillStyle='#e8bf12';c.beginPath();c.arc(0,-r*.6,r*.1,0,TAU);c.fill();c.stroke()},1,0];else if(w(a('m8')-.35,b('m13')+2,t))o.mano=[r=>{c.save();c.translate(r*.1,-r*.1);hallaca(r/88);c.restore()},1,-.1];if(e.k=='d2'&&w(a('d6')-.2,b('d6')+.3,t))o.mano=['maracas',.9,0]}
 if(id=='pe'&&e.sc=='bajo'){o.mano=[uvasM(6),1,0];o.mano2=[uvasM(6),1,0]}
 if(id=='ar'&&(e.sc=='ventana'||e.sc=='p_ar'))o.mano=['page-facing-up',.8,.2];
 if(id=='it'&&e.sc=='mesa'&&w(a('u9')-.2,TOT,t))o.mano=[r=>{c.save();c.scale(r/170,r/170);olla(t);c.restore()},1,0];
 if(id=='it'&&e.sc=='percha'&&t>a('n20')-.2)o.mano=[r=>calzon(0,-r*.2,r/150,'#d3202f'),1,0];if(id=='pe'&&e.sc=='percha'&&t>a('n21')-.2)o.mano=[r=>calzon(0,-r*.2,r/150,'#f4cf22'),1,0];
 if(id=='x'&&(e.k=='u1'||e.sc=='calle'))o.mano=['luggage',1.2,0];if(id=='jp'&&e.k=='s1')o.mano=['hourglass-not-done',.8,0];if(id=='es'&&e.k=='l12'&&t<a('l12')+.75)o.mano=[r=>{c.save();c.scale(r/90,r/90);llave();c.restore()},1,.2];
 if(id=='br'&&t<a('g1')&&t>a('f7')||id=='br'&&e.sc=='mesa'&&t>a('f7'))o.gorro=(r)=>{blanco(r);if(!cub('br',t))flor(r)};if(id=='pe'&&e.sc=='bajo'&&t>a('e9')-1)o.gorro=calz('#f4cf22');
 if(e.sc=='torre'&&id!='x')o.mano=[uvasM(Math.max(1,12-Math.floor((t-M)/2.55))),1,0];
 if(id=='bb')o.gorro=(r,t)=>{c.save();c.translate(0,-r*1.02);ic('party-popper',r*.02,-r*.02,.1);c.fillStyle=ROS;c.strokeStyle=INK;c.lineWidth=r*.05;c.beginPath();c.moveTo(-r*.3,r*.12);c.lineTo(0,-r*.62);c.lineTo(r*.3,r*.12);c.closePath();c.fill();c.stroke();brillo(0,-r*.62,r*.2,ORO);c.restore()};return o};
// ---- repartos por escena: id -> [x,y,r]
const fila=(o,t)=>o;
const saltos=(t,ts,h,d=.62)=>{let y=0;for(const q of ts){const u=(t-q)/d;if(u>0&&u<1)y=-h*4*u*(1-u)}return y};
const PLA=[a('c28')-.95,a('c29')-.45,a('c37')-.75]; // platos contra la puerta
const OLA=[a('f10'),a('f12'),a('f14')];
const GOL=[a('d15')-2.45,a('d15')-1.15,b('d16')+.15,b('d17')+1.35];
const CAMP=Array.from({length:12},(_,i)=>M+i*2.55);
const TOR=['it','co','dk','jp','pe','br','es','ec','ve','mx','ar','cl'];
function reparto(e,t){const o=[],u=t-e.a,add=(id,x,y,r,k={})=>o.push({id,x,y,r,...k});
 switch(e.sc){
 case'mesa':{for(const id of IDS){const n=P[id].n;if(id=='ve'&&w(a('d19'),a('e1'),t))continue;if(id=='pe'&&w(a('d18')-2,a('e21')-1,t))continue;if(id=='br'&&w(a('e21')-3,a('g1')-1,t)&&t>a('f6')+9)continue;const q=asiento(n);let y=q.y-(n==13&&t<a('c0')?0:0),r=76*q.z,x=q.x,k={};if(id=='it'&&t<a('c0')){y+=14}
   if(id=='x'&&t>TB.x){k.enc=1.6;if(e.k=='u5')continue}if(e.k=='u5'&&id=='x')continue;y+=saltos(t,[TB[id]+.05,TB[id]+.62],r*.7,.55);if(id=='it')y+=saltos(t,[a('s5')+.35],40,.5);add(id,x,y,r,k)}
  if(e.k=='u5'){const q=asiento(10);add('bb',q.x,q.y+8,58*q.z)}break}
 case'cenital':{IDS.forEach((id,i)=>{const n=P[id].n,q=cen(n);let k=1,yy=0;if(e.i==0){const t0=id=='it'?a('a3')-1.05:id=='es'?-1:-.3+((n+5)%12)*.15,v=(t-t0)/.42;if(v<=0)return;k=v<1?mix(2.6,1,eo(v)):1+.1*S2(Math.min(1,(v-1)*2.2)*Math.PI);if(v<1)yy=-(1-eo(v))*130}add(id,q.x,q.y+yy,n==13&&t>=a('c0')-2?80:80,{k})});break}
 case'puerta':if(e.k=='c29'){const j=t>a('c39')-.1&&t<b('c40');add('dk',560,j?640:735,108,{y2:0});o[0].y+=saltos(t,[TB.dk+.05,TB.dk+.65],70,.55)+saltos(t,[a('c41')-1.55,a('c41')+.15],150,.62);if(j)o[0].silla=1;add('es',1370,740,108);add('ar',1690,755,100)}else if(e.k=='u1'){const v=ss(t,b('u2')+.1,e.b+.2);add('x',960,mix(760,700,v),mix(118,92,v),{enc:1.2});add('co',560,770,104);add('es',1360,770,104);add('ec',290,790,98);add('it',1640,790,98);add('cl',60,800,96);add('jp',1870,800,96)}else{const v=(t-a('u4')+1.75)/1.15;add('es',420,775,106);add('co',170,790,98);add('it',1500,780,102);add('ec',1760,790,98);if(v>0)add('bb',mix(1010,960,eo(v)),mix(600,775,ss(v))+saltos(t,[a('u4')-1.75,a('u4')-1.2,a('u4')-.65,a('u4')-.1],130,.5),mix(40,74,ss(v)))}break;
 case'mapa':{const zx=h=>cl(D.pmap(h*15,0)[0],300,1620);add('es',110,800,108);const z={d2:['cl',-3],d3:['mx',-6],d4:['br',-3],d5:['pe',-5],d6:['ve',-4],d7:['jp',9]};for(const k in z){const[id,h]=z[k],f=k=='d7'?1e9:b(k)+.35;const v=(t-a(k)+.3)/.3;if(v>0&&t<f+.25)add(id,zx(h)+(h>5?-20:0),800,108,{k:Math.min(back(v),1.1)*(t>f?1-ss(t,f,f+.25):1)})}const v=(t-a('d10')+.3)/.3;if(v>0)add('co',900,810,104,{k:Math.min(1.1,back(v))});const v2=(t-a('d11')+.35)/.3;if(v2>0)add('x',1195,810,104,{k:Math.min(1.1,back(v2))});break}
 case'despensa':add('co',270,745,100);add('es',560,745,106);add('ec',1160,745,98);add('dk',1430,745,98);add('jp',1700,745,98);add('ve',1960,745,96);break;
 case'bajo':add('pe',960,830,120);add('es',430,800,106);add('it',1420,810,104);add('co',1700,820,100);o[0].y+=saltos(t,[TB.pe+.05,TB.pe+.65],60,.55);break;
 case'engranaje':if(e.k=='f7'){add('es',560,830,108);add('dk',1000,850,100);add('ar',1420,850,102);add('it',1720,860,96)}else{add('es',700,830,112);add('mx',1260,840,106)}break;
 case'banio':{const j=saltos(t,OLA,250,.75);add('br',960,665+j+S2(t*3)*8+saltos(t,[TB.br+.05,TB.br+.65],80,.55),122);add('es',330,850,112);add('co',1690,860,104);break}
 case'ventana':add('ar',800,770+saltos(t,[TB.ar+.05,TB.ar+.65],70,.55),112);add('es',1180,790,108);add('x',1450,800,98);add('dk',480,800,98);break;
 case'percha':add('es',905,650-saltos(t,[a('n19')-1.2],60)*0,112,{tras:1});add('it',330,830,106);add('pe',120,840,98);add('mx',1440,835,102);add('jp',1650,840,98);add('cl',1850,845,96);break;
 case'p_it':add('it',640,630,128);add('es',1290,630,122);break;
 case'p_co':{add('es',250,850,104);add('x',1690,850,104);const t0=e.a,q=a('c6')-.25;let x,y=790;if(t<q){x=((t-t0-.1)*1180)%2900-420}else{const v=eo((t-q)/.5);x=mix(-300,960,v)}add('co',x,y-Math.abs(S2(t*11))*34,112,{rot:t<q?.22:.05+S2(t*11)*.05,corre:1});break}
 case'p_ec':add('ec',560,825,112);add('x',1370,840,108);add('es',220,850,96);break;
 case'p_jp':add('jp',560,820,122);add('es',1360,825,118);break;
 case'p_br':add('br',960,850+Math.min(0,saltos(t,[e.a+.15,e.a+.95,e.a+1.75,e.a+2.55,e.a+3.35],220,.7)),120);add('es',1560,960,96);break;
 case'p_cl':add('cl',800,725,120);add('x',1130,745,104);add('it',1420,735,108);add('es',470,735,108);break;
 case'p_ar':add('ar',960,880+S2(t*3)*-10,130,{arriba:.9});break;
 case'p_mx':add('mx',900+S2(t*1.6)*60,840,122);add('es',1420,860,106);break;
 case'p_ve':add('ve',820,690,122);for(const[x,r,i]of[[470,66,1],[600,54,2],[1060,60,3],[330,50,4]])add('ve',x,770-S2(t*3+i*2)*8,r,{mini:i});add('es',1390,700,110);break;
 case'torre':TOR.forEach((id,i)=>{const x=i<6?70+i*140:1150+(i-6)*140,l=by['t'+({it:1,co:2,dk:3,jp:4,pe:5,br:6,cl:7,ar:8,mx:9,ve:10,ec:11,es:12}[id])];add(id,x,930+(i%2)*26+saltos(t,[l.a-.05],90,.5)+(t>CAMP[11]+1?-Math.abs(S2(t*5+i))*26:0),88)});add('x',960,915,104,{enc:mix(1,.2,ss(t,M,M+28))});break;
 case'calle':{const v=ss(t,b('u3')+.1,e.b+.5),q=ss(t,e.a,a('u3')-.3);add('x',mix(900,960,q)+v*30,mix(mix(960,885,q),735,v)-Math.abs(S2(t*4))*12*(q<1||v>0?1:0),mix(mix(140,112,q),42,v),{arriba:w(a('u3')-.1,b('u3')+1.2,t)?.9:0,enc:.6});break}
 }return o}
// ---- estado del decorado
function estado(e,t){const S={hor:hora(t),fu:1};const f=falta(t);S.vib=f==420?0:Math.exp(-((t%1)*9))*S2((t%1)*60)*.02;S.seg=f==420?37:Math.floor(60-(f%60))%60;
 if(e.sc=='mesa'){S.tab=t>a('c0')-.5||0;S.sil13=ss(t,a('s5')-.2,a('s5')+.35)*(t>a('s5')-.2);S.uvas=t<a('d19')?12:(t>a('s1')?12:0);S.lent=t<a('b10')-1?ss(t,a('b7')+.3,a('b7')+.6):w(a('b10')-1,a('d1'),t)?1:0}
 if(e.k=='k1')S.foco=[6,8,10].filter((n,i)=>t>pal('k1',[4,6,9][i])-.1);
 if(e.sc=='puerta'){S.abre=e.k=='c29'?0:e.k=='u1'?ss(t,e.a+.5,e.a+1.3):1}
 if(e.sc=='despensa')S.ras=a('e7')-.2;if(e.sc=='engranaje'){S.char=e.k=='f7'&&t>a('f8')-.2;if(e.k=='l12'){S.llave=ss(t,a('l12')+.7,a('l12')+1.15);S.giro=Math.pow(Math.max(0,t-a('l12')-1.15),1.6)*3}else S.giro=S2(t*9)*.006}
 if(e.sc=='banio'){let q=0;for(const z of OLA){const u=t-z-.58;if(u>0)q=Math.max(q,Math.exp(-u*2.2)*Math.min(1,u*12))}S.ola=q;S.cerrado=0}
 if(e.sc=='p_jp')S.gol=GOL;if(e.sc=='p_mx')S.barre=1;if(e.sc=='torre'){S.camp=CAMP;S.fu=t>CAMP[11]?4:2.4}
 if(e.sc=='mapa'){const m=hora(t)[1];const z=(h,k,hh,c_,y,ff)=>({h,t:a(k)-.1,f:ff||0,hh,mm:m,tx:String(hh).padStart(2,'0')+':'+String(Math.floor(m)).padStart(2,'0'),c:c_,y});S.zona=[z(1,'d1',23,'#ffd45e',150),z(-3,'d2',19,'#c58bff',470,a('d3')-.1),z(-6,'d3',16,'#a5dc4f',470),z(-3,'d4',19,'#4fd6df',470),z(-5,'d5',17,'#ffe14d',310),z(-4,'d6',18,'#9b8cff',150),z(9,'d7',7,'#ff86b8',310)]}
 return S}
// ---- camara
const CK={ // tomas a mano: [desfase respecto a la frase, x,y,ancho, corte]
 a1:[[-9,960,540,2060],[1.1,960,530,1980]],a2:[[0,960,500,1500]],a3:[[-1.1,1500,330,1100],[.3,1640,290,760]],
 a5:[[-.75,960,560,2080,1],[.9,960,580,1900]],a6:[[-.25,0,0,0,'cu'],[3.05,960,600,2000,1]],
 b2:[[0,0,0,0,'cu']],b16:[[.0,0,0,0,'cu'],[1.3,960,600,2050]],c0:[[-1.4,960,540,1150,1],[-.3,960,540,1900]],
 c5:[[-2.5,960,640,1900,1],[.1,700,740,1300]],c6:[[-.2,960,720,1050]],c7:[[0,1500,770,1000]],c20:[[-2.2,960,560,1850,1],[-.6,1150,650,1350]],c21:[[0,800,640,1350]],c22:[[0,1320,770,820]],c23:[[0,800,650,1300]],
 c12:[[-1.2,520,640,1150]],c29:[[-.95,960,590,1900,1],[0,760,680,1200]],c37:[[-.9,860,600,1400]],c41:[[-1.8,620,640,1250]],
 d2:[[-1,960,540,1950,1]],d3:[[0,820,560,1600]],d4:[[0,820,560,1550]],d5:[[0,780,560,1500]],d6:[[0,800,540,1600]],d7:[[-.2,1400,580,1200]],d8:[[0,700,580,1700]],d9:[[0,1440,700,950]],d10:[[0,1180,690,1250]],d11:[[0,1250,740,900]],d12:[[0,1440,720,920]],
 d15:[[-3,960,560,1800,1],[0,1120,620,1400]],d16:[[0,700,660,1150]],d17:[[0,1100,630,1400],[1.2,700,660,1250]],
 e8:[[-1.5,960,600,1900,1],[.2,860,700,1300]],f1:[[-.8,960,540,700,1],[.8,960,540,900]],f7:[[-1.2,960,540,1750,1],[.1,860,570,1450]],f9:[[0,1200,740,1300]],f10:[[-1.7,960,600,1950,1],[0,960,620,1200]],
 f19:[[-.9,960,640,1700,1],[.2,960,720,1100]],f20:[[0,1300,800,1150]],g3:[[-.5,0,0,0,'cu']],g9:[[-1.3,960,540,1950,1],[.8,900,680,1300],[4,960,620,1700]],g10:[[0,1330,715,950]],g11:[[0,1130,735,800]],
 h1:[[-1.3,960,540,1900,1],[.1,960,600,1350]],h12:[[-.8,960,480,2000,1],[1.4,960,680,1350]],n19:[[-1.7,960,560,1900,1],[.3,900,560,1150]],
 k1:[[-1.7,960,540,2050,1],[.6,960,560,1950]],k2:[[0,960,545,1850],[4.6,960,545,2050]],l1:[[-1.2,1700,690,760,1],[-.05,0,0,0,'cu']],l2:[[-.05,1700,660,900,1]],l3:[[0,0,0,0,'cu']],l11:[[-.75,960,580,1800,1],[.3,1010,720,1150]],l12:[[-.6,960,600,1700,1],[.9,960,520,1050]],l13:[[-1.7,960,540,900,1],[.5,960,540,1500]],l14:[[0,960,540,1950]],
 m10:[[-1.3,860,600,1800,1],[.2,820,650,1300]],m11:[[0,1250,640,1150]],m12:[[0,860,650,1050]],r1:[[-1.3,960,600,2050],[0,0,0,0,'cu']],r7:[[0,0,0,0,'cu'],[1.0,460,610,900]],r8:[[-2,470,630,820],[-.2,520,610,640]],r15:[[-1.3,960,540,1950,1],[.3,960,540,1500]],r16:[[0,960,540,2050]],
 s5:[[-1,150,600,950,1],[1.2,420,640,900]],t1:[[-2.3,960,420,1950,1],[-.6,960,300,900]],u1:[[-1.7,960,560,1950,1],[0,960,650,1000]],u2:[[0,740,680,1100]],u3:[[-2,960,640,1950,1],[0,960,740,1150],[2.6,980,650,1500]],u4:[[-2.4,960,600,1750,1],[-.3,960,680,950]],u5:[[-.7,960,600,1900,1],[.3,700,620,1150]],u8:[[0,0,0,0,'cu'],[1.35,960,590,2050,1]],u10:[[-.2,960,600,820,1]]};
const FPS=60,NF=Math.ceil(TOT*FPS)+2;const keys=[];const posDe=(e,id,t)=>{const r=reparto(e,t).filter(q=>q.id==id&&!q.mini)[0];return r};
E.forEach(e=>{let ul=null,kk=null;const mete=(t,x,y,w_,corte)=>{if(t>=e.b-.1&&t>e.a)return;t=Math.max(t,e.a);keys.push([t,x,y,w_,corte?'corte':'',3.2]);kk=[x,y,w_]};
 if(!CK[e.k])mete(e.a,960,e.sc=='mesa'?600:560,e.sc=='mesa'?2000:1850,1);
 e.l.forEach((l,i)=>{const pp=posDe(e,l.q,l.a+.1);const enc=(tipo)=>{const p=pp||{x:960,y:600,r:90},r=Math.max(p.r,60);let W_=tipo=='cu'?r*7.4:tipo=='me'?r*11.5:r*15;let x=p.x,y=p.y+W_*.045-({despensa:45,ventana:55,puerta:25,banio:20}[e.sc]||0);if(tipo!='cu'&&ul){const o=posDe(e,ul.q,l.a);if(o&&ul.q!=l.q){const d=Math.abs(o.x-p.x);if(d<r*9){x=(o.x*.45+p.x*.55);W_=Math.max(W_,d+r*6.5)}}}return[cl(x,-240+W_/2,2160-W_/2),cl(y,-135+W_*.28,1215-W_*.29),W_]};
  if(l.id[0]=='t'){const n=+l.id.slice(1);if(n>1){if(n==5||n==9)mete(CAMP[n-1]-.05,960,280,900,1);const p=pp;const x=p.x*.62+960*.38;mete(l.a-(n==5||n==9?.12:.45),cl(x,460,1460),830,Math.max(900,Math.abs(p.x-960)*1.05+520),1)}else{mete(e.a,960,430,1950,1);mete(e.a+.5,960,330,1150);mete(M-.3,960,240,820);mete(l.a-.12,480,820,1300,1)}if(n==12)mete(l.b+.5,960,560,1950,0);ul=l;return}
  const ck=CK[l.id];if(ck){for(const[d,x,y,w_,co]of ck){if(co=='cu'){const q=enc('cu');mete(l.a+d,...q,kk&&Math.hypot(kk[0]-q[0],kk[1]-q[1])>330)}else mete(Math.max(e.a,l.a+d),x,y,w_,co||(l.a+d<=e.a))}ul=l;return}
  const h=hs(l.a*7.7),dur=l.b-l.a;let tipo=dur<.75?(h>.6?'cu':'me'):h<.42?'cu':h<.86?'me':'la';if(ul&&ul.q==l.q)tipo=h>.5?'la':'cu';if('hm'.includes(l.id[0])&&e.sc!='mesa')tipo=h<.4?'me':'la';const q=enc(tipo),lejos=kk&&Math.abs(kk[0]-q[0])>q[2]*.42;mete(l.a-(i==0&&!lejos?.1:.14),...q,lejos||(kk&&kk[2]/q[2]>2.1));ul=l;
  // plano general cuando se rompe la bola
  for(const k in RV)if(RV[k]==l.id&&k!='x'){const p=posDe(e,k,TB[k]);if(p){const W_=p.r*10.5;mete(TB[k]-.1,cl(p.x,-240+W_/2,2160-W_/2),cl(p.y-p.r*.1,-135+W_*.28,1215-W_*.29),W_,Math.abs(p.x-kk[0])>300);mete(TB[k]+1.05,cl(p.x,-240+p.r*7,2160-p.r*7),p.y,p.r*14)}}
 })});
keys.sort((p,q)=>p[0]-q[0]);const PC=pista(keys,NF);
const golpes=[...PLA.map(t=>[t,16]),...Object.keys(RV).map(k=>[TB[k],k=='x'?20:10]),[b('a6')+.12,16],[a('c41')-.95,14],[a('c41')+.77,14],...OLA.map(t=>[t+.6,10]),...CAMP.map(t=>[t,7]),[a('l14')-.1,14],[a('f1')-.6,8]];
// ---- cartel de quien habla
const LH=62;const partes=(s,z,mw)=>{const o=[];let l=[];s.split(' ').forEach((p,i)=>{if(l.length&&ancho([...l.map(q=>q[0]),p].join(' '),z)>mw){o.push(l);l=[]}l.push([p,i])});o.push(l);return o};
function cartel(t){const l=L.find(l=>t>=l.a-.14&&t<l.b+Math.min(.42,((L[L.indexOf(l)+1]?.a||1e9)-l.b)-.06));if(!l)return;const k=Math.min(1,back((t-l.a+.14)/.2)),z=50,R=partes(l.s,z,1080),tw=Math.max(...R.map(q=>ancho(q.map(p=>p[0]).join(' '),z)));const cu=cub(l.q,t),nom=cu?'LA '+NUM[P[l.q].n]:P[l.q].nom,nw=ancho(nom,27,'Lime');const w_=Math.max(tw+190,nw+240),h=R.length*LH+46,x=960-w_/2,y=1040-h;
 c.save();c.translate(960,1040);c.scale(k,k);c.translate(-960,-1040);c.lineJoin='round';const f=(m)=>{c.beginPath();const p=26;c.moveTo(x-m+p,y-m);c.lineTo(x+w_+m-p,y-m);c.lineTo(x+w_+m,y-m+p);c.lineTo(x+w_+m,y+h+m-p);c.lineTo(x+w_+m-p,y+h+m);c.lineTo(x-m+p,y+h+m);c.lineTo(x-m,y+h+m-p);c.lineTo(x-m,y-m+p);c.closePath()};c.save();c.translate(0,8);c.globalAlpha=.35;f(9);c.fillStyle='#02041a';c.fill();c.restore();f(9);c.fillStyle=INK;c.fill();f(5);c.fillStyle=ORO;c.fill();f(-2);c.fillStyle='#121a4e';c.fill();f(-9);c.lineWidth=2.5;c.strokeStyle='rgba(240,185,63,.55)';c.stroke();
 const n=Math.round(w_/46);for(let i=0;i<=n;i++)for(const yy of[y+1.5,y+h-1.5]){const X=x+24+i*(w_-48)/n,on=(i+Math.floor(t*6)+(yy>y+9?1:0))%3==0;c.beginPath();c.arc(X,yy,on?5:4,0,TAU);c.fillStyle=on?'#fff7d0':'#c98a2b';c.fill()}
 // medallon
 c.save();c.beginPath();c.arc(x+22,y+h/2,52,0,TAU);c.fillStyle=ORO;c.fill();c.lineWidth=6;c.strokeStyle=INK;c.stroke();c.beginPath();c.arc(x+22,y+h/2,43,0,TAU);c.fillStyle=VIN;c.fill();c.restore();per(l.q,x+22,y+h/2+(cu?5:0),cu?33:36,t,{...animo(l.q,t),talk:hab(l.q,t),cub:cu,sombra:0,sinm:1,calma:.25});
 // nombre
 c.beginPath();c.roundRect(x+84,y-33,nw+44,44,12);c.fillStyle=cu?P[l.q].c[1]:VIN;c.fill();c.lineWidth=5;c.strokeStyle=INK;c.stroke();TX(nom,x+84+(nw+44)/2,y-10,27,{col:'#fff',lw:.18});
 R.forEach((q,j)=>{let X=x+112+(w_-150-ancho(q.map(p=>p[0]).join(' '),z))/2,Y=y+23+LH*(j+.55);for(const[p,i]of q){const u=(t-l.w[i]+.07)/.1,pw=ancho(p+' ',z);if(u>0){const act=t<(l.w[i+1]??l.b);c.save();c.globalAlpha=cl(u);c.translate(X,Y+(1-eo(u))*12);c.font=`${z}px Jos`;c.textAlign='left';c.textBaseline='middle';c.fillStyle=act?'#ffd45e':'#fff';c.fillText(p,0,4);c.restore()}X+=pw}});c.restore()}
// ---- marcadores
function hud(t){const v=ss(t,a('a8'),a('a8')+.4)*(1-ss(t,a('r1')-.3,a('r1')+.1)),v1=ss(t,a('a2')+.2,a('a2')+.6)*(1-ss(t,M-.05,M+.25));if(v1>0){const f=falta(t),par_=f==420&&t>a('d22'),s=Math.max(0,Math.ceil(f-.001)),tx=`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`;const ur=t>a('l14')&&t<M,q=ur?1+.05*Math.exp(-((t%1)*7)):1;c.save();c.translate(-330*(1-eo(v1)),0);c.translate(170,84);c.scale(q,q);c.beginPath();c.roundRect(-136,-56,272,112,22);c.fillStyle=INK;c.fill();c.beginPath();c.roundRect(-130,-50,260,100,18);c.fillStyle=ORO;c.fill();c.beginPath();c.roundRect(-123,-43,246,86,14);c.fillStyle=ur?'#7a1230':'#121a4e';c.fill();const se=par_&&t>a('f1');TX(tx,38,9,62,{f:'Lime',col:se&&(t%1)<.5?'#ff8fae':'#fff',lw:0});TX('PARA LAS DOCE',38,-29,17,{f:'Jos',col:ORO2,lw:0});c.save();c.translate(-82,2);dial(36,...hora(t),{num:0});c.restore();if(se){c.save();c.rotate(-.12);TX('¡PARADO!',30,52,34,{col:'#ff5f7e',lw:.24});c.restore()}c.restore()}
 if(v>0){const n=orden.filter(k=>t<TB[k]).length,ul=orden.filter(k=>t>=TB[k]).at(-1),u=ul?t-TB[ul]:9,q=1+(u<.5?.18*S2(u/.5*Math.PI):0);c.save();c.translate(360*(1-eo(v)),0);c.translate(1716,86);c.scale(q,q);c.beginPath();c.roundRect(-186,-58,372,124,22);c.fillStyle=INK;c.fill();c.beginPath();c.roundRect(-180,-52,360,112,18);c.fillStyle=ORO;c.fill();c.beginPath();c.roundRect(-173,-45,346,98,14);c.fillStyle='#121a4e';c.fill();TX('SIN DESTAPAR',-38,-21,29,{f:'Lime',col:'#fff',lw:0});TX(String(n),132,-20,46,{f:'Lime',col:'#ffd45e',lw:0});orden.forEach((k,i)=>{const x=-152+i*27.6,y=24,r=11.5;c.save();if(t>=TB[k]&&IMG(k)){c.beginPath();c.arc(x,y,r+1,0,TAU);c.clip();per(k,x,y,r,0,{sombra:0,sinm:1,calma:0,m1:'f'})}c.restore();if(t<TB[k]){}});const num=[1,2,3,4,5,6,7,8,9,10,11,13];num.forEach((n_,i)=>{const id=D.DE[n_],x=-152+i*27.6,y=24,r=11.5;c.beginPath();c.arc(x,y,r+1.5,0,TAU);c.fillStyle='#121a4e';c.fill();c.beginPath();c.arc(x,y,r,0,TAU);c.fillStyle=P[id].c[1];c.fill();if(t>=TB[id])bandera(id,x,y,r);c.beginPath();c.arc(x,y,r,0,TAU);c.lineWidth=3;c.strokeStyle=INK;c.stroke();if(t<TB[id])TX(String(n_),x,y+1,14,{f:'Jos',col:'#fff',lw:.25})});c.restore()}}
const IMG=()=>false;const bandera=(id,x,y,r)=>{c.save();c.beginPath();c.arc(x,y,r,0,TAU);c.clip();per(id,x,y,r*1.02,0,{sombra:0,sinm:1,calma:0,m1:'z',sincara:1});c.restore()};
const golpeT=(s,t,t0,d,y,z,o={})=>{const u=t-t0;if(u<0||u>d)return;const k=u<.22?mix(2.4,1,eo(u/.22)):1+.02*S2(u*9),al=Math.min(1,u*9)*(1-ss(u,d-.18,d));TX(s,960,y,z,{k,a:al,rot:-.025,g:['#fff6cf','#ffd045','#ef8b1d'],lw:.2,...o})};
function titulos(t){golpeT('HAY UN IMPOSTOR',t,b('a6')+.12,a('a7')-b('a6')-.3,330,190);if(w(a('a5')-.1,b('a5')+.35,t)){const u1=back((t-pal('a5',0))/.25),u2=back((t-pal('a5',2))/.25);if(t>pal('a5',0))TX('12 SILLAS',560,300,120,{k:Math.min(1.1,u1),g:['#fff6cf','#ffd045','#ef8b1d'],lw:.2});if(t>pal('a5',2))TX('13 INVITADOS',1300,300,120,{k:Math.min(1.1,u2),g:['#ffd9e4','#ff7ea8','#d6245e'],lw:.2})}
 const fk=a('k3')-b('k2');if(w(b('k2')+.1,a('k3')-.3,t)){const u=t-b('k2')-.1,n=5-Math.floor(u/((fk-.4)/5)),v=(u%((fk-.4)/5));if(u>.45)TX('¿SEIS, OCHO O DIEZ?',960,880,112,{k:Math.min(1,back((u-.45)/.3)),g:['#fff6cf','#ffd045','#ef8b1d'],lw:.2});TX(String(Math.max(1,n)),960,545,260,{k:mix(1.5,1,eo(v/.2)),a:.95,g:['#fff','#ffd9e4','#ff7ea8'],lw:.16});TX('ESCRÍBELO EN LOS COMENTARIOS',960,980,54,{f:'Jos',col:'#fff',lw:.22,k:Math.min(1,back((u-.7)/.3))})}
 golpeT('¡2 MINUTOS!',t,a('l14')+.1,1.3,300,170,{g:['#fff','#ff9db7','#e2244f']});if(w(M-.1,CAMP[11]+2.4,t)){const n=Math.min(12,Math.floor((t-M)/2.55)+1);c.save();c.translate(960,72);c.beginPath();c.roundRect(-372,-40,744,80,40);c.fillStyle=INK;c.fill();c.beginPath();c.roundRect(-366,-34,732,68,34);c.fillStyle='#121a4e';c.fill();c.lineWidth=5;c.strokeStyle=ORO;c.stroke();for(let i=0;i<12;i++){const u=t-CAMP[i],z=u>0?1+.6*Math.exp(-u*5):1;c.globalAlpha=u>0?1:.28;uva(-319+i*58,0,18*z);c.globalAlpha=1}c.restore()}
 golpeT('¡FELIZ 2027!',t,CAMP[11]+1.0,2.6,330,200)}
// ---- extras por escena (delante de los personajes, en el mundo)
function extras(e,t,R){const de=id=>R.find(r=>r.id==id&&!r.mini);
 if(e.sc=='mesa'){if(w(a('c12')-1.2,a('c25'),t)){const q=asiento(7),v=back((t-a('c12')+1.2)/.35);muneco(t,q.x+150,q.y+128,.8*Math.min(1.08,v))}
  if(e.k=='g12'&&t>a('g14')-.2)papeles(t,-200,520,26,a('g14')-.2,1);
  if(w(a('l1')-1.1,a('l11'),t)){const q=de('mx'),u=t-a('l1')+1.1;if(q){c.save();const y=q.y+q.r*.9-(u<.5?(1-u/.5)*90:Math.abs(S2(Math.min(1,(u-.5)/.4)*Math.PI))*24);c.translate(q.x-q.r*1.5,y+22);c.rotate(1.35);llave();c.restore();if(u>.4)for(let i=0;i<3;i++)brillo(q.x-q.r*1.5+S2(t*4+i*2)*44,y-20+Math.cos(t*4+i*2)*40,20*(.5+.5*S2(t*7+i)))}}
  if(e.k=='m13'&&t>TB.x){const q=de('x');for(let i=0;i<72;i++){const h=hs(i*3.7),h2=hs(i*7.9),u=t-TB.x-h*.5;if(u<0)continue;const fl=.55+h2*.35,vx=(h-.5)*620,X=q.x+vx*Math.min(u,fl*2.2),hit=655+h2*150,y0=q.y-20;let y=y0-430*(.4+h2)*u+1500*u*u*.62;if(y>hit){const k2=u-fl;y=hit-Math.abs(S2(k2*7))*46*Math.exp(-k2*3)}uva(X,Math.min(y,hit),13+h2*5)}}
  if(w(a('u8')+1.0,a('u9')-.1,t))for(let i=0;i<9;i++){const u=(t*.7+i*.13)%1;c.globalAlpha=1-u;ic('musical-notes',180+i*200,470-u*170,64,{rot:S2(t*3+i)*.3});c.globalAlpha=1}}
 if(e.sc=='puerta'&&e.k=='c29'){let n=0;for(const q of PLA){const u=t-q;if(u>-.34&&u<0){const v=1+u/.34;c.save();c.translate(mix(640,930,v),mix(690,560,v)-S2(v*Math.PI)*90);c.rotate(v*7);platoM(90);c.restore()}if(u>=0){n++;for(let i=0;i<13;i++){const h=hs(i*3+q),h2=hs(i*7+q),x=930+(h-.5)*520*Math.min(1,u*1.7),y=Math.min(835+h2*34,560-300*h2*u+1100*u*u);c.save();c.translate(x,y);c.rotate(i+Math.min(u,.75)*9*(h-.5));c.fillStyle=i%3?'#fff':'#dfe8ff';c.strokeStyle=INK;c.lineWidth=5;c.lineJoin='round';c.beginPath();c.moveTo(-20,-10);c.lineTo(17,-15);c.lineTo(12,14);c.closePath();c.fill();c.stroke();c.restore()}if(u<.25){c.save();c.globalAlpha=1-u*4;TX('¡CRASH!',930,440,130,{rot:-.1,g:['#fff','#ffd45e','#ef6b2d'],k:1+u});c.restore()}}}}
 if(e.sc=='p_ec'){muneco(t,960,610,1.45,ss(t,e.a+.5,e.a+1.6)*.95)}
 if(e.sc=='p_co'){const q=de('co');if(q)ic('luggage',q.x-150,q.y+14+Math.abs(S2(t*11+1))*10,150,{rot:-.25+S2(t*13)*.1})}
 if(e.sc=='banio'){}if(e.sc=='despensa'&&t<a('e1')+.9){}
 if(e.sc=='bajo'&&t<a('e9')){const u=ss(t,a('e9')-.35,a('e9')),q=de('pe');c.save();c.globalAlpha=.86*(1-u);c.fillStyle='#03051c';c.fillRect(-400,-300,2800,1800);c.restore();if(u<1&&q){c.globalAlpha=1-u;for(const d of[-1,1]){const bl=(t%1.7)<.12?.1:1;c.fillStyle='#fff';c.beginPath();c.ellipse(q.x+d*34,q.y-16,30,36*bl,0,0,TAU);c.fill();c.fillStyle=INK;c.beginPath();c.arc(q.x+d*34+S2(t*3)*10,q.y-16,13*bl,0,TAU);c.fill()}c.globalAlpha=1}}
 if(e.sc=='ventana'){const q=de('ar');papeles(t,q.x+30,q.y-90,30,e.a-3,1.1);papeles(t,q.x-10,q.y-90,20,e.a-3,-.7)}
 if(e.sc=='percha'){const v=back((t-a('n19')+.25)/.4);if(v>0)calzon(960,318+(1-Math.min(1,v))*130+S2(t*2)*4,1.5*Math.min(1.05,v),'#d3202f',S2(t*1.7)*.04)}
 if(e.k=='u4'){const v=t-a('u4');}
 if(e.sc=='p_ar'){}
 if(e.sc=='calle'){const q=de('x');if(q)for(let i=0;i<9;i++){const z=1+i*.16;c.fillStyle='rgba(110,135,205,.32)';c.beginPath();c.ellipse(q.x-i*7*z+(i%2?16:-16),q.y+q.r+30+i*34*z,q.r*.22,q.r*.08,0,0,TAU);c.fill()}}}
// ---- transicion: abanico dorado
const FAN=E.filter((e,i)=>i&&(e.sc.startsWith('p_')||E[i-1].sc.startsWith('p_')||['torre','calle'].includes(e.sc)||e.k=='u1')).map(e=>e.a);
function abre(t){for(const q of FAN){const u=(t-q)/.3;if(u<=-1||u>=1)continue;const v=1-Math.abs(u),R=1250;for(let i=0;i<14;i++){const g0=-Math.PI+i/14*Math.PI,w_=Math.PI/14*cl(v*1.45-(u<0?i:13-i)/14*.45);if(w_<=0)continue;c.beginPath();c.moveTo(960,1130);c.arc(960,1130,R,g0,g0+w_+.004);c.closePath();c.fillStyle=i%2?'#8b2252':'#121a4e';c.fill();c.lineWidth=7;c.strokeStyle=ORO;c.stroke()}}}
// ---- cuadro
function draw(t){t=Math.min(t,TOT-1e-3);const e=esc(t),f=Math.min(NF-1,Math.round(t*FPS)),S=estado(e,t);let[x,y,w_]=[PC[f*3],PC[f*3+1],PC[f*3+2]];w_=Math.min(w_,2330);const h_=w_*9/16;x=cl(x,-240+w_/2,2160-w_/2);y=cl(y,-135+h_/2,1215-h_/2);for(const[q,z]of golpes){const u=t-q;if(u>=0&&u<.5){x+=S2(u*70)*z*Math.exp(-u*9);y+=S2(u*83+1)*z*Math.exp(-u*9)}}Object.assign(CAM,{x,y,s:W/w_});
 c.fillStyle='#0a0f2c';c.fillRect(0,0,W,H);c.save();c.translate(W/2,H/2);c.scale(W/w_,W/w_);c.translate(-x,-y);const R=reparto(e,t),Z=SET[e.sc];const ln=linea(t),sp=ln&&R.find(r=>r.id==ln.q&&!r.mini),pv=ln&&L[L.indexOf(ln)-1],ps=pv&&R.find(r=>r.id==pv.q&&!r.mini);
 const pinta=(r)=>{if(r.silla)silla(r.x,r.y+150,1.15,'#1f6f78');const id=r.id,cu=cub(id,t);let lk=[0,.05];const ob=sp&&sp.id!=id?sp:ps&&ps.id!=id?ps:null;if(ob){const d=Math.hypot(ob.x-r.x,ob.y-r.y)||1;lk=[(ob.x-r.x)/d*.95,(ob.y-r.y)/d*.7]}if(e.k=='k1'&&t>a('k2')&&id=='es'||e.k=='u5'&&t>a('u10')-.2&&id=='es')lk=[0,0];if(e.k=='u5'&&w(a('u8')+1.0,a('u9'),t)&&id!='bb')lk=[P[id].n%2?1:-1,-.9];if(e.sc=='torre'&&id!='x'&&!(sp&&sp.id==id))lk=[(960-r.x)/900,-.1];
  let an=animo(id,t);if(r.mini)an={m0:'f',m1:'f',u:1};if(e.k=='u5'&&w(a('u8')+1.0,a('u9')-.1,t)&&id!='bb')an={m0:'o',m1:'o',u:1};const tk=r.mini?0:hab(id,t),mn=mano(id,t,e);if(r.mini){delete mn.mano;delete mn.mano2}
  const bk=TB[id]>0&&!r.mini?t-TB[id]:9,k=(r.k??1)*(bk>=0&&bk<.35?mix(1.22,1,back(bk/.35)):bk<0&&bk>-.5?1+.03*S2(t*60)*ss(bk,-.5,0):1);per(id,r.x,r.y,r.r,t,{...an,talk:tk,look:lk,cub:cu,k,rot:(r.rot||0)+(bk<0&&bk>-.5?S2(t*50)*.05:0),enc:r.enc||0,arriba:r.arriba||0,...mn});if(bk>=0&&bk<2.2)rotas.push([id,r.x,r.y,r.r,bk])};const rotas=[];
 if(e.k=='u4')S.fuera=null;Z.atras(t,S);R.filter(r=>r.tras).forEach(pinta);if(Z.medio)Z.medio(t,S);if(e.sc=='p_ec')extras(e,t,R);if(e.sc=='p_br'||e.sc=='banio'){R.filter(r=>r.id=='br').forEach(pinta);Z.frente(t,S);R.filter(r=>r.id!='br').forEach(pinta)}else{R.filter(r=>!r.tras).sort((p,q)=>(p.y-q.y)).forEach(pinta);if(e.sc!='mesa')Z.frente(t,S)}
 if(e.sc=='mesa'){const mu=w(a('c12')-1.2,a('c25'),t);if(mu)extras(e,t,R);Z.frente(t,S);if(!mu)extras(e,t,R)}else if(e.sc!='p_ec')extras(e,t,R);for(const q of rotas)rota(...q);
 confeti(t,e.sc=='torre'?ss(t,CAMP[11]+.6,CAMP[11]+1.4):e.k=='u5'?.9:0,90);c.restore();
 // vineta calida
 const g=c.createRadialGradient(960,520,560,960,540,1180);g.addColorStop(0,'rgba(5,6,30,0)');g.addColorStop(1,'rgba(5,6,30,.42)');c.fillStyle=g;c.fillRect(0,0,W,H);
 if(w(b('a6')+.08,a('a7')-.15,t)){c.fillStyle='rgba(150,10,60,.28)';c.fillRect(0,0,W,H)}
 abre(t);titulos(t);hud(t);cartel(t);const fi=ss(t,TOT-.35,TOT);if(fi>0){c.fillStyle=`rgba(10,15,44,${fi})`;c.fillRect(0,0,W,H)}}
// ---- efectos de sonido [t,nombre,dB,pan]
const sfx=[];const s=(t,n,g=-12)=>sfx.push([Math.max(0,t),n,g,0]);
for(let i=0;i<12;i++)s(-.3+i*.15+.4,'pop_in',-17);s(a('a3')-.75,'pop_in',-12);s(b('a6')+.12,'impact_big',-9);s(b('a6')-1,'riser',-20);for(const k in RV){s(TB[k],'cristal',-9);s(TB[k]+.05,'trophy_shine',-19);s(TB[k]-1,'redoble',-20)}PLA.forEach(t=>s(t,'plato',-7));OLA.forEach(t=>s(t+.58,'agua',-12));GOL.forEach(t=>s(t,'gong',-11));CAMP.forEach((t,i)=>s(t,'campanada',i==11?-6:-9));FAN.forEach(t=>s(t-.28,'whoosh_fast',-19));
s(a('c5')-2.4,'ruedas',-15);s(a('c20')-1.7,'fuego',-15);s(a('c41')-.95,'impact_punch',-11);s(a('c41')+.77,'impact_punch',-11);s(a('f1')-.7,'apaga',-9);s(a('e8')-1.2,'crunch',-10);s(a('e8')-.7,'crunch',-10);s(a('e9')-.3,'enciende',-14);s(a('f10')-1.6,'agua',-20);s(a('k1')-1.5,'riser',-18);const kk5=(a('k3')-b('k2')-.4)/5;for(let i=0;i<5;i++)s(b('k2')+.1+i*kk5,'tic',-9);s(a('l1')-.65,'metal',-8);s(a('l12')+1.05,'cuerda',-10);s(a('l12')+1.5,'cuerda',-10);s(a('l13')-1.6,'riser',-15);s(a('l14')+.1,'impact_big',-9);s(TB.x+.5,'canicas',-9);s(a('s5')-.1,'pop_in',-10);for(let q=Math.ceil(a('l14')+1);q<M;q++)s(q,'tic',-21);s(CAMP[11]+1,'fireworks',-13);s(CAMP[11]+1,'crowd_cheer',-15);s(a('u1')-1.2,'puerta',-13);s(a('u3')-2,'viento',-17);for(const d of[-1.25,-.7,-.15])s(a('u4')+d,'boing',-15);s(a('u8')+1.2,'grillos',-13);s(b('u10')+.1,'trophy_shine',-14);s(a('n19')-.1,'crowd_laugh',-20);s(a('h1')-1.1,'papel',-13);s(a('g9')-1.2,'trophy_shine',-20);s(a('b8')-1.3,'monedas',-14);s(a('d2')-.3,'whoosh_heavy',-19);for(const k of['d2','d3','d4','d5','d6','d7'])s(a(k)-.2,'pop_in',-16);
sfx.sort((p,q)=>p[0]-q[0]);
return{draw,sfx,TOT,E,TB,CAMP,iconos:'luggage hibiscus maracas page-facing-up hourglass-not-done party-popper musical-notes duck palm-tree bouquet candle sunflower potted-plant pot-of-food'.split(' ')}}
