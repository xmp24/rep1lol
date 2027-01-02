// LIB vertical 1080x1920. Todo es funcion de t con periodo L (bucle exacto).
import fs from 'fs';import * as N from './nucleo.mjs';import {EX,mezcla,pintaCara} from './cara.mjs';import * as GI from './gorros_i.mjs';import * as GL from './gorros_l.mjs';
export const {clamp,lerp,seg,eo,eio,back,rnd,INK,txt,rr,icon,YEL}=N;export const W=1080,H=1920,TAU=6.283185307;export const ic=icon;
N.setCara(pintaCara);Object.assign(N.PIEL,{ar:'#7fb9e6',co:'#f0c030',ve:'#f0c030',cl:'#4a64b8',pe:'#d84a5a',bo:'#d8483a',ec:'#f0c030',gt:'#7fb9e6',sv:'#4a68c8',br:'#2fa35a',uy:'#8fb8e8',py:'#d84a5a',cu:'#4a64b8',do:'#4a64b8',pr:'#d84a5a',hn:'#5f9fe0',ni:'#5f9fe0',cr:'#4a64b8',pa:'#c8d0e8',pl:'#e8b8c0',id:'#d84a5a',jp:'#e6dfe6',kr:'#dfe2ee',th:'#4a5498',vn:'#d8404a',ph:'#4a64b8',ng:'#2f9a5a',ua:'#5f8fe0',ro:'#4a64b8',se:'#3f78b8',no:'#d0455a',dk:'#d0455a',be:'#4a4654',at:'#d84a5a',cz:'#8f9fc8',hu:'#d84a5a',hr:'#d84a5a'});const IND=new Set(['in','pk','bd','np','lk','za','ch','eg','us','ca','fr','gb','de','pt','es','it','ie','nl','gr','ma','lu','au','fi']);
const ALIAS={ua:'corona',se:'snow',no:'snow',dk:'snow',ro:'corona',ph:'sombrerito',vn:'sombrerito',th:'corona'};
N.setHats((x,h,c,R,t)=>{if(h=='-')return;if(!h&&IND.has(c))GI.hat(x,h,c,R,t);else GL.hat(x,h||ALIAS[c],c,R,t)});
export const mod=(a,b)=>((a%b)+b)%b;
/** seno con k ciclos enteros por bucle */
export const sn=(q,k,f=0)=>Math.sin(TAU*(k*q.t/q.L+f));
/** reloj de gorro: periodico */
const rg=(q,s=0)=>.75*Math.sin(TAU*(Math.round(q.L*.7)*q.t/q.L+s));
const BK=['gb','co','at','pl','ve','ec','py'];
/** cara(q,{e:[[peso,'expr'],...]}, hab, gx,gy, sem) -> parametros */
export function cara(q,{w,hab=0,gx=0,gy=0,sem=1}){let c=null,s=0;for(const[p,e]of w){if(p<=0)continue;const E=EX[e];if(!c){c={...E};s=p}else{s+=p;c=mezcla(c,E,p/s)}}c=c||{...EX.angry};
 const n=Math.round(q.L*1.4),k=Math.floor(q.t/q.L*n),u=eio(clamp((q.t/q.L*n-k)/.15)),h=i=>{const r=rnd(sem*71+mod(i,n)*13);return[r()-.5,r()-.5]};const a=h(k-1),b=h(k);
 c.gx=clamp(c.gx+gx+lerp(a[0],b[0],u)*.45,-1,1);c.gy=clamp(c.gy+gy+lerp(a[1],b[1],u)*.25,-1,1);
 const nb=Math.round(q.L/1.7),bp=mod(q.t+sem*.37,q.L/nb)/.16;if(bp<1&&c.ca<.5)c.ca=Math.max(c.ca,Math.sin(bp*Math.PI));
 if(hab>0){c.o=Math.max(c.o*.4,hab*(.6+.4*Math.abs(Math.sin(q.t*21+sem))));c.mw*=1.06}
 c.T=q.t*(Math.round(q.L*1.25)/1.25/q.L);c.sem=sem;return c}
/** bola(q,x,{c,x,y,r,rot,sx,sy,hat,cara,al,cen}) */
export const bola=(q,x,o)=>N.bola(x,{...o,t:rg(q,(o.c.charCodeAt(0)*7+o.c.charCodeAt(1))%10/10),cara:o.cara||cara(q,{w:[[1,'angry']]})});
export const BRILLO=(x,a,b,r,g=0,col='#fff')=>{x.save();x.translate(a,b);x.rotate(g);x.beginPath();for(let i=0;i<8;i++){const z=i%2?r*.28:r,w=i*TAU/8;x[i?'lineTo':'moveTo'](Math.cos(w)*z,Math.sin(w)*z)}x.closePath();x.fillStyle=col;x.fill();x.restore()};
/** golpe de comic en (X,Y); u = segundos desde el golpe */
export function pum(x,X,Y,u,s=1,cols=['#ffd42e','#fff'],sem=1){if(u<0||u>.3)return;s*=.74;const k=eo(clamp(u/.1)),al=clamp(1-(u-.09)/.2),r=rnd(sem*19+3);x.save();x.globalAlpha*=al;x.translate(X,Y);x.rotate(sem*.9);const R=150*s*k;const es=(a,b,c,lw)=>{x.beginPath();for(let i=0;i<22;i++){const z=i%2?b:a*(.86+.28*((i*7)%5)/4),w=i/22*TAU;x[i?'lineTo':'moveTo'](Math.cos(w)*z,Math.sin(w)*z)}x.closePath();x.lineJoin='round';if(lw){x.lineWidth=lw;x.strokeStyle=INK;x.stroke()}x.fillStyle=c;x.fill()};es(R*1.15,R*.6,cols[0],18*s);es(R*.72,R*.36,cols[1],0);
 for(let i=0;i<9;i++){const a=i/9*TAU+r()*.5,l=(120+r()*150)*s*eo(clamp(u/.4)),z=(9+r()*13)*s*(1-u/.5);x.beginPath();x.arc(Math.cos(a)*l,Math.sin(a)*l,Math.max(1,z),0,TAU);x.fillStyle=cols[i%2];x.fill();x.lineWidth=5*s;x.strokeStyle=INK;x.stroke()}x.restore()}
export const humo=(x,X,Y,u,s=1,col='#fff')=>{if(u<0||u>.5)return;x.save();x.globalAlpha*=.85*(1-u/.5);x.fillStyle=col;for(let i=0;i<6;i++){const a=(i/5-.5)*2.6,l=eo(u/.5)*120*s;x.beginPath();x.arc(X+a*l*.8,Y-Math.abs(Math.sin(i*2.1))*l*.5,(20+i%3*9)*s*(1-u),0,TAU);x.fill()}x.restore()};
/** trazo con contorno */
export function cinta(x,col,w,f,b=14){x.lineCap='round';x.lineJoin='round';x.beginPath();f(x);x.lineWidth=w+b;x.strokeStyle=INK;x.stroke();x.lineWidth=w;x.strokeStyle=col;x.stroke()}
export function fig(x,fill,f,lw=9){x.beginPath();f(x);if(fill){x.fillStyle=fill;x.fill()}if(lw){x.lineWidth=lw;x.lineJoin='round';x.strokeStyle=INK;x.stroke()}}
export const circ=(a,b,r,s=r,g=0)=>x=>{x.moveTo(a+r*Math.cos(g),b+r*Math.sin(g));x.ellipse(a,b,r,s,g,0,TAU)};
/** brazo con manopla */
export function brazo(x,x0,y0,x1,y1,comba,col,pu='#fff',R=44,w=40){const mx=(x0+x1)/2,my=(y0+y1)/2+comba;cinta(x,col,w,x=>{x.moveTo(x0,y0);x.quadraticCurveTo(mx,my,x1,y1)});fig(x,pu,circ(x1,y1,R),10);x.save();x.globalAlpha*=.35;x.fillStyle='#1a0830';x.beginPath();x.arc(x1+R*.15,y1+R*.2,R*.72,.2,2.2);x.fill();x.restore()}
const T2=(n)=>{const c=N.PIEL[n]||'#888';return c};
/** pantalla partida: dos mitades con rayos que giran y linea de frente en zigzag */
export function mitades(x,q,A,B){const px=q.fx;const mitad=(izq,[c1,c2])=>{x.save();x.beginPath();const zz=y=>px+((Math.floor(y/96)%2)?34:-34)+Math.sin(y*.004+TAU*q.t/q.L*3)*14;x.moveTo(izq?-60:W+60,-60);for(let y=-60;y<=H+60;y+=96)x.lineTo(zz(y+60),y);x.lineTo(izq?-60:W+60,H+60);x.closePath();x.fillStyle=c1;x.fill();x.clip();const cx=izq?250:830,cy=1180;x.fillStyle=c2;const n=14,g=(izq?1:-1)*TAU/n*2*q.t/q.L;x.beginPath();for(let i=0;i<n;i++){const a=g+i/n*TAU;x.moveTo(cx,cy);x.lineTo(cx+Math.cos(a)*1900,cy+Math.sin(a)*1900);x.lineTo(cx+Math.cos(a+TAU/n/2)*1900,cy+Math.sin(a+TAU/n/2)*1900)}x.fill();
   const gr=x.createLinearGradient(0,0,0,H);gr.addColorStop(0,'rgba(10,4,40,.34)');gr.addColorStop(.45,'rgba(10,4,40,0)');gr.addColorStop(1,'rgba(10,4,40,.25)');x.fillStyle=gr;x.fillRect(-60,-60,W+120,H+120);x.restore()};mitad(true,A);mitad(false,B);
 x.beginPath();for(let y=-60;y<=H+60;y+=96){const zz=px+((Math.floor((y+60)/96)%2)?34:-34)+Math.sin((y+60)*.004+TAU*q.t/q.L*3)*14;x[y<0&&y==-60?'moveTo':'lineTo'](zz,y)}x.lineJoin='miter';x.lineWidth=40;x.strokeStyle=INK;x.stroke();x.lineWidth=22;x.strokeStyle='#fff';x.stroke();x.lineWidth=8;x.strokeStyle=YEL;x.stroke()}
/** titulo de dos lineas que entra con golpe. items=[{t,a,b}] */
export function titulo(x,q,items,y0=212){let i=items.length-1;while(i>0&&q.t<items[i].t)i--;const it=items[i],u=q.t-it.t,k=i==0?1+.035*Math.max(0,1-u/.16):.55+.45*back(clamp(u/.17)),g=Math.sin(TAU*q.t/q.L*Math.round(q.L*1))*.016;
 const li=[[it.a,it.ca||'#fff'],[it.b,it.cb||YEL]];x.save();x.translate(W/2,y0);x.rotate(g);x.scale(k,k);let y=-66;for(const[s,c]of li){x.font='100px M9';let z=Math.min(it.z||142,100*960/x.measureText(s).width);const h=it.a.length>0?z*1.06:0;txt(x,s,0,y+(z<100?6:0),z,{fill:c,sw:.24});y+=Math.max(118,h*.96)}x.restore()}
const num=(v,es)=>{const s=String(Math.round(v));return s.replace(/\B(?=(\d{3})+(?!\d))/g,es?'.':',')};export {num};
/** panel LIKE / COMENTAR con contador. k: 'like'|'com' */
export function panel(x,q,k,cx,cy,pais,v,gana,u,lab){const la=Math.max(0,gana),hit=u>=0&&u<.6?Math.exp(-u*6)*Math.cos(u*26):0;
 // pulgares/bocadillos que salen volando
 const nn=5;for(let i=0;i<nn;i++){const p=mod(q.t/q.L*Math.round(q.L*.9)+i/nn+(k=='like'?0:.1),1),rr_=rnd(i*7+(k=='like'?1:50)+Math.floor(mod(q.t/q.L*Math.round(q.L*.9)+i/nn,Math.round(q.L*.9)))*31);const X=cx+(rr_()-.5)*330,Y=cy+170-p*360;icon(x,k=='like'?'thumbs-up':'speech-balloon',X,Y,(46+30*rr_())*Math.sin(p*Math.PI),(rr_()-.5)*.8+p*.4,false,.95*Math.sin(p*Math.PI))}
 const s=.92+.13*la+.42*hit+.025*sn(q,Math.round(q.L*2),k=='like'?0:.5);x.save();x.translate(cx,cy);x.rotate((k=='like'?-1:1)*.05+hit*.16);x.scale(s,s);
 if(la>.05){x.save();x.globalAlpha=.55*la;x.fillStyle='#fff7b0';for(let i=0;i<12;i++){const a=i/12*TAU+TAU/12*q.t/q.L*6;x.beginPath();x.moveTo(0,0);x.lineTo(Math.cos(a)*250,Math.sin(a)*250);x.lineTo(Math.cos(a+.26)*250,Math.sin(a+.26)*250);x.fill()}x.restore()}
 if(k=='like'){x.save();x.fillStyle='rgba(12,4,34,.35)';x.beginPath();x.arc(8,16,142,0,TAU);x.fill();x.restore();fig(x,'#2f7bff',circ(0,0,138),14);x.save();x.beginPath();x.arc(0,0,131,0,TAU);x.clip();x.fillStyle='#5fa2ff';x.beginPath();x.ellipse(-26,-60,150,92,-.3,0,TAU);x.fill();x.restore();icon(x,'thumbs-up',2,-4-16*Math.abs(sn(q,Math.round(q.L*1.5))),228,-.1+.12*sn(q,Math.round(q.L*1.5)))}
 else{const b=x=>{x.moveTo(-110,-128);x.lineTo(110,-128);x.quadraticCurveTo(152,-128,152,-88);x.lineTo(152,42);x.quadraticCurveTo(152,84,110,84);x.lineTo(20,84);x.lineTo(-64,146);x.lineTo(-52,84);x.lineTo(-110,84);x.quadraticCurveTo(-152,84,-152,42);x.lineTo(-152,-88);x.quadraticCurveTo(-152,-128,-110,-128);x.closePath()};x.save();x.translate(8,16);x.fillStyle='rgba(12,4,34,.35)';x.beginPath();b(x);x.fill();x.restore();fig(x,'#ff3f5e',b,14);x.save();x.beginPath();b(x);x.clip();x.fillStyle='#ff7488';x.beginPath();x.ellipse(-30,-110,170,80,-.1,0,TAU);x.fill();x.restore();for(let i=0;i<3;i++){const d=Math.max(0,sn(q,Math.round(q.L*1.5),-i*.13));fig(x,'#fff',circ(-74+i*74,-22-d*30,26),9)}}
 x.restore();
 // minibola del pais pegada
 x.save();x.translate(cx+(k=='like'?-128:128),cy-112);const z=1+.35*Math.max(0,hit);x.scale(z,z);N.bola(x,{c:pais,x:0,y:0,r:54,e:'flat',hat:'-',cara:cara(q,{w:[[1,la>.3?'laugh':'angry']],sem:k=='like'?3:5})});x.restore();
 if(la>.25)icon(x,'crown',cx+(k=='like'?-128:128),cy-196-8*Math.abs(sn(q,Math.round(q.L*2))),96*clamp((la-.25)*6),(k=='like'?-.2:.2));
 const r=mod(q.t*q.L,1),sh=1+.07*Math.abs(sn(q,Math.round(q.L*3)))+.1*la;txt(x,num(v,q.es),cx,cy+214,92*sh,{fill:la>.05?YEL:'#fff',sw:.26});}
/** publico: cabezas de bolas que botan. y base */
export function publico(x,q,y,filas,cols,sem=1,r=34){for(let f=0;f<filas;f++){const n=Math.ceil(W/(r*1.9))+2,R=rnd(sem*31+f);for(let i=0;i<n;i++){const a=R(),b=R(),X=(i-.5)*r*1.9+(f%2)*r,Y=y+f*r*1.25-Math.abs(Math.sin(Math.PI*(q.t/q.L*Math.round(q.L*(1.2+a*1.4))+b)))*r*(.5+a*.6);x.fillStyle=cols[Math.floor(b*cols.length)];x.beginPath();x.ellipse(X,Y,r,r*.92,0,0,TAU);x.fill();x.lineWidth=5;x.strokeStyle=INK;x.stroke();x.fillStyle='#fff';x.beginPath();x.arc(X-r*.3,Y-r*.05,r*.2,0,TAU);x.arc(X+r*.3,Y-r*.05,r*.2,0,TAU);x.fill();x.fillStyle=INK;x.beginPath();x.arc(X-r*.28,Y-r*.02,r*.1,0,TAU);x.arc(X+r*.28,Y-r*.02,r*.1,0,TAU);x.ellipse(X,Y+r*.35,r*.16,r*(.06+.16*a),0,0,TAU);x.fill()}}}
/** caida periodica de objetos: f(i,p,X,Y,rot) p 0..1 */
export function lluvia(q,n,k,sem,f){for(let i=0;i<n;i++){const r=rnd(sem*97+i),X=r()*W,o=r(),v=Math.max(1,Math.round(k*(.7+r()*.6))),p=mod(q.t/q.L*v+o,1);f(i,p,X,p,(r()-.5)*2+TAU*(r()>.5?1:-1)*p,r())}}
export const CR={mx:['#0a8f54','#16ab68'],ar:['#4aa7e6','#74c0f2'],co:['#f0b41e','#ffcd45'],ve:['#8c1f3a','#ad2c4c'],cl:['#2450b4','#3467d6'],pe:['#d0213a','#ea3c52'],br:['#12984a','#22b35e'],bo:['#c8281e','#e24034'],ec:['#e8a80e','#fcc330'],gt:['#3d9fe0','#68bcf0'],sv:['#1c48b8','#2f60d8'],in:['#f0802a','#ff9a48'],us:['#2a44a0','#3c5cc4'],id:['#d22436','#ec3e4e'],de:['#3a3448','#544c68'],fr:['#2c50c0','#4068de'],pl:['#d8304c','#f04a64'],it:['#149650','#26b066']};
export const sombra=(x,a,b,r,s=.17,al=.3)=>{x.save();x.globalAlpha*=al;x.fillStyle='#0a0618';x.beginPath();x.ellipse(a,b,r,r*s,0,0,TAU);x.fill();x.restore()};
export const BOLAS_=BK;export {N};
