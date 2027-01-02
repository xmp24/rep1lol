import fs from 'fs';import * as N from './nucleo.mjs';import * as E from './esfera.mjs';import {actua,pintaCara} from './cara.mjs';import {bolaVoz,hueco} from './mundo.mjs';import './escena.mjs';
const{createCanvas,INK,YEL,rnd}=N,W=2560,esc=W/1920;const{mira,ll,nor}=E;
const bg=async n=>N.loadImage(fs.readFileSync('fondos/'+n+'.jpg'));
const nuevo=async n=>{const c=createCanvas(W,W*9/16),x=c.getContext('2d');x.setTransform(esc,0,0,esc,0,0);const b=await bg(n),k=Math.max(1920/b.width,1080/b.height)*1.15;x.drawImage(b,960-b.width*k/2,540-b.height*k/2,b.width*k,b.height*k);return[c,x]};
const tit=(x,a,b,Y=118,z=190)=>{x.save();x.font=z+'px M9';const wa=x.measureText(a+' ').width,wb=x.measureText(b).width,X=960-(wa+wb)/2;for(const[s,p,f]of[[a,X,'#fff'],[b,X+wa,'#ffc81e']]){x.textAlign='left';x.textBaseline='middle';x.lineJoin='round';x.font=z+'px M9';x.lineWidth=z*.30;x.strokeStyle='#0c0814';x.strokeText(s,p,Y+10);x.strokeText(s,p,Y);x.fillStyle=f;x.fillText(s,p,Y)}x.restore()};
const bola=(x,k,X,Y,r,f,o={})=>bolaVoz(x,{k,t0:0,d:2,f},1.0,X,Y,r,{hb:.95,mira:[0,0],...o});
const cara=(x,X,Y,r,f,piel,hb=.9,mi=null)=>{x.save();x.translate(X,Y);pintaCara(x,r,actua([f],1,2,1,hb,mi,3),{piel});x.restore()};
const estela=(x,X,Y,dx,dy,n=9)=>{const r=rnd(4);x.lineCap='round';for(let i=0;i<n;i++){const o=(i-(n-1)/2)*46,l=.6+r()*.8,px=X-dy*o,py=Y+dx*o;x.beginPath();x.moveTo(px+dx*210,py+dy*210);x.lineTo(px+dx*(210+430*l),py+dy*(210+430*l));x.lineWidth=20;x.strokeStyle=['#ffd42e','#ff8a2e','#fff3b0'][i%3];x.stroke()}};
const llama=(x,X,Y,r,a)=>{x.save();x.translate(X,Y);x.rotate(a);for(const[c,k]of[['#e8402a',1],['#ff9a2e',.78],['#ffe14a',.54]]){x.beginPath();x.moveTo(-r*1.16*k,0);x.bezierCurveTo(-r*1.5*k,-r*1.3*k,-r*.5*k,-r*1.6*k,-r*.45*k,-r*2.9*k);x.bezierCurveTo(-r*.1*k,-r*2.1*k,r*.05*k,-r*2.2*k,r*.1*k,-r*3.5*k);x.bezierCurveTo(r*.3*k,-r*2.2*k,r*.5*k,-r*2.1*k,r*.62*k,-r*2.7*k);x.bezierCurveTo(r*.6*k,-r*1.6*k,r*1.5*k,-r*1.2*k,r*1.16*k,0);x.arc(0,0,r*1.16*k,0,Math.PI);x.closePath();x.fillStyle=c;x.fill();if(k==1){x.lineWidth=15;x.strokeStyle=INK;x.stroke()}}x.restore()};
for(const k of'ru us br in es mx jp ca cn gb'.split(' '))await N.cargaBola(k);
const mundo=(x,pl,P,V,no=[],borde=3.6)=>{const st=new Array(256);if(P)for(const c of P.P)if(!no.includes(c.k))st[c.id]={r:9,f:0};E.planeta(x,V,pl,{t:1});if(P)E.paises(x,V,P,st,{borde});E.luz(x,V,pl)};
const guarda=(c,n)=>fs.writeFileSync('salida/'+n+'.jpg',c.toBuffer('image/jpeg',93));
{// A: Rusia en llamas cae sobre Marte lleno
 const[c,x]=await nuevo('espacio_rojo');const P=await E.pack('s_mars'),V={cx:1240,cy:900,R:610,M:mira(ll(0,0)),esc};const r=P.by.RU.ca;let b=nor([-r[0],-r[1],.25]);V.M=mira(b);mundo(x,'mars',P,V,['RU']);
 cara(x,1270,800,360,'scared','#a63f25',.9,[-.9,-.9]);
 llama(x,470,620,255,-.62+Math.PI*0+ -.0);bola(x,'RU',470,620,255,'laugh',{mira:[.8,.5],rot:.12});
 tit(x,'WILL IT','FIT?');guarda(c,'miniatura_v3_A')}
{// B: la Tierra echa a todos
 const[c,x]=await nuevo('espacio_azul');const P=await E.pack('tierra'),V={cx:960,cy:680,R:345,M:mira(ll(12,16)),esc};
 const Q=[['US',235,535,150,-.16],['BR',440,880,145,.15],['IN',1685,535,150,.16],['ES',1490,890,145,-.15]];for(const[k,X,Y,R]of Q){const dx=(960-X),dy=(680-Y),l=Math.hypot(dx,dy);estela(x,X,Y,dx/l,dy/l,7)}
 mundo(x,'earth',null,V);const st=new Array(256);E.paises(x,V,P,st,{hueco:[122,190,98],borde:2.6});E.luz(x,V,'earth');cara(x,960,680,290,'furious','#2561b0',1);
 for(const[k,X,Y,R,rot]of Q)bola(x,k,X,Y,R,k=='BR'?'scared':'shock',{rot});
 tit(x,'EVERYBODY','OUT!',112,172);guarda(c,'miniatura_v3_B')}
{// C: Luna llena con tres paises, EE. UU. fuera
 const[c,x]=await nuevo('espacio_verde');const P=await E.pack('h'),V={cx:640,cy:690,R:425,esc};const a=P.by,H=hueco({pk:'hm',P,lands:['RU','CA','CN'].map(k=>({t1:-9,c:a[k]}))},1);V.M=mira(H.c);mundo(x,'moon',P,V,[],4.5);
 console.log('hueco',H.a,['RU','CA','CN'].map(k=>k+E.pro(V,a[k].ca).map(v=>v.toFixed(2))));
 for(const k of['RU','CA','CN']){const[X,Y]=E.pro(V,a[k].ca),dx=X-V.cx,dy=Y-V.cy,l=Math.hypot(dx,dy),h=V.R*.64;cara(x,V.cx+dx/l*h,V.cy+dy/l*h,150,k=='CA'?'laugh':'smug',E.pielDe(k),.8)}
 cara(x,V.cx,V.cy,Math.min(200,V.R*H.a*1.15),'scared','#a9adc2',.9);
 bola(x,'US',1470,740,235,'cry',{mira:[-.8,0],rot:.08});
 tit(x,'MOON IS','FULL!',118,186);guarda(c,'miniatura_v3_C')}
// hoja de banderas
{const ks=Object.keys(E.SIL).sort(),c=createCanvas(2000,1100),x=c.getContext('2d');x.fillStyle='#888';x.fillRect(0,0,2000,1100);let i=0;for(const k of ks){await E.bandera(k);const X=(i%16)*124+8,Y=(i/16|0)*84+6;x.drawImage(E.FLAGS[k].cv,X,Y,100,64);x.fillStyle='#000';x.font='14px M7';x.textAlign='left';x.fillText(k,X+2,Y+77);i++}fs.writeFileSync('salida/banderas.jpg',c.toBuffer('image/jpeg',88))}
