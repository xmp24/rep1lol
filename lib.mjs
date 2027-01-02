// Base vertical 1080x1920: mapa, fondos, crowd y utilidades comunes a mundial.mjs y serie.mjs
import * as N from './nucleo.mjs';import {actua,pintaCara} from './cara.mjs';import * as G from './gorros.mjs';
export {N,actua};export const{createCanvas,Path2D,clamp,lerp,seg,eo,eio,back,rnd,INK,txt,YEL,rr,icon,cargaIcono,cargaBola,bola,LL,PAIS}=N;
N.setCara(pintaCara);N.setHats((x,h,c,R,t)=>G.hat(x,h,c,R,t));
Object.assign(N.PIEL,{gt:'#58a8dc',hn:'#4a8ad0',sv:'#3a62b8',cr:'#3a52a8',ni:'#4a8ad0',pa:'#d8404a',id:'#d8404a',ph:'#2a57b8',jp:'#e86a78',th:'#3a3f8a',vn:'#d8303e',pk:'#1f7a4a',tr:'#d8303e',eg:'#c8394a',bd:'#1f8a5a'});
export const COD={ar:'x032',bo:'x068',br:'x076',cl:'x152',ec:'x218',hn:'x340',ni:'x558',pa:'x591',py:'x600',pe:'x604',uy:'x858',sv:'x222',cr:'x188',do:'x214',id:'x360',ph:'x608',jp:'x392',th:'x764',vn:'x704',pk:'pk'};
export const pais=c=>PAIS[COD[c]||c];
/** mapa vertical. cam {x,y,z}; hi {codigo:color}; gris: apaga el resto */
export function mapaV(x,cam,{hi={},sea='#2f7fc4',apaga=0,w=1080,h=1920}={}){x.save();x.fillStyle=sea;x.fillRect(-80,-80,w+160,h+160);
 x.globalAlpha=.16;x.strokeStyle='#fff';x.lineWidth=4;x.lineCap='round';const g=230;for(let i=-1;i<7;i++)for(let j=-1;j<10;j++){const a=((i*g+(j%2)*115-cam.x*cam.z)%(g*7)+g*7)%(g*7)-g,b=((j*g-cam.y*cam.z)%(g*10)+g*10)%(g*10)-g;x.beginPath();x.arc(a,b,16,.5,2.64);x.stroke();x.beginPath();x.arc(a+28,b,16,.5,2.64);x.stroke()}x.globalAlpha=1;
 const H=new Set(Object.keys(hi).map(k=>COD[k]||k)),inv=Object.fromEntries(Object.keys(hi).map(k=>[COD[k]||k,hi[k]]));
 const dib=(c,col,lw,X)=>{const v=(w/2+120)/cam.z,u=(h/2+120)/cam.z;if(c.b[2]+X<cam.x-v||c.b[0]+X>cam.x+v||c.b[3]<cam.y-u||c.b[1]>cam.y+u)return;x.save();x.translate(w/2,h/2);x.scale(cam.z,cam.z);x.translate(-cam.x+X,-cam.y);x.fillStyle=col;x.fill(c.p,'evenodd');x.lineWidth=lw/cam.z;x.strokeStyle=INK;x.lineJoin='round';x.stroke(c.p);x.restore()};
 for(const X of cam.x-w/2/cam.z<-180?[0,-360]:cam.x+w/2/cam.z>180?[0,360]:[0]){for(const k in PAIS){const c=PAIS[k];if(!H.has(k))dib(c,apaga?N.mez(c.col,'#31518a',apaga):c.col,clamp(2+cam.z*.05,2.5,6),X)}for(const k of H)if(PAIS[k])dib(PAIS[k],inv[k],clamp(4+cam.z*.08,5,10),X)}x.restore()}
export function caja(cs){let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const k of cs){const q=pais(k).b;a=Math.min(a,q[0]);b=Math.min(b,q[1]);c=Math.max(c,q[2]);d=Math.max(d,q[3])}return[a,b,c,d]}
export const luz=(x,cx,cy,r0,r1,...st)=>{const g=x.createRadialGradient(cx,cy,r0,cx,cy,r1);st.forEach(([p,c])=>g.addColorStop(p,c));x.fillStyle=g;x.fillRect(-80,-80,1240,2080)};
export function rayos(x,cx,cy,a0,n,col,R=1500){x.fillStyle=col;x.beginPath();for(let i=0;i<n;i++){const a=a0+i/n*6.28319,w=3.1416/n*.5;x.moveTo(cx,cy);x.lineTo(cx+Math.cos(a-w)*R,cy+Math.sin(a-w)*R);x.lineTo(cx+Math.cos(a+w)*R,cy+Math.sin(a+w)*R);x.closePath()}x.fill()}
export function ajusta(x,s,w,z,f='M9'){x.font=`${z}px ${f}`;const m=x.measureText(s).width;return m>w?z*w/m:z}
/** texto que entra de golpe; se encoge para caber en w */
export function golpe(x,s,px,py,z,t,{w=900,fill='#fff',rot=0,sale=1e9,sw=.24}={}){if(t<0)return;const q=clamp(t/.16);const k=lerp(1.9,1,eo(q))*(1+.05*Math.sin(clamp((t-.16)/.25)*Math.PI))*(t>sale?1-clamp((t-sale)/.12):1);if(k<=0)return;z=ajusta(x,s,w,z);txt(x,s,px,py,z*k,{fill,rot,sw,al:clamp(q*2)})}
/** chispas que salen de un punto */
export function chispas(x,cx,cy,t,n=16,R=260,cs=['#fff','#ffd42e','#ff6b5a'],s=7){if(t<0||t>.6)return;const q=t/.6,r=rnd(s);for(let i=0;i<n;i++){const a=i/n*6.283+r()*.4,d=R*(.35+.65*r())*eo(q),z=(10+r()*14)*(1-q);x.save();x.translate(cx+Math.cos(a)*d,cy+Math.sin(a)*d);x.rotate(a);x.fillStyle=cs[i%cs.length];x.strokeStyle=INK;x.lineWidth=5;x.beginPath();x.roundRect(-z*1.5,-z*.5,z*3,z,z*.5);x.stroke();x.fill();x.restore()}}
export function onda(x,cx,cy,t,R=420,c='#fff'){if(t<0||t>.45)return;const q=t/.45;x.save();x.globalAlpha=1-q;x.lineWidth=34*(1-q)+3;x.strokeStyle=c;x.beginPath();x.ellipse(cx,cy,R*eo(q),R*eo(q),0,0,7);x.stroke();x.restore()}
export const cara=(seq,t,d,T,hab,mira,sem,rap)=>actua(seq,t,d,T,hab,mira,sem,rap);
