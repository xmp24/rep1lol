// v2f = v2 + escena "cerco nocturno" (v2c) insertada en el fotograma 7259
import * as E from '../eng.mjs';import * as F from '../fondos.mjs';import {titulo} from '../comun.mjs';import {senal,camion,carretera,nieve} from '../carretera.mjs';import V2 from '../v2/esc.mjs';
const{c,W,H,cl,mix,ss,sm,pop,txt,ic,TAU,S2,INK,GO,WG,hs,rr,eo}=E;const ROJ=['#ff7a6a','#e8323c'];
const mkT=TL=>{const by=Object.fromEntries(TL.L.map(l=>[l.id,l]));const T={TL,L:TL.L,total:TL.total,a:k=>by[k].a,b:k=>by[k].b,l:k=>by[k],w:(k,i)=>by[k].w[Math.min(i,by[k].w.length-1)]};
T.hab=(id,t)=>{const l=TL.L.find(l=>l.q==id&&t>=l.a-.12&&t<l.b+(l.b-l.a<.9?.55:.34));if(!l)return{talk:0,l:null};let k=0;if(t>=l.a&&t<l.b){const e=TL.env[Math.floor(t*50)]||0;k=Math.min(1,e*1.25);if(k<.12)k=0}return{talk:k,l}};
T.boc=(id,t,x,y,o={})=>{const{l}=T.hab(id,t);if(!l)return;let n=0;for(let i=0;i<l.w.length;i++)if(t>=l.w[i]-.06)n=i+Math.min(1,(t-l.w[i]+.06)/.12);E.bocad(l.s,x,y,{k:E.pop(t-l.a+.12,l.b-l.a+(l.b-l.a<.9?.66:.45),.26,.16),vis:n,...o})};return T};
export const S=7259/60;
export default async function(){
const old=await V2(mkT(E.J('v2/tl.json')));const T=mkT(E.J('v2c/tl.json')),D=T.total,a=T.a,b=T.b,w=T.w;
const sfx=old.sfx.map(([t,...r])=>[t>=S-.4?t+D:t,...r]);const X=(t,n,g=0)=>sfx.push([S+t,n,g,0]);
// ---- bola en silueta con ojos brillantes
const sil=(x,y,r,t,i,nv,asus)=>{c.save();c.translate(x,y+S2(t*(2+hs(i))+i*2)*r*.06);c.fillStyle='#0a1122';c.strokeStyle='#4a5a8c';c.lineWidth=r*.09;c.beginPath();c.arc(0,0,r,0,TAU);c.fill();c.stroke();const ab=S2(t*1.3+i*4)>.985?.1:1;
 for(const e of[-1,1]){const X_=e*r*.36,g=c.createRadialGradient(X_,-r*.05,0,X_,-r*.05,r*.6);g.addColorStop(0,'rgba(255,214,90,.55)');g.addColorStop(1,'rgba(255,214,90,0)');c.fillStyle=g;c.fillRect(X_-r*.6,-r*.65,r*1.2,r*1.2);c.save();c.beginPath();if(!asus){c.moveTo(X_-e*r*.34,-r*.16);c.lineTo(X_+e*r*.36,-r*.5);c.lineTo(X_+e*r*.36,r);c.lineTo(X_-e*r*.34,r);c.clip()}c.fillStyle='#ffe27a';c.beginPath();c.ellipse(X_,-r*.02,r*(asus?.28:.24),r*(asus?.32:.27)*ab,0,0,TAU);c.fill();c.fillStyle='#0a1122';c.beginPath();c.arc(X_+(asus?0:r*.03),-r*.02,r*(asus?.07:.1),0,TAU);c.fill();c.restore()}
 if(asus){c.fillStyle='#ffe27a';c.beginPath();c.ellipse(0,r*.5,r*.12,r*.17,0,0,TAU);c.fill()}
 if(nv>0){c.fillStyle='#f4f9ff';c.strokeStyle=INK;c.lineWidth=r*.07;c.beginPath();c.arc(0,0,r*1.03,Math.PI*1.12,Math.PI*1.88);c.quadraticCurveTo(r*.55,-r*(.2+.25*nv),r*.3,-r*.5);c.quadraticCurveTo(0,-r*.3,-r*.3,-r*.52);c.quadraticCurveTo(-r*.6,-r*.2,-r*.98,-r*.38);c.globalAlpha=nv;c.fill();c.stroke();c.globalAlpha=1}c.restore()};
// ---- camioneta oscura (dir 1 = mira a la derecha)
const pk=(x,y,s,dir,t,i,{nv=0,rot=0,faros=1,n=2}={})=>{c.save();c.translate(x,y);c.rotate(rot);c.scale(s*dir,s);const tr=S2(t*27+i)*2;
 c.globalAlpha=.4;c.fillStyle='#02060f';c.beginPath();c.ellipse(0,4,290,20,0,0,TAU);c.fill();c.globalAlpha=1;
 if(faros){const f=faros*(1-nv*.75);const g=c.createLinearGradient(260,0,900,0);g.addColorStop(0,`rgba(255,244,190,${.62*f})`);g.addColorStop(1,'rgba(255,244,190,0)');c.fillStyle=g;c.beginPath();c.moveTo(262,-128);c.lineTo(900,-250);c.lineTo(900,50);c.lineTo(262,-84);c.fill()}
 c.translate(0,tr);const as=nv>.4;for(let j=0;j<n;j++){sil(-190+j*112,-206,50,t,i*3+j,nv,as)}
 c.lineJoin='round';c.lineWidth=9;c.strokeStyle='#05080f';const G=F.gr(-300,-40,'#2b3550','#161d30');c.fillStyle=G;c.beginPath();c.moveTo(-268,-48);c.lineTo(-268,-168);c.lineTo(-10,-168);c.lineTo(18,-270);c.quadraticCurveTo(22,-284,38,-284);c.lineTo(128,-284);c.quadraticCurveTo(142,-284,150,-270);c.lineTo(190,-172);c.lineTo(256,-158);c.quadraticCurveTo(272,-154,272,-138);c.lineTo(272,-48);c.closePath();c.fill();c.stroke();c.strokeStyle='#5668a0';c.lineWidth=4;c.beginPath();c.moveTo(-262,-162);c.lineTo(-6,-162);c.moveTo(196,-166);c.lineTo(254,-152);c.stroke();
 c.save();c.beginPath();c.moveTo(34,-176);c.lineTo(50,-262);c.lineTo(124,-262);c.lineTo(162,-176);c.closePath();c.fillStyle='#0d1426';c.fill();c.clip();sil(98,-200,38,t,i*3+7,0,as);if(nv>0){c.globalAlpha=nv;c.fillStyle='#f4f9ff';c.beginPath();c.moveTo(118,-264);c.lineTo(200,-264);c.lineTo(200,-170);c.lineTo(96,-170);c.quadraticCurveTo(130,-205,112,-230);c.fill();c.globalAlpha=1}c.restore();c.strokeStyle='#05080f';c.lineWidth=7;c.beginPath();c.moveTo(34,-176);c.lineTo(50,-262);c.lineTo(124,-262);c.lineTo(162,-176);c.closePath();c.stroke();
 if(nv>0){c.globalAlpha=nv;c.fillStyle='#f4f9ff';for(const[x0,x1,y0]of[[34,146,-286],[176,268,-164],[-268,-14,-170]]){c.beginPath();c.moveTo(x0,y0+8);c.quadraticCurveTo((x0+x1)/2,y0-44,x1,y0+8);for(let q=5;q>=0;q--)c.quadraticCurveTo(x0+(x1-x0)*(q+.5)/6,y0+24+hs(q+i)*14,x0+(x1-x0)*q/6,y0+8);c.fill()}c.globalAlpha=1}
 const g2=c.createRadialGradient(262,-106,4,262,-106,86);g2.addColorStop(0,'rgba(255,250,215,.95)');g2.addColorStop(1,'rgba(255,244,190,0)');c.fillStyle=g2;c.globalAlpha=faros*(1-nv*.6);c.fillRect(176,-192,172,172);c.globalAlpha=1;c.fillStyle='#fff6c8';rr(248,-126,24,40,8);c.fill();
 for(const X_ of[-172,172]){c.save();c.translate(X_,-44);c.fillStyle='#070b14';c.beginPath();c.arc(0,0,50,0,TAU);c.fill();c.rotate(t*12);c.fillStyle='#6d7894';c.beginPath();c.arc(0,0,23,0,TAU);c.fill();c.fillStyle='#070b14';for(let q=0;q<5;q++){c.rotate(TAU/5);c.beginPath();c.arc(0,-13,5,0,TAU);c.fill()}c.restore()}c.restore()};
const tb=w('x8',0),hu=w('x8',4),go=w('x8',6)-.05,fin=b('x8')+.12;
const P=[w('x2',1)-.25,w('x2',2)-.2,w('x2',3)-.2,w('x2',3)+.1];
function cerco(t){const cong=old.CG.v;const gone=t>=fin;const TC=t+S;
 const z=gone?1:1+.10*ss(t,a('x3')-.4,a('x7'))-.10*ss(t,tb-.1,tb+.5);const temb=t>tb&&t<tb+.7?(1-(t-tb)/.7)*12:0;
 c.save();c.translate(W/2,600);c.scale(z,z);c.translate(-W/2+S2(t*61)*temb,-600+S2(t*73)*temb);
 const d=TC*820*.75;carretera(TC,'noche',{d});F.noche(gone?.12:.34);
 // ojos entre los arboles
 if(!gone)for(let i=0;i<9;i++){const q=ss(t,2.9+i*.22,3.4+i*.22)*(1-ss(t,tb,tb+.3));if(q<=0)continue;const x=120+i*215+hs(i)*70,y=640+hs(i*5)*70,k=S2(t*1.1+i*2.3)>.96?.1:1;c.globalAlpha=q;c.fillStyle='#ffe27a';for(const e of[-1,1]){c.beginPath();c.ellipse(x+e*13,y,7,9*k,e*.35,0,TAU);c.fill()}c.globalAlpha=1}
 const s0=t-.5;if(!gone&&s0>-.5){const u=eo(cl((s0+.5)/.7));c.save();c.translate(mix(W+500,1500,u)-Math.max(0,s0)*7,650);senal(0,0,'verde','MÉXICO',{sub:'Carretera federal',al:170,z:110});c.restore()}
 const nv=ss(t,tb+.25,tb+.9);const ab=ss(t,hu-.35,go+.05);const ent=(i,x0,x1)=>mix(x0,x1,eo((t-P[i])/.75));
 const ac=ss(t,a('x5')-.2,b('x6'));// se acercan
 if(!gone){if(t>P[2])pk(ent(2,W+400,1330)-ac*60+ab*90,792-ab*20,.5,-1,t,3,{nv,rot:ab*-.1+S2(t*9)*.05*nv*(1-ab)});if(t>P[2]+.15)pk(ent(2,-900,420)+ac*50,792,.5,1,t+1,5,{nv,rot:S2(t*8)*.04*nv})}
 const tx=gone?mix(-500,940,eo((t-fin)/.9)):900+S2(t*.9)*12+Math.pow(cl((t-go)/(fin-go)),2.2)*1650;const HE=T.hab('he',t),MX=T.hab('mx',t);const sus=t>a('x7')-.1;
 // luz de faros sobre el camion
 if(gone){const u=t-fin;for(let i=0;i<3;i++)pk(130+i*190-u*55,858+(i%2)*26,.3,1,t,i+1,{nv:1,rot:S2(t*8+i)*.06,n:1});}
 camion(tx,912,.9,t,{n:old.niv(0),cop:'mx',copm:gone?'risa':sus?'feliz':t>P[0]?'miedo':'duda',copt:MX.talk,hm:gone?'triste':t>tb?'risa':t>a('x6')-.1?'sorpresa':t>a('x3')-.1&&t<a('x4')?'feliz':t>P[0]?'miedo':'duda',ht:HE.talk,luz:1,rot:t>go&&!gone?-.035:0});
 if(!gone){if(t>P[0])pk(ent(0,-500,250)+ac*70-ab*60,915,.72,1,t,1,{nv,rot:S2(t*9+1)*.04*nv});
  if(t>P[1])pk(ent(1,W+500,1660)-ac*75+ab*250,mix(915,860,ab),.72,-1,t,2,{nv,rot:ab*.22+S2(t*10)*.05*nv*(1-ab)});
  if(t>P[3])pk(ent(3,W+500,1270)+ab*60,1086+ab*330,.86,-1,t,4,{nv,rot:-ab*.2,faros:.8})}
 // chorro de nieve desde el equipo de frio
 if(t>tb-.02&&t<fin+.2){const ox=tx+130,oy=912-430*.9;for(let i=0;i<230;i++){const t0=tb+hs(i)*1.7,u=(t-t0)/(.75+.5*hs(i*3));if(u<0||u>1)continue;const an=hs(i*5)*TAU,R=(260+900*hs(i*7))*eo(u);const x=ox+Math.cos(an)*R*1.05,y=oy+S2(an)*R*.55+u*u*330;c.globalAlpha=(1-u*u)*.95;c.fillStyle=i%4?'#fff':'#cfeaff';c.beginPath();c.arc(x,y,8+30*hs(i*11)*(1-.4*u),0,TAU);c.fill()}c.globalAlpha=1;const q=t-tb;for(let i=0;i<3;i++){const r=(q-i*.22)*1500;if(r>0&&r<1700){c.globalAlpha=.5*(1-r/1700);c.strokeStyle='#e6f6ff';c.lineWidth=34;c.beginPath();c.ellipse(ox,oy+60,r,r*.6,0,0,TAU);c.stroke();c.globalAlpha=1}}}
 if(t>tb)nieve(t,.5*(1-ss(t,fin+.6,D)));
 c.restore();F.vin(gone?.45:.72);
 if(t>tb-.03&&t<tb+.35){c.fillStyle=`rgba(240,250,255,${.8*(1-(t-tb+.03)/.38)})`;c.fillRect(0,0,W,H)}
 if(t>go&&t<fin+.25)F.lineas(t,.8);
 if(!gone){titulo('PERDIDOS',t-w('x1',4),P[0]-w('x1',4)-.05,{y:1000,z:110,g:WG});titulo('RODEADOS',t-w('x2',4),a('x3')-w('x2',4)-.1,{y:300,z:150,g:ROJ});titulo('¡UN HUECO!',t-hu,go-hu+.25,{y:300,z:150})}
 const px=x=>W/2+(x-W/2)*z,py=y=>600+(y-600)*z;T.boc('he',t,px(tx-170),py(540),{mw:600});T.boc('mx',t,px(tx+265),py(570),{mw:620,lado:.4});
}
const SH=D;
X(.05,'whoosh_passby',-15);X(w('x1',8)-.1,'sub_drop',-9);P.forEach((p,i)=>X(p,'whoosh_fast',-10+(i==3?2:0)));X(w('x2',4),'impact_punch',-7);for(let i=0;i<9;i++)X(a('x3')-.3+i*.62,'heartbeat',-8);X(a('x5')+.2,'riser',-8);X(a('x6')+.1,'rope_strain',-12);X(a('x3')-.1,'pop_in',-17);X(tb-.05,'impact_big',-7);X(tb,'viento',-3);X(hu,'pop_in',-7);X(go,'whoosh_fast',-6);X(go+.25,'claxon',-13);X(fin+.05,'motor',-9);X(a('x9')-.1,'gota',-4);
const F0=7259,FN=Math.round(D*60);
return{sfx,draw(t){const f=Math.round(t*60);if(f<F0)return old.draw(t);if(f>=F0+FN)return old.draw((f-FN)/60);
 const u=(f-F0)/60;old.CG.v=(F0-1)/60;const tr=.34;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
 if(u<tr){old.draw((F0-1)/60);old.CG.v=(F0-1)/60;c.save();c.beginPath();c.arc(W/2,H/2,sm(u/tr)*1180,0,TAU);c.clip()}else c.save();
 E.bocad.top=150;E.bocad.hud=false;titulo.hud=false;old.hud.mm=true;E.bocad.dr=1610;c.save();cerco(u);c.restore();old.hud(t);c.restore();old.CG.v=null}}}
