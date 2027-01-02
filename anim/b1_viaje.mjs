// B1 EL VIAJE: India cruza el oceano, choca, se escapa de noche, rodea Africa y se encaja en Portugal. Todo por codigo y determinista.
import fs from 'fs';import * as N from '../nucleo.mjs';
const{INK,clamp,lerp,seg,eo,eio,back,rnd,txt,LL,PAIS,pr,mez,Path2D,usT,DEST}=N;
const TAU=6.28319,PI=Math.PI,{sin,cos,abs,hypot,floor,max,min,exp,atan2}=Math,SH='rgba(20,5,40,.22)';
function F(x,fill,f,lw=8,st=INK){x.beginPath();f(x);if(fill){x.fillStyle=fill;x.fill()}if(lw){x.lineWidth=lw;x.strokeStyle=st;x.stroke()}}
function clip(x,f,g){x.save();x.beginPath();f(x);x.clip();g(x);x.restore()}
function V3(x,fill,f,o={}){const{lw=8,dx=-14,dy=-14,g,sh=SH}=o;F(x,fill,f,0);clip(x,f,x=>{if(g)g(x);x.save();x.fillStyle=sh;x.beginPath();x.rect(-4000,-4000,8000,8000);x.translate(dx,dy);f(x);x.fill('evenodd');x.restore()});if(lw)F(x,null,f,lw)}
const ln=(x,c,w,f)=>{x.beginPath();f(x);x.lineWidth=w;x.strokeStyle=c;x.stroke()},li2=(x,w,c,f,b=12)=>{ln(x,INK,w+b,f);ln(x,c,w,f)};
const base=x=>{x.lineJoin=x.lineCap='round'},som=(x,a,b,w,h,al=.28)=>F(x,`rgba(10,6,24,${al})`,circ(a,b,w,h),0);
const pop=(t,a=0,d=.3)=>max(.001,back(seg(t,a,a+d)));
const pts=a=>x=>{a.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath()},lin=a=>x=>a.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));
const circ=(a,b,r,s=r,g=0)=>x=>{x.moveTo(a+r*cos(g),b+r*sin(g));x.ellipse(a,b,max(.01,r),max(.01,s),g,0,TAU)},caja=(a,b,w,h,r)=>x=>x.roundRect(a,b,w,h,r);
const estr=(a,b,r,k=.45,n=5,g=0)=>x=>{for(let i=0;i<n*2;i++){const z=i%2?r*k:r,w=-PI/2+g+i*PI/n;i?x.lineTo(a+cos(w)*z,b+sin(w)*z):x.moveTo(a+cos(w)*z,b+sin(w)*z)}x.closePath()};
const grad=(x,a,b,c,d,...s)=>{const g=x.createLinearGradient(a,b,c,d);s.forEach(([p,k])=>g.addColorStop(p,k));return g},rad=(x,a,b,r0,r1,...s)=>{const g=x.createRadialGradient(a,b,r0,a,b,r1);s.forEach(([p,k])=>g.addColorStop(p,k));return g};
const en=(x,X,Y,f,{rot=0,k=1,sx=1,sy=1,al=1}={})=>{x.save();x.globalAlpha*=al;x.translate(X,Y);x.rotate(rot);x.scale(k*sx,k*sy);f(x);x.restore()};
const todo=(x,c)=>{x.fillStyle=c;x.fillRect(-120,-120,2160,1320)};
/** nubes de polvo fundidas: [[a,b,s,q,sem]] */
const pufs=(x,G,c='#efe6d6')=>{const L=[];for(const[a,b,s,q,sem]of G){if(q<=0||q>=1)continue;const r=rnd(sem),e=eo(q),k=1-seg(q,.4,1);for(let i=0;i<6;i++){const g=r()*TAU,d=s*(.25+.55*r())*e,R=s*(.3+.2*r())*(.4+.6*e)*k;if(R>2)L.push([a+cos(g)*d*1.25,b+sin(g)*d*.7-e*s*.25,R])}}for(const p of L)F(x,INK,circ(p[0],p[1],p[2]+6),0);for(const p of L)F(x,mez(c,'#5a4a7a',.28),circ(...p),0);for(const p of L)F(x,c,circ(p[0]-p[2]*.1,p[1]-p[2]*.16,p[2]*.86),0)};
const gota=(x,a,b,s,rot=0,c='#8fdcff')=>{en(x,a,b,x=>{F(x,c,x=>{x.moveTo(0,-s);x.bezierCurveTo(s*.75,0,s*.55,s*.7,0,s*.7);x.bezierCurveTo(-s*.55,s*.7,-s*.75,0,0,-s)},max(4,s*.2));F(x,'rgba(255,255,255,.85)',circ(-s*.18,s*.18,s*.13,s*.2),0)},{rot})};
const bum=(x,a,b,r,rot,c1='#ffdf3d',c2='#ff7a2b',lw=10)=>{const f=k=>x=>{const z=rnd(5);for(let i=0;i<24;i++){const g=rot+i/24*TAU,d=r*k*(i%2?.62:.92+.22*z());i?x.lineTo(a+cos(g)*d,b+sin(g)*d):x.moveTo(a+cos(g)*d,b+sin(g)*d)}x.closePath()};F(x,c2,f(1),lw);F(x,c1,f(.7),0);F(x,'#fffbe0',f(.38),0)};
const zzz=(x,a,b,s,T,dir=1)=>{for(let i=0;i<3;i++){const q=(T*.5+i/3)%1;x.save();x.globalAlpha*=clamp(q*6)*clamp((1-q)*3);txt(x,'Z',a+dir*(q*s*1.5+sin(q*7+i)*s*.2),b-q*s*2.1,s*(.42+.62*q),{fill:'#d9ecff',sw:.26,rot:dir*(.1+sin(T*2+i)*.16)});x.restore()}};
const estrellas=(x,a,b,r,T,k=1,n=5)=>{for(let i=0;i<n;i++){const g=T*4.6+i/n*TAU,z=sin(g);F(x,i%2?'#fff3b0':'#ffd42e',estr(a+cos(g)*r,b+z*r*.26,k*(r*.17+r*.05*z),.45,5,T*3+i),6)}};
const casc=(x,X,Y,h,n,sem,v0=420,v1=620,cs=['#8b6a4a','#b8905c','#7a6f96'])=>{if(h<=0||h>1.6)return;const z=rnd(sem);for(let i=0;i<n;i++){const g=-PI/2+(z()-.5)*2.7,v=v0+v1*z(),s=8+17*z(),w=(z()-.5)*14;en(x,X+cos(g)*v*h,Y+sin(g)*v*h+h*h*1150,x=>F(x,cs[i%cs.length],pts([[-s,-s*.6],[s*.3,-s],[s,s*.2],[-s*.2,s*.8]]),5),{rot:h*w})}};
const aros=(x,a,b,h,n=3,R=1050)=>{for(let i=0;i<n;i++){const z=seg(h,i*.09,i*.09+.75);if(z>0&&z<1)ln(x,`rgba(255,250,225,${.85*(1-z)})`,(28-i*7)*(1-z)+3,x=>x.ellipse(a,b,60+R*eo(z),40+R*.66*eo(z),0,0,TAU))}};
const chis=(x,a,b,s,T,n=9,sd=0)=>{for(let i=0;i<n;i++){const k=T*1.7+i/n,r=rnd(sd+i*7+floor(k)*13),q=k%1,g=r()*TAU,d=s*(.3+.9*r()),z=sin(q*PI)*(13+17*r());F(x,i%3?'#fff6b8':'#ffffff',estr(a+cos(g)*d,b+sin(g)*d*.9,z,.3,4,q),z>9?4:0)}};
const fila=(T,i,v=1)=>{const k=T*v+i*.37;return[k%1,floor(k)]};
/** pasa a pantalla fija dentro de f0/f1 */
const pan=(x,C)=>{const c=C.cm;x.translate(c.x,c.y);x.scale(1/c.z,1/c.z);x.translate(-960,-540);base(x)};
const FIJA=()=>({x:960,y:540,z:1}),OCU=V=>{for(const k in V)V[k].oculta=true};
const camA=(w,s,z)=>({x:w[0]-(s[0]-960)/z,y:w[1]-(s[1]-540)/z,z});
/** bola propia en pantalla fija; Y=centro */
const B=(x,C,c,X,Y,r,o={})=>{const h=o.hab??C.hab(c);C.bola(x,{seq:C.p.cara?.[c]||C.p.f?.[c]||['happy'],sem:c.charCodeAt(0)*3+c.charCodeAt(1),hab:h,t:C.T,...o,c,x:X,y:Y-h*r*.08,r,sx:(o.sx||1)*(1-h*.03),sy:(o.sy||1)*(1+h*.06),rot:(o.rot||0)+h*.05*sin(C.T*5.3)})};
// ---- territorio de India con grosor
const UX=80,UY=-N.my(23),U=PAIS.in;
function enIN(x,cam,T,f){x.save();x.translate(960,540);x.scale(cam.z,cam.z);x.translate(T.x-cam.x,T.y-cam.y);x.rotate(T.a||0);const e=T.e||1;x.scale(e*(T.sx||1),e*(T.sy||1));x.translate(-UX,-UY);f(x);x.restore()}
function losa(x,cam,T,o={}){const{g=22,n=0,al=.5}=o,z=cam.z*(T.e||1),col=mez('#ff9a3c','#3b2c7a',n*.5),l1=mez('#c9641c','#241a5c',n*.5),l2=mez('#8f4212','#1a1248',n*.5);base(x);const sub=(d,f)=>enIN(x,{...cam,y:cam.y-d/cam.z},T,f);
 sub(g+18,x=>{x.fillStyle=`rgba(8,6,34,${al*.7})`;x.fill(U.p,'evenodd')});sub(g,x=>{x.lineWidth=11/z;x.strokeStyle=INK;x.stroke(U.p)});
 for(let i=g;i>0;i-=4)sub(i,x=>{x.fillStyle=x.strokeStyle=i>g*.5?l2:l1;x.fill(U.p,'evenodd');x.lineWidth=4/z;x.stroke(U.p)});
 enIN(x,cam,T,x=>{x.fillStyle=col;x.fill(U.p,'evenodd');x.save();x.clip(U.p,'evenodd');const G=x.createLinearGradient(68,-38,92,-8);G.addColorStop(0,'rgba(255,240,190,.42)');G.addColorStop(.5,'rgba(255,255,255,0)');G.addColorStop(1,'rgba(120,20,40,.24)');x.fillStyle=G;x.fillRect(60,-45,45,45);x.restore();if(U.m){x.lineWidth=clamp(1.4+cam.z*.022,1.6,4)/z;x.strokeStyle='rgba(110,40,10,.38)';x.stroke(U.m)}x.lineWidth=clamp(3+cam.z*.06,4,8)/z;x.strokeStyle=INK;x.stroke(U.p)})}
const enT=(T,lo,la)=>{const dx=(lo-UX)*(T.sx||1),dy=(-N.my(la)-UY)*(T.sy||1),c=cos(T.a||0),s=sin(T.a||0),e=T.e||1;return[T.x+(dx*c-dy*s)*e,T.y+(dx*s+dy*c)*e]};
const COSTA=[[68.7,23.6],[70,21],[72.8,19],[74,15],[76,10],[77.5,8],[80,12],[81.5,16],[85,19.5],[88.3,21.6],[92.5,23],[96.8,28],[92,27.6],[88,27.2],[84,27.6],[80.5,30],[78.6,34.5],[75,35.5],[74,32],[71,28],[69.6,26]];
// ---- mar: estela por posiciones pasadas y espuma de proa
function estela(x,cam,P,t,o={}){const{n=26,dt=.045,w=9.5,k=1}=o;if(k<=0)return;const S=[];for(let i=0;i<=n;i++){const a=P(t-i*dt),b=P(t-i*dt-.03),dx=a.x-b.x,dy=a.y-b.y,l=hypot(dx,dy);if(l<1e-4)continue;const e=a.e||1,W=(w*e*.78+i*.3)*cam.z,c=pr(cam,[a.x,a.y]);S.push([c,[-dy/l,dx/l],W,i/n])}if(S.length<3)return;
 const lado=(s,m)=>S.map(([c,q,W])=>[c[0]+q[0]*W*s*m,c[1]+q[1]*W*s*m]);
 x.save();x.globalAlpha*=k;for(const[m,c,al]of[[1.12,'#a9dcff',.3],[.72,'#d8f1ff',.36]]){const L=lado(1,m),R=lado(-1,m).reverse();for(let j=0;j<S.length-1;j++){const q=S[j][3];x.globalAlpha=k*al*(1-q);F(x,c,pts([L[j],L[j+1],R[S.length-2-j],R[S.length-1-j]]),0)}}
 for(const[g,c]of[[1,'rgba(90,150,215,.7)'],[0,'#f6fcff']])S.forEach(([C0,q,W,u],j)=>{const r=rnd(j*3+floor((t-j*dt)/dt)*17);const sg=S[min(S.length-1,j+1)][0];for(const s of[-1,1,-1,1,-1,1,-.45,.5]){const m=r(),R=cam.z*(.45+1.05*r()*r())*(1-u)*(abs(s)<1?.55:1),de=1+.3*(r()-.5)*(1+u),X=lerp(C0[0],sg[0],m),Y=lerp(C0[1],sg[1],m);x.globalAlpha=k*(1-u*u);F(x,c,circ(X+q[0]*W*s*de+g*3,Y+q[1]*W*s*de+g*6,R,R*.8),0)}});x.restore()}
function proa(x,cam,T,v,t,o={}){const{k=1,c='#f6fcff',s0=1}=o,l=hypot(v[0],v[1])||1,d=[v[0]/l,v[1]/l],ce=pr(cam,enT(T,80,22)),P=COSTA.map((p,i)=>{const q=pr(cam,enT(T,...p)),a=q[0]-ce[0],b=q[1]-ce[1],m=hypot(a,b);return[q[0],q[1],(a*d[0]+b*d[1])/m,i]}).filter(p=>p[2]>.15);x.save();
 const J=[];for(const[a,b,w,i]of P)for(let j=0;j<2;j++){const h=cam.z*(1.25+.55*sin(t*19+i*1.9+j*2))*w*k*s0;J.push([a+d[0]*h*.75+j*11*(i%2?1:-1),b+d[1]*h*.75+j*8,h*(j?.7:1)])}
 for(const p of J)F(x,INK,circ(p[0],p[1],p[2]*1.1+6,p[2]*.9+6),0);for(const p of J)F(x,'#9fd4f6',circ(p[0],p[1]+p[2]*.15,p[2]*1.1,p[2]*.9),0);for(const p of J)F(x,c,circ(p[0],p[1]-p[2]*.1,p[2]*1.0,p[2]*.74),0);
 for(const[a,b,w,i]of P)for(let j=0;j<2;j++){const[q,n]=fila(t,i+j*.5,2.6),r=rnd(i*9+n);x.globalAlpha=(1-q)*min(1,k);const g=atan2(d[1],d[0])+(r()-.5)*1.9,D=q*cam.z*(4+5*r())*k;gota(x,a+cos(g)*D,b+sin(g)*D-sin(q*PI)*40,cam.z*(.45+.3*r()),g+PI/2,'#e6f6ff')}x.restore()}
const noche=(x,al)=>{x.fillStyle=`rgba(13,14,66,${.6*al})`;x.fillRect(-100,-100,2120,1280);x.fillStyle=grad(x,0,-60,0,1140,[0,`rgba(70,40,160,${.3*al})`],[1,`rgba(4,6,40,${.3*al})`]);x.fillRect(-100,-100,2120,1280)};
const astros=(x,T,y1=420,n=46,sd=9)=>{const r=rnd(sd);for(let i=0;i<n;i++){const X=r()*1920,Y=r()*y1,s=(3+r()*6)*(.75+.35*sin(T*(1.5+r()*3)+i));F(x,i%4?'#fff':'#ffe9a0',estr(X,Y,s*1.6,.32,4),0)}};
function luna(x,a,b,r,T){x.fillStyle=rad(x,a,b,r*.8,r*3,[0,'rgba(255,246,200,.45)'],[.4,'rgba(255,246,200,.15)'],[1,'rgba(255,246,200,0)']);x.fillRect(a-r*3,b-r*3,r*6,r*6);V3(x,'#fff1b8',circ(a,b,r),{lw:8,dx:-r*.14,dy:-r*.14,sh:'rgba(200,140,60,.35)',g:x=>{for(const[u,v,s]of[[-.4,-.3,.2],[.35,.3,.24],[.3,-.45,.12],[-.3,.45,.13]])F(x,'rgba(214,170,90,.45)',circ(a+u*r,b+v*r,s*r),0)}})}
/** montaña con cara de sombra y nieve: (a,b)=centro de la base */
function monte(x,a,b,w,h,k,sem,o={}){if(k<=.01)return;const H=h*k,r=rnd(sem),c=o.c||'#9488b8',j=()=>(r()-.5)*w*.09,L=[[-.5,0],[-.36,.3],[-.26,.42],[-.13,.76],[0,1]],R=[[.1,.8],[.22,.56],[.33,.34],[.5,0]],P=L.concat(R).map(([u,v],i)=>[a+u*w+(v>0&&v<1?j():0),b-v*H]);const f=pts(P),top=P[4];
 F(x,c,f,0);clip(x,f,x=>{F(x,o.s||'#5f5590',pts([top,[a+w*.06,b-H*.62],[a-w*.05,b-H*.4],[a+w*.07,b-H*.2],[a,b+9],[a+w,b+9],[a+w,b-H]]),0);F(x,'rgba(255,255,255,.16)',pts([top,[a-w*.1,b-H*.5],[a-w*.3,b],[a-w*.5,b]]),0);
  const z=b-H*(o.nv||.66),Q=[[a-w,z]];for(let i=0;i<=8;i++)Q.push([a-w*.34+i*w*.085,z+(i%2?-1:1)*H*.055]);Q.push([a+w,z],[a+w,b-H*1.1],[a-w,b-H*1.1]);F(x,'#fbfdff',pts(Q),5);F(x,'rgba(150,170,230,.5)',pts([top,[a+w*.05,b-H*.72],[a+w*.02,b-H*.5],[a+w,b-H*.5],[a+w,b-H]]),0)});F(x,null,f,o.lw||8)}
const CORD=[[73.8,35.6,.62],[76,34.2,.74],[78.3,32.6,.66],[80.3,31,.82],[82.3,29.9,.72],[84.3,29,.88],[88.9,28.2,.8],[91,28.2,.62],[93.4,28.8,.7],[95.8,29.2,.5],[86.7,28.4,1.25]];
/** cordillera; g(i)=crecimiento 0..1. Devuelve la cima del Everest */
function montes(x,cam,g,o={}){let E;CORD.map((p,i)=>[pr(cam,LL(p[0],p[1])),p[2],i]).sort((a,b)=>a[0][1]-b[0][1]).forEach(([s,h,i])=>{const k=g(i),H=cam.z*9.5*h;monte(x,s[0],s[1]+cam.z*.9,cam.z*4.4*(.75+h*.4),H,k,i+2,{lw:clamp(cam.z*.34,5,8),...(o.n?{c:'#6a62a0',s:'#3c3676'}:{})});if(i==10)E=[s[0],s[1]+cam.z*.9-H*k]});return E}
const HOGAR=[80,UY];
/** hatillo de viaje: (a,b) punto de apoyo, s alto */
const hatillo=(x,a,b,s,T,dir=-1)=>en(x,a,b,x=>{x.scale(dir*s/200,s/200);li2(x,11,'#b9793c',lin([[-40,40],[120,-130]]),14);en(x,122,-122,x=>{V3(x,'#e23b4a',x=>{x.moveTo(-6,-6);x.bezierCurveTo(-90,30,-76,128,2,126);x.bezierCurveTo(80,128,88,30,6,-6);x.closePath()},{lw:10,g:x=>{for(const[u,v]of[[-36,40],[10,28],[40,62],[-10,76],[-46,88],[24,104]])F(x,'#fff',circ(u,v,9),0)}});for(const q of[-1,1])F(x,'#e23b4a',x=>{x.moveTo(0,-4);x.quadraticCurveTo(q*18,-46,q*46,-34);x.quadraticCurveTo(q*38,-8,0,-4);x.closePath()},8)},{rot:sin(T*9)*.16})},{rot:sin(T*9)*.05});
const pelota=(x,a,b,r,g)=>en(x,a,b,x=>{V3(x,'#c8242f',circ(0,0,r),{lw:7,dx:-r*.25,dy:-r*.25});ln(x,'#fff',r*.14,x=>x.ellipse(0,0,r*.3,r*.96,0,-1.5,1.5));F(x,'rgba(255,255,255,.7)',circ(-r*.45,-r*.45,r*.18,r*.12,-.7),0)},{rot:g});
const pez=(x,a,b,s,g,c,T)=>en(x,a,b,x=>{x.scale(s/100,s/100);const w=sin(T*22)*.3;en(x,-62,0,x=>F(x,c,pts([[8,0],[-44,-36],[-30,0],[-44,36]]),11),{rot:w});V3(x,c,circ(0,0,70,42),{lw:11});F(x,'#fff',circ(34,-10,15),6);F(x,INK,circ(38,-9,7),0);F(x,'rgba(255,255,255,.6)',circ(-10,-22,22,7,-.1),0)},{rot:g});
/** ballena que se aparta asustada */
const ballena=(x,a,b,s,g,T,fl=1)=>en(x,a,b,x=>{x.scale(fl*s/200,s/200);en(x,-150,-14,x=>F(x,'#4a7fc9',x=>{x.moveTo(20,10);x.quadraticCurveTo(-40,-10,-74,-66);x.quadraticCurveTo(-34,-56,-14,-34);x.quadraticCurveTo(-8,-74,30,-84);x.quadraticCurveTo(34,-30,20,10);x.closePath()},12),{rot:sin(T*14)*.25});V3(x,'#5b95e0',x=>{x.moveTo(-160,-10);x.bezierCurveTo(-110,-20,-60,-98,40,-94);x.bezierCurveTo(140,-90,176,-20,160,28);x.bezierCurveTo(130,88,-20,92,-160,-10);x.closePath()},{lw:12,g:x=>F(x,'#eaf5ff',circ(70,84,150,52,-.12),0)});for(const u of[62,116]){F(x,'#fff',circ(u,-22,21,26),8);F(x,INK,circ(u+2,-18,8,9),0)}F(x,'#5a0f22',circ(98,26,15,18),7);const q=(T*1.8)%1;for(const k of[-1,0,1])gota(x,20+k*50*q,-110-sin(q*PI)*80,15*(1-q*.5),k*.6)},{rot:g});
// ================= 1. VIEJO
const bez=(a,b,c,d,q)=>{const p=1-q;return p*p*p*a+3*p*p*q*b+3*p*q*q*c+q*q*q*d};
const coS=(t,D)=>t<.24?-.035*sin(t/.24*PI):Math.pow(seg(t,.24,D),1.45);
const coT=(t,D)=>{const q=coS(t,D),x=bez(56,67,80,80,q),y=bez(27,27,14,UY+12.5,q);return{x,y,a:lerp(.42,0,eio(q))+sin(t*17)*.035,e:1,sy:1+.05*sin(t*24),sx:1-.04*sin(t*24)}};
const IM=.3;const chT=t=>{const h=t-IM;if(h<0){const q=clamp(t/IM);return{x:80,y:UY+12.5*(1-(.8*q+.2*q*q)),a:sin(t*17)*.02,e:1,sy:1+.08*q}}const z=exp(-h*6.5);return{x:80,y:UY-z*cos(h*21)*1.1,a:sin(h*24)*z*.05,e:1,sy:1-.13*z*cos(h*23),sx:1+.11*z*cos(h*23)}};
const coCam=(t,D)=>{const T=coT(t,D),q=eio(seg(t,.1,D*.9)),z=lerp(24,17,q);return camA([T.x,T.y],[lerp(760,960,q)+sin(t*61)*3,lerp(590,700,q)+cos(t*53)*3],z)};
const chCam=(t,d)=>{const h=t-IM,q=h<0?0:eo(seg(h,0,.28)),z=lerp(17,25.5,q)+.9*eio(seg(h,.4,d)),s=(h>0?exp(-h*4.2)*1.15:0)+(t>d*.56?exp(-(t-d*.56)*5)*.5:0);const Y0=UY+12.5-(700-540)/17;return h<0?{x:80,y:lerp(Y0,-26,eio(seg(t,0,IM))*.35),z:17}:{x:lerp(80,82.3,q)+sin(t*71)*s,y:lerp(lerp(Y0,-26,.35),-29.2,q)+cos(t*63)*s,z}};
const veci=(x,C,cam,o={})=>{const{T}=C,z=cam.z,f=o.seq||['sleep'],P={pk:[68.6,29.6,3.5],bd:[90.4,23.6,2.8]};for(const k in P){if(o.no==k)continue;const p=pr(cam,LL(P[k][0],P[k][1])),r=P[k][2]*z,j=o.sal?o.sal(k)*z:0;B(x,C,k,p[0],p[1]-j,r,{seq:f,tt:o.tt,dd:o.dd,rot:(k=='pk'?-.08:.08)+sin(T*1.6+r)*.03,sy:f.length<2?1+.03*sin(T*2+r):1,hab:0});if(f.length<2)zzz(x,p[0]+r*.7,p[1]-r*.8,r*.55,T+(k=='pk'?.3:0))}};
const nep=(x,C,cam,E,g,o={})=>{const r=3.3*cam.z,p=pr(cam,LL(84.6,28.6)),X=lerp(p[0],E[0],clamp(g*3)),Y=lerp(p[1],E[1]-r*.66,clamp(g*3));B(x,C,'np',X,Y,r,{seq:['sleep'],hab:0,...o});return[X,Y,r]};
const olas=(x,cam,t,n,x0,x1,y0,y1)=>{const r=rnd(21);for(let i=0;i<n;i++){const p=pr(cam,[lerp(x0,x1,r()),lerp(y0,y1,r())]),s=cam.z*(1.1+1.1*r()),q=.5+.5*sin(t*5+i*2);if(p[0]<-90||p[0]>2010||p[1]<-60||p[1]>1140)continue;ln(x,`rgba(225,243,255,${.5+.4*q})`,cam.z*.32,x=>{x.moveTo(p[0]-s,p[1]+s*.3);x.quadraticCurveTo(p[0]-s*.5,p[1]-s*.55*q-4,p[0],p[1]+s*.2);x.quadraticCurveTo(p[0]+s*.5,p[1]-s*.55*q-4,p[0]+s,p[1]+s*.3)})}};
const D0=C=>C.e.pl[0].t1-C.e.pl[0].t0;
const viejo={bolas:['in','np','pk','bd'],cam:FIJA,mueve:OCU,
 mapa(C){const{t,d,arg,T}=C;if(arg=='corre'){const P=coT(t,d);return{cam:coCam(t,d),k:null,off:{lk:[P.x-83-sin(t*9)*1.2+(-3*(1-t/d)),P.y-UY+3+sin(t*13)*.7]}}}
  if(arg=='choca'){const h=t-IM,off={};if(h>0)['cn','np','bt','pk','bd','mm','af','ir','uz','tj','kg','kz','mn','la','th','vn','tm'].forEach((c,i)=>{const q=h-(i>4?.07:0),z=q>0?exp(-q*4.5)*cos(q*17):0,g=i<5?1.5:.8,s=c=='pk'||c=='af'||c=='ir'?-1:c=='mm'||c=='bd'||c=='la'||c=='th'||c=='vn'?1:0;off[c]=[s*g*z*.9,-g*z*(s?.4:1)]});off.lk=[(h<0?-1:exp(-h*3)*-1)*1.5,max(0,chT(t).y-UY)+(h>0?exp(-h*5)*3*abs(cos(h*9)):2)];return{cam:chCam(t,d),k:null,off}}
  return{cam:this.nc(C),k:null}},
 nc(C){const q=eio(C.u);return camA([81.5,-27],[940+10*q,500+20*q],lerp(19.5,23.5,q))},
 f0(x,C){pan(x,C);const{t,d,T,arg,cam,u}=C;
  if(arg=='corre'){const P=s=>coT(s,d),K=P(t),a=P(t-.02),v=[K.x-a.x,K.y-a.y],fu=seg(t,.2,.5);olas(x,cam,t,60,53,94,-3,46);
   // vecinos dormidos que no se lo esperan
   veci(x,C,cam);const np=pr(cam,LL(84.6,28.6));B(x,C,'np',np[0],np[1],3.3*cam.z,{seq:['sleep'],hab:0,rot:sin(T*1.4)*.04});zzz(x,np[0]+40,np[1]-40,30,T);
   // fauna que salta fuera de su camino
   const t0=d*.3,Pw=P(t0),wp=pr(cam,[Pw.x+9,Pw.y-9]),q=seg(t,t0,t0+.8);if(q>0&&q<1){const X=wp[0]+q*430,Y=wp[1]-sin(q*PI)*190+60;ballena(x,X,Y,260,(q-.5)*1.5,T,1)}
   [[70,22,.5,'#ffd23a',1],[78,20,.62,'#ff6fa0',1],[67,14,.78,'#7fe0b0',-1],[88,-2,1.5,'#ffd23a',1],[72,-4,1.75,'#ff6fa0',-1],[90,-9,2.1,'#7fe0b0',1]].forEach(([a,b,t0,c,s],i)=>{const q=(t-t0)/.6;if(q>0&&q<1){const p=pr(cam,[a,b]);pez(x,p[0]+s*q*150,p[1]-sin(q*PI)*130,78,s>0?-1+q*2:PI+1-q*2,c,T)}});
   estela(x,cam,P,t,{k:fu,n:30,dt:.05});if(t<.3)pufs(x,[0,4,8,12,16].map((i,j)=>{const p=pr(cam,enT(K,...COSTA[i]));return[p[0],p[1],90,(t+.12)/.5,j+2]}),'#eaf7ff');proa(x,cam,K,v,t,{k:fu*lerp(.9,1.35,u)});losa(x,cam,K,{g:24});
   const c=pr(cam,enT(K,78.6,18.6)),r=4.9*cam.z,w=sin(T*26);B(x,C,'in',c[0],c[1]-r*.25-abs(w)*6,r,{rot:lerp(.3,.05,u)+w*.03,sy:1+.05*w,mira:[lerp(.8,.1,u),-.7],seq:['laugh','happy','laugh'],hab:.25+.2*sin(T*15)});
   // cuerda a Sri Lanka, que va a remolque
   const L=pr(cam,[K.x-83+80.7-sin(t*9)*1.2-3*(1-t/d),K.y-UY+3-9.2+sin(t*13)*.7]),s=pr(cam,enT(K,78,8.6));li2(x,6,'#f4dca0',x=>{x.moveTo(s[0],s[1]);x.quadraticCurveTo((s[0]+L[0])/2+10,(s[1]+L[1])/2+16*sin(T*20),L[0],L[1])},8)}
  else if(arg=='choca'){const h=t-IM,K=chT(t),t2=d*.56,ce=pr(cam,LL(83.5,29.6));
   if(h<0){veci(x,C,cam);const np=pr(cam,LL(84.6,28.6));B(x,C,'np',np[0],np[1],3.3*cam.z,{seq:['sleep'],hab:0});estela(x,cam,s=>s<0?coT(D0(C)+s,D0(C)):chT(s),t,{n:30,dt:.05});proa(x,cam,K,[0,-1],t,{k:1.5});losa(x,cam,K,{g:24});const c=pr(cam,enT(K,78.6,18.6)),r=4.9*cam.z;B(x,C,'in',c[0],c[1]-r*.25,r,{seq:['laugh','shock'],tt:t*8,dd:.6,sy:1.12,sx:.92,mira:[0,-.9]});return}
   const lim=eo(seg(h,.1,.62))*1350;if(lim>1){x.save();x.beginPath();x.arc(ce[0],ce[1],lim,0,TAU);x.clip();N.mapa(x,cam,C.o);x.restore();base(x);if(lim<1340){ln(x,'#fffbe0',26,x=>x.arc(ce[0],ce[1],lim,0,TAU))}}const im=exp(-h*4),s=h<.55?back(seg(h,0,.1))*(1-seg(h,.36,.55)):0;aros(x,ce[0],ce[1],h);if(s>.01)bum(x,ce[0],ce[1]-60,430*s,T*.9);
   const gr=i=>{const de=.04+abs(CORD[i][0]-85)*.014,a=seg(h,de,de+.3);return a<=0?0:.7*back(a)+.3*back(seg(t,t2+de*.6,t2+de*.6+.3))+.012*sin(T*30+i)*im};
   const E=montes(x,cam,gr);
   const g=gr(10);nep(x,C,cam,E,g,{seq:h<.12?['sleep']:['shock','flat'],tt:h,dd:1.6,sy:1+.3*exp(-abs(h-.15)*12),rot:im*.3*sin(h*26)});
   losa(x,cam,K,{g:22});veci(x,C,cam,{seq:['sleep','shock'],tt:h*6,dd:1,sal:k=>{const q=(h-.02)/.5;return q>0&&q<1?sin(q*PI)*(k=='pk'?5.5:4.5):0}});
   {const r=rnd(12);for(let i=0;i<8;i++){const a=pr(cam,LL(74+i*2.6,33.4-i*.85)),g=PI/2+(r()-.5)*1.3,L=(80+90*r())*eo(seg(h,.02,.16));ln(x,INK,7,x=>{x.moveTo(a[0],a[1]+14);for(let j=1;j<5;j++)x.lineTo(a[0]+cos(g)*L*j/4+(r()-.5)*28,a[1]+14+sin(g)*L*j/4)})}}
   pufs(x,[...CORD.slice(0,10).map((p,i)=>{const a=pr(cam,LL(p[0],p[1]-.6));return[a[0],a[1],130,(h-i*.012)/.95,i+9]}),...CORD.slice(0,10).map((p,i)=>{const a=pr(cam,LL(p[0],p[1]-.6));return[a[0],a[1],74,(t-t2-i*.02)/.7,i+29]})],'#e6dccb');
   const c=pr(cam,enT(K,78.6,17)),r=4.7*cam.z,sq=exp(-h*7)*cos(h*24);B(x,C,'in',c[0],c[1]-r*.1-(h<.5?sin(h/.5*PI)*34:0),r,{seq:['squash','dead'],tt:h,dd:1.6,sy:1-.42*sq,sx:1+.34*sq,rot:im*.25*sin(h*19)+.05*sin(T*3)});estrellas(x,c[0],c[1]-r*1.1,r*1.25,T,pop(h,.25,.3))}
  else{const q=seg(u,.58,.94),K={x:80+sin(T*48)*.12*q-q*.5,y:UY+sin(T*41)*.1*q+eo(seg(u,.72,1))*1.3,a:sin(T*9)*.02*q};
   noche(x,1);astros(x,T,230,34);luna(x,1690,150,86,T);const E=montes(x,cam,()=>1,{n:1});const n=nep(x,C,cam,E,1,{rot:sin(T*1.4)*.05,sy:1+.025*sin(T*2)});zzz(x,n[0]+50,n[1]-50,42,T+.5);
   losa(x,cam,K,{g:round2(6+18*eio(seg(u,.6,.85))),n:.5});veci(x,C,cam);if(q>0)pufs(x,COSTA.slice(11,20).map((p,i)=>{const a=pr(cam,LL(...p));return[a[0],a[1],62,(t-d*.6-i*.03)/.6,i+5]}),'#b8b1d8');
   const c=pr(cam,enT(K,78.4,18)),r=5.3*cam.z,bo=t/.5,bq=bo%1,fin=d*.58,jug=t<fin,toc=exp(-bq*9),y=c[1]-r*.15;
   B(x,C,'in',c[0],y+(jug?toc*9:-q*12),r,{sy:jug?1-.06*toc:1+.03*q,rot:jug?-.05+.06*sin(T*1.7):.1*sin(t*9)*q,mira:jug?[.95,.5-sin(bq*PI)*1.1]:[sin(t*8)*.95,.1]});
   // aburrido: bota la pelota de criquet en la cabeza
   if(t<fin+.3){const z=jug?0:seg(t,fin,fin+.3),h=sin(bq*PI)*lerp(170,120,bo%2>1?1:0);x.save();x.globalAlpha*=1-seg(z,.8,1);pelota(x,c[0]+r*1.5,y+r*.74-(z?sin(z*PI)*90:h*1.15),31,t*7);x.restore()}
   if(q>0)hatillo(x,c[0]+r*.9,y+r*.2,r*1.15*back(seg(u,.6,.74)),T,1)}},
 f1(x,C){pan(x,C);const{t,T,arg,cam}=C;if(arg!='choca')return;const h=t-IM;if(h<=0)return;const ce=pr(cam,LL(83.5,29.6));casc(x,ce[0],ce[1],h,26,31,480,760);casc(x,ce[0]+60,ce[1]-90,t-C.d*.56,14,57,300,500);
  const r=rnd(5);for(let i=0;i<26;i++){const X=r()*1920,Y=((r()*900+T*(120+r()*120))%900),s=4+r()*6;x.save();x.globalAlpha*=.9*seg(h,.5,1.2)*(1-Y/900);F(x,'#fff',circ(X+sin(T*2+i)*20,Y,s),0);x.restore()}},
 fs(x,C){const h=C.t-IM;if(C.arg=='choca'&&h>0&&h<.1){x.fillStyle=`rgba(255,252,230,${.6*(1-h/.1)})`;x.fillRect(-60,-60,2040,1200)}}};
const round2=v=>Math.round(v/2)*2;
// ================= 2. CIMA
const nube=(x,a,b,s,c='#fff',c2='#cfe2f7')=>{const P=[[-1.1,.1,.46],[-.55,-.2,.62],[.1,-.34,.74],[.7,-.1,.58],[1.15,.14,.42]];for(const[u,v,r]of P)F(x,INK,circ(a+u*s,b+v*s,r*s+7),0);for(const[u,v,r]of P)F(x,c2,circ(a+u*s,b+v*s,r*s),0);for(const[u,v,r]of P)F(x,c,circ(a+u*s-s*.03,b+v*s-s*.09,r*s*.9),0)};
function cimaFig(x,X,Y,H,o={}){// pico visto de cerca: (X,Y)=cima aplanada por el peso
 const W=H*1.05,f=pts([[X-92,Y+4],[X-30,Y-14],[X+36,Y-10],[X+96,Y+6],[X+W*.2,Y+H*.2],[X+W*.27,Y+H*.3],[X+W*.5,Y+H*.62],[X+W*.8,Y+H],[X-W*.8,Y+H],[X-W*.46,Y+H*.58],[X-W*.33,Y+H*.44],[X-W*.2,Y+H*.19]]);
 F(x,'#9a8fc0',f,0);clip(x,f,x=>{F(x,'#665b98',pts([[X+40,Y-40],[X+30,Y+H*.2],[X-30,Y+H*.34],[X+50,Y+H*.55],[X-10,Y+H*1.1],[X+W,Y+H*1.1],[X+W,Y-40]]),0);for(const[a,b,c,e]of[[-.3,.62,-.12,.8],[-.42,.8,-.3,.95],[.2,.55,.3,.72],[.36,.74,.46,.9]])ln(x,'rgba(40,28,80,.5)',7,lin([[X+a*W,Y+b*H],[X+c*W,Y+e*H]]));
  const z=Y+H*(o.nv||.36),Q=[[X-W,z-40],[X-W,Y-60],[X+W,Y-60],[X+W,z-40]];for(let i=12;i>=0;i--)Q.push([X-W*.5+i*W/12,z+(i%2?-.055:.06)*H]);F(x,'#fbfdff',pts(Q),8);F(x,'rgba(150,170,235,.45)',pts([[X+44,Y-60],[X+36,Y+H*.16],[X+8,Y+H*.27],[X+W*.4,Y+H*.3],[X+W*.5,Y-60]]),0)});F(x,null,f,10)}
const gaviota=(x,a,b,s,T,o={})=>en(x,a,b+sin(T*3)*10,x=>{x.scale((o.fl||1)*s/100,s/100);const w=sin(T*11)*.6;if(!o.pos)en(x,-6,-8,x=>F(x,'#d5deea',x=>{x.moveTo(-16,0);x.quadraticCurveTo(-26,-64,-74,-84);x.quadraticCurveTo(20,-72,24,0);x.closePath()},9),{rot:w*.5,sy:cos(w)*(w>0?1:.7)});V3(x,'#fff',x=>{x.moveTo(-78,8);x.quadraticCurveTo(-20,-34,38,-22);x.quadraticCurveTo(74,-16,62,10);x.quadraticCurveTo(0,40,-78,8);x.closePath()},{lw:9,dx:0,dy:-9});if(o.pos){F(x,'#d5deea',x=>{x.moveTo(20,-8);x.quadraticCurveTo(-30,-26,-92,-4);x.quadraticCurveTo(-30,26,20,-8);x.closePath()},8);for(const u of[-8,14])li2(x,5,'#ffb02e',lin([[u,26],[u,44]]),7)}F(x,'#ffb02e',pts([[60,-8],[96,2],[60,10]]),7);F(x,INK,circ(44,-8,o.ab?8:6),0)});
const cumbre={bolas:['np'],cam:FIJA,mueve:OCU,f0(x,C){pan(x,C);const{t,T,d}=C;todo(x,grad(x,0,0,0,1080,[0,'#3f86dd'],[.6,'#9fd2ff'],[1,'#e8f6ff']));
  x.fillStyle=rad(x,1560,170,20,620,[0,'rgba(255,250,210,.95)'],[.2,'rgba(255,244,180,.5)'],[1,'rgba(255,240,170,0)']);x.fillRect(900,-120,1140,900);
  const s=back(seg(t,0,.26)),Y=lerp(1180,650,s)+sin(T*40)*5*exp(-t*6),v=1-s;for(const[a,b,w,h,i]of[[240,1000,620,460,3],[1690,1010,680,520,5],[560,1040,460,330,7],[1370,1050,420,310,8]])monte(x,a,b+v*200,w,h,1,i);
  cimaFig(x,960,Y,720);[[150,910,150,.6],[560,985,130,1],[1390,975,140,1.2],[1790,900,160,.5]].forEach(([a,b,z,k],i)=>nube(x,a+sin(T*.8+i)*26+(a<960?-1:1)*60*eo(seg(t,0,.4)),b+v*110,z));
  const sq=exp(-t*8)*cos(t*26);B(x,C,'np',960,Y-216,226,{seq:['flat'],sy:1+.24*sq,sx:1-.16*sq,rot:.03*sin(T*3)});
  // un copete de nieve que se le escurre y un pajaro a su altura, perplejo
  gaviota(x,lerp(1960,1400,eo(seg(t,.02,.45))),330,150,T,{fl:-1,ab:1});pufs(x,[[800,Y+20,110,(t-.12)/.5,3],[1120,Y+22,110,(t-.12)/.5,4]],'#ffffff')},
 f1(x,C){pan(x,C);const r=rnd(7);for(let i=0;i<22;i++){const X=r()*1920,v=260+r()*260,Y=(r()*1200+C.T*v)%1200-60;F(x,'#fff',circ(X-C.T*60%200,Y,5+r()*8),0)}}};
// ================= 3. DE PUNTILLAS
const puntillas={bolas:['np','pk','bd'],cam:FIJA,mueve:OCU,
 paso(C){const{t,d}=C,n=5,pa=[.02,.19,.35,.62,.8].map(v=>v*d),du=.15*d;let s=0,hop=0,rot=0,toe=[];pa.forEach((a,i)=>{const q=seg(t,a,a+du);s+=eio(q);if(q>0&&q<1){hop=sin(q*PI);rot=(i%2?-1:1)*hop}if(t>a+du)toe.push([i+1,t-a-du])});const L=k=>({x:80-k*2.15,y:UY+k*1.15});const P=L(s);return{K:{x:P.x,y:P.y-hop*1.5,a:rot*.085,e:1,sy:1+.05*hop,sx:1-.04*hop},hop,s,toe,L,quieto:t>pa[2]+du&&t<pa[3]}},
 mapa(C){const s=this.paso(C).s;return{cam:camA([80-s*1.3,-24.2+s*.5],[1000,560],21.5+C.u*1.2),k:null}},
 f0(x,C){pan(x,C);const{t,T,d,cam}=C,{K,hop,toe,L,quieto}=this.paso(C),zz=seg(t,d*.5,d*.53);noche(x,.95);astros(x,T,200,26);luna(x,1740,140,84,T);
  // hueco oscuro que va dejando
  enIN(x,cam,{x:80,y:UY},x=>{x.setLineDash([.9,.7]);x.lineWidth=.22;x.strokeStyle='rgba(255,255,255,.75)';x.stroke(U.p);x.setLineDash([])});
  const E=montes(x,cam,()=>1,{n:1});const n=nep(x,C,cam,E,1,{rot:sin(T*1.4)*.05});zzz(x,n[0]+50,n[1]-50,44,T+.5);
  losa(x,cam,K,{g:20+round2(hop*26),n:.55,al:.4});
  toe.forEach(([i,a])=>{const k=L(i),p=pr(cam,enT({...k,a:0},77.6,8.2));const q=a/.5;if(q<1){x.globalAlpha=1-q;for(const s of[-1,0,1])li2(x,7,'#fff6c8',lin([[p[0]+s*26,p[1]+24+abs(s)*-6],[p[0]+s*(40+40*q),p[1]+50+30*q-abs(s)*20]]),8);x.globalAlpha=1}});
  const c=pr(cam,enT(K,78.5,18.6)),r=150,y=c[1]-14;hatillo(x,c[0]+r*.86,y+r*.15,r*1.25,T,1);
  B(x,C,'in',c[0],y,r,{rot:K.a*1.6,sy:1+.07*hop,sx:1-.05*hop,mira:quieto?[-1,-.25]:[-.5,.15],...(quieto?{seq:['shock'],hab:0}:{})});if(quieto)gota(x,c[0]+r*.72,y-r*.9+seg(t,d*.5,d*.6)*40,24,.2);
  // vecinos: a Pakistan le explota la pompa de la nariz
  const pk=pr(cam,LL(67.6,31)),R=112;B(x,C,'pk',pk[0]-60,pk[1],R,{seq:['sleep'],hab:0,rot:-.08+sin(T*1.7)*.03+(zz>0&&zz<1?.1:0),sy:1+.03*sin(T*2)});const b=t<d*.52?28+50*seg(t,0,d*.5):0;if(b){F(x,'rgba(190,232,255,.62)',circ(pk[0]-60+b*.6,pk[1]+18+b*.25,b),6);F(x,'#fff',circ(pk[0]-60+b*.3,pk[1]+18-b*.15,b*.2,b*.14,-.6),0)}else{const q=seg(t,d*.52,d*.66);if(q<1)for(let i=0;i<8;i++){const g=i/8*TAU;li2(x,7*(1-q)+1,'#dff3ff',lin([[pk[0]-15+cos(g)*(60+50*q),pk[1]+36+sin(g)*(60+50*q)],[pk[0]-15+cos(g)*(86+66*q),pk[1]+36+sin(g)*(86+66*q)]]),7)}}zzz(x,pk[0]+20,pk[1]-90,60,T+.2);
  const bd=pr(cam,LL(91.2,23.3));B(x,C,'bd',bd[0]+40,bd[1]+26,92,{seq:['sleep'],hab:0,rot:.08+sin(T*1.5)*.03});zzz(x,bd[0]+110,bd[1]-50,50,T)}};
// ================= 4. RUTA TURISTICA
const RP=[[80,-24],[73,4],[58,28],[46,46],[33,58],[22,50],[30,40],[41,49],[33,60],[14,54],[1,34],[-12,12],[-28,-8],[-37,-24],[-31,-40]];
const cat=q=>{const n=RP.length-1,v=clamp(q,0,1)*n,i=min(n-1,floor(v)),f=v-i,g=j=>RP[clamp(j,0,n)],h=k=>{const a=g(i-1)[k],b=g(i)[k],c=g(i+1)[k],d=g(i+2)[k];return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f*f*f)};return[h(0),h(1)]};
const ruT=(q,T)=>{const p=cat(q),a=cat(q-.012),b=cat(q+.012),dx=b[0]-a[0];return{x:p[0],y:p[1],e:lerp(1,1.1,q),a:clamp(dx*-.02,-.24,.24)+sin(T*15)*.03}};
const boya=(x,a,b,s,T,l1,l2)=>{en(x,a,b,x=>{x.scale(s/300,s/300);F(x,'rgba(220,242,255,.7)',circ(0,104,128,30),0);V3(x,'#ff5a3c',x=>{x.moveTo(-78,64);x.lineTo(78,64);x.lineTo(58,116);x.lineTo(-58,116);x.closePath()},{lw:12});li2(x,16,'#c98a48',lin([[0,64],[0,-30]]),16);V3(x,'#2f9a5c',caja(-178,-176,356,150,24),{lw:13,dx:0,dy:-12});F(x,null,caja(-162,-160,324,118,15),6,'#fff');txt(x,l1,0,-127,54,{sw:0});txt(x,l2,0,-73,54,{sw:0})},{rot:sin(T*5)*.1})};
const camino=(x,cam,q0,q1,T,c='#ff3d4d',fn=cat)=>{const P=[];for(let i=0;i<=150;i++)P.push(pr(cam,fn(lerp(q0,q1,i/150))));const S=(w,c)=>{x.setLineDash([34,26]);ln(x,c,w,lin(P));x.setLineDash([])};S(20,INK);S(10,c)};
const AFR=[['#ffd23a',48,30,.2],['#ff6fa0',20,56,.42],['#7fe0b0',-8,26,.7],['#ffd23a',-26,0,.84]];
const totR=C=>{const P=C.e.pl.filter(p=>p.an.some(a=>a.n=='ruta'));return[P[0].t0,P.at(-1).t1]};
const ruta={cam:FIJA,mueve:OCU,q(C,T=C.T){const[a,b]=totR(C),u=clamp((T-a)/(b-a));return lerp(.05,.97,.86*u+.14*u*u)},
 mapa(C){const q=this.q(C),p=cat(q),s=cat(q+.05),z=lerp(15,13,sin(clamp(q)*PI));return{cam:camA([p[0]*.72+s[0]*.18+2,p[1]*.72+s[1]*.18-.5],[960,560],z),k:null,oculta:[]}},
 f0(x,C){pan(x,C);const{T,cam}=C,q=this.q(C),K=ruT(q,T),P=t=>ruT(this.q(C,t),t),a=P(T-.02);noche(x,.42);
  camino(x,cam,0,q,T);AFR.forEach(([c,a,b,w],i)=>{const u=(q-w)/.13+.3;if(u>0&&u<1){const p=pr(cam,[a,b]);pez(x,p[0]+u*120,p[1]-sin(u*PI)*120,80,-1+u*2,c,T)}});
  for(const[w,l,m]of[[[60,14],'SCENIC','ROUTE'],[[-3,8],'PHOTO','SPOT']]){const p=pr(cam,w);if(p[0]>-200&&p[0]<2100&&p[1]>-250&&p[1]<1250)boya(x,p[0],p[1],250,T,l,m)}
  estela(x,cam,P,T,{n:24,dt:.022});proa(x,cam,K,[K.x-a.x,K.y-a.y],T,{k:1.3});losa(x,cam,K,{g:20,n:.16});
  const c=pr(cam,enT(K,78.8,20)),r=6.4*cam.z,y=c[1]-r*.35-abs(sin(T*12))*10,m=[clamp((K.x-a.x)*.8,-1,1),clamp((K.y-a.y)*.5,-.8,.8)];hatillo(x,c[0]+r*.8,y+r*.1,r*1.25,T,1);B(x,C,'in',c[0],y,r,{seq:C.arg=='0'?['happy','laugh']:['love'],rot:K.a*1.2+sin(T*13)*.05,mira:m,hab:0});
  // notas de tarareo
  for(let i=0;i<3;i++){const[u]=fila(T,i,1.4);x.save();x.globalAlpha*=sin(u*PI);en(x,c[0]-r*.6-u*120-i*14,y-r*1.1-u*90,x=>{F(x,'#ffd42e',circ(0,0,15,11,-.3),5);li2(x,6,'#ffd42e',lin([[12,-3],[12,-46],[32,-36]]),8)},{rot:sin(T*6+i)*.3,k:1.1});x.restore()}},
 fs(x,C){const q=this.q(C),f=seg(q,.765,.785)*(1-seg(q,.785,.84));if(f>0){x.fillStyle=`rgba(255,255,255,${.75*f})`;x.fillRect(-60,-60,2040,1200)}}};
// ================= 5. SUDAFRICA LO VE PASAR
const pinguino=(x,a,b,s,T,o={})=>en(x,a,b,x=>{x.scale((o.fl||1)*s/200,s/200);som(x,0,2,58,10);for(const q of[-1,1])F(x,'#ffae2e',circ(q*24,-4,24,11),7);V3(x,'#2c3352',x=>{x.moveTo(-58,-12);x.bezierCurveTo(-76,-110,-56,-196,0,-196);x.bezierCurveTo(56,-196,76,-110,58,-12);x.quadraticCurveTo(0,8,-58,-12);x.closePath()},{lw:10,dx:-8,dy:-6,g:x=>F(x,'#fff',x=>{x.moveTo(-36,0);x.bezierCurveTo(-52,-90,-40,-128,-22,-152);x.quadraticCurveTo(0,-134,22,-152);x.bezierCurveTo(44,-128,54,-90,36,0);x.closePath()},0)});for(const q of[-1,1])en(x,q*56,-112,x=>F(x,'#2c3352',circ(q*6,32,13,40,q*-.25),8),{rot:q*(-.15-(o.al||0)*(.9+.5*sin(T*24)))});const g=o.g||0;for(const q of[-1,1]){F(x,'#fff',circ(q*18+g*6,-152,14,o.ab?18:14),5);F(x,INK,circ(q*18+g*13,-151,6),0)}F(x,'#ffae2e',pts([[-12+g*12,-136],[12+g*12,-136],[g*26,-120]]),6)},{rot:(o.rot||0)+sin(T*3+a)*.03});
const tupper=(x,a,b,w,c)=>{V3(x,c,caja(a-w/2,b-w*.5,w,w*.5,w*.1),{lw:7,dx:-6,dy:-6});F(x,'#fff',caja(a-w*.56,b-w*.62,w*1.12,w*.17,w*.06),7)};
const silla=(x,a,b,s)=>en(x,a,b,x=>{x.scale(s/200,s/200);for(const u of[-52,52])li2(x,13,'#c98a3c',lin([[u,-70],[u*1.15,0]]));V3(x,'#c98a3c',caja(-62,-196,124,128,30),{lw:10});V3(x,'#d8445a',caja(-44,-180,88,84,20),{lw:7});V3(x,'#d8445a',caja(-72,-92,144,34,16),{lw:10})});
function bahia(x,T,n){if(n){todo(x,grad(x,0,0,0,600,[0,'#141549'],[.7,'#3a3a92'],[1,'#7a63b8']));astros(x,T,430,60,4);luna(x,250,170,92,T)}else{todo(x,grad(x,0,0,0,600,[0,'#3f93ea'],[1,'#c9ecff']));x.fillStyle=rad(x,1650,150,20,520,[0,'rgba(255,250,200,1)'],[.16,'rgba(255,240,150,.9)'],[.22,'rgba(255,240,150,.35)'],[1,'rgba(255,240,150,0)']);x.fillRect(1000,-120,1040,800);[[330,170,90],[980,120,70]].forEach(([a,b,s],i)=>nube(x,a+((T*26)%400)-100,b,s))}
 // montaña de cima plana al fondo
 const f=pts([[-80,570],[60,470],[120,330],[150,318],[560,316],[590,332],[650,470],[800,570]]);V3(x,n?'#3d3a78':'#7f9a78',f,{lw:9,dx:-30,dy:-10,g:x=>{for(let i=0;i<9;i++)ln(x,n?'rgba(20,16,60,.5)':'rgba(40,60,50,.35)',7,lin([[150+i*52,330],[130+i*58,420+(i%3)*30]]))}});
 x.fillStyle=grad(x,0,560,0,900,[0,n?'#27357f':'#3f8ed8'],[1,n?'#1c2766':'#5fb4ee']);x.fillRect(-120,560,2160,700);ln(x,INK,7,lin([[-120,560],[2040,560]]));if(n){x.fillStyle='rgba(255,240,180,.28)';for(let i=0;i<9;i++){const w=130-i*6+30*sin(T*3+i);x.beginPath();x.roundRect(250-w/2,576+i*24,w,9,5);x.fill()}}}
const marD=(x,T,y,c,am,v,lw=8)=>{const f=x=>{x.moveTo(-120,1300);for(let i=0;i<=44;i++){const X=-120+i*50;x.lineTo(X,y+sin(i*.55+T*v)*am+sin(i*1.3-T*v*.7)*am*.4)}x.lineTo(2080,1300);x.closePath()};F(x,c,f,0);ln(x,'rgba(240,250,255,.85)',lw,x=>{for(let i=0;i<=44;i++){const X=-120+i*50,Y=y+sin(i*.55+T*v)*am+sin(i*1.3-T*v*.7)*am*.4;i?x.lineTo(X,Y):x.moveTo(X,Y)}})};
const pasa={bolas:['in','za'],cam:FIJA,mueve:OCU,f0(x,C){pan(x,C);const{t,d,T,u}=C,v=C.arg=='2',n=!v,dir=v?1:-1,q=seg(t,-.14*d,d*(v?.98:.72)),X=v?lerp(-260,1900,.5*q+.5*eio(q)):lerp(1980,-460,q),z=23,Y=338+sin(T*6)*12;bahia(x,T,n);
  const cam={x:0,y:0,z},K={x:(X-960)/z,y:(Y-540)/z,a:dir*.07+sin(T*7)*.03,e:1};marD(x,T,596,n?'#2c3c8c':'#4b9ce2',8,2.4,5);
  // isla-pais que pasa a toda vela
  x.save();x.beginPath();x.rect(-200,-300,2400,300+700);x.clip();losa(x,cam,K,{g:24,n:n?.25:0,al:0});const c=pr(cam,enT(K,v?76.6:78.6,19.5)),r=132;
  hatillo(x,c[0]-dir*r*.85,c[1]-10,r*1.2,T,-dir);B(x,C,'in',c[0],c[1]-abs(sin(T*11))*12,r,{seq:['happy'],rot:dir*.1+sin(T*11)*.06,mira:[q<.5?(v?.9:-.2):.3,.5],hab:.2+.2*sin(T*17)});
  if(v){const p=pr(cam,enT(K,85.6,20.6));[['#ffb52e',0],['#57b8e0',1],['#f07aa0',2]].forEach(([k,i])=>tupper(x,p[0]+sin(T*9+i)*i*3,p[1]+10-i*52,100,k));const s=pr(cam,enT(K,93.6,24.5));silla(x,s[0],s[1]+14,140)}x.restore();
  // espuma de la quilla
  const E=[];for(let i=0;i<20;i++){const r=rnd(i+floor(T*12+i*.4)*31),a=(i/19-.5)*2;E.push([X+a*300-dir*max(0,-a*dir)*240,694-abs(cos(a*1.5))*16,(30+36*r())*(1-abs(a)*.35)])}for(const e of E)F(x,INK,circ(e[0],e[1],e[2]*1.15+6,e[2]+6),0);for(const e of E)F(x,'#9fd4f6',circ(e[0],e[1],e[2]*1.15,e[2]),0);for(const e of E)F(x,'#f6fcff',circ(e[0]-3,e[1]-e[2]*.16,e[2],e[2]*.8),0);
  for(let i=0;i<12;i++){const[w,k]=fila(T,i,2.2),r=rnd(i*5+k);x.save();x.globalAlpha*=1-w;gota(x,X+dir*(230-200*r())-dir*w*260,680-sin(w*PI)*(90+150*r()),14+8*r(),-dir*.9);x.restore()}
  marD(x,T,724,n?'#3a4fa6':'#6cbcf2',13,3.2);
  const ola=seg(t,d*.34,d*.95),arena=x=>{x.moveTo(-120,1300);x.lineTo(-120,830);x.bezierCurveTo(300,790,500,812,900,792);x.bezierCurveTo(1300,776,1700,800,2050,786);x.lineTo(2050,1300);x.closePath()};F(x,n?'#b59a86':'#f4d896',arena,9);clip(x,arena,x=>{F(x,n?'rgba(60,50,120,.35)':'rgba(214,164,90,.45)',x=>{x.rect(-120,930,2200,400)},0);const r=rnd(3);for(let i=0;i<50;i++)F(x,'rgba(90,60,40,.3)',circ(r()*1920,830+r()*240,3+r()*4),0)});
  ln(x,'rgba(246,252,255,.95)',20+30*sin(ola*PI),x=>{for(let i=0;i<=30;i++){const X=-100+i*72,Y=812+sin(i*.7+T*3)*7+52*sin(ola*PI);i?x.lineTo(X,Y):x.moveTo(X,Y)}});
  // pingüinos y Sudafrica
  const gi=clamp((X-420)/320,-1,1);[[190,905,190],[345,930,160],[500,898,205]].forEach(([a,b,s],i)=>{const sal=n&&t>d*.3+i*.06?abs(sin((t-d*.3-i*.06)*13))*34*exp(-(t-d*.3)*2.2):0;pinguino(x,a,b-sal,s,T,{g:gi,ab:n,al:n?seg(t,.1,.3)*(1-seg(t,d*.75,d)):0,rot:gi*.1})});
  const zx=1230,zr=250,mi=clamp((X-zx)/500,-1,1);B(x,C,'za',zx,880-zr*.95,zr,{mira:[mi,-.35],rot:v?sin(T*1.5)*.02:mi*.13,sy:n?1+.05*exp(-abs(t-d*.6)*9):1});
  if(v){en(x,1590,905,x=>{som(x,0,0,84,14);V3(x,'#8a5530',circ(0,-62,80,66),{lw:10});F(x,'#fff8ea',circ(0,-98,64,20),8);li2(x,10,'#ff5fa2',lin([[8,-100],[30,-186],[70,-200]]),10);en(x,-34,-118,x=>{li2(x,5,'#e9c893',lin([[0,16],[-8,-44]]),6);F(x,'#ffd42e',x=>{x.moveTo(-54,-36);x.quadraticCurveTo(-10,-96,40,-50);x.closePath()},7)})})}
 },
 f1(x,C){pan(x,C);if(C.arg=='2')return;const h=C.t-C.d*.42;if(h<0||h>.9)return;const r=rnd(8);for(let i=0;i<22;i++){const X=700+r()*1100,v=500+500*r();const Y=860-v*h+h*h*1300;if(Y<900)gota(x,X-h*120*(r()-.2),Y,13+13*r(),h*2-.8)}}};
// ================= 6. 1498: EL BARQUITO EN EL SUEÑO
const SEP={},tonos=['#dcb87c','#d2aa6a','#e4c48e','#cda05e'];Object.keys(PAIS).forEach((k,i)=>SEP[k]=tonos[i%4]);SEP.in='#ff9a3c';SEP.pt='#2fae62';SEP.es='#f5b942';
const carabela=(x,a,b,s,T,fl=1,rot=0)=>en(x,a,b,x=>{x.scale(fl*s/200,s/200);for(const[u,h,w]of[[-52,150,62],[20,186,82]]){li2(x,10,'#a86a34',lin([[u,-20],[u,-h]]),12);const in_=8+5*sin(T*7+u);const f=x=>{x.moveTo(u-w*.5,-h+14);x.lineTo(u+w*.5,-h+14);x.quadraticCurveTo(u+w*.5+in_*2.6,-h*.6,u+w*.55,-52);x.quadraticCurveTo(u,-40,u-w*.55,-52);x.quadraticCurveTo(u-w*.5+in_*2,-h*.6,u-w*.5,-h+14);x.closePath()};V3(x,'#fff6df',f,{lw:9,dx:-8,dy:-6,g:x=>{x.fillStyle='#2fae62';x.fillRect(u-w,-h*.74,w*3,h*.13);x.fillStyle='#e0394a';x.fillRect(u-w,-h*.74+h*.13,w*3,h*.13)}})}F(x,'#e0394a',x=>{x.moveTo(20,-186);x.quadraticCurveTo(-4,-204+6*sin(T*12),-32,-190+8*sin(T*12+1));x.lineTo(20,-168);x.closePath()},7);V3(x,'#b0713a',x=>{x.moveTo(-112,-58);x.lineTo(-64,-30);x.lineTo(62,-30);x.lineTo(118,-52);x.quadraticCurveTo(104,26,54,34);x.lineTo(-62,34);x.quadraticCurveTo(-100,20,-112,-58);x.closePath()},{lw:10,g:x=>{x.fillStyle='rgba(70,34,10,.5)';x.fillRect(-120,-8,260,7);x.fillStyle='#ffd42e';x.fillRect(-120,-30,260,9)}});for(const u of[-40,2,44])F(x,INK,circ(u,8,7),0)},{rot});
const BP=[[-10.5,-44],[-20,-28],[-24,-6],[-8,16],[6,36],[20,47],[36,42],[48,20],[54,0],[61,-8],[66,-12]];const bar=q=>{const n=BP.length-1,v=clamp(q)*n,i=min(n-1,floor(v)),f=v-i,g=j=>BP[clamp(j,0,n)],h=k=>{const a=g(i-1)[k],b=g(i)[k],c=g(i+1)[k],d=g(i+2)[k];return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f*f*f)};return[h(0),h(1)]};
const nubeF=(X,Y,W,H,T)=>{const P=[],n=22;for(let i=0;i<n;i++){const g=i/n*TAU,c=cos(g),s=sin(g);P.push([X+Math.sign(c)*Math.pow(abs(c),.7)*W*.5,Y+Math.sign(s)*Math.pow(abs(s),.7)*H*.5,(i%2?112:136)+5*sin(T*2+i)])}return P};
const sueno=(P,d=0)=>x=>{P.forEach(p=>circ(p[0],p[1],p[2]+d)(x));const c=P.reduce((a,p)=>[a[0]+p[0]/P.length,a[1]+p[1]/P.length],[0,0]);P.forEach((p,i)=>{const q=P[(i+1)%P.length];x.moveTo(...c);x.lineTo(p[0],p[1]);x.lineTo(q[0],q[1]);x.closePath()})};
const mapaEn=(x,C,cam,o)=>{N.mapa(x,cam,o)};
const barquito={bolas:['in'],cam:FIJA,mueve:OCU,mapa:C=>({k:null}),f0(x,C){pan(x,C);const{t,d,T,cam}=C;noche(x,1);astros(x,T,300,40);
  const X=330,Y=716,r=180,ro=sin(T*1.7)*.04;B(x,C,'pt',X,Y,r,{seq:['sleep'],hab:0,rot:ro,sy:1+.03*sin(T*2)});const pb=.5+.5*sin(T*2),R=r*(.1+.13*pb);F(x,'rgba(190,232,255,.65)',circ(X+R*.9,Y+38+R*.5,R),6);
  const k=pop(t,.05,.34),Q=[[X+120,Y-214,26],[X+168,Y-284,38]];Q.forEach(([a,b,s],i)=>F(x,'#fff',circ(a,b+sin(T*2+i)*5,s*pop(t,i*.05,.2)),9));if(k<.02)return;
  const P=nubeF(1170,412,1090,540,T).map(p=>[1170+(p[0]-1170)*k,412+(p[1]-412)*k,p[2]*k]);F(x,INK,sueno(P,9),0);F(x,'#fff',sueno(P),0);
  const q=lerp(0,1,.75*seg(t,.3,d*.9)+.25*eio(seg(t,.3,d*.9))),b=bar(q),cm=camA([30,-4],[1160,430],lerp(6.1,6.5,t/d)*k);clip(x,sueno(P,-20),x=>{mapaEn(x,C,cm,{k:0,sea:'#f3e2b8',col:SEP});base(x);
   x.fillStyle=rad(x,1170,412,300,720,[0,'rgba(150,90,30,0)'],[1,'rgba(150,90,30,.4)']);x.fillRect(300,-100,1700,1100);
   // rosa de los vientos
   en(x,1560,690,x=>{F(x,'#c8643a',estr(0,0,78,.22,4),6);F(x,'#f3e2b8',estr(0,0,48,.3,4,PI/4),5);F(x,'#c8643a',circ(0,0,10),4)},{rot:sin(T*1.3)*.3});
   x.save();x.setLineDash([22,16]);const L=[];for(let i=0;i<=90;i++)L.push(pr(cm,bar(q*i/90)));ln(x,'#b3262e',10,lin(L));x.restore();
   // serpiente marina que mira pasar el barco
   const sp=pr(cm,[72,18]),se=pop(t,d*.42,.3)*(1-seg(t,d*.86,d*.95));if(se>.02)en(x,sp[0]+40,sp[1]+40,x=>{for(const[u,s]of[[150,.62],[86,.85]])li2(x,30*s,'#4fb58c',x=>x.ellipse(u,10,26*s,58*s*(1+.1*sin(T*5+u)),0,PI,TAU),14);li2(x,34,'#4fb58c',x=>{x.moveTo(20,14);x.bezierCurveTo(30,-60,-16,-70,-6,-128)},14);V3(x,'#4fb58c',circ(-18,-138,44,34,-.1),{lw:8});for(const u of[-36,-6]){F(x,'#fff',circ(u,-152,13,15),5);F(x,INK,circ(u-3,-150,6),0)}F(x,'#e8d8a8',circ(12,26,120,13),0)},{k:se,rot:sin(T*3)*.06});
   const s=pr(cm,b),w=sin(T*6);for(const u of[-1,1])F(x,'#fffaf0',circ(s[0]+u*46-10,s[1]+20+w*3,40,11),0);const fl=bar(q+.01)[0]<b[0]?-1:1,to=exp(-Math.pow((q-.48)*9,2));carabela(x,s[0],s[1]-8-to*18*abs(sin(T*8)),168,T,fl,w*.07+to*.25*sin(T*9));if(to>.2)for(let i=0;i<7;i++){const[u,n]=fila(T,i,2);const r=rnd(i+n*7);gota(x,s[0]+(r()-.5)*200,s[1]-sin(u*PI)*100,13,0,'#6fb8dc')}
   const I=pr(cm,LL(79,22)),l=seg(q,.93,1);B(x,C,'in',I[0],I[1]-8-(l?abs(sin(T*9))*16:0),54+14*back(l),{seq:l?['laugh']:['happy'],hab:0,rot:sin(T*3)*.06})});
  const c2=pop(t,.22,.3);en(x,820,640,x=>{for(const q of[-1,1])F(x,'#b3262e',pts([[q*130,-22],[q*224,-10],[q*196,22],[q*224,54],[q*120,42]]),9);V3(x,'#e0394a',caja(-156,-52,312,98,16),{lw:10,dx:0,dy:-9});txt(x,'1498',0,-1,78,{sw:.16})},{k:c2,rot:-.03+sin(T*2)*.02});zzz(x,X-130,Y-150,58,T,-1)}};
// ================= 7. LA SOMBRA
const HU=[-7.95,-N.my(39.55)];// centro del hueco / Portugal
const noct={cam:FIJA};
const sombra={cam:FIJA,mueve:OCU,mapa:C=>({cam:camA(HU,[1010,560],lerp(46,54,eio(C.u))),k:null}),f0(x,C){pan(x,C);const{t,d,T,cam,u}=C;noche(x,.9);const X=960,Y=600,r=178;
  B(x,C,'pt',X,Y+sin(T*2)*4,r,{seq:u<.7?['sleep']:['sleep','sleepy'],tt:(u-.7)*3,dd:.6,hab:0,rot:sin(T*1.7)*.04+(u>.55?sin(T*50)*.014:0),sy:1+.03*sin(T*2)});if(u<.55)zzz(x,X+130,Y-150,64,T)},
 f1(x,C){pan(x,C);const{t,T,cam,u}=C,q=eio(seg(u,0,.9)),K={x:lerp(-52,DEST.x+.2,q),y:lerp(-60,DEST.y-.8,q),a:lerp(-.5,0,q),e:lerp(2,1.34,q)};enIN(x,cam,K,x=>{x.fillStyle=`rgba(5,2,26,${lerp(.5,.78,q)})`;x.fill(U.p,'evenodd');x.lineWidth=.16;x.strokeStyle='rgba(5,2,26,.5)';x.stroke(U.p)});
  // viento: hojas y rachas
  const r=rnd(6);for(let i=0;i<16;i++){const a=r(),b=r(),z=(T*(1.3+a)+b)%1,Xx=-100+z*2200,Yy=120+a*760+sin(z*9+i)*40;if(i%2)ln(x,'rgba(225,235,255,.6)',6,x=>{x.moveTo(Xx-120,Yy);x.quadraticCurveTo(Xx-50,Yy-24,Xx,Yy)});else en(x,Xx,Yy,x=>F(x,i%4?'#7fc06a':'#e0a040',x=>{x.moveTo(-20,0);x.quadraticCurveTo(0,-18,20,0);x.quadraticCurveTo(0,18,-20,0);x.closePath()},5),{rot:T*9+i})}
  // dos ojos amables que asoman en la sombra
  const o=pop(t,C.d*.3,.25);if(o>.02)en(x,lerp(150,330,q),250,x=>{for(const s of[-1,1]){F(x,'#fff',circ(s*62,0,46,56*(1-seg((T*1.1)%1,.0,.06)*(1-seg((T*1.1)%1,.06,.12)))),9);F(x,INK,circ(s*62+16,10,22,25),0);F(x,'#fff',circ(s*62+8,0,8),0)}},{k:o,rot:.05})}};
// ================= 8. ENCAJA
const enc={T(h){if(h<0){const q=clamp(1+h/.14);return{x:lerp(DEST.x-2.5,DEST.x,q*q),y:lerp(DEST.y-3,DEST.y,q*q),a:-.07*(1-q),e:lerp(1.9,DEST.e,q*q)}}const z=exp(-h*8);return{x:DEST.x+z*.22*sin(h*34),y:DEST.y-z*.3*abs(cos(h*20)),a:z*.012*sin(h*30),e:DEST.e*(1+.035*z*cos(h*26))}}};
const shoves=h=>{const off={};['es','fr','ma','dz','gb','ie','it','ch','be','nl','de','tn'].forEach((c,i)=>{const q=h-.02-i*.008,z=q>0?exp(-q*5)*cos(q*19):0,g=i<3?.75:.4;off[c]=[g*z,c=='ma'||c=='dz'?g*z:-g*z*.5]});return off};
const apretada=(x,C,X,Y,r,h,o={})=>{const z=h>0?exp(-h*6)*cos(h*30):0;B(x,C,'pt',X,Y,r,{sx:.63-.1*z,sy:1.2+.16*z,rot:.03*sin(C.T*24)*(o.q??1),...o})};
const TIMP=.14;
const encaja={cam:FIJA,mueve:OCU,mapa(C){const h=C.t-TIMP,s=h>0?exp(-h*5)*.34:0;return{cam:{...camA([HU[0]+sin(C.T*73)*s,HU[1]+cos(C.T*61)*s],[1060,545],h<0?54:54+10*eo(seg(h,0,.14))-3*seg(h,.14,.7)),},k:null,off:shoves(h)}},
 f0(x,C){pan(x,C);const{t,T,cam}=C,h=t-TIMP,K=enc.T(h),c=pr(cam,HU);if(h<0)noche(x,.8*(1-t/TIMP));const s=h>0&&h<.6?back(seg(h,0,.1))*(1-seg(h,.4,.6)):0;
  if(h<0){B(x,C,'pt',c[0],c[1]+20,175,{seq:['sleepy','shock'],tt:t*6,dd:.6,hab:0});losa(x,cam,K,{g:40,al:.6});return}
  losa(x,cam,K,{g:24});aros(x,c[0],c[1],h);if(s>.01)bum(x,c[0],c[1],390*s,T*.9);
  pufs(x,COSTA.slice(8,12).concat([[90,26],[91.5,24.5],[92.3,23.8],[88.6,24.5],[88.8,26.2]]).map((p,i)=>{const a=pr(cam,enT(K,...p));return[a[0],a[1],120,(h-i*.01)/.8,i+4]}),'#e6dccb');
  apretada(x,C,c[0],c[1]-10-sin(seg(h,0,.3)*PI)*46,178,h,{seq:['squash']});estrellas(x,c[0],c[1]-262,150,T,pop(h,.08,.22))},
 f1(x,C){pan(x,C);const h=C.t-TIMP;casc(x,1060,560,h,26,11,520,760,['#c9641c','#ff9a3c','#2fae62','#8b6a4a'])},
 fs(x,C){const h=C.t-TIMP;if(h>0&&h<.09){x.fillStyle=`rgba(255,252,230,${.65*(1-h/.09)})`;x.fillRect(-60,-60,2040,1200)}}};
const encajado={bolas:['in'],cam:FIJA,mueve:OCU,mapa(C){const q=eio(seg(C.t,0,.5));return{cam:camA(HU,[lerp(1060,1180,q),lerp(545,540,q)],lerp(61,45,q)+C.u*1.2),k:null}},
 f0(x,C){pan(x,C);const{t,T,d,cam,u}=C,K={...usT(1),a:.006*sin(T*3),e:DEST.e*(1+.006*sin(T*5))},c=pr(cam,HU),z=cam.z/61;todo(x,`rgba(255,190,110,${.2*seg(u,0,.5)})`);losa(x,cam,K,{g:24});
  // brillo que recorre la junta
  const r=178*z*1.08,sh=u>.45?sin((u-.45)*55)*9:0;apretada(x,C,c[0]+sh,c[1]-8,r,9,{seq:['squash','shock'],mira:[u<.72?-1:1,0]});estrellas(x,c[0],c[1]-r*1.5,r*.9,T,1-seg(u,.35,.5));
  const I=pr(cam,enT(K,79.6,21.5)),en_=back(seg(t,.1,.4)),R=180;B(x,C,'in',lerp(-260,I[0]+10,en_),I[1]+10-abs(sin(T*7))*16,R,{seq:['happy','love'],rot:.07+sin(T*3.5)*.05,mira:[1,.05],hab:0});hatillo(x,lerp(-260,I[0]+10,en_)-R*.85,I[1]+20,R*1.1,T,-1);
  const g=seg(t,.45,.8);gaviota(x,lerp(2100,c[0]+8,eo(g)),lerp(40,c[1]-r*2.12,eo(g)),112,T,{fl:-1,ab:1,pos:g>=1})}};
// ================= 9. APRETADO
const NIDO=(x,a,b,s,T)=>en(x,a,b,x=>{x.scale(s/100,s/100);for(const[u,v]of[[-30,-22],[0,-30],[30,-22]])F(x,'#fff6e0',circ(u,v,20,26),7);V3(x,'#a8733a',x=>{x.moveTo(-84,-18);x.quadraticCurveTo(0,10,84,-18);x.quadraticCurveTo(70,44,0,44);x.quadraticCurveTo(-70,44,-84,-18);x.closePath()},{lw:9,g:x=>{for(let i=0;i<9;i++)ln(x,'rgba(60,30,8,.55)',5,lin([[-80+i*18,-20+(i%3)*9],[-50+i*18,26-(i%2)*14]]))}})});
const tigre=(x,a,b,s,T,g=1)=>en(x,a,b,x=>{x.scale(s/100,s/100);for(const q of[-1,1]){F(x,'#ffa63d',circ(q*58,-62,25),9);F(x,'#ffd9b0',circ(q*58,-60,12),0)}V3(x,'#ffa63d',circ(0,0,88,78),{lw:10,g:x=>{F(x,'#fff3df',circ(0,42,56,38),0);for(const q of[-1,1])for(const[u,v,w]of[[88,-8,.1],[84,22,-.1]])ln(x,INK,11,lin([[q*u,v],[q*(u-32),v+w*60]]));for(const u of[-20,0,20])ln(x,INK,10,lin([[u,-80],[u*.8,-50+abs(u)*-.3]]))}});for(const q of[-1,1]){F(x,'#fff',circ(q*32,-6,17,21),7);F(x,INK,circ(q*32+g*6,-4,9,11),0);F(x,'#fff',circ(q*32+g*6-3,-9,3.5),0)}F(x,'#ff7a90',pts([[-12,20],[12,20],[0,33]]),6);ln(x,INK,6,x=>{x.moveTo(-18,42);x.quadraticCurveTo(-8,50,0,34);x.quadraticCurveTo(8,50,18,42)})});
const nAp=C=>{const P=C.e.pl.filter(p=>p.an.some(a=>a.n=='apretado'));return C.e.id=='buenos'?P.indexOf(C.p):C.e.id=='fuera'?2:3};
/** pared de tierra de India: s=-1 izquierda, 1 derecha; X borde */
const pared=(x,s,X,T,pul)=>{const r=rnd(s>0?14:5),P=[];for(let i=0;i<=17;i++){const y=-140+i*82,v=abs(y-545)/500;P.push([X+s*(Math.pow(v,2.1)*130+(r()-.5)*44-(i%5==2?34:0)+pul*(1-v)*10),y])}const f=(d=0)=>x=>{P.forEach((p,i)=>i?x.lineTo(p[0]+s*d,p[1]):x.moveTo(p[0]+s*d,p[1]));x.lineTo(s>0?2100:-180,1300);x.lineTo(s>0?2100:-180,-160);x.closePath()};
 F(x,'#8f4212',f(0),11);F(x,'#c9641c',f(20),0);F(x,'#ff9a3c',f(44),0);clip(x,f(44),x=>{x.fillStyle=grad(x,X,0,X+s*600,0,[0,'rgba(120,30,20,.28)'],[.3,'rgba(120,30,20,0)'],[1,'rgba(255,240,190,.3)']);x.fillRect(-200,-200,2400,1500);
  // arrozales y palmeras
  const q=rnd(s>0?33:22);for(let i=0;i<5;i++){const a=X+s*(230+q()*330),b=90+i*235+q()*40,w=120+q()*50;en(x,a,b,x=>{if(i%2){for(const[u,v,z]of[[-34,6,38],[36,10,34],[0,-22,46]])V3(x,'#4fae4a',circ(u,v,z),{lw:8,dx:-9,dy:-9});return}const k=w/130;for(const[R,c]of[[96,'#4f9a3a'],[70,'#7cc653'],[44,'#b6e07a'],[20,'#8fdcff']])F(x,c,circ(4*sin(R),R*-.12,R*k,R*.52*k,.1*sin(R)),7)},{rot:s*.12})}});ln(x,INK,8,x=>P.forEach((p,i)=>i?x.lineTo(p[0]+s*44,p[1]):x.moveTo(p[0]+s*44,p[1])))};
const palm=(x,a,b,s,T)=>en(x,a,b,x=>{x.scale(s/200,s/200);li2(x,18,'#b0713a',x=>{x.moveTo(0,0);x.quadraticCurveTo(-14,-80,10,-150)},14);for(const g of[-2.7,-2.1,-1.3,-.6,.1])en(x,10,-150,x=>F(x,'#4fae4a',x=>{x.moveTo(0,0);x.quadraticCurveTo(50,-34,104,10);x.quadraticCurveTo(50,10,0,0);x.closePath()},8),{rot:g+sin(T*3+g)*.07})});
const apretado={bolas:['pt'],cam:FIJA,mueve:OCU,
 f0(x,C){pan(x,C);const{t,T,d,u}=C,n=nAp(C),w=n==3,X=w?1180:960,r=w?205:245,pu=Math.pow(.5+.5*sin(T*6.5),3),hw=r*(w?.72:.7)-pu*12,Y=w?610:600;
  x.fillStyle=grad(x,0,0,0,1080,[0,'#1d6f63'],[.5,'#14574f'],[1,'#0f3f48']);x.fillRect(X-420,-120,840,1320);for(let i=0;i<7;i++){const q=(T*.5+i/7)%1;F(x,'rgba(255,255,255,.14)',circ(X+(i%2?1:-1)*(40+i*14),1100-q*1200,12+i*3),0)}
  // intentos de salir: n==1 salta y vuelve a caer
  const sal=n==1?max(0,sin(t*7.5))*70:n==0?0:n==2?-seg(u,.5,1)*8:0,tr=n==1?sin(T*60)*7:sin(T*3)*3;
  const st=sal/70;B(x,C,'pt',X+tr,Y-sal-(w?0:0),r,{sx:.74-.05*pu-.06*st,sy:1.17+.07*pu+.12*st,rot:n==1?sin(T*19)*.06:sin(T*2.3)*.035});C._y=Y-sal;
  pared(x,-1,X-hw-22,T,pu);pared(x,1,X+hw+22,T,pu);
  if(w){B(x,C,'in',420,620-abs(sin(T*3))*8,250,{rot:.05*sin(T*2),mira:[1,0]})}
  else{const ti=pop(t,.18,.3);tigre(x,X-hw-150,Y+(n==2?-210:-235)+(1-ti)*240,118*ti,T,1);palm(x,X+hw+210,Y+(n==1?-60:-90),250,T)}},
 f1(x,C){pan(x,C);const{t,T,d,u}=C,n=nAp(C),w=n==3,X=w?1180:960,r=w?205:245,Y=C._y||600;
  for(let i=0;i<4;i++){const[q]=fila(T,i,1.5),s=i%2?1:-1;x.save();x.globalAlpha*=1-q;gota(x,X+s*(r*.55+q*110),Y-r*.85-sin(q*PI)*80,20,s*.7);x.restore()}
  const pu=Math.pow(.5+.5*sin(T*6.5),3);for(const s of[-1,1])for(const k of[-1,0,1])ln(x,`rgba(255,255,255,${.9*pu})`,9,lin([[X+s*(r*.95+28),Y+k*70],[X+s*(r*.95+28+34*pu),Y+k*92]]));
  if(n==2){const k=pop(t,.12,.3);en(x,X,Y+r*1.13,x=>{li2(x,9,'#c9a06a',lin([[-90,-70],[0,-118],[90,-70]]),9);V3(x,'#e0394a',caja(-190,-74,380,112,20),{lw:11,dx:0,dy:-10});txt(x,'RESERVED',0,-17,70,{sw:.14})},{k,rot:-.05+sin(T*3)*.05})}
  if(w){NIDO(x,X+4,Y-r*1.98,125,T);gaviota(x,X+8,Y-r*1.98-66-abs(sin(T*5))*5,105,T,{pos:1,fl:sin(T*1.5)>0?1:-1});for(const[a,b,s]of[[X-r*.72,Y-r*.95,-1],[X+r*.72,Y-r*.95,1]])for(let i=0;i<4;i++)ln(x,'rgba(255,255,255,.85)',4,i<3?lin([[a+s*40,b-60],[a-s*(60-i*36),b+20+i*34]]):x=>{x.moveTo(a-s*30,b-6);x.quadraticCurveTo(a-s*6,b+8,a+s*6,b+30)})}}};
// ================= 10. EL HUECO Y EL CLIC
const RAW=JSON.parse(fs.readFileSync(new URL('../mapa.json',import.meta.url)));const trozo=c=>{const R=RAW.find(z=>z.c==c).R.reduce((a,b)=>b.length>a.length?b:a);let d='';for(let i=0;i<R.length;i+=2)d+=(i?'L':'M')+R[i]+' '+R[i+1];return new Path2D(d+'Z')};const PTP=trozo('pt'),BDP=trozo('bd');
/** pieza de Portugal: desplazada (dx,dy) grados y girada a alrededor de su centro */
const pieza=(x,cam,dx,dy,a,e,g,lu=0)=>{const f=(o,fn)=>{x.save();const c=pr(cam,[HU[0]+dx,HU[1]+dy]);x.translate(c[0],c[1]+o);x.rotate(a);x.scale(cam.z*e,cam.z*e);x.translate(-HU[0],-HU[1]);fn(x);x.restore()},z=cam.z*e;if(g>4)f(g+22,x=>{x.fillStyle='rgba(8,6,34,.35)';x.fill(PTP)});f(g,x=>{x.lineWidth=12/z;x.strokeStyle=INK;x.stroke(PTP)});for(let i=g;i>0;i-=4)f(i,x=>{x.fillStyle=x.strokeStyle=i>g/2?'#0f5c33':'#177a44';x.lineWidth=4/z;x.fill(PTP);x.stroke(PTP)});f(0,x=>{x.fillStyle=lu>0?mez('#2fbd68','#fff6a8',lu):'#2fbd68';x.fill(PTP);x.lineWidth=8/z;x.strokeStyle=INK;x.stroke(PTP)})};
const CLI=C=>C.d*.56;
const hueco={bolas:['bd'],cam:FIJA,mueve:OCU,mapa(C){const c=C.arg=='clic',h=c?C.t-CLI(C):-1,s=h>0?exp(-h*9)*.12:0;return{cam:camA([HU[0]+sin(C.T*71)*s,HU[1]+cos(C.T*59)*s],[1100,520],c?lerp(77,84,eio(C.u)):lerp(66,77,eio(C.u))),k:null,oculta:['pt']}},
 f0(x,C){pan(x,C);const{t,T,d,u,cam,arg}=C,K=usT(1),H=pr(cam,HU),cl=arg=='clic',h=cl?t-CLI(C):-1,hecho=h>=0;
  losa(x,cam,K,{g:26});
  // hueco vacio y su contorno que late
  enIN(x,cam,K,x=>{const z=cam.z*K.e;x.fillStyle='#123a6e';x.fill(BDP);x.save();x.clip(BDP);x.lineWidth=30/z;x.strokeStyle='rgba(4,8,40,.5)';x.stroke(BDP);x.restore();x.lineWidth=10/z;x.strokeStyle=INK;x.stroke(BDP);if(!hecho){x.lineWidth=(11+5*sin(T*9))/z;x.setLineDash([.34,.26]);x.lineDashOffset=-T*1.2;x.strokeStyle='#ffe14a';x.stroke(BDP);x.setLineDash([])}});
  const I=[275,700];B(x,C,'in',I[0],I[1]-abs(sin(T*5))*10-(hecho?sin(seg(h,0,.35)*PI)*60:0),195,{seq:hecho?['laugh']:cl?['think','smug']:C.p.cara.in,mira:[1,-.15],rot:sin(T*2.6)*.05,hab:0});
  if(!cl){// Banglades fantasma: encaja, saluda y se va
   const a=back(seg(t,.08,.36)),b=eio(seg(u,.52,.72)),al=.88*seg(t,.05,.2)*(1-seg(u,.62,.74));if(al>0){const o={...K,y:K.y-(1-a)*3-b*5,a:-.12*b};x.save();x.globalAlpha*=al;enIN(x,cam,o,x=>{x.fillStyle='#35c48c';x.fill(BDP);x.lineWidth=9/cam.z;x.strokeStyle='#fff';x.setLineDash([.3,.2]);x.stroke(BDP);x.setLineDash([])});const p=pr(cam,enT(o,90.2,24));B(x,C,'bd',p[0],p[1],118,{seq:['happy'],hab:0,rot:sin(T*4)*.06});x.restore()}}
  // Portugal hecho pieza de puzle
  let dx,dy,a,g=26;if(!cl){const q=back(seg(u,.5,.72));dx=lerp(13,5.1,q);dy=lerp(-5,-.3,q)+sin(T*3)*.12;a=.55+sin(T*2.4)*.06}
  else{const c=CLI(C),q1=eio(seg(t,c*.06,c*.3)),q2=eo(seg(t,c*.33,c*.5)),gi=eio(seg(t,c*.48,c*.8)),ca=Math.pow(seg(t,c*.84,c),2),bo=t>c*.3?exp(-(t-c*.3)*12)*sin((t-c*.3)*50):0;dx=lerp(5.1,1.1,q1)+2.9*q2;dy=lerp(-.3,-.1,q1)-.3*q2+bo*.12;a=.55+bo*.2;const BC=enT(usT(1),90.1,23.75);dx=lerp(dx,BC[0]-HU[0],gi);dy=lerp(dy,-1.3,gi);a=lerp(a,0,gi)+gi*(1-ca)*sin(T*9)*.02;dy=lerp(dy,BC[1]-HU[1],ca);g=round2(lerp(26,0,ca))}
  const lu=hecho?exp(-h*5):0,ek=1.0+(hecho?.05*exp(-h*10)*cos(h*40):0);if(hecho)for(const w of[0,.08]){const z=seg(h,w,w+.6);if(z<1)ln(x,`rgba(255,240,150,${.9*(1-z)})`,26*(1-z)+3,x=>x.ellipse(H[0],H[1],130+620*eo(z),230+480*eo(z),0,0,TAU))}
  if(hecho)enIN(x,cam,K,x=>{const z=cam.z*K.e,w=1+.07*exp(-h*9)*cos(h*36);x.translate(90.1,-N.my(23.75));x.scale(w,2-w);x.translate(-90.1,N.my(23.75));x.fillStyle=lu>0?mez('#2fbd68','#fff6a8',lu):'#2fbd68';x.fill(BDP);x.lineWidth=9/z;x.strokeStyle=INK;x.stroke(BDP)});else pieza(x,cam,dx,dy,a,ek,g,0);const p=pr(cam,[HU[0]+dx,HU[1]+dy]);
  if(hecho){// destello que barre la pieza
   const q=seg(h,.12,.5);if(q>0&&q<1){x.save();x.translate(960,540);x.scale(cam.z,cam.z);x.translate(K.x-cam.x,K.y-cam.y);x.scale(K.e,K.e);x.translate(-UX,-UY);x.clip(BDP);x.translate(90.1,-N.my(23.75));x.rotate(-.5);x.fillStyle='rgba(255,255,240,.85)';x.fillRect(-4,lerp(-5,5,q),8,.8);x.fillRect(-4,lerp(-5,5,q)+1.1,8,.25);x.restore()}}
  const te=hecho?max(0,1-h*2):0;B(x,C,'pt',p[0]-4,p[1]+6,122,{sx:hecho?1.04-.1*te*sin(h*40):.92,sy:hecho?.95+.1*te*sin(h*40):1,rot:a*.8,mira:hecho?null:[-.7,0],seq:cl?(hecho?['shock','dead']:['scared']):['flat','scared'],tt:hecho?h:t,dd:hecho?1:d,hab:0});
  if(cl&&!hecho){const c=CLI(C),b=t-c*.3;if(b>0&&b<.22)bum(x,pr(cam,[HU[0]+.1,HU[1]-1.5])[0],H[1]-120,90*back(seg(b,0,.08))*(1-seg(b,.14,.22)),1,'#fff3a0','#ff5a4a',8)}},
 f1(x,C){pan(x,C);if(C.arg!='clic')return;const h=C.t-CLI(C);if(h<0)return;const H=pr(C.cam,HU);chis(x,H[0],H[1],360,C.T,14);const k=pop(h,0,.2)*(1+.04*sin(C.T*8));en(x,1540,210,x=>txt(x,'CLICK!',0,0,150,{fill:'#ffe14a',sw:.22}),{k,rot:.09})},
 fs(x,C){if(C.arg!='clic')return;const h=C.t-CLI(C);if(h>0&&h<.08){x.fillStyle=`rgba(255,255,220,${.5*(1-h/.08)})`;x.fillRect(-60,-60,2040,1200)}}};
// ================= 11. DEBAJO
const debajo={cam:FIJA,mueve:OCU,f0(x,C){pan(x,C);const{t,T,d}=C,bo=(t+.1)/.62,q=bo%1,hop=sin(q*PI)*46,gol=exp(-q*7)*(t>.3?1:.3),lu=.5+.5*sin(T*13),h=238-gol*52+(1-gol)*14*lu,px=1790,py=858,L=1230,fi=Math.asin(clamp((h+6)/L,0,.5));
  som(x,960,862,900,34,.3);const ex=600,R=205,sy=h/(1.9*R);B(x,C,'es',ex+sin(T*30)*3,852-R*.95,R,{sy,sx:1.28+gol*.12,rot:0});
  // losa de tierra vista de canto
  en(x,px,py,x=>{const Lg=1480,g=104,r=rnd(9),ab=[];for(let i=0;i<=16;i++)ab.push([-Lg*i/16,-4+(r()-.5)*22*(i&&i<16?1:0)]);const f=x=>{x.moveTo(40,-g+10);x.lineTo(-Lg-20,-g);x.quadraticCurveTo(-Lg-56,-g*.5,-Lg,0);for(let i=15;i>=0;i--)x.lineTo(ab[i][0],ab[i][1]);x.closePath()};V3(x,'#c9641c',f,{lw:11,dx:0,dy:-26,g:x=>{x.fillStyle='#ff9a3c';x.fillRect(-1700,-g-10,1900,48);for(let i=0;i<20;i++)F(x,'rgba(90,36,8,.45)',circ(-60-i*74,-24-(i%3)*12,11+(i%4)*4,8),0)}});
   for(let i=0;i<15;i++){const X=-40-i*100;if(abs(X+400)<170)continue;V3(x,i%2?'#4fae4a':'#5fc258',x=>{x.moveTo(X-48,-g+6);x.bezierCurveTo(X-54,-g-52,X-14,-g-54,X,-g-38);x.bezierCurveTo(X+14,-g-54,X+54,-g-52,X+48,-g+6);x.closePath()},{lw:8,dx:-6,dy:-6})}},{rot:fi});
  // India encima, tan contenta
  const D=400,Ri=178,bx=px-D*cos(fi)+104*sin(fi)*-1+8,by=py-D*sin(fi)-104*cos(fi);B(x,C,'in',bx,by-Ri*.93-hop,Ri,{rot:fi*.55+sin(T*4)*.05,sy:1-.12*gol+.06*sin(q*PI),sx:1+.1*gol,mira:[sin(T*2)*.6,-.1]});
  const P=[];for(const[a,s]of[[ex-310,-1],[ex+300,1]])P.push([a,846,80,q/.7,a]);pufs(x,P,'#e6dccb');
  for(let i=0;i<4;i++){const[u]=fila(T,i,1.6),s=i%2?1:-1;x.save();x.globalAlpha*=1-u;gota(x,ex+s*(280+u*70),800-sin(u*PI)*70,17,s*.8);x.restore()}}};
// ================= 12. COLON
const catalejo=(x,a,b,s,g)=>en(x,a,b,x=>{x.scale(s/200,s/200);V3(x,'#a8642c',caja(-10,-20,84,40,8),{lw:9,dx:0,dy:-10});V3(x,'#ffd042',caja(66,-26,70,52,8),{lw:9,dx:0,dy:-12});V3(x,'#a8642c',caja(128,-34,74,68,10),{lw:9,dx:0,dy:-14});F(x,'#ffd042',caja(192,-42,24,84,9),9);F(x,'#bfeaff',circ(216,0,9,34),7)},{rot:g});
const confe=(x,T,t,n=70)=>{const r=rnd(44),K=['#ffd42e','#ff5a7a','#4fc3f0','#7fe0a0','#b88cff','#fff'];for(let i=0;i<n;i++){const X=r()*1960-20,v=330+r()*360,Y=-80-r()*900+t*v*1.5;if(Y<-40||Y>1100)continue;en(x,X+sin(T*3+i)*30,Y,x=>F(x,K[i%6],i%3?caja(-12,-8,24,16,3):circ(0,0,10),4),{rot:T*(3+r()*5)+i,sy:abs(cos(T*6+i))*.8+.2})}};
const colon={cam:FIJA,mueve(V,C){if(C.arg=='mapa'){OCU(V);return}if(V.es){V.es.x=500;V.es.r=205;V.es.y+=24}if(V.in){V.in.x=1430;V.in.r=205;V.in.y+=36;V.in.sy*=1+.05*sin(C.T*20)*exp(-C.t*3)}},
 f0(x,C){pan(x,C);const{t,T,d,u}=C;if(C.arg=='fiesta'){
   // dos carabelas de juguete que botan al fondo
   for(const[a,s,f]of[[965,1,1],[1790,.7,-1]]){const j=abs(sin(T*6+a))*40;F(x,'#dff3ff',circ(a,852,130*s,20),0);carabela(x,a,838-j,300*s,T,f,sin(T*6+a)*.12)}}
  else{const k=back(seg(t,.03,.33)),ex=372,R=232,X0=720,Y0=70,W=1130,H=770;B(x,C,'es',ex,600-abs(sin(T*5))*14,R,{rot:-.04+sin(T*3)*.05,mira:[1,-.1]});x.save();x.translate((1-k)*1300,0);
   // mapa antiguo
   const bor=x=>{const r=rnd(6);x.moveTo(X0,Y0);for(let i=1;i<=10;i++)x.lineTo(X0+W*i/10,Y0+(r()-.5)*16*(i<10));for(let i=1;i<=8;i++)x.lineTo(X0+W+(r()-.5)*18*(i<8),Y0+H*i/8);for(let i=9;i>=0;i--)x.lineTo(X0+W*i/10,Y0+H+(r()-.5)*16*(i>0));for(let i=7;i>0;i--)x.lineTo(X0+(r()-.5)*18,Y0+H*i/8);x.closePath()};en(x,16,20,x=>F(x,'rgba(10,4,30,.4)',bor,0));F(x,'#f3e2b8',bor,0);
   const ap=C.d*.46,a=seg(t,.3,ap-.12),im=back(seg(t,ap,ap+.3)),cm=camA([-38,-27],[X0+W/2,Y0+H/2+10],10.4),h=t-ap;
   if(k>.985||seg(t,.03,.33)>=1)clip(x,bor,x=>{mapaEn(x,C,cm,{k:null,sea:'#f3e2b8',col:SEP});base(x);
    const S=pr(cm,LL(-7,37.5)),fin=pr(cm,LL(-74,23));if(h>0){const K={...usT(1),e:DEST.e*max(.01,im)};losa(x,cm,K,{g:16});const c=pr(cm,enT(K,79,21.5));B(x,C,'in',c[0],c[1]-10-abs(sin(T*6))*10,74*max(.02,im),{seq:['laugh'],hab:0,rot:sin(T*5)*.1})}
    // ruta hacia el oeste: antes se pasaba de largo, ahora India esta al lado
    const hasta=h>0?lerp(1,.27,eo(seg(h,0,.35))):eio(a),L=[];for(let i=0;i<=50;i++){const q=i/50*hasta;L.push([lerp(S[0],fin[0],q),lerp(S[1],fin[1],q)+sin(q*PI)*95])}x.setLineDash([26,18]);ln(x,INK,20,lin(L));ln(x,'#e0394a',11,lin(L));x.setLineDash([]);const e=L.at(-1);
    if(h<0)carabela(x,e[0],e[1]-10,190,T,-1,sin(T*6)*.1);else{const s=1+.12*sin(T*9);en(x,e[0]-16,e[1]-4,x=>{li2(x,20,'#e0394a',lin([[-30,-30],[30,30]]),14);li2(x,20,'#e0394a',lin([[30,-30],[-30,30]]),14)},{k:s*pop(h,.2,.25)});chis(x,pr(cm,[-21,-42])[0],pr(cm,[-21,-42])[1],210,T,10)}
    en(x,X0+W-120,Y0+H-120,x=>{F(x,'#c8643a',estr(0,0,86,.22,4),6);F(x,'#f3e2b8',estr(0,0,52,.3,4,PI/4),5)},{rot:h<0?t*5:sin(T*2)*.1});
    txt(x,h>0?'2027':'1492',X0+170,Y0+H-90,100*(h>0?pop(h,.05,.25):1),{fill:h>0?'#ffe14a':'#fff',sw:.18,rot:-.05});
    const fl=pop(t,d*.74,.25)*(1+.1*sin(T*10));if(t>d*.74)en(x,X0+W*.55+40,Y0+H-225,x=>{V3(x,'#2fae62',pts([[150,-32],[-30,-32],[-30,-78],[-150,0],[-30,78],[-30,32],[150,32]]),{lw:11});},{k:fl})
   });F(x,null,bor,12);for(const y of[Y0,Y0+H])V3(x,'#d9b06c',caja(X0-34,y-26,W+68,52,26),{lw:10,dx:0,dy:-12});x.restore()}},
 f1(x,C){if(C.arg!='fiesta')return;pan(x,C);const{t,T}=C;confe(x,T,t+.35);{   const k=back(seg(t,.04,.34)),Y=lerp(-300,62,k),ro=(X)=>Y+70*(1-Math.pow((X-960)/700,2));
   li2(x,8,'#fff6df',x=>{x.moveTo(-60,Y-50);x.quadraticCurveTo(960,Y+150,1980,Y-50)},8);'FOUND IT!'.split('').forEach((c,i)=>{const X=960+(i-4)*128,y=Y+48-Math.pow((i-4)/4,2)*52;if(c==' ')return;en(x,X,y,x=>{V3(x,['#e0394a','#ffc62e','#2fae62','#3f8fe0','#ff7a2b'][i%5],pts([[-62,-34],[62,-34],[62,84],[0,122],[-62,84]]),{lw:9,dx:0,dy:-10});txt(x,c,0,32,100,{sw:.17})},{rot:sin(T*5+i*.8)*.12,k:.86})});
}const b=C.pos('es'),k=pop(t,.05,.25);const X=960+(b.x-C.cm.x)*C.cm.z,Y=540+(b.y-C.cm.y)*C.cm.z,r=b.r*C.cm.z;catalejo(x,X+r*.92,Y+r*.28,r*1.25*k,-.5+sin(T*8)*.18)}};
// ================= 13. VUELTA A CASA
const vuQ=(C,T)=>{const u=(T-C.p.t0)/(C.p.t1-C.p.t0);return lerp(1,.2,clamp(.06+.94*(.7*clamp(u)+.3*clamp(u)*clamp(u))))};
const vuelta={cam:FIJA,mueve:OCU,mapa(C){const q=vuQ(C,C.T),p=cat(q),s=cat(q-.05);return{cam:camA([p[0]*.8+s[0]*.18+1,p[1]*.8+s[1]*.18],[960,570],16.5),k:null}},
 f0(x,C){pan(x,C);const{T,cam,t}=C,P=s=>ruT(vuQ(C,s),s),K=P(T),a=P(T-.02),r=118;AFR.forEach(([c,a,b],i)=>{const u=(t-.4-i*.6)/.6;if(u>0&&u<1){const p=pr(cam,[cat(vuQ(C,T))[0]+(i%2?17:-16),cat(vuQ(C,T))[1]+8]);pez(x,p[0]+u*120,p[1]-sin(u*PI)*130,84,-1+u*2,c,T)}});
  estela(x,cam,P,T,{n:30,dt:.05});proa(x,cam,K,[K.x-a.x,K.y-a.y],T,{k:1.2});losa(x,cam,K,{g:22});
  const c=pr(cam,enT(K,76.4,19.6)),tp=pr(cam,enT(K,85.4,20.2)),si=pr(cam,enT(K,93.6,24.4)),y=c[1]-abs(sin(T*8))*14;
  silla(x,si[0]+6,si[1]+16,150);[['#57b8e0',0],['#ffb52e',1],['#f07aa0',2],['#7fe0a0',3]].forEach(([k,i])=>tupper(x,tp[0]+sin(T*7+i*.5)*i*5,tp[1]+10-i*50,98,k));
  hatillo(x,c[0]-r*.84,y+r*.15,r*1.2,T,-1);B(x,C,'in',c[0]+20,y+20,r,{rot:-.1+sin(T*8)*.06,mira:[-.7,-.6]})}};
// ================= 14. FRENA
const frT=(t,d)=>{const q=seg(t,0,d),s=1-Math.pow(1-q,2.1)*.97-.03*(1-q);return{x:lerp(64,80,eo(clamp(s*1.1))),y:lerp(19,UY+5,s),a:lerp(.3,0,s)+sin(t*44)*.022*(1-q*.5),e:1,sy:1-.05*sin(t*30)*(1-q)-.05,sx:1.03}};
const frena={bolas:['in'],cam:FIJA,mueve:OCU,mapa(C){const{t,d,u}=C,K=frT(t,d),q=eo(seg(u,.3,.62));const s=.12*u;return{cam:camA([81.5+sin(C.T*55)*s,-32.5+cos(C.T*61)*s],[960,345],lerp(16.5,18.6,eio(u))),k:null,off:{lk:[q*12,q*3-sin(seg(u,.3,.62)*PI)*5]}}},
 f0(x,C){pan(x,C);const{t,d,T,u,cam}=C,P=s=>frT(s,d),K=P(t),a=P(t-.02),v=[K.x-a.x,K.y-a.y],z=cam.z;
  // playa de Nepal
  const PL=[[80.2,28.7],[81.6,28.1],[83,27.5],[84.6,27.2],[86,26.6],[88,26.5]].map(p=>pr(cam,LL(p[0],p[1]-.35)));ln(x,INK,z*1.9+14,lin(PL));ln(x,'#f4d896',z*1.9,lin(PL));ln(x,'#fff',9,x=>PL.forEach((p,i)=>x.lineTo(p[0],p[1]+z*1.05+sin(T*5+i)*5)));
  const ps=(a,b,s,c)=>en(x,a,b,x=>{x.scale(s/100,s/100);li2(x,8,'#e9c893',lin([[0,0],[0,-96]]),9);V3(x,c,x=>{x.moveTo(-66,-66);x.bezierCurveTo(-60,-128,60,-128,66,-66);x.quadraticCurveTo(33,-54,0,-66);x.quadraticCurveTo(-33,-54,-66,-66);x.closePath()},{lw:9})},{rot:sin(T*24)*.07*u});ps(PL[1][0]-16,PL[1][1]+6,105,'#ff5a4f');ps(PL[4][0]+34,PL[4][1]+8,92,'#ffd42e');
  estela(x,cam,P,t,{n:26,dt:.05});
  // marcas de frenazo en el agua
  const q=seg(u,.08,.9);for(const s of[-1,1]){const L=[];for(let i=0;i<=16;i++){const p=P(max(0,t-i*.06)),w=pr(cam,enT(p,78+s*5,14));L.push([w[0]+sin(i*1.7+T*9)*5,w[1]])}ln(x,'rgba(255,255,255,.9)',20,lin(L));ln(x,'rgba(60,110,180,.7)',7,lin(L))}
  proa(x,cam,K,v,t,{k:lerp(1.5,1,u)});losa(x,cam,K,{g:24});
  pufs(x,Array.from({length:9},(_,i)=>{const[w,n]=fila(T,i,2.1),r=rnd(i+n*11),p=pr(cam,enT(K,72+r()*16,9+r()*6));return[p[0],p[1],78,w,i+n*3]}),'#f2f4fa');
  const B2=(k,X,Y,r,o)=>B(x,C,k,X,Y,r,o);const pk=pr(cam,LL(68,30)),bd=pr(cam,LL(91.4,24)),lk=pr(cam,LL(80.7,7.6)),q2=eo(seg(u,.3,.62));
  B2('pk',pk[0]-60,pk[1]+10-abs(sin(T*9))*10,118,{rot:-.1*u,mira:[.5,.8]});B2('bd',bd[0]+120,bd[1]+20-abs(sin(T*10+1))*12,104,{rot:.1*u,mira:[-.6,.8]});
  const lx=lk[0]+q2*12*z,ly=lk[1]+(q2*3-sin(seg(u,.3,.62)*PI)*5)*z;B2('lk',lx,ly-30,78,{seq:['happy','laugh'],rot:q2*TAU,cen:true,mira:[-.8,0]});
  const c=pr(cam,enT(K,78.6,18.6)),r=5.8*z;hatillo(x,c[0]-r*.85,c[1],r*1.15,T,-1);B2('in',c[0],c[1]-10,r,{seq:['laugh','shock','squint'],rot:-.1+sin(T*30)*.03,sy:.95,mira:[.1,-.8],hab:0});
  const np=pr(cam,LL(84.3,28.4)),nr=138;B2('np',np[0]+sin(T*58)*4,np[1]-nr*.8-abs(sin(T*11))*16,nr,{mira:[-.1,.9]});for(let i=0;i<4;i++){const[w]=fila(T,i,1.8),s=i%2?1:-1;x.save();x.globalAlpha*=1-w;gota(x,np[0]+s*(nr*.9+w*80),np[1]-nr*1.5-sin(w*PI)*50,17,s*.8);x.restore()}},
 f1(x,C){pan(x,C);const{T,u}=C;// señal de alarma que parpadea
  for(const s of[-1,1]){const k=pop(C.t,.1,.3)*(1+.07*sin(T*14));en(x,960+s*790,170,x=>{V3(x,sin(T*14)>0?'#ffd42e':'#ff6a3c',x=>{x.moveTo(0,-92);x.lineTo(98,76);x.lineTo(-98,76);x.closePath()},{lw:16});txt(x,'!',0,18,128,{sw:0,fill:INK})},{k:k*.92,rot:s*.06+sin(T*9)*.05})}}};
// ================= 15. AUN MAS ALTO
const sateli=(x,a,b,s,T)=>en(x,a,b,x=>{x.scale(s/100,s/100);for(const q of[-1,1]){li2(x,8,'#c9d2e4',lin([[q*30,0],[q*56,0]]),9);V3(x,'#3f74d8',caja(q>0?52:-142,-30,90,60,7),{lw:8,g:x=>{for(let i=1;i<4;i++)ln(x,'rgba(255,255,255,.5)',4,lin([[(q>0?52:-142)+i*22,-30],[(q>0?52:-142)+i*22,30]]))}})}V3(x,'#e9eef8',caja(-34,-38,68,76,14),{lw:9});F(x,'#ffd042',circ(0,0,16),7);li2(x,6,'#c9d2e4',lin([[0,-38],[0,-66]]),8);F(x,sin(T*12)>0?'#ff4a4a':'#8a2430',circ(0,-72,9),5)},{rot:-.2+sin(T*2)*.1});
const masalto={bolas:['np','in'],cam:FIJA,mueve:OCU,f0(x,C){pan(x,C);const{t,T,d,u}=C,m=C.arg=='mide';
  todo(x,grad(x,0,0,0,1080,[0,'#0c0f3c'],[.38,'#24409c'],[.75,'#6fb4f0'],[1,'#dff2ff']));astros(x,T,430,54,12);
  if(!m){const s=back(seg(t,0,.24)),v=1-s,Y=lerp(1250,640,s)+sin(T*42)*6*exp(-t*6);sateli(x,lerp(2050,1480,eo(seg(t,.02,.5))),250,125,T);for(const[a,b,w,h,i]of[[260,1100,560,330,3],[1690,1110,620,360,5]])monte(x,a,b+v*240,w,h,1,i);cimaFig(x,960,Y,760,{nv:.44});
   // la sombrilla de la playa se ha venido con el
   en(x,1180,Y+120,x=>{li2(x,10,'#e9c893',lin([[0,10],[22,-130]]),11);V3(x,'#ff5a4f',x=>{x.moveTo(-70,-96);x.bezierCurveTo(-50,-196,110,-186,116,-78);x.quadraticCurveTo(70,-76,22,-92);x.quadraticCurveTo(-30,-100,-70,-96);x.closePath()},{lw:10})},{rot:.25+sin(T*6)*.05});en(x,742,Y+150,x=>{V3(x,'#ffd42e',circ(0,0,56),{lw:10});F(x,'#dfeaff',circ(0,0,24),9);for(const g of[0,1.57,3.14,4.71])en(x,cos(g)*40,sin(g)*40,x=>F(x,'#ff5fa2',caja(-10,-15,20,30,5),0),{rot:g})},{rot:-.2});
   [[170,930,150],[600,1010,130],[1370,1000,140],[1770,920,160]].forEach(([a,b,z],i)=>nube(x,a+sin(T*.8+i)*26,b+v*120,z));const sq=exp(-t*8)*cos(t*26);B(x,C,'np',960,Y-216,226,{seq:['flat'],sy:1+.26*sq,sx:1-.17*sq,rot:.03*sin(T*3)});return}
  const X=900,g=eo(seg(t,d*.34,d*.34+.18)),cr=g*26,B0=905,H=565+cr,Y=B0-H,sac=t>d*.34?exp(-(t-d*.34)*6)*7:0;x.translate(sin(T*67)*sac,0);for(const[a,b,w,h,i]of[[330,930,620,330,3],[1480,935,640,350,5],[90,950,420,220,8],[1800,950,460,250,9]])monte(x,a,b,w,h,1,i);cimaFig(x,X,Y,H+60,{nv:.3});
  [[150,930,150],[470,985,120],[1330,985,130],[1740,930,160]].forEach(([a,b,z],i)=>nube(x,a+sin(T*.8+i)*24,b+40,z));
  B(x,C,'np',X,Y-112-sin(seg(t,d*.34,d*.34+.4)*PI)*36,122,{rot:.03*sin(T*3),sy:1+.05*sin(T*2)});
  // cinta metrica
  const mx=1290,k=eo(seg(t,.04,.42)),top=Y+4,yy=lerp(B0,top,k);som(x,mx+10,B0+6,110,18);V3(x,'#ffd42e',caja(mx-32,yy,64,B0-yy,4),{lw:9,dx:-10,dy:0,g:x=>{for(let i=0;i<40;i++){const b=B0-i*18;ln(x,INK,i%5?4:7,lin([[mx-32,b],[mx-32+(i%5?20:38),b]]))}}});F(x,'#c9d2e4',caja(mx-44,yy-16,88,22,6),8);if(k>=1)ln(x,'#fff',7,x=>{x.setLineDash([20,14]);x.moveTo(mx-50,top-4);x.lineTo(X+100,top-4)}),x.setLineDash([]);en(x,mx+14,B0-46,x=>{V3(x,'#e0394a',caja(-74,-62,148,118,34),{lw:11});F(x,'#fff',circ(0,-4,34),8);F(x,INK,circ(0,-4,9),0)},{rot:sin(T*40)*.05*(1-k)});
  // cartel con la altura
  const n=g>0,p=pop(t,.16,.3)*(n?1+.14*exp(-(t-d*.34)*6)*cos((t-d*.34)*20):1);en(x,1624,420,x=>{V3(x,n?'#2fae62':'#3f6fd0',caja(-252,-86,504,172,30),{lw:12,dx:0,dy:-12});txt(x,n?'8,850 m':'8,849 m',0,4,98,{sw:.16,fill:n?'#ffe14a':'#fff'})},{k:p,rot:.03+sin(T*2.4)*.02});if(n){const h=t-d*.34;en(x,1690,230-20*eo(seg(h,0,.4)),x=>txt(x,'+1 m',0,0,100,{fill:'#7dffa0',sw:.24}),{k:pop(h,.04,.22),rot:-.08});}
  // India se asoma abajo, disculpandose
  const ia=back(seg(t,d*.5,d*.5+.3));if(ia>0)B(x,C,'in',330,lerp(1250,770,ia),165,{seq:['scared','happy'],tt:t-d*.5,dd:1.1,hab:0,mira:[.8,-.8],rot:.1+sin(T*3)*.04})}};
export default{viejo,cumbre,puntillas,ruta,pasa,barquito,sombra,encaja,encajado,apretado,hueco,debajo,colon,vuelta,frena,masalto};
