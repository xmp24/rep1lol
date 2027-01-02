// utilidades comunes de los gags
import * as N from './nucleo.mjs';import * as P from './papel.mjs';import {F,TR,band,goma,islas,chakra} from './formas.mjs';
export {N,P,F,TR,band,goma,islas,chakra};export const{INK,clamp,lerp,seg,eo,eio,back,rnd}=N;export const{linea,pol,elip,rect,suave,escrito,lapiz,mano,C:K,cera,raya,caja,pth,boil}=P;export const PI=Math.PI,sin=Math.sin,cos=Math.cos;
export const MC={x:84,y:-21,z:22};export const pm=(lo,la)=>[960+(lo-MC.x)*MC.z,540+(-N.my(la)-MC.y)*MC.z];
export function mapaF(x,o={}){x.fillStyle='#a9dbf2';x.fillRect(-600,-400,3120,1900);const c={x:MC.x,y:MC.y,z:MC.z*4/3*.8};x.drawImage(P.mapaPapel(2560,1440,c,o),960-960/.8,540-540/.8,1920/.8,1080/.8)}
export function huecoF(x,k=1,pun=true){return P.hueco(x,1920,1080,MC,{k,pun})}
export const mano2=(x,c,a,b,s,rot,tipo='puno',fl=1)=>mano(x,a,b,s,rot,tipo,N.PIEL[c]||c,fl);
/** brazo que entra desde (a,b) hasta (u,v) con lapiz */
export function brazo(x,c,a,b,u,v,s=34,{lap=true,tipo='puno',col='#f9b233'}={}){const g=Math.atan2(v-b,u-a);linea(x,suave([[a,b],[(a+u)/2+sin(g)*30,(b+v)/2-cos(g)*30],[u,v]],false),{w:s*1.5+16,tem:0});linea(x,suave([[a,b],[(a+u)/2+sin(g)*30,(b+v)/2-cos(g)*30],[u,v]],false),{w:s*1.5,c:N.PIEL[c]||c,tem:0});if(lap)lapiz(x,u+cos(g)*s*2.3,v+sin(g)*s*2.3+s*.7,s/42,g+PI,col);mano2(x,c,u,v,s,g+PI/2,tipo)}
export function migas(x,a,b,n,t,sem=1,z=1,col=['#ff9db5','#ffd3de','#fffdf6']){const r=rnd(sem);for(let i=0;i<n;i++){const g=r()*6.28,v=(200+r()*600)*z,l=r()*.25;const q=Math.max(0,t-l);if(q<=0||q>1.1)continue;x.save();x.globalAlpha*=1-seg(q,.7,1.1);x.translate(a+cos(g)*v*q,b+sin(g)*v*q*.7+700*z*q*q-260*z*q);x.rotate(r()*6+q*9);pol(x,rect(-11*z,-6*z,22*z,12*z,5*z),col[i%col.length],{lw:4*z,paso:9});x.restore()}}
export function gotas(x,a,b,t,n=14,c='#7fd0ff',sem=2,z=1){const r=rnd(sem);for(let i=0;i<n;i++){const g=-PI/2+(r()-.5)*2.6,v=(260+r()*420)*z,q=t-r()*.15;if(q<=0||q>.9)continue;const X=a+cos(g)*v*q,Y=b+sin(g)*v*q+900*z*q*q;pol(x,elip(X,Y,(9+r()*9)*z,(12+r()*10)*z,10),c,{lw:5*z,paso:9})}}
export function corazon(x,a,b,z,c=K.ro){pol(x,suave([[0,.9],[-.95,.05],[-.85,-.65],[-.35,-.8],[0,-.4],[.35,-.8],[.85,-.65],[.95,.05]],true,5).map(q=>[a+q[0]*z,b+q[1]*z]),c,{lw:Math.max(4,z*.14)})}
export function nota(x,a,b,z,c=INK){pol(x,elip(a,b,z*.3,z*.22,12),c,{lw:4,paso:9});linea(x,[[a+z*.27,b],[a+z*.27,b-z],[a+z*.62,b-z*.72]],{w:z*.13,c})}
export function estrella(x,a,b,z,c=K.am,rot=0,lw=6){pol(x,Array.from({length:10},(_,i)=>{const g=rot-PI/2+i*PI/5,q=i%2?z*.45:z;return[a+cos(g)*q,b+sin(g)*q]}),c,{lw})}
/** cartel de papel con palo */
export function cartel(x,a,b,w,h,s,{c=K.ro,z=h*.5,rot=0,f='#fffdf6',palo=0}={}){x.save();x.translate(a,b);x.rotate(rot);if(palo){linea(x,[[0,h/2],[0,h/2+palo]],{w:26});linea(x,[[0,h/2],[0,h/2+palo]],{w:13,c:K.ma})}pol(x,rect(-w/2,-h/2,w,h,14),f,{lw:10,som:1,paso:30});const L=s.split('/');L.forEach((l,i)=>escrito(x,l,0,(i-(L.length-1)/2)*z*1.1,z,{c,sem:i+3}));x.restore()}
/** texto grande de onomatopeya */
export const ono=(x,s,a,b,z,t,c=K.am,rot=-.1)=>{if(t<0)return;escrito(x,s,a,b,z*back(seg(t,0,.2)),{c,bor:INK,rot:rot+sin(t*20)*.03*Math.exp(-t*3)})};
/** hoja grande a pantalla (fs) */
export function hojaFS(x,{fondo='#3c7f6e',rot=0,w=1180,h=900,cx=960,cy=520,base}={}){x.fillStyle=fondo;x.fillRect(-80,-80,2080,1240);x.strokeStyle='rgba(255,255,255,.16)';x.lineWidth=3;x.beginPath();for(let i=-80;i<2000;i+=80){x.moveTo(i,-80);x.lineTo(i,1160)}for(let j=-80;j<1160;j+=80){x.moveTo(-80,j);x.lineTo(2000,j)}x.stroke();x.save();x.translate(cx,cy);x.rotate(rot);x.save();x.shadowColor='rgba(20,10,50,.45)';x.shadowBlur=40;x.shadowOffsetY=16;x.fillStyle='#fff';x.fillRect(-w/2,-h/2,w,h);x.restore();P.hojaLineas(x,-w/2,-h/2,w,h,{base:base||'#fdfaf0'});linea(x,rect(-w/2,-h/2,w,h),{w:8,cerr:true,tem:.6});x.restore()}
