// B5: estacion, bici, vaca, numero musical, boda y Holi. Todo dibujado por codigo y determinista.
import * as N from '../nucleo.mjs';import {EX,actua,pintaCara} from '../cara.mjs';import {hat as GORRO} from '../gorros.mjs';
const{INK,clamp,lerp,seg,eo,eio,back,rnd,txt,rr,createCanvas}=N;const TAU=6.28319,S0=850,sin=Math.sin,cos=Math.cos,abs=Math.abs,PI=Math.PI;
const SH='rgba(24,6,48,.24)';
const P=(x,f,fill,lw=8,st=INK)=>{x.beginPath();f(x);if(fill){x.fillStyle=fill;x.fill()}if(lw){x.lineWidth=lw;x.strokeStyle=st;x.lineJoin=x.lineCap='round';x.stroke()}};
const En=(x,f,g)=>{x.save();x.beginPath();f(x);x.clip();g(x);x.restore()};
/** pieza con relleno + sombra abajo-derecha + filo de luz arriba-izquierda + contorno */
const pz=(x,f,fill,{lw=8,dx=13,dy=9,sh=SH,lt=0,in:dentro}={})=>{P(x,f,fill,0);En(x,f,x=>{if(dentro)dentro(x);if(dx||dy){x.fillStyle=sh;x.beginPath();x.rect(-3000,-3000,6000,6000);x.translate(-dx,-dy);f(x);x.fill('evenodd');x.translate(dx,dy)}if(lt){x.fillStyle=`rgba(255,255,255,${lt})`;x.beginPath();x.rect(-3000,-3000,6000,6000);x.translate(dx*.7,dy*.7);f(x);x.fill('evenodd')}});P(x,f,null,lw)};
const li=(x,col,lw,f)=>{x.beginPath();f(x);x.lineWidth=lw;x.strokeStyle=col;x.lineCap=x.lineJoin='round';x.stroke()};
const el=(a,b,r,s=r,g=0)=>x=>{x.moveTo(a+r*cos(g),b+r*sin(g));x.ellipse(a,b,Math.max(.01,r),Math.max(.01,s),g,0,TAU)};
const rc=(a,b,w,h,r=8)=>x=>x.roundRect(a,b,w,h,r);
const po=(...p)=>x=>{for(let i=0;i<p.length;i+=2)i?x.lineTo(p[i],p[i+1]):x.moveTo(p[i],p[i+1]);x.closePath()};
const st=(a,b,r,k=.45,g=0,n=5)=>x=>{for(let i=0;i<2*n;i++){const z=i%2?r*k:r,w=-TAU/4+g+i*TAU/2/n;x[i?'lineTo':'moveTo'](a+cos(w)*z,b+sin(w)*z)}x.closePath()};
const gl=(x,a,b,c,d,...s)=>{const g=x.createLinearGradient(a,b,c,d);s.forEach((k,i)=>g.addColorStop(s.length>1?i/(s.length-1):0,k));return g};
const gr=(x,a,b,r0,r1,...s)=>{const g=x.createRadialGradient(a,b,r0,a,b,r1);s.forEach((k,i)=>g.addColorStop(i/(s.length-1),k));return g};
/** grupo con transformacion */
const G=(x,X,Y,o,f)=>{x.save();x.translate(X,Y);if(o.r)x.rotate(o.r);const s=o.s??1;x.scale(s*(o.sx??1),s*(o.sy??1));if(o.al!=null)x.globalAlpha*=clamp(o.al);f(x);x.restore()};
/** dibuja en unidades de radio pegado a una bola viva */
const enB=(x,b,f)=>{x.save();x.translate(b.x,b.y+b.r*.95);x.rotate(b.rot||0);x.scale(b.sx||1,b.sy||1);x.translate(0,-b.r*.95);x.scale(b.r,b.r);f(x);x.restore()};
const ptB=(b,u,v)=>{const r=b.r,a=b.rot||0,X=u*r*(b.sx||1),Y=(v-.95)*r*(b.sy||1);return[b.x+X*cos(a)-Y*sin(a),b.y+.95*r+X*sin(a)+Y*cos(a)]};
/** nubecillas de polvo que estallan (q 0..1) */
const polvo=(x,X,Y,q,{n=8,R=130,s=34,sem=1,col='#f3e8d4',abre=TAU/2,lw=6}={})=>{if(q<=0||q>=1)return;const r=rnd(sem),e=eo(q);for(let i=0;i<n;i++){const a=-TAU/4+(i/(n-1)-.5)*abre+(r()-.5)*.25,d=R*(.5+.6*r())*e,z=s*(.6+.7*r())*(q<.18?q/.18:1-Math.pow((q-.18)/.82,1.6));if(z<1)continue;P(x,el(X+cos(a)*d*1.3,Y+sin(a)*d*.75,z),col,lw)}};
/** vapor en cintas onduladas */
const vapor=(x,X,Y,t,{h=150,w=22,n=3,sep=34,col='255,255,255',al=.8}={})=>{for(let i=0;i<n;i++){const f=i*1.9,X0=X+(i-(n-1)/2)*sep,H=h*(.8+.28*sin(f*2+1)),a=[],b=[];for(let k=0;k<=14;k++){const v=k/14,c=X0+sin(v*5.2-t*3.1+f)*w*.9*(.25+v),z=w*.5*sin(Math.PI*Math.pow(v,.75))*(1+.25*sin(t*2+f+v*6));a.push([c-z,Y-v*H]);b.unshift([c+z,Y-v*H])}const g=x.createLinearGradient(0,Y,0,Y-H);g.addColorStop(0,`rgba(${col},0)`);g.addColorStop(.25,`rgba(${col},${al})`);g.addColorStop(1,`rgba(${col},0)`);const p=[...a,...b];x.beginPath();p.forEach((q,j)=>x[j?'lineTo':'moveTo'](...q));x.closePath();x.fillStyle=g;x.fill()}};
/** haz de rayos giratorios */
const rayos=(x,X,Y,R,n,a0,c,al=1)=>{const g=gr(x,X,Y,R*.05,R,`rgba(${c},${al})`,`rgba(${c},${al*.45})`,`rgba(${c},0)`);x.fillStyle=g;x.beginPath();for(let i=0;i<n;i++){const a=a0+i/n*TAU,w=TAU/n*.27*(1+.25*sin(i*2.3+a0*6));x.moveTo(X,Y);x.lineTo(X+cos(a-w)*R,Y+sin(a-w)*R);x.lineTo(X+cos(a+w)*R,Y+sin(a+w)*R);x.closePath()}x.fill()};
const halo=(x,X,Y,R,c,al=1)=>{x.fillStyle=gr(x,X,Y,0,R,`rgba(${c},${al})`,`rgba(${c},${al*.5})`,`rgba(${c},0)`);x.fillRect(X-R,Y-R,2*R,2*R)};
const onda=(x,X,Y,r,lw,c,al=1)=>{if(al<=0||r<=0)return;x.save();x.globalAlpha*=clamp(al);x.beginPath();x.arc(X,Y,r,0,TAU);x.lineWidth=lw;x.strokeStyle=c;x.stroke();x.restore()};
const arco=(x,X,Y,r,a,b,lw,c,al=1)=>{if(al<=0||r<=0)return;x.save();x.globalAlpha*=clamp(al);x.lineCap='round';x.beginPath();x.arc(X,Y,r,a,b);x.lineWidth=lw+9;x.strokeStyle=INK;x.stroke();x.lineWidth=lw;x.strokeStyle=c;x.stroke();x.restore()};
const ch=(x,X,Y,s,r=0,c='#fffbe0',lw=5)=>{if(s<2)return;G(x,X,Y,{r},x=>P(x,x=>{x.moveTo(0,-s);x.quadraticCurveTo(s*.12,-s*.12,s,0);x.quadraticCurveTo(s*.12,s*.12,0,s);x.quadraticCurveTo(-s*.12,s*.12,-s,0);x.quadraticCurveTo(-s*.12,-s*.12,0,-s);x.closePath()},c,lw))};
const cor=(x,X,Y,s,r=0,c='#ff4f78')=>{if(s<2)return;G(x,X,Y,{r,s:s/100},x=>{const f=x=>{x.moveTo(0,80);x.bezierCurveTo(-130,-10,-70,-95,0,-38);x.bezierCurveTo(70,-95,130,-10,0,80);x.closePath()};pz(x,f,c,{lw:15,dx:14,dy:10});P(x,el(-44,-34,14,10,-.6),'rgba(255,255,255,.75)',0)})};
const gota=(x,X,Y,s,r=0,c='#8fdcff')=>{if(s<1)return;G(x,X,Y,{r,s:s/40},x=>{P(x,x=>{x.moveTo(0,-44);x.bezierCurveTo(10,-18,28,-4,28,14);x.bezierCurveTo(28,48,-28,48,-28,14);x.bezierCurveTo(-28,-4,-10,-18,0,-44);x.closePath()},c,7);P(x,el(-9,14,6,10,.3),'#fff',0)})};
const rayo=(x,X,Y,s,r=0,c='#ffd42e')=>G(x,X,Y,{r,s:s/100},x=>pz(x,po(12,-100,-52,8,-8,8,-22,100,58,-26,12,-26,44,-100),c,{lw:14,dx:9,dy:6}));
/** carita de objeto con el mismo estilo que las bolas */
const cara=(x,X,Y,R,seq,C,o={})=>G(x,X,Y,{r:o.r||0,sx:o.sx,sy:o.sy},x=>{const c=actua(Array.isArray(seq)?seq:[seq],o.tt??C.t,o.dd??C.d,C.T,o.hab||0,o.mira||null,o.sem||3);pintaCara(x,R,o.mod?{...c,...o.mod}:c,{piel:o.piel||'#4a4560'})});
const mini=(C,x,c,X,Y,r,e,o={})=>C.bola(x,{c,x:X,y:Y,r,seq:Array.isArray(e)?e:[e],...o});
// ======== PROPIOS
const pop=(t,a=0,d=.3)=>Math.max(.001,back(seg(t,a,a+d)));
/** segundos desde que se dice la palabra re (n-esima vez); si no esta, usa la fraccion f del plano */
const pal=(C,re,f=0,n=0)=>{const w=((C.p.T&&C.p.T.w)||[]).filter(z=>re.test(z[0]))[n];return w?C.T-w[1]:C.t-f*C.d};
/** compas comun: es el mismo bote que usa el motor con !hop en India */
const PH=(105*7+110*3)%6.28,FR=7.4,bote=(T,o=0)=>abs(sin(T*FR+PH-o)),lado=(T,o=0)=>{const q=sin(T*FR/2+PH/2-o);return Math.sign(q)*Math.pow(abs(q),.55)};
const FB={},PUEB=['th','id','vn','br','jm','ke','co','kr','jp','se','gh','mu','ar','ph','no','pl','fj','sg'];
const carga=async()=>{for(const c of PUEB)FB[c]=await N.cargaBola(c)};
const fijo=(e,gx=0,gy=0)=>({...(EX[e]||EX.neutral),gx,gy,T:.3,hab:0,sem:1});
// ---- ropa en unidades de R
const kurtaF=x=>{x.moveTo(-1.3,.12);x.quadraticCurveTo(-.86,.42,-.6,.62);x.quadraticCurveTo(0,1,.6,.62);x.quadraticCurveTo(.86,.42,1.3,.12);x.lineTo(1.3,1.3);x.lineTo(-1.3,1.3);x.closePath()};
const kurta=(x,c,o='#ffd24a')=>{P(x,kurtaF,c,.05);En(x,kurtaF,x=>{x.fillStyle=SH;x.beginPath();x.moveTo(1.3,.1);x.quadraticCurveTo(.8,.9,-.1,1.1);x.lineTo(1.3,1.2);x.fill()});const g=x=>{x.moveTo(-1.3,.2);x.quadraticCurveTo(-.84,.5,-.58,.7);x.quadraticCurveTo(0,1.08,.58,.7);x.quadraticCurveTo(.84,.5,1.3,.2)};li(x,INK,.13,g);li(x,o,.075,g)};
const guirnalda=(x,c1='#ff9a1e',c2='#ffd23a')=>{for(let i=0;i<=14;i++){const u=i/14*2-1,a=u*.98,b=.34+.6*(1-Math.pow(abs(u),1.9));P(x,el(a,b,.085),i%2?c1:c2,.032)}};
const turb=(x,c,c2='#ffd24a',s=0)=>{li(x,INK,.27,x=>{x.moveTo(.62,-.82);x.quadraticCurveTo(1.05,-.8+s,1.16,-.3+s)});li(x,c,.18,x=>{x.moveTo(.62,-.82);x.quadraticCurveTo(1.05,-.8+s,1.16,-.3+s)});
 const f=x=>{x.moveTo(-.84,-.6);x.bezierCurveTo(-1,-1.1,-.6,-1.5,-.05,-1.5);x.bezierCurveTo(.6,-1.52,1,-1.1,.84,-.6);x.quadraticCurveTo(0,-.86,-.84,-.6);x.closePath()};P(x,f,c,.065);
 En(x,f,x=>{for(const k of[0,1,2,3])li(x,'rgba(30,6,50,.3)',.035,x=>{x.moveTo(-.95+k*.1,-.66-k*.17);x.quadraticCurveTo(-.1,-1.02-k*.13,.95,-.95-k*.19)});li(x,'rgba(255,255,255,.35)',.05,x=>{x.moveTo(-.7,-1.02);x.quadraticCurveTo(-.5,-1.33,-.15,-1.38)});x.fillStyle=SH;x.fillRect(.5,-1.6,.6,1.1)});
 P(x,x=>{x.moveTo(0,-1.12);x.bezierCurveTo(-.2,-1.5,-.05,-1.8,.12,-1.92);x.bezierCurveTo(.26,-1.7,.16,-1.4,.06,-1.12);x.closePath()},'#fff3d0',.05);P(x,el(0,-1.02,.14,.16),c2,.05);P(x,el(0,-1.02,.06,.07),'#ff3d6b',.025)};
/** manchas de polvo de color */
const COLP=['#ff2f8e','#ffc400','#17c964','#1aa7ff','#a238ff','#ff6a1a'];
const TM={};const mancha=(c,s)=>TM[c+s]??=(()=>{const cv=createCanvas(220,220),x=cv.getContext('2d'),r=rnd(s*31+7);x.translate(110,110);x.fillStyle=c;for(let i=0;i<26;i++){const a=r()*TAU,d=Math.pow(r(),.7)*62;x.globalAlpha=.34;x.beginPath();x.arc(cos(a)*d,sin(a)*d,16+r()*26,0,TAU);x.fill()}x.globalAlpha=.9;for(let i=0;i<70;i++){const a=r()*TAU,d=55+r()*50;x.beginPath();x.arc(cos(a)*d,sin(a)*d,1+r()*4*(1-(d-55)/60),0,TAU);x.fill()}x.fillStyle='#fff';for(let i=0;i<24;i++){x.globalAlpha=.2;const a=r()*TAU,d=r()*50;x.beginPath();x.arc(cos(a)*d,sin(a)*d,2+r()*6,0,TAU);x.fill()}return cv})();
const manchas=(x,sem,L,cols=COLP,n=17)=>{const r=rnd(sem*13+1);for(let i=0;i<n;i++){const a=r()*TAU,d=Math.sqrt(r())*1.05,s=.55+r()*.5,th=i/n,g=r()*6,c=cols[i%cols.length],k=eo(seg(L,th*.95,th*.95+.05));if(k<=0)continue;const z=s*(.3+.7*k);x.save();x.translate(cos(a)*d,sin(a)*d*.95-.12);x.rotate(g);x.drawImage(mancha(c,i%4),-z,-z,2*z,2*z);x.restore()}};
/** pinta una bola viva vestida: cuerpo(x) en unidades de R bajo la cara; gorro(x,r) encima */
const viste=(x,q,o)=>{const r=q.r;N.bola(x,{...q,cara:null,e:'none',hat:'-'});x.save();x.translate(q.x,q.y);if(q.cen){x.rotate(q.rot||0);x.scale(q.sx,q.sy)}else{x.translate(0,r*.95);x.rotate(q.rot||0);x.scale(q.sx,q.sy);x.translate(0,-r*.95)}
 x.lineJoin=x.lineCap='round';x.save();x.scale(r,r);N.forma(x,1);x.clip();o.cuerpo(x);x.restore();N.forma(x,r);x.lineWidth=r*.072;x.strokeStyle=INK;x.stroke();pintaCara(x,r,q.cara,{piel:o.piel||N.PIEL[q.c]});if(o.gorro)o.gorro(x,r);x.restore()};
/** gorro propio del pais, blanqueado, con manchas opcionales */
const GB={};const gorroB=c=>GB[c]??=(()=>{const R=200,cv=createCanvas(720,800),q=cv.getContext('2d');q.translate(360,500);GORRO(q,undefined,c,R,.4);const im=q.getImageData(0,0,720,800),d=im.data;for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const l=(d[i]*.35+d[i+1]*.5+d[i+2]*.15)/255;if(l<.17&&d[i+3]>200)continue;const v=clamp(.72+.34*l);d[i]=255*v*.985;d[i+1]=255*v*.99;d[i+2]=255*Math.min(1,v*1.03)}q.putImageData(im,0,0);return cv})();
let TMP=null;const gorroM=(x,r,c,sem,L,cols)=>{const g=gorroB(c);let s=g;if(L>0){TMP??=createCanvas(720,800);const q=TMP.getContext('2d');q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='copy';q.drawImage(g,0,0);q.globalCompositeOperation='source-atop';q.translate(360,500-170);q.scale(200,200);q.globalAlpha=.8;manchas(q,sem+5,L,cols,12);q.globalAlpha=1;s=TMP}const k=r/200;x.drawImage(s,-360*k,-500*k,720*k,800*k)};
// ---- figurantes: bola entera cacheada
const SPR={};const spr=(c,o={})=>SPR[c+JSON.stringify(o)]??=(()=>{const R=o.R||90,cv=createCanvas(Math.ceil(R*3.2),Math.ceil(R*3.3)),x=cv.getContext('2d'),f=FB[c];x.translate(R*1.6,R*2.15);if(!f)return cv;const k=R/f.R;x.drawImage(f,-f.S/2*k,-f.S/2*k,f.S*k,f.S*k);x.lineJoin=x.lineCap='round';x.save();x.scale(R,R);x.save();N.forma(x,1);x.clip();if(o.kur)kurta(x,o.kur,o.ri);if(o.man)manchas(x,o.man,1);if(o.gar)guirnalda(x);x.restore();N.forma(x,1);x.lineWidth=.075;x.strokeStyle=INK;x.stroke();x.restore();pintaCara(x,R,fijo(o.e||'happy',o.gx||0,o.gy||0),{piel:N.PIEL[c]||'#7a6a9a'});x.scale(R,R);
 if(o.tur){x.save();turb(x,o.tur,o.ri);if(o.man){x.globalCompositeOperation='source-atop';x.translate(0,-1);x.globalAlpha=.75;x.save();x.beginPath();x.rect(-2,-1.2,4,1.5);x.clip();manchas(x,o.man+3,1,COLP,9);x.restore()}x.restore()}if(o.novio)for(const q of[-1,1])for(let i=0;i<4;i++)for(let j=0;j<5-i;j++)P(x,el(q*(.92-i*.11),-.58+j*.13,.05),j%2?'#fff':'#ffd24a',.02);return cv})();
/** dibuja figurante apoyado en (X,Y) */
const fig=(x,s,X,Y,r,rot=0,sx=1,sy=1)=>{x.save();x.translate(X,Y);if(rot)x.rotate(rot);x.scale(sx,sy);x.drawImage(s,-1.6*r,-3.1*r,3.2*r,3.3*r);x.restore()};
const petalo=(x,X,Y,s,g,v,c)=>{x.save();x.translate(X,Y);x.rotate(g);x.scale(1,.35+.65*abs(cos(v)));x.beginPath();x.moveTo(0,-s);x.bezierCurveTo(s*.9,-s*.6,s*.7,s*.7,0,s);x.bezierCurveTo(-s*.7,s*.7,-s*.9,-s*.6,0,-s);x.fillStyle=c;x.fill();x.lineWidth=Math.max(2,s*.16);x.strokeStyle=INK;x.stroke();x.restore()};
const PET=['#ff5fa8','#ffb21e','#ff7a2b','#ffe04a','#ff3d6b'];
const petalos=(x,T,n,sem,{s0=9,s1=17,v=170,vx=0,cols=PET}={})=>{const r=rnd(sem);for(let i=0;i<n;i++){const X0=r()*2300,Y0=r()*1300,w=v*(.7+.6*r()),s=s0+r()*(s1-s0),f=r()*6.3,c=cols[i%cols.length],Y=(Y0+T*w)%1300-110,X=((X0+T*vx*(.8+.4*f/6.3)+sin(T*1.6+f)*46)%2300+2300)%2300-190;petalo(x,X,Y,s,f+T*(1+f*.3)*(i%2?1:-1),T*3+f,c)}};
/** foco: haz de luz desde arriba hasta (X,Y) */
const foco=(x,X0,X,Y,w,c,al=.5)=>{x.save();x.globalCompositeOperation='lighter';const g=x.createLinearGradient(X0,-120,X,Y);g.addColorStop(0,`rgba(${c},${al})`);g.addColorStop(1,`rgba(${c},${al*.22})`);x.fillStyle=g;x.beginPath();x.moveTo(X0-16,-140);x.lineTo(X0+16,-140);x.lineTo(X+w,Y);x.ellipse(X,Y,w,w*.2,0,0,PI);x.closePath();x.fill();x.fillStyle=gr(x,X,Y,0,w,`rgba(${c},${al*.9})`,`rgba(${c},${al*.55})`);x.beginPath();x.ellipse(X,Y,w,w*.2,0,0,TAU);x.fill();x.restore()};
const noche=(x,c,al)=>{x.save();x.globalAlpha*=al;x.fillStyle=c;x.fillRect(-500,-400,2920,1900);x.restore()};
const LLENO={x:960,y:540,z:1};
const pon=(V,C,k,X,r,dy=0)=>{const b=V[k];if(!b)return;b.y=b.y+b.r*.95-r*.95+dy;b.x=X+b.x-C.e.p[k].x;b.r=r};
/** multitud: filas de bolas de mil paises. y0..y1 pies de la primera y la ultima fila */
const TELA=[['#ff3d8b','#c81e63'],['#ffb21e','#e8622a'],['#19b5a8','#7a3df0'],['#e8354d','#1f8fe0'],['#8a3df0','#ff8a1e'],['#3fae4e','#ff3d8b']];
const multitud=(x,C,o={})=>{const{T}=C,F=o.filas||9,r0=o.r0||14,k=o.k||1.235,y0=o.y0||335,y1=o.y1||770;let s=0;const R=[];for(let j=0;j<F;j++){R.push(r0*Math.pow(k,j));s+=j?R[j]:0}let Y=y0;for(let j=0;j<F;j++){const r=R[j];if(j)Y+=(y1-y0)*r/s;const z=r*1.98,n=Math.ceil(2250/z),q=rnd(j*97+5);for(let i=0;i<n;i++){const a=q(),b=q(),X=-165+i*z+(j%2)*z/2+(a-.5)*r*.3,ci=(i*7+j*5)%PUEB.length,c=PUEB[ci],te=TELA[(ci+j)%3*2%6+((ci>>1)%2)],ent=o.ent!=null?seg(o.ent,a*.5+j*.03,a*.5+j*.03+.3):1;if(ent<=0)continue;let op,rot=0,sy=1,dy=0;
  const R_=r>46?120:r>26?70:40;
  if(o.dorm){op={R:R_,e:'sleep',tur:te[0],kur:te[1]};rot=(a-.5)*1.3+(b>.6?.5:-.3);dy=sin(T*1.7+a*6)*r*.03;sy=.97+.03*sin(T*1.7+a*6)}
  else{const ola=Math.pow(Math.max(0,sin(X*.0042-T*(o.v||4.6)+j*.25)),4),h=bote(T,a*(o.sync?0:1.4)+j*.2);op={R:R_,e:ola>.25||o.baile?(ci%3?'laugh':'love'):(ci%2?'happy':'love'),tur:o.tela?o.tela:te[0],kur:o.tela?o.tela:te[1],...(o.tela?{ri:'#e6e4f2'}:{}),...(o.man?{man:1+ci%4}:{})};dy=-ola*r*.95-h*r*(o.baile?.42:.12);rot=(o.baile?lado(T,j*.5)*.16:sin(T*2+a*6)*.06);sy=.95+.1*h}
  const e=back(ent);fig(x,spr(c,op),X+(o.baile?lado(T,j*1.57)*r*.35:0),Y+dy+(1-e)*r*2.4,r,rot,1,sy*Math.min(1,.4+ent))}
  if(o.bruma!==false&&j<F-2){const g=x.createLinearGradient(0,Y-r*2.6,0,Y+10);const al=(F-2-j)*.03;g.addColorStop(0,`rgba(${o.bruma||'255,170,90'},0)`);g.addColorStop(1,`rgba(${o.bruma||'255,170,90'},${al})`);x.fillStyle=g;x.fillRect(-300,Y-r*2.6,2520,r*2.6+10)}}};

// ======== ESTACION
/** celda de panel de aletas: gira letras hasta quedarse en la buena */
const ABC='ABCDEFGHIJKLMNOPRSTUVWXYZ0123456789+';
const aletas=(x,X,Y,w,h,s,t,c='#ffe36a')=>{for(let i=0;i<s.length;i++){const fin=.18+i*.055,q=t/fin,ch=q>=1?s[i]:ABC[Math.floor(t*26+i*7)%ABC.length],fl=q<1?(t*26+i*.3)%1:0,a=X+i*(w+5);if(s[i]==' '&&q>=1){rr(x,a,Y,w,h,7,'#1d2130',INK,4);continue}rr(x,a,Y,w,h,7,'#2b3044',INK,4);txt(x,ch,a+w/2,Y+h*.54,h*.78,{fill:c,sw:0,font:'M7'});x.fillStyle=`rgba(0,0,0,${.25+.3*fl})`;x.fillRect(a+2,Y+2,w-4,(h/2-2)*(.35+.65*fl));x.fillStyle=INK;x.fillRect(a,Y+h/2-1.5,w,3)}};
const panel=(x,X,Y,w,h,rot,f)=>{x.save();x.translate(X,Y-200);x.rotate(rot);x.translate(0,200);for(const q of[-1,1])li(x,INK,11,x=>{x.moveTo(q*w*.36,-900);x.lineTo(q*w*.36,0)});pz(x,rc(-w/2,0,w,h,20),'#3c435e',{lw:9,lt:.14});f(x);x.restore()};
/** tren regional de perfil. Morro en X, hacia la izquierda; Y=via */
const morro=(x,X,Y,s,C,o={})=>G(x,X,Y,{s},x=>{const{T}=C,j=o.j||0;for(let i=0;i<7;i++){const a=190+i*310;P(x,el(a,-28,34),'#3a3a4c',9);P(x,el(a,-28,13),'#aab',5);li(x,'#aab',6,x=>{const g=-(o.g||0);x.moveTo(a+cos(g)*24,-28+sin(g)*24);x.lineTo(a-cos(g)*24,-28-sin(g)*24)})}
 x.translate(0,-50);x.scale(1+j*.03,1-j*.05);const f=x=>{x.moveTo(2300,0);x.lineTo(60,0);x.quadraticCurveTo(-8,-6,0,-70);x.bezierCurveTo(8,-250,90,-420,300,-430);x.lineTo(2300,-430);x.closePath()};pz(x,f,'#e8414b',{lw:10,dx:0,dy:16,lt:.25});En(x,f,x=>{x.fillStyle='#fff';x.fillRect(-20,-120,2400,38);x.fillStyle='#b92536';x.fillRect(-20,-58,2400,80)});P(x,f,null,10);
 for(let i=0;i<6;i++)pz(x,rc(470+i*260,-350,190,140,22),'#9fdcf5',{lw:9,dx:14,dy:-12,sh:'rgba(40,60,120,.3)',lt:.4});
 const v=x=>{x.moveTo(52,-205);x.bezierCurveTo(90,-320,160,-382,300,-384);x.lineTo(385,-384);x.lineTo(385,-205);x.closePath()};pz(x,v,'#c8f0ff',{lw:9,dx:12,dy:-10,sh:'rgba(40,60,120,.22)'});cara(x,215,-262,150,o.e||['scared'],C,{piel:'#e8414b',mira:o.mira,mod:{o:0,mw:.001,m:0},hab:0});
 const m=sin(T*16)*6;P(x,x=>{x.moveTo(62,-165);x.quadraticCurveTo(130,-178+m,190,-160);x.quadraticCurveTo(140,-118+m,70,-132);x.closePath()},'#5a0f22',7)
 ;P(x,el(40,-88,20,16),'#fff6b0',7)});
const SIG=[['DELAYED','+005 MIN'],['DELAYED','+045 MIN'],['DELAYED','+120 MIN']];
const anden={cam:q=>q.k=='c'?{x:1075,y:520,z:1.14}:null,f0(x,C){const{ts,T}=C,cer=C.p.k=='c';
  const q=eo(seg(ts,.15,1.15)),X=lerp(2150,742,q)+(q>=1?sin(T*17)*1.5:0),jad=q>=1?(.5+.5*sin(T*9)):0;morro(x,X,812,.78,C,{g:(2150-X)/40,j:jad,e:cer?['scared','love']:['scared'],mira:[cer?.8:-.8,-.1]});
  if(q<1)for(let i=0;i<7;i++){const y=520+i*42;li(x,'rgba(255,255,255,.75)',7,x=>{x.moveTo(X+500+i*30,y);x.lineTo(X+760+i*50,y)})}
  for(let i=0;i<4;i++){const z=(T*1.5+i/4)%1;if(ts>.8)gota(x,X+60+i*55-z*50,470-sin(z*PI)*70+z*40,(1-z)*20+5,.5-i*.25)}
  for(let i=0;i<3;i++)polvo(x,X+20,790,(T*.9+i/3)%1,{n:5,R:70,s:20,sem:i+2,abre:2.4});
  },f1(x,C){const{ts,T}=C,k=ts<.28?-420*(1-back(seg(ts,0,.28))):0;const n=ts<.62?0:ts<1.15?1:2,t0=[.05,.62,1.15][n],g=.018*sin(T*2.1)+.05*Math.exp(-(ts-t0)*4)*sin(ts*24),cer=C.p.k=='c';
  panel(x,960,50+k,520,232,g,x=>{txt(x,'TRAIN 7',0,38,34,{fill:'#fff',sw:0});aletas(x,-200,64,52,66,cer?' ONLY ':SIG[n][0],cer?C.ta-C.ta+C.t:ts-t0,'#fff');aletas(x,-228,142,52,66,cer?'2 HOURS!':SIG[n][1],cer?C.t:ts-t0,n==2?(cer?'#8dff9a':'#ff8a6a'):'#ffe36a')});
  if(cer)for(let i=0;i<8;i++){const a=i/8*TAU+T*.8,z=.5+.5*sin(T*6+i*2);ch(x,960+cos(a)*330,170+sin(a)*150,10+22*z,a)}}};
// ---- vagon
const VEN=[-60,140,340,540,1180,1380,1580,1780],YT=318;
const HUE=(()=>{const L=[],r=rnd(77);// huecos donde acaba cada bola: ventanas, puerta y techo
 for(let j=0;j<7;j++)VEN.forEach((a,i)=>{const col=j%3,fi=Math.floor(j/3);L.push({k:'v',x:a+28+col*53+(r()-.5)*14,y:528-fi*62+(r()-.5)*8,r:36+r()*5,v:i})});for(let j=0;j<12;j++)L.push({k:'p',x:878+(j%3)*80+(r()-.5)*16,y:770-Math.floor(j/3)*112+(r()-.5)*10,r:50});
 const T=[];for(let f=0;f<3;f++)for(let i=0;i<25-f*2;i++)T.push({k:'t',x:-40+f*68+i*82+(r()-.5)*22,y:YT+6-f*58,r:41+r()*5});const m=[...L.sort(()=>r()-.5),...[]];const o=[];let a=0,b=0;while(a<m.length||b<T.length){if(a<m.length)o.push(m[a++]);if(b<T.length)o.push(T[b++])}return o.map((h,i)=>({...h,c:PUEB[(i*5+3)%PUEB.length],s:r(),e:['laugh','happy','love','squash','laugh','shock'][Math.floor(r()*6)],t:TELA[i%6][0]}))})();
const huesped=(x,C,h,n)=>{const{T}=C,b=bote(T,h.s*3),ap=h.k=='t'?0:.05*sin(T*9+h.s*9);fig(x,spr(h.c,{R:80,e:h.e,...(n%3==0?{tur:h.t}:{})}),h.x+sin(T*3+h.s*6)*3,h.y-b*h.r*(h.k=='t'?.28:.08),h.r,sin(T*4+h.s*7)*.12,1+ap,1-ap+.06*b)};
const coche=(x,C,lleno,o)=>{const{T}=C,ab=o.ab;base(x);for(const a of[40,190,560,1290,1640,1790]){P(x,el(a,808,42),'#3a3a4c',9);P(x,el(a,808,16),'#aab',5);li(x,'#aab',7,x=>{const g=o.g||0;x.moveTo(a+cos(g)*30,808+sin(g)*30);x.lineTo(a-cos(g)*30,808-sin(g)*30)})}
 const f=rc(-120,YT,2160,460,46);
 // gente del techo detras del borde
 for(let n=0;n<HUE.length;n++)if(HUE[n].k=='t'&&lleno(n)>=1)huesped(x,C,HUE[n],n);
 pz(x,f,'#e8414b',{lw:10,dx:0,dy:18,lt:.22});En(x,f,x=>{x.fillStyle='#fff';x.fillRect(-200,640,2400,44);x.fillStyle='#b92536';x.fillRect(-200,716,2400,80)});P(x,f,null,10);
 const hueco=(a,y,w,h,k,i)=>{const fv=rc(a,y,w,h,20);P(x,fv,k=='p'?'#3b2f52':'#4a4a78',0);En(x,fv,x=>{x.fillStyle='rgba(255,220,140,.28)';x.fillRect(a,y,w,h*.5);if(k=='v'){for(const s of[14,92])pz(x,rc(a+s,y+h-78,52,110,14),'#3f78c8',{lw:6,dx:6,dy:0});if(!o.sin&&i%2==0){const e=i%4?'sleep':'flat',Y=y+h+34;fig(x,spr(PUEB[i+4],{R:80,e}),a+80,Y+sin(T*2+i)*2,58,i%4?.16+sin(T*1.6)*.05:sin(T*1.3+i)*.05);if(!(i%4))G(x,a+80,y+h-6,{r:.03*sin(T*2)},x=>{pz(x,rc(-44,-26,88,60,4),'#fff8e6',{lw:5,dx:5,dy:4});for(let z=0;z<3;z++)li(x,'#9a93ac',4,x=>{x.moveTo(-32,-12+z*13);x.lineTo(30,-12+z*13)})});else if(i%4)txt(x,'z',a+122,y+40-((T*40+i*20)%40),30,{sw:.25})}}
   });for(let n=0;n<HUE.length;n++){const H=HUE[n];if(H.k==k&&(k=='p'||H.v==i)&&lleno(n)>=1){if(H.y<y+h-30||k=='p'&&0)En(x,fv,x=>huesped(x,C,H,n));else{x.save();x.beginPath();x.rect(a-46,y-80,w+92,h+80);x.clip();huesped(x,C,H,n);x.restore()}}}
   li(x,INK,10,x=>{fv(x)});if(k=='v')li(x,'rgba(255,255,255,.5)',7,x=>{x.moveTo(a+20,y+46);x.lineTo(a+50,y+18)})};
 VEN.forEach((a,i)=>hueco(a,372,160,160,'v',i));
 hueco(850,372,220,398,'p',0);const d=ab*104;for(const q of[-1,1]){const X=q<0?850-d:960+d;pz(x,rc(X,372,110,398,10),'#f4f4fa',{lw:9,dx:10,dy:8});pz(x,rc(X+22,402,66,150,12),'#9fdcf5',{lw:7,dx:8,dy:-8,sh:'rgba(40,60,120,.3)'})}};
const base=x=>{x.lineJoin=x.lineCap='round'};
const cuenta=(x,n,col,k,T,r=0)=>panel(x,960,18-k*300,400,120,.012*sin(T*2.3)+r,x=>{txt(x,String(n),-10,64,86,{fill:col,sw:0,font:'M9'});G(x,148,62,{s:.5},x=>{const f=x=>{x.arc(0,0,60,0,TAU)};P(x,f,col,8);li(x,INK,11,x=>{x.moveTo(-24,-10);x.lineTo(-24,-16);x.moveTo(24,-10);x.lineTo(24,-16);x.arc(0,8,26,.3,PI-.3)})})});
const vagon={carga,cam:q=>q.k=='c'?(q.arg=='sale'?{x:1060,y:520,z:1.12}:{x:1190,y:560,z:1.28}):LLENO,
 mueve(V,C){const s=C.arg;pon(V,C,'in',s=='sale'?250:s=='llena'?265:300,s=='llena'?165:185);pon(V,C,'de',s=='sale'?1600:s=='llena'?1640:1590,s=='sale'?185:170);if(s=='vacio')for(const k in V)V[k].mira=[k=='in'?.8:-.8,-.25]},
 f0(x,C){const{t,d,T,arg,ts}=C;if(arg=='vacio'){const X=2300*(1-eo(seg(ts,0,.55)));x.save();x.translate(X,Math.sin(T*3)*1.5);coche(x,C,()=>0,{ab:eio(seg(ts,.7,1.05)),g:-X/42});x.restore();return}
  if(arg=='llena'){const n=HUE.length,ini=i=>.25+Math.pow(i/n,.8)*Math.max(.9,d-.85),ll=i=>(t-ini(i))/.42;const te=sin(T*38)*3*seg(t,.5,1);x.save();x.translate(te,0);x.translate(960,800);x.scale(1+.012*sin(T*15),1-.018*abs(sin(T*15)));x.translate(-960,-800);coche(x,C,ll,{ab:1,sin:t>.5});x.restore();
   for(let i=0;i<n;i++){const q=ll(i);if(q<=0||q>=1)continue;const h=HUE[i],L=h.s<.5?-1:1,x0=960+L*(1050+h.s*300),y0=900-h.s*260,X=lerp(x0,h.x,q),Y=lerp(y0,h.y,q)-sin(q*PI)*(230+h.s*170);for(const e of[.07,.14])fig(x,spr(h.c,{R:80,e:'laugh'}),lerp(x0,h.x,q-e),lerp(y0,h.y,q-e)-sin(clamp(q-e)*PI)*(230+h.s*170),h.r*(1.1-e*3),0);fig(x,spr(h.c,{R:80,e:'laugh',...(i%3==0?{tur:h.t}:{})}),X,Y,h.r*1.2,q*TAU*-L)}return}
  // sale
  const q=seg(t,d*.5,d*1.15),X=-q*q*2100;x.save();x.translate(X,0);x.translate(960,800);const r=sin(T*13);x.scale(1+.02*r,1-.022*abs(r));x.translate(-960,-800);coche(x,C,()=>1,{ab:1,sin:1,g:X/42});x.restore();for(let i=0;i<5;i++)polvo(x,1900+X+i*40,800,(T*1.3+i/5)%1,{n:6,R:110,s:30,sem:i+4});},
 f1(x,C){const{t,d,T,arg,ts}=C;if(arg=='vacio')cuenta(x,C.p.k=='c'?280:Math.round(6*seg(ts,.8,1.4)),C.p.k=='c'?'#8dff9a':'#ffe36a',1-back(seg(ts,.1,.4)),T);
  if(arg=='llena'){const n=Math.round(lerp(6,2000,Math.pow(seg(t,.3,d-.25),1.3)));cuenta(x,n,n>280?'#ff7a5a':'#8dff9a',0,T,n>280?sin(T*40)*.012:0);// pajaros de silbido
   const b=C.pos('in');for(let i=0;i<4;i++){const q=(t*1.6-i*.22);if(q>0&&q<1)nota(x,b.x+b.r*.8+q*190,b.y-b.r*.6-q*150+sin(q*9)*22,1.1*(1-q*.3),sin(q*8)*.3,PET[i])}}
  if(arg=='sale'){const k=back(seg(t,.1,.38));panel(x,1060,64-(1-k)*330,470,128,.014*sin(T*2.2),x=>{txt(x,'ON TIME',0,66,82,{fill:'#8dff9a',sw:0})});for(let i=0;i<6;i++){const a=i/6*TAU+T;ch(x,1060+cos(a)*280,130+sin(a)*92,12+14*abs(sin(T*5+i)),a)}}}};
export default {anden,vagon};
