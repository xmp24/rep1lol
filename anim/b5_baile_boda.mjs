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
const nota=(x,X,Y,s,r,c)=>G(x,X,Y,{r,s},x=>{li(x,INK,17,x=>{x.moveTo(14,20);x.lineTo(14,-46);x.quadraticCurveTo(24,-28,40,-22)});li(x,c,7,x=>{x.moveTo(14,20);x.lineTo(14,-46);x.quadraticCurveTo(24,-28,40,-22)});P(x,el(0,22,17,13,-.35),c,6)});
const sombra=(x,X,Y,w,h=w*.16,al=.28)=>P(x,el(X,Y,w,h),`rgba(10,6,24,${al})`,0);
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
const kurtaF=x=>{x.moveTo(-1.3,-.3);x.quadraticCurveTo(-.92,.28,-.58,.56);x.quadraticCurveTo(0,.98,.58,.56);x.quadraticCurveTo(.92,.28,1.3,-.3);x.lineTo(1.3,1.3);x.lineTo(-1.3,1.3);x.closePath()};
const kurta=(x,c,o='#ffd24a')=>{P(x,kurtaF,c,.05);En(x,kurtaF,x=>{x.fillStyle=SH;x.beginPath();x.moveTo(1.3,.1);x.quadraticCurveTo(.8,.9,-.1,1.1);x.lineTo(1.3,1.2);x.fill()});const g=x=>{x.moveTo(-1.3,-.3);x.quadraticCurveTo(-.92,.28,-.58,.56);x.quadraticCurveTo(0,.98,.58,.56);x.quadraticCurveTo(.92,.28,1.3,-.3)};li(x,INK,.15,g);li(x,o,.09,g)};
const guirnalda=(x,c1='#ff9a1e',c2='#ffd23a')=>{for(let i=0;i<=14;i++){const u=i/14*2-1,a=u*.9,b=.42+.45*(1-Math.pow(abs(u),1.9));P(x,el(a,b,.085),i%2?c1:c2,.032)}};
const turb=(x,c,c2='#ffd24a',s=0)=>{li(x,INK,.27,x=>{x.moveTo(.62,-.82);x.quadraticCurveTo(1.05,-.8+s,1.16,-.3+s)});li(x,c,.18,x=>{x.moveTo(.62,-.82);x.quadraticCurveTo(1.05,-.8+s,1.16,-.3+s)});
 const f=x=>{x.moveTo(-.84,-.6);x.bezierCurveTo(-1,-1.1,-.6,-1.5,-.05,-1.5);x.bezierCurveTo(.6,-1.52,1,-1.1,.84,-.6);x.quadraticCurveTo(0,-.86,-.84,-.6);x.closePath()};P(x,f,c,.065);
 En(x,f,x=>{for(const k of[0,1,2,3])li(x,'rgba(30,6,50,.3)',.035,x=>{x.moveTo(-.95+k*.1,-.66-k*.17);x.quadraticCurveTo(-.1,-1.02-k*.13,.95,-.95-k*.19)});li(x,'rgba(255,255,255,.35)',.05,x=>{x.moveTo(-.7,-1.02);x.quadraticCurveTo(-.5,-1.33,-.15,-1.38)});x.fillStyle=SH;x.fillRect(.5,-1.6,.6,1.1)});
 P(x,x=>{x.moveTo(0,-1.12);x.bezierCurveTo(-.2,-1.5,-.05,-1.8,.12,-1.92);x.bezierCurveTo(.26,-1.7,.16,-1.4,.06,-1.12);x.closePath()},'#fff3d0',.05);P(x,el(0,-1.02,.14,.16),c2,.05);P(x,el(0,-1.02,.06,.07),'#ff3d6b',.025)};
/** manchas de polvo de color */
const COLP=['#ff2f8e','#ffc400','#17c964','#1aa7ff','#a238ff','#ff6a1a'];
const TM={};const mancha=(c,s)=>TM[c+s]??=(()=>{const cv=createCanvas(220,220),x=cv.getContext('2d'),r=rnd(s*31+7);x.translate(110,110);x.fillStyle=c;for(let i=0;i<26;i++){const a=r()*TAU,d=Math.pow(r(),.7)*62;x.globalAlpha=.34;x.beginPath();x.arc(cos(a)*d,sin(a)*d,16+r()*26,0,TAU);x.fill()}x.globalAlpha=.9;for(let i=0;i<70;i++){const a=r()*TAU,d=55+r()*50;x.beginPath();x.arc(cos(a)*d,sin(a)*d,1+r()*4*(1-(d-55)/60),0,TAU);x.fill()}x.fillStyle='#fff';for(let i=0;i<24;i++){x.globalAlpha=.2;const a=r()*TAU,d=r()*50;x.beginPath();x.arc(cos(a)*d,sin(a)*d,2+r()*6,0,TAU);x.fill()}return cv})();
const manchas=(x,sem,L,cols=COLP,n=17,tam=1)=>{const r=rnd(sem*13+1);for(let i=0;i<n;i++){const a=r()*TAU,d=Math.sqrt(r())*1.05,s=(.55+r()*.5)*tam,th=i/n,g=r()*6,c=cols[i%cols.length],k=eo(seg(L,th*.95,th*.95+.05));if(k<=0)continue;const z=s*(.3+.7*k);x.save();x.translate(cos(a)*d,sin(a)*d*.95-.12);x.rotate(g);x.drawImage(mancha(c,i%4),-z,-z,2*z,2*z);x.restore()}};
/** pinta una bola viva vestida: cuerpo(x) en unidades de R bajo la cara; gorro(x,r) encima */
const viste=(x,q,o)=>{const r=q.r;N.bola(x,{...q,cara:null,e:'none',hat:'-'});x.save();x.translate(q.x,q.y);if(q.cen){x.rotate(q.rot||0);x.scale(q.sx,q.sy)}else{x.translate(0,r*.95);x.rotate(q.rot||0);x.scale(q.sx,q.sy);x.translate(0,-r*.95)}
 x.lineJoin=x.lineCap='round';x.save();x.scale(r,r);N.forma(x,1);x.clip();o.cuerpo(x);x.restore();N.forma(x,r);x.lineWidth=r*.072;x.strokeStyle=INK;x.stroke();pintaCara(x,r,q.cara,{piel:o.piel||N.PIEL[q.c]});if(o.gorro)o.gorro(x,r);x.restore()};
/** gorro propio del pais, blanqueado, con manchas opcionales */
const GB={};const gorroB=c=>GB[c]??=(()=>{const R=200,cv=createCanvas(720,800),q=cv.getContext('2d');q.translate(360,500);GORRO(q,undefined,c,R,.4);const im=q.getImageData(0,0,720,800),d=im.data;for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const l=(d[i]*.35+d[i+1]*.5+d[i+2]*.15)/255;if(l<.105)continue;const v=clamp(.72+.34*l);d[i]=255*v*.985;d[i+1]=255*v*.99;d[i+2]=255*Math.min(1,v*1.03)}q.putImageData(im,0,0);return cv})();
let TMP=null;const gorroM=(x,r,c,sem,L,cols)=>{const g=gorroB(c);let s=g;if(L>0){TMP??=createCanvas(720,800);const q=TMP.getContext('2d');q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='copy';q.drawImage(g,0,0);q.globalCompositeOperation='source-atop';q.translate(360,500-170);q.scale(200,200);q.globalAlpha=.66;manchas(q,sem+5,L,cols,12);q.globalAlpha=1;s=TMP}const k=r/200;x.drawImage(s,-360*k,-500*k,720*k,800*k)};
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
  const e=back(ent);fig(x,spr(c,op),X+(o.baile?lado(T,j*1.57)*r*.35:0),Y+dy+(o.tela?0:(1-e)*r*2.4),r*(o.tela?Math.max(.01,e):1),rot,1,sy*(o.tela?1:Math.min(1,.4+ent)))}
  if(o.bruma!==false&&j<F-2){const g=x.createLinearGradient(0,Y-r*2.6,0,Y+10);const al=(F-2-j)*.03;g.addColorStop(0,`rgba(${o.bruma||'255,170,90'},0)`);g.addColorStop(1,`rgba(${o.bruma||'255,170,90'},${al})`);x.fillStyle=g;x.fillRect(-300,Y-r*2.6,2520,r*2.6+10)}}};

// ======== ESTACION
/** celda de panel de aletas: gira letras hasta quedarse en la buena */
const ABC='ABCDEFGHIJKLMNOPRSTUVWXYZ0123456789+';
const aletas=(x,X,Y,w,h,s,t,c='#ffe36a')=>{for(let i=0;i<s.length;i++){const fin=.08+i*.028,q=t/fin,ch=q>=1?s[i]:ABC[Math.floor(t*26+i*7)%ABC.length],fl=q<1?(t*26+i*.3)%1:0,a=X+i*(w+5);if(s[i]==' '&&q>=1){rr(x,a,Y,w,h,7,'#1d2130',INK,4);continue}rr(x,a,Y,w,h,7,'#2b3044',INK,4);txt(x,ch,a+w/2,Y+h*.54,h*.78,{fill:c,sw:0,font:'M7'});x.fillStyle=`rgba(0,0,0,${.25+.3*fl})`;x.fillRect(a+2,Y+2,w-4,(h/2-2)*(.35+.65*fl));x.fillStyle=INK;x.fillRect(a,Y+h/2-1.5,w,3)}};
const panel=(x,X,Y,w,h,rot,f)=>{x.save();x.translate(X,Y-200);x.rotate(rot);x.translate(0,200);for(const q of[-1,1])li(x,INK,11,x=>{x.moveTo(q*w*.36,-900);x.lineTo(q*w*.36,0)});pz(x,rc(-w/2,0,w,h,20),'#3c435e',{lw:9,lt:.14});f(x);x.restore()};
/** tren regional de perfil. Morro en X, hacia la izquierda; Y=via */
const morro=(x,X,Y,s,C,o={})=>G(x,X,Y,{s},x=>{const{T}=C,j=o.j||0;for(let i=0;i<7;i++){const a=190+i*310;P(x,el(a,-28,34),'#3a3a4c',9);P(x,el(a,-28,13),'#aab',5);li(x,'#aab',6,x=>{const g=-(o.g||0);x.moveTo(a+cos(g)*24,-28+sin(g)*24);x.lineTo(a-cos(g)*24,-28-sin(g)*24)})}
 x.translate(0,-50);x.scale(1+j*.03,1-j*.05);const f=x=>{x.moveTo(2300,0);x.lineTo(60,0);x.quadraticCurveTo(-8,-6,0,-70);x.bezierCurveTo(8,-250,90,-420,300,-430);x.lineTo(2300,-430);x.closePath()};pz(x,f,'#e8414b',{lw:10,dx:0,dy:16,lt:.25});En(x,f,x=>{x.fillStyle='#fff';x.fillRect(-20,-120,2400,38);x.fillStyle='#b92536';x.fillRect(-20,-58,2400,80)});P(x,f,null,10);
 for(let i=0;i<6;i++)pz(x,rc(470+i*260,-350,190,140,22),'#9fdcf5',{lw:9,dx:14,dy:-12,sh:'rgba(40,60,120,.3)',lt:.4});
 const v=x=>{x.moveTo(52,-205);x.bezierCurveTo(90,-320,160,-382,300,-384);x.lineTo(385,-384);x.lineTo(385,-205);x.closePath()};pz(x,v,'#c8f0ff',{lw:9,dx:12,dy:-10,sh:'rgba(40,60,120,.22)'});cara(x,215,-262,150,o.e||['scared'],C,{piel:'#e8414b',mira:o.mira,mod:{o:0,mw:.001,m:0},hab:0});
 const m=sin(T*16)*6;P(x,x=>{x.moveTo(62,-165);x.quadraticCurveTo(130,-178+m,190,-160);x.quadraticCurveTo(140,-118+m,70,-132);x.closePath()},'#5a0f22',7)
 ;P(x,el(40,-88,20,16),'#fff6b0',7)});
const SIG=[['DELAYED','+005 MIN'],['DELAYED','+045 MIN'],['DELAYED','+120 MIN']];
const anden={cam:q=>q.k=='c'?{x:1110,y:520,z:1.12}:LLENO,mueve(V,C){pon(V,C,'de',400,185);pon(V,C,'in',1500,200)},f0(x,C){const{ts,T}=C,cer=C.p.k=='c';
  const q=eo(seg(ts,.15,1.15)),X=lerp(2150,690,q)+(q>=1?sin(T*17)*1.5:0),jad=q>=1?(.5+.5*sin(T*9)):0;morro(x,X,812,.78,C,{g:(2150-X)/40,j:jad,e:cer?['scared','love']:['scared'],mira:[cer?.8:-.8,-.1]});
  if(q<1)for(let i=0;i<7;i++){const y=520+i*42;li(x,'rgba(255,255,255,.75)',7,x=>{x.moveTo(X+500+i*30,y);x.lineTo(X+760+i*50,y)})}
  for(let i=0;i<4;i++){const z=(T*1.5+i/4)%1;if(ts>.8)gota(x,X+60+i*55-z*50,470-sin(z*PI)*70+z*40,(1-z)*20+5,.5-i*.25)}
  for(let i=0;i<3;i++)polvo(x,X+20,790,(T*.9+i/3)%1,{n:5,R:70,s:20,sem:i+2,abre:2.4});
  },f1(x,C){const{ts,T}=C,k=ts<.28?-420*(1-back(seg(ts,0,.28))):0;const n=ts<.62?0:ts<1.15?1:2,t0=[.05,.62,1.15][n],g=.018*sin(T*2.1)+.05*Math.exp(-(ts-t0)*4)*sin(ts*24),cer=C.p.k=='c';
  panel(x,960,50+k,520,232,g,x=>{txt(x,'TRAIN 7',0,38,34,{fill:'#fff',sw:0});aletas(x,cer?-112:-200,64,52,66,cer?'ONLY':SIG[n][0],cer?C.ta-C.ta+C.t:ts-t0,'#fff');aletas(x,-228,142,52,66,cer?'2 HOURS!':SIG[n][1],cer?C.t:ts-t0,n==2?(cer?'#8dff9a':'#ff8a6a'):'#ffe36a')});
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
 const hueco=(a,y,w,h,k,i)=>{const fv=rc(a,y,w,h,20);P(x,fv,k=='p'?'#3b2f52':'#4a4a78',0);En(x,fv,x=>{x.fillStyle='rgba(255,220,140,.28)';x.fillRect(a,y,w,h*.5);if(k=='v'){for(const s of[14,92])pz(x,rc(a+s,y+h-78,52,110,14),'#3f78c8',{lw:6,dx:6,dy:0});if(!o.sin&&i%3!=1){const e=i%2?'sleep':'flat',Y=y+h+34;fig(x,spr(PUEB[i+4],{R:80,e}),a+80,Y+sin(T*2+i)*2,58,i%2?.16+sin(T*1.6)*.05:sin(T*1.3+i)*.05);if(!(i%2))G(x,a+80,y+h-6,{r:.03*sin(T*2)},x=>{pz(x,rc(-44,-26,88,60,4),'#fff8e6',{lw:5,dx:5,dy:4});for(let z=0;z<3;z++)li(x,'#9a93ac',4,x=>{x.moveTo(-32,-12+z*13);x.lineTo(30,-12+z*13)})});else txt(x,'z',a+122,y+40-((T*40+i*20)%40),30,{sw:.25})}}
   });for(let n=0;n<HUE.length;n++){const H=HUE[n];if(H.k==k&&(k=='p'||H.v==i)&&lleno(n)>=1){if(H.y<y+h-30||k=='p'&&0)En(x,fv,x=>huesped(x,C,H,n));else{x.save();x.beginPath();x.rect(a-46,y-80,w+92,h+80);x.clip();huesped(x,C,H,n);x.restore()}}}
   li(x,INK,10,x=>{fv(x)});if(k=='v')li(x,'rgba(255,255,255,.5)',7,x=>{x.moveTo(a+20,y+46);x.lineTo(a+50,y+18)})};
 VEN.forEach((a,i)=>hueco(a,372,160,160,'v',i));
 hueco(850,372,220,398,'p',0);const d=ab*104;for(const q of[-1,1]){const X=q<0?850-d:960+d;pz(x,rc(X,372,110,398,10),'#f4f4fa',{lw:9,dx:10,dy:8});pz(x,rc(X+22,402,66,150,12),'#9fdcf5',{lw:7,dx:8,dy:-8,sh:'rgba(40,60,120,.3)'})}};
const base=x=>{x.lineJoin=x.lineCap='round'};
const cuenta=(x,n,col,k,T,r=0)=>panel(x,960,18-k*300,400,120,.012*sin(T*2.3)+r,x=>{txt(x,String(n),-10,64,86,{fill:col,sw:0,font:'M9'});G(x,148,62,{s:.5},x=>{const f=x=>{x.arc(0,0,60,0,TAU)};P(x,f,col,8);li(x,INK,11,x=>{x.moveTo(-24,-10);x.lineTo(-24,-16);x.moveTo(24,-10);x.lineTo(24,-16);x.arc(0,8,26,.3,PI-.3)})})});
const vagon={carga,cam:q=>q.k=='c'?(q.arg=='sale'?{x:1000,y:530,z:1.03}:{x:1150,y:490,z:1.14}):LLENO,
 mueve(V,C){const s=C.arg;pon(V,C,'in',s=='sale'?262:s=='llena'?265:300,s=='llena'||s=='sale'?165:185);pon(V,C,'de',s=='sale'?1600:s=='llena'?1640:1590,s=='sale'?185:170);if(C.p.k=='c'&&s=='vacio'&&V.in)V.in.oculta=true;if(s=='vacio')for(const k in V)V[k].mira=[k=='in'?.8:-.8,-.25]},
 f0(x,C){const{t,d,T,arg,ts}=C;if(arg=='vacio'){const X=2300*(1-eo(seg(ts,0,.55)));x.save();x.translate(X,Math.sin(T*3)*1.5);coche(x,C,()=>0,{ab:eio(seg(ts,.7,1.05)),g:-X/42});x.restore();return}
  if(arg=='llena'){const n=HUE.length,ini=i=>.25+Math.pow(i/n,.8)*Math.max(.9,d-.85),ll=i=>(t-ini(i))/.42;const te=sin(T*38)*3*seg(t,.5,1);x.save();x.translate(te,0);x.translate(960,800);x.scale(1+.012*sin(T*15),1-.018*abs(sin(T*15)));x.translate(-960,-800);coche(x,C,ll,{ab:1,sin:t>.5});x.restore();
   for(let i=0;i<n;i++){const q=ll(i);if(q<=0||q>=1)continue;const h=HUE[i],L=h.s<.5?-1:1,x0=960+L*(1050+h.s*300),y0=900-h.s*260,X=lerp(x0,h.x,q),Y=lerp(y0,h.y,q)-sin(q*PI)*(230+h.s*170);for(const e of[.07,.14])fig(x,spr(h.c,{R:80,e:'laugh'}),lerp(x0,h.x,q-e),lerp(y0,h.y,q-e)-sin(clamp(q-e)*PI)*(230+h.s*170),h.r*(1.1-e*3),0);fig(x,spr(h.c,{R:80,e:'laugh',...(i%3==0?{tur:h.t}:{})}),X,Y,h.r*1.2,q*TAU*-L)}return}
  // sale
  const q=seg(t,d*.5,d*1.15),X=-q*q*2100;x.save();x.translate(X,0);x.translate(960,800);const r=sin(T*13);x.scale(1+.02*r,1-.022*abs(r));x.translate(-960,-800);coche(x,C,()=>1,{ab:1,sin:1,g:X/42});x.restore();for(let i=0;i<5;i++)polvo(x,1900+X+i*40,800,(T*1.3+i/5)%1,{n:6,R:110,s:30,sem:i+4});},
 f1(x,C){const{t,d,T,arg,ts}=C;if(arg=='vacio')cuenta(x,C.p.k=='c'?280:Math.round(6*seg(ts,.8,1.4)),C.p.k=='c'?'#8dff9a':'#ffe36a',1-back(seg(ts,.1,.4)),T);
  if(arg=='llena'){const n=Math.round(lerp(6,2000,Math.pow(seg(t,.3,d-.25),1.3)));cuenta(x,n,n>280?'#ff7a5a':'#8dff9a',0,T,n>280?sin(T*40)*.012:0);// pajaros de silbido
   const b=C.pos('in');for(let i=0;i<4;i++){const q=(t*1.6-i*.22);if(q>0&&q<1)nota(x,b.x+b.r*.8+q*190,b.y-b.r*.6-q*150+sin(q*9)*22,1.1*(1-q*.3),sin(q*8)*.3,PET[i])}}
  if(arg=='sale'){const k=back(seg(t,.1,.38));panel(x,1060,64-(1-k)*330,470,128,.014*sin(T*2.2),x=>{txt(x,'ON TIME',0,66,82,{fill:'#8dff9a',sw:0})});for(let i=0;i<6;i++){const a=i/6*TAU+T;ch(x,1060+cos(a)*280,130+sin(a)*92,12+14*abs(sin(T*5+i)),a)}}}};

// ======== BICI
const bicicleta=(x,X,Y,s,m,g,c,T)=>G(x,X,Y,{s,sx:m},x=>{const R=92;const ru=a=>{li(x,INK,24,el(a,-R,R-10));li(x,'#5a5568',11,el(a,-R,R-10));for(let i=0;i<5;i++)li(x,'#e6e6f2',4,x=>{const w=g+i*PI/5;x.moveTo(a+cos(w)*(R-18),-R+sin(w)*(R-18));x.lineTo(a-cos(w)*(R-18),-R-sin(w)*(R-18))});P(x,el(a,-R,13),'#cfd0e0',6)};ru(-165);ru(165);
 const tu=(w,...p)=>{const f=x=>p.forEach((q,i)=>x[i?'lineTo':'moveTo'](...q));li(x,INK,w+12,f);li(x,c,w,f)};li(x,INK,8,x=>{x.moveTo(-165,-78);x.lineTo(-20,-72);x.moveTo(-165,-106);x.lineTo(-20,-112)});
 tu(13,[-165,-92],[-20,-92],[112,-222],[-62,-222],[-165,-92]);tu(13,[-20,-92],[-70,-250]);tu(14,[165,-92],[104,-262]);li(x,INK,20,x=>{x.moveTo(60,-292);x.lineTo(104,-266);x.quadraticCurveTo(140,-280,130,-310)});li(x,'#cfd0e0',9,x=>{x.moveTo(60,-292);x.lineTo(104,-266);x.quadraticCurveTo(140,-280,130,-310)});
 pz(x,x=>{x.moveTo(-130,-262);x.quadraticCurveTo(-70,-280,-16,-258);x.quadraticCurveTo(-40,-238,-76,-238);x.quadraticCurveTo(-122,-236,-130,-262);x.closePath()},'#7a4a30',{lw:8});
 pz(x,rc(-300,-212,190,20,8),'#cfd0e0',{lw:7});li(x,INK,8,x=>{x.moveTo(-270,-194);x.lineTo(-170,-95)});
 P(x,el(-20,-92,24),'#cfd0e0',7);for(const q of[0,PI]){const a=-20+cos(g*.7+q)*46,b=-92+sin(g*.7+q)*46;li(x,INK,13,x=>{x.moveTo(-20,-92);x.lineTo(a,b)});pz(x,rc(a-22,b-7,44,15,5),'#ffd24a',{lw:6})}
 P(x,el(182,-232,18,16),'#fff2a0',7);x.globalAlpha=.3;x.fillStyle='#fff2a0';x.beginPath();x.moveTo(196,-240);x.lineTo(360,-290);x.lineTo(360,-170);x.lineTo(196,-224);x.fill()});
/** cosa apilada en la torre: se mece mas cuanto mas alta; cae con rebote a los q segundos */
const ap=(x,C,X0,X,Y,q,f)=>{if(q<=0)return;const h=S0-Y,{T}=C,v=sin(T*3.1),b=v*h*.055+sin(T*6.2+h*.01)*h*.008,k=seg(q,0,.17),y=Y-(1-k)*(1-k)*520,z=q>.17?Math.exp(-(q-.17)*9)*cos((q-.17)*30)*.2:-.1;G(x,X0+X+b,y,{r:v*.05*(1+h*.0006),sx:1+z*.7,sy:1-z},f)};
const nino=(x,C,c,r,e,o={})=>{C.bola(x,{c,x:0,y:-r*.95,r,seq:[e],hat:'-',sem:o.sem||3,mira:o.mira});const b={x:0,y:-r*.95,r};enB(x,b,x=>{if(o.gorra){const w=C.T*14+(o.sem||0);pz(x,x=>{x.moveTo(-.72,-.62);x.bezierCurveTo(-.7,-1.35,.7,-1.35,.72,-.62);x.quadraticCurveTo(0,-.82,-.72,-.62);x.closePath()},o.gorra,{lw:.075,dx:.14,dy:.08,lt:.3});li(x,INK,.1,x=>{x.moveTo(0,-1.16);x.lineTo(0,-1.38)});P(x,el(cos(w)*.27,-1.4,.3*abs(cos(w))+.06,.09),'#ffd24a',.055);P(x,el(-cos(w)*.27,-1.4,.3*abs(cos(w))+.06,.09),'#ff5a7a',.055)}
 if(o.flor){for(let i=0;i<6;i++)P(x,el(.55+cos(i*1.05+C.T)*.2,-.78+sin(i*1.05+C.T)*.2,.15),'#ff5fa8',.05);P(x,el(.55,-.78,.13),'#ffd24a',.05);for(const q of[-1,1]){const s=sin(C.T*7)*.06;li(x,INK,.05,x=>{x.moveTo(q*1.02,.1);x.lineTo(q*1.04+s,.3)});P(x,el(q*1.04+s,.36,.1),'#ffd24a',.05)}}
 if(o.abuela){const f=x=>{x.moveTo(-1.02,.0);x.bezierCurveTo(-1.2,-1.35,1.2,-1.35,1.02,0);x.bezierCurveTo(.86,-.5,.4,-.68,0,-.66);x.bezierCurveTo(-.4,-.68,-.86,-.5,-1.02,0);x.closePath()};pz(x,f,'#e9e4f4',{lw:.07,dx:.12,dy:.1});pz(x,el(0,-1.16,.3,.26),'#e9e4f4',{lw:.07,dx:.1,dy:.07});for(const q of[-1,1]){li(x,INK,.11,el(q*.33,-.02,.3));li(x,'#ffd24a',.055,el(q*.33,-.02,.3))}pz(x,x=>{x.moveTo(-1.2,.45);x.quadraticCurveTo(0,1.16,1.2,.45);x.lineTo(1.2,1.1);x.quadraticCurveTo(0,1.4,-1.2,1.1);x.closePath()},'#b04ad8',{lw:.06,dx:.1,dy:.08})}})};
const perro=(x,X,Y,s,C,o={})=>G(x,X,Y,{s,r:o.r||0,sx:1+(o.q||0)*.16,sy:1-(o.q||0)*.24},x=>{const T=C.T,f=o.feliz||0;li(x,INK,30,x=>{x.moveTo(40,-20);x.quadraticCurveTo(86,-30,82+sin(T*19)*20*(.3+f),-78)});li(x,'#d99a52',17,x=>{x.moveTo(40,-20);x.quadraticCurveTo(86,-30,82+sin(T*19)*20*(.3+f),-78)});
 pz(x,x=>{x.moveTo(-46,0);x.bezierCurveTo(-60,-90,60,-90,46,0);x.closePath()},'#d99a52',{lw:7});P(x,el(0,-20,22,24),'#fff0d8',0);for(const q of[-1,1])pz(x,rc(q*26-15,-16,30,18,9),'#fff0d8',{lw:6,dx:4,dy:3});
 x.translate(0,-98);pz(x,el(0,0,58,50),'#d99a52',{lw:8});for(const q of[-1,1])G(x,q*44,-28,{r:q*(-.35-f*.5-sin(T*9)*.1*f)},x=>pz(x,x=>{x.moveTo(-q*12,-12);x.quadraticCurveTo(q*40,-16,q*30,40);x.quadraticCurveTo(q*4,44,-q*12,-12);x.closePath()},'#8a5228',{lw:7,dx:6,dy:4}));P(x,el(0,20,30,23),'#fff0d8',0);
 for(const q of[-1,1])if(f>.4)li(x,INK,8,x=>{x.moveTo(q*24-12,-4);x.quadraticCurveTo(q*24,-20,q*24+12,-4)});else{P(x,el(q*24,-8,10,12),INK,0);P(x,el(q*24-3,-13,4),'#fff',0)}if(f>.2)P(x,x=>{x.moveTo(-11,26);x.lineTo(11,26);x.quadraticCurveTo(13,56,0,57);x.quadraticCurveTo(-13,56,-11,26);x.closePath()},'#ff7a98',6);P(x,el(0,9,13,9),INK,0);li(x,INK,6,x=>{x.moveTo(-16,25);x.quadraticCurveTo(-7,32,0,24);x.quadraticCurveTo(7,32,16,25)})});
const nevera=(x,C,ab)=>{const w=158,h=262;for(const q of[-1,1])pz(x,rc(q*52-14,-12,28,14,4),'#6a6a80',{lw:6});pz(x,rc(-w/2,-h-6,w,h,18),'#dff3f4',{lw:9,dx:16,dy:10});li(x,INK,7,x=>{x.moveTo(-w/2,-176);x.lineTo(w/2,-176)});
 if(ab>.02){P(x,rc(-w/2+12,-164,w-24,146,10),'#fff4c0',6);const s=sin(C.T*9)*3;pz(x,rc(-52,-76+s,34,56,7),'#fff',{lw:6,dx:6,dy:4});P(x,rc(-52,-58+s,34,16,0),'#4aa8f0',4);pz(x,po(-4,-24,58,-24,58,-58),'#ffc92e',{lw:6,dx:6,dy:4});P(x,el(40,-36,6),'#e89a1a',0);li(x,INK,6,x=>{x.moveTo(-w/2+12,-92);x.lineTo(w/2-12,-92)});for(const[a,c]of[[-38,'#e8453c'],[-4,'#ff9a2a'],[30,'#3fae4e']])pz(x,el(a,-112,17),c,{lw:5,dx:5,dy:4})}
 const d=1-ab*1.55,D=x=>{pz(x,rc(0,-168,w*Math.max(.1,abs(d))*Math.sign(d||1),160,12),'#eefcfc',{lw:8,dx:10,dy:8})};G(x,w/2,0,{sx:-1},x=>{D(x);li(x,INK,13,x=>{x.moveTo((w-26)*d,-140);x.lineTo((w-26)*d,-96)})});li(x,INK,13,x=>{x.moveTo(-50,-236);x.lineTo(-50,-202)});
 cara(x,8,-226,62,['happy'],C,{mod:{o:0,mw:.001,m:0}})};
const puerta=(x,C,ab)=>{const w=170,h=318;pz(x,rc(-w/2-16,-h-16,w+32,h+14,10),'#fff3dc',{lw:9,dx:10,dy:8});P(x,rc(-w/2,-h,w,h,4),'#4a3a66',6);if(ab>.05)En(x,rc(-w/2,-h,w,h,4),x=>{x.fillStyle=gr(x,0,-130,10,190,'#ffe9a0','#ff9a4a');x.fillRect(-100,-h,200,h);perro(x,-14,6,1.15,C,{feliz:1,q:.3*abs(sin(C.T*9))})});
 G(x,w/2,0,{sx:Math.max(.16,1-ab*.95)},x=>{pz(x,rc(-w,-h,w,h,4),'#1f9fd8',{lw:8,dx:12,dy:8,lt:.25});for(const[a,b,c,d]of[[-w+24,-h+28,52,110],[-76,-h+28,52,110],[-w+24,-h+168,52,120],[-76,-h+168,52,120]])pz(x,rc(a,b,c,d,8),'#35b8ee',{lw:6,dx:7,dy:-5});P(x,el(-w+14,-150,11),'#ffd24a',6)});if(ab<.3){G(x,0,-h+96,{r:sin(C.T*8)*.12},x=>{for(let i=0;i<9;i++)P(x,el(cos(i*.7)*32,sin(i*.7)*32,13),i%2?'#ff9a1e':'#ffd23a',4)})}};
const bici={cam:q=>q.p.l.sp=='nl'&&q.arg=='nl'?{x:960,y:575,z:1.1}:q.arg=='in'&&q.k=='c'?{x:720,y:560,z:1.15}:{x:975,y:525,z:1.03},
 _X(C){const q=eo(seg(C.ts,0,.55));return C.arg=='in'?lerp(2500,1160,q)+sin(C.T*1.3)*26:lerp(-620,760,q)+sin(C.T*1.3)*26},
 mueve(V,C){const X=bici._X(C),{T}=C,IN=C.arg=='in',k=IN?'in':'nl',r=IN?108:132,Y=IN?574:578,h=S0-Y,v=sin(T*3.1);pon(V,C,IN?'nl':'in',IN?285:1500,IN?165:185);const b=V[k];if(!b)return;b.r=r;b.x=X+(IN?36:-56)*1.0+v*h*.055;b.y=Y-r*.95+abs(sin(T*9))*-5;b.rot=v*.06;if(C.p.l.sp==k)b.hat=b.hat;V[IN?'nl':'in']&&(V[IN?'nl':'in'].mira=[IN?.9:-.9,-.35])},
 f0(x,C){const X=bici._X(C),{T,t}=C,IN=C.arg=='in',s=1.12,m=IN?-1:1,g=T*9*m*m;sombra(x,X,S0+4,290*s,24);for(let i=0;i<6;i++){const z=((T*1.9+i/6)%1),a=X-m*(250+z*420);li(x,`rgba(255,255,255,${.75*(1-z)})`,8,x=>{x.moveTo(a,700+i*26);x.lineTo(a-m*(130-60*z),700+i*26)})}
  const nx=C.p.k=='c';
  if(IN){const D=pal(C,/door/i,.8),W=pal(C,/wife/i,.2),q0=nx?9:0;ap(x,C,X,350,618,q0||D+.05,x=>{x.scale(.84,.84);puerta(x,C,eio(seg(q0||D,.35,.6))*(.8+.2*sin(T*5)))})
  ;ap(x,C,X,212,620,q0||W+.05,x=>nino(x,C,'in',80,'love',{flor:1,mira:[-.5,.1],sem:5}))}
  else{const q0=nx?9:0;ap(x,C,X,-262,622,q0||pal(C,/fridge/i,.6)+.05,x=>nevera(x,C,eio(seg(q0||pal(C,/fridge/i,.6),.3,.55))))}
  bicicleta(x,X,S0,s,m,g,IN?'#ff8a1e':'#1f6fd0',T);polvo(x,X-m*190*s,S0-6,(T*2)%1,{n:5,R:80,s:20,sem:3,abre:2.2})},
 f1(x,C){const X=bici._X(C),{T,t}=C,IN=C.arg=='in',q0=C.p.k=='c'?9:0;
  if(IN){const K=pal(C,/kids/i,.4),A=pal(C,/grand/i,.6);ap(x,C,X,-140,520,q0||K+.05,x=>nino(x,C,'in',52,'laugh',{gorra:'#19b5a8',sem:2,mira:[-.8,0]}));ap(x,C,X,216,490,q0||K-.12,x=>nino(x,C,'in',50,'happy',{gorra:'#ff3d8b',sem:7,mira:[-.6,.3]}));ap(x,C,X,218,402,q0||K-.28,x=>nino(x,C,'in',44,'laugh',{gorra:'#8a3df0',sem:11}));
   ap(x,C,X,30,290,q0||A+.05,x=>{nino(x,C,'in',78,'smug',{abuela:1,sem:13,mira:[-.4,.4]});for(const q of[-1,1])G(x,q*46-4,-26,{r:q*(.5+.25*sin(T*12+q))},x=>{li(x,INK,11,x=>{x.moveTo(0,10);x.lineTo(0,-64)});li(x,'#d9d9ea',5,x=>{x.moveTo(0,10);x.lineTo(0,-64)})});pz(x,rc(-38,-26,76,44+8*sin(T*2),8),'#ff6a8a',{lw:6});for(let i=0;i<3;i++)li(x,'#ffd24a',6,x=>{x.moveTo(-32,-14+i*12);x.lineTo(32,-14+i*12)})})}
  else{const K=pal(C,/kids/i,.35);ap(x,C,X,150,520,q0||K+.05,x=>nino(x,C,'nl',58,'laugh',{gorra:'#ff8a1e',sem:2,mira:[.8,0]}));ap(x,C,X,-232,354,q0||Math.min(K-.1,9),x=>{});ap(x,C,X,-60,200+118,0,x=>{});
   const F=q0||pal(C,/fridge/i,.6)-.06;const ky=F>.05?350:622;ap(x,C,X,-262,ky,q0||K-.12,x=>nino(x,C,'nl',58,'happy',{gorra:'#ff5a7a',sem:8,mira:[.5,.2]}))}
  // timbre
  const b=(T*.9)%1;if(b<.35)for(let i=0;i<3;i++)li(x,'#fff',7,x=>{const a=(IN?-1:1)*(105+i*26);x.arc(X+(IN?-1:1)*95,S0-325,40+i*24+b*60,IN?PI*.85:-.55,IN?PI*1.3:.25)})}};

// ======== VACA
const vaca=(x,X,Y,s,C,o={})=>G(x,X,Y,{s,r:o.r||0,sx:o.sx||1,sy:o.sy||1},x=>{const{T}=C,v=o.v||0,w=sin(T*13)*v;// cola
 const col=x=>{x.moveTo(158,-205);x.quadraticCurveTo(206+v*40,-190-v*40,190+sin(T*3)*26+v*70,-96-v*150+w*20)};li(x,INK,22,col);li(x,'#fff',11,col);P(x,el(190+sin(T*3)*26+v*70,-88-v*152+w*20,15,24,-.4),'#5a3a2c',7);
 for(const[a,d]of[[-92,0],[-34,8],[88,0],[140,8]]){const h=o.baila?Math.max(0,sin(T*FR/2*2+a))*26:0;pz(x,rc(a-19,-96-h,38,98,10),d?'#dcd6e6':'#fff',{lw:8,dx:8,dy:0});pz(x,rc(a-21,-22-h,42,24,7),'#5a4a58',{lw:7,dx:7,dy:0})}
 pz(x,el(36,-84,36,24),'#ffb0bd',{lw:7});const cu=rc(-140,-252,312,176,76);pz(x,cu,'#fff',{lw:9,dx:10,dy:18});En(x,cu,x=>{for(const[a,b,r,q]of[[70,-226,74,46],[150,-120,50,44],[-34,-112,46,30],[-110,-236,40,34]])P(x,el(a,b,r,q,.3),'#a8622e',0);x.fillStyle=SH;x.fillRect(-150,-98,340,40)});P(x,cu,null,9);
 // cabeza
 const ma=o.mira||0;G(x,-128+ma*16,-262+sin(T*2.4)*5,{r:(o.cab||0)+sin(T*1.3)*.04+w*.05},x=>{for(const q of[-1,1]){G(x,q*62,-34,{r:q*(.25+.12*sin(T*2.6+q))+v*(-.5+w*.3)},x=>pz(x,x=>{x.moveTo(0,-14);x.bezierCurveTo(q*50,-34,q*88,-6,q*78,18);x.bezierCurveTo(q*48,28,q*16,24,0,14);x.closePath()},q<0?'#a8622e':'#fff',{lw:8,dx:6,dy:8}));pz(x,x=>{x.moveTo(q*24,-64);x.quadraticCurveTo(q*34,-104,q*62,-108);x.quadraticCurveTo(q*64,-78,q*50,-54);x.closePath()},'#f0dfae',{lw:7,dx:5,dy:3})}
  const f=x=>{x.moveTo(-64,-50);x.bezierCurveTo(-50,-84,50,-84,64,-50);x.bezierCurveTo(78,10,62,60,0,64);x.bezierCurveTo(-62,60,-78,10,-64,-50);x.closePath()};pz(x,f,'#fff',{lw:9});En(x,f,x=>P(x,el(-52,-34,48,58,.3),'#a8622e',0));P(x,f,null,9);cara(x,0,-18,104,o.e||['flat'],C,{sem:4,piel:'#a8622e',mira:[ma,o.my||0],mod:{o:0,mw:.001,m:0}});
  const mx=sin(T*5)*9,my=abs(cos(T*5))*6;pz(x,el(mx*.3,48,64,38),'#ffc0c6',{lw:8,dx:8,dy:8});for(const q of[-1,1])P(x,el(q*24+mx*.3,36,8,11,q*.3),'#8a3a50',0);li(x,INK,7,x=>{x.moveTo(-28+mx,60);x.quadraticCurveTo(mx,70+my,28+mx,58)});
  // flor en la boca
  li(x,INK,12,x=>{x.moveTo(26+mx,60);x.quadraticCurveTo(64+mx,70,88+mx,52+my)});li(x,'#3fae4e',6,x=>{x.moveTo(26+mx,60);x.quadraticCurveTo(64+mx,70,88+mx,52+my)});for(let i=0;i<5;i++)P(x,el(92+mx+cos(i*1.26)*12,48+my+sin(i*1.26)*12,10),'#fff',5);P(x,el(92+mx,48+my,8),'#ffd23a',4);if(o.tur){x.translate(0,0);x.scale(72,72);turb(x,o.tur)}});
 // cencerro
 li(x,INK,30,x=>{x.moveTo(-176,-196);x.quadraticCurveTo(-128,-168,-78,-198)});li(x,'#d23a50',17,x=>{x.moveTo(-176,-196);x.quadraticCurveTo(-128,-168,-78,-198)});G(x,-126,-178,{r:sin(T*(o.baila||v?11:3))*(o.baila||v?.45:.14)},x=>{P(x,el(0,58,10),'#8a5a10',6);pz(x,x=>{x.moveTo(-18,0);x.lineTo(18,0);x.lineTo(32,54);x.quadraticCurveTo(0,64,-32,54);x.closePath()},'#ffc53a',{lw:8,lt:.4})})});
const mariposa=(x,X,Y,s,T,c)=>G(x,X,Y,{s,r:.2*sin(T*2)},x=>{const f=.3+.7*abs(sin(T*15));for(const q of[-1,1])G(x,0,0,{sx:f*q},x=>{pz(x,x=>{x.moveTo(3,0);x.bezierCurveTo(10,-46,60,-44,46,-8);x.bezierCurveTo(44,0,20,4,3,0);x.closePath()},c,{lw:6,dx:5,dy:4});pz(x,el(22,16,17,14,.4),'#ffe04a',{lw:6,dx:4,dy:3})});P(x,el(0,3,5,20),INK,0)});
const brisa=(x,C,n,v,al)=>{const r=rnd(5),{T}=C;for(let i=0;i<n;i++){const Y=130+r()*690,L=260+r()*380,X=2300-((T*v*(.7+.6*r())+r()*3000)%3000),h=18+r()*26;x.save();x.globalAlpha*=al*(.5+.5*r());li(x,'#fff',5+r()*5,x=>{for(let k=0;k<=12;k++){const a=X+k/12*L,b=Y+sin(k*.55+T*3+i)*h*(k/12);x[k?'lineTo':'moveTo'](a,b)}if(i%3==0)x.arc(X+L,Y-22,24,PI/2,-PI*.9,true)});x.restore()}};
const SOLA=C=>C.pos('ch');
const vacaE={cam:q=>q.k=='w'?{x:960,y:560,z:1.06}:null,mueve(V,C){if(C.p.k=='w'){pon(V,C,'ch',430,200);pon(V,C,'in',1500,205)}},f0(x,C){const{T,t,d,u}=C,en=1-back(seg(C.ts,0,.35)),q=eio(seg(u,.38,.46))-eio(seg(u,.72,.8))*.5;sombra(x,965,808,190,24);vaca(x,960,806+en*0,1.28,C,{sy:Math.max(.05,1-en)*(1+.012*sin(T*2.4)),e:u>.72?['flat','love']:['flat'],mira:lerp(-.9,.9,q),my:.1,cab:lerp(-.05,.07,q)});
  const r=rnd(8);for(let i=0;i<4;i++){const a=T*(.7+.2*i)+i*2;mariposa(x,1060+cos(a)*(120+50*i),330+sin(a*1.7)*70+i*16,.7+.12*i,T+i,['#ff8ac0','#7ac8ff','#ffb04a','#b08aff'][i])}
  // campanilla
  for(let i=0;i<2;i++){const z=(T*.8+i*.5)%1;nota(x,1060+z*90,470-z*150+sin(z*8)*14,.8*(1-z*.4),sin(z*8)*.2,'#fff')}},
  f1(x,C){petalos(x,C.T,10,3,{v:60,vx:80,s0:6,s1:10,cols:['#fff','#fff6c0']})}};
const viento2={cam:q=>({x:960,y:545,z:1}),mueve(V,C){const k=eio(seg(C.t,.1,.8));pon(V,C,'ch',430,195);pon(V,C,'in',1480,215);if(V.ch){V.ch.rot-=.16*k+sin(C.T*17)*.02*k;V.ch.x+=30}if(V.in)V.in.rot-=.03},
 f0(x,C){const{T,t,u}=C,k=eio(seg(t,0,.9));rayos(x,1480,620,900,14,T*.5,'255,214,110',.75*k);brisa(x,C,16,2600,.8*k);sombra(x,955,808,190,24);vaca(x,955-seg(u,.4,1)*26,806,1.28,C,{v:k,r:-.06*k+sin(T*15)*.008*k,e:['flat','shock'],mira:.9,cab:-.08*k});},
 f1(x,C){const{T,t,u}=C,k=eio(seg(t,0,.9)),b=C.pos('in');petalos(x,T,Math.round(20+50*u),9,{v:150,vx:-1500,s0:9,s1:19});brisa(x,C,5,3600,.6*k);
  for(let i=0;i<7;i++){const a=i*.9+T*.7,z=abs(sin(T*4+i*1.7));ch(x,b.x+cos(a)*b.r*1.5,b.y-40+sin(a)*b.r*1.4,26*z*k,a)}
  for(let i=0;i<3;i++){const z=(T*1.1+i/3)%1;nota(x,1900-z*1500,260+i*70+sin(z*9+i)*60,1.1,sin(z*9)*.3,PET[i])}}};

// ======== NUMERO MUSICAL
const TEMA={1:['#ff3d8b','255,90,170','#ffd24a'],2:['#10b8b0','70,240,230','#ffd24a'],3:['#ff8a1e','255,180,60','#ff3d8b'],4:['#8a3df0','180,110,255','#ffd24a'],5:['#e8254d','255,210,80','#ffd24a'],fin:['#e8254d','255,210,80','#ffd24a']};
const BAIL=['th','br','ke','jm','id','se','vn','gh','co','kr'],NB=30;
/** sitio del bailarin i en el cuadro a: x, pies y, radio, giro, delante */
const FORMA=(a,i,C)=>{const{T}=C,L=lado(T),H=bote(T);
 if(a=='2'){const k=Math.floor(i/2)%5,f=Math.floor(i/10),s=i%2?1:-1,w=Math.pow(Math.max(0,sin(T*FR/2-k*.75+f*.5)),2);return{x:960+s*(300+k*135-f*26),y:800-k*26-f*96-w*58,r:70-f*12-k*1.5,rot:s*.16*sin(T*FR/2-k*.7),z:-f*10-k}}
 if(a=='3'){const d=i<10;if(d){const g=i/10*TAU+T*1.9,s=sin(g);return{x:960+cos(g)*530,y:824+s*66-H*14,r:50+s*6,rot:cos(g)*.18,z:s>.2?5:-5+s,f:s>.2}}const g=(i-10)/20*TAU-T*1.05,s=sin(g);return{x:960+cos(g)*880,y:545+s*92-bote(T,i)*26,r:52+s*12,rot:-cos(g)*.2,z:-20+s}}
 if(a=='4'){const s=i%2?1:-1,j=Math.floor(i/2);let f=0,c=j;for(const n of[5,4,3,2,1]){if(c<n)break;c-=n;f++}const n=5-f,r=56,b=sin(T*FR/2)*(.03+.012*f);return{x:960+s*560+(c-(n-1)/2)*r*2.04+b*f*90,y:800-f*r*1.72-H*4*(f+1),r,rot:b*2+(f==4?sin(T*9)*.3:0),z:-f,s,fi:f}}
 if(a=='5'||a=='fin'){const f=Math.floor(i/10),c=i%10,s=f%2?-1:1,w=f==2?Math.max(0,sin(T*FR/2-c*.6)):0;return{x:960+(c-4.5)*(196-f*13)+s*L*46,y:715-f*112-H*(f==1?34:12)-w*60,r:70-f*9,rot:s*L*.2,z:-f*10}}
 const f=i<8?0:i<19?1:2,c=f==0?i:f==1?i-8:i-19,n=[8,11,11][f],s=f%2?-1:1;let X=f==0?960+(c<4?-1:1)*(345+(c%4)*150):960+(c-(n-1)/2)*(f==1?172:158);return{x:X+s*L*(44-f*9),y:[812,690,585][f]-H*(20-f*4),r:[72,62,50][f],rot:s*L*.19,z:-f*10}};
const cuadros=C=>{const P=C.e.pl.filter(p=>p.an.some(a=>a.n=='baile'));return{ant:C.prev}};
const bailarines=(x,C,del)=>{const{T,ta,ts,arg,t}=C,{ant}=cuadros(C),te=TEMA[arg],L=[];
 for(let i=0;i<NB;i++){const f=FORMA(arg,i,C);let y=f.y,X=f.x,ap=1;
  if(arg=='1'){const q=ts-(.12+((i*7)%NB)*.03);ap=seg(q,0,.3);if(q<=0)continue;y-=sin(clamp(q/.34)*PI)*130;f.q=q}
  else if(ta<.42&&C.T-C.ta>0){const ord={1:'1',2:'1',3:'2',4:'3',5:'4',fin:'5'}[arg],g=FORMA(ord,i,C),q=eio(seg(ta,i*.004,.3+i*.004));X=lerp(g.x,X,q);y=lerp(g.y,y,q)-sin(q*PI)*120;f.r=lerp(g.r,f.r,q);f.rot+=q*TAU*(i%2?1:-1)}
  L.push({...f,x:X,y,i,ap})}
 L.sort((a,b)=>a.z-b.z);for(const b of L){if(!!b.f!=!!del)continue;const c=BAIL[b.i%BAIL.length],h=bote(T),e=arg=='fin'?(C.u<.5?'dead':'laugh'):(Math.floor(T*FR/PI/2)+b.i)%4?'laugh':'love',s=spr(c,{R:110,e,tur:te[0],ri:te[2],kur:te[0],gar:1}),k=back(b.ap);
  sombra(x,b.x,(del?S0-4:b.y)+4+(del?0:h*10),b.r*.95*k,b.r*.15,.25);
  // pañuelo al viento
  const q=b.i%2?1:-1,A=[b.x+q*b.r*.7,b.y-b.r*1.45],cinta=x=>{x.moveTo(...A);for(let n=1;n<=6;n++)x.lineTo(A[0]+q*n*b.r*.2,A[1]-b.r*.1*n+sin(T*9-n*.9+b.i)*b.r*.07*n)};if(arg!='fin'&&b.ap>=1){li(x,INK,b.r*.27,cinta);li(x,te[2],b.r*.16,cinta)}
  fig(x,s,b.x,b.y,b.r*k,b.rot,1.05-.1*h,.93+.13*h);
  if(arg=='4'&&b.ap>=1){// palos que chocan
   const g=.55+.5*abs(cos(T*FR+PH));for(const s of[-1,1])G(x,b.x+s*b.r*.95,b.y-b.r*.8,{r:-s*g+s*.9},x=>{li(x,INK,15,x=>{x.moveTo(0,16);x.lineTo(0,-62)});li(x,'#ffd24a',8,x=>{x.moveTo(0,16);x.lineTo(0,-62)});li(x,'#ff3d8b',8,x=>{x.moveTo(0,-34);x.lineTo(0,-44)})});if(g<.68&&b.i%3==Math.floor(T*FR/PI)%3)ch(x,b.x,b.y-b.r*1.9,26,T*3)}
  if(b.q!=null&&b.q<.5)polvo(x,b.x,b.y,b.q/.5,{n:6,R:b.r*1.5,s:b.r*.34,sem:b.i+2,col:'#ffe9b0'})}};
const fuegos=(x,T,n,sem)=>{for(let i=0;i<n;i++){const z=T*.95+i/n,k=Math.floor(z),q=z-k,r=rnd(k*17+i*5+sem),X=180+r()*1560,Y=70+r()*210,c=[...PET,'#6ae0ff','#9aff8a'][Math.floor(r()*7)],R=(120+r()*90)*eo(q);x.save();x.globalAlpha*=clamp((1-q)*1.8);for(let j=0;j<16;j++){const a=j/16*TAU+i,X1=X+cos(a)*R,Y1=Y+sin(a)*R+q*q*40;li(x,INK,11*(1-q*.6),x=>{x.moveTo(X+cos(a)*R*.55,Y+sin(a)*R*.55);x.lineTo(X1,Y1)});li(x,c,6*(1-q*.6),x=>{x.moveTo(X+cos(a)*R*.55,Y+sin(a)*R*.55);x.lineTo(X1,Y1)})}x.restore()}};
let HAYB={};const hayGorro=n=>HAYB[n]??=(()=>{const cv=createCanvas(300,300),q=cv.getContext('2d');q.translate(150,200);GORRO(q,n,'zz',80,0);const d=q.getImageData(0,0,300,300).data;for(let i=3;i<d.length;i+=4)if(d[i])return true;return false})();
const baile={carga,cam:q=>q.arg=='fin'?{x:600,y:575,z:1.42}:q.arg=='5'?{x:960,y:560,z:1.05}:q.arg=='3'?{x:960,y:540,z:1.03}:LLENO,
 mueve(V,C){const{T,arg,u,ta,t}=C,i=V.in,c=V.ch;if(!i||!c)return;const L=lado(T);
  if(arg=='5'){pon(V,C,'in',985+L*40,205);pon(V,C,'ch',560+L*40*seg(u,.45,.7),185);i.rot+=L*.16;c.rot+=L*.16*seg(u,.45,.7)}else if(arg=='fin'){pon(V,C,'ch',470,180);pon(V,C,'in',930,180);if(u<.5){c.rot+=sin(T*8)*.03}else c.rot+=L*.14}
  else{pon(V,C,'in',960,arg=='3'?185:arg=='2'?225:215,arg=='3'?-64:0);pon(V,C,'ch',205,140);if(arg!='3')i.rot+=L*.14;c.mira=[.9,-.2]}
  i.hat='baile'+(arg=='fin'?5:arg);i.skin='baile';i._a=arg;if(arg=='fin'||arg=='5'&&u>.55){c.skin='baile';c._a=arg;c._t=1}
  if(C.ta<.3&&arg!='fin'){const q=seg(C.ta,0,.3);i.sx*=abs(cos(q*PI*3))*.85+.15}},
 bola(x,q,C){const te=TEMA[q._a]||TEMA[1],g=q.hat;const K={1:'#b81f3c',2:'#2b2f6e',3:'#ff6fb0',4:'#e0a012',5:'#14964a',fin:'#14964a'}[q._a];viste(x,q,{cuerpo:x=>{if(q._t){kurta(x,te[0],te[2]);guirnalda(x)}else kurta(x,K)},gorro:(x,r)=>{if(!q._t&&hayGorro(g))GORRO(x,g,q.c,r,q.t);else{x.scale(r,r);turb(x,te[0],te[2],sin(q.t*6)*.08)}}})},
 f0(x,C){const{T,t,ta,ts,arg,u}=C,te=TEMA[arg],k=arg=='1'?eo(seg(ts,0,.2)):1;noche(x,'#2c0c66',.64*k);
  const cx=arg=='5'?985:arg=='fin'?700:960;rayos(x,cx,590,1500,18,T*.55,te[1],.62*k);
  const CF=['255,90,170','90,220,255','255,210,80','170,110,255','110,255,160'];for(let i=0;i<6;i++){const a=130+i*332,m=sin(T*1.85+i*1.3);foco(x,a,a+m*330,700+(i%2)*70,150,CF[(i+Object.keys(TEMA).indexOf(arg))%5],.5*k)}foco(x,cx,cx,S0+4,330,'255,245,200',.55*k);
  if(arg=='4'||arg=='5'||arg=='3')fuegos(x,T,arg=='5'?6:4,3);
  if(arg=='5'){const h=bote(T);for(const s of[-1,1]){const X=960+s*870;for(let i=0;i<14;i++){const z=(T*1.5+i/14)%1,g=(i%5-2)*.16;petalo(x,X+g*z*420-s*z*90,840-sin(z*PI*.62)*520,15*(1-z*.3),z*9+i,T*5+i,PET[i%5])}}}
  bailarines(x,C,false);if(arg=='5'){sombra(x,1620,846,190,24);vaca(x,1610+lado(T)*30,850-bote(T)*34,1.12,C,{baila:1,e:['laugh'],tur:te[0],r:lado(T)*.1,mira:-.5})}
  if(ta<.45&&arg!='fin'){const q=seg(ta,0,.45);for(let i=0;i<12;i++){const a=i/12*TAU;ch(x,cx+cos(a)*(140+420*eo(q)),600+sin(a)*(140+300*eo(q)),70*(1-q),a+q*3,i%2?'#fff':te[2])}}},
 f1(x,C){const{T,ta,arg,u,t,d}=C,te=TEMA[arg];bailarines(x,C,true);
  if(ta<.24&&arg!='fin'){const b=C.pos('in');polvo(x,b.x,b.y+60,seg(ta,0,.24),{n:12,R:290,s:80,sem:4,abre:TAU,col:te[2],lw:8})}
  if(arg=='5'){const q=(u-.55)*d/.4,b=C.pos('ch');if(q>0&&q<1)polvo(x,b.x,b.y-60,q,{n:11,R:240,s:66,sem:6,abre:TAU,col:te[2],lw:8})}
  petalos(x,T,arg=='5'?60:arg=='fin'?30:42,21,{v:230,vx:-50,s0:9,s1:19});for(let i=0;i<5;i++){const z=(T*.7+i/5)%1;nota(x,(i%2?1:-1)*(300+i*110)+960+sin(z*7+i)*40,420-z*330,(1.1+.1*i)*sin(z*PI),sin(z*8+i)*.3,PET[i])}},
 fs(x,C){const{ta,arg}=C;if(ta<.16&&arg!='fin'){x.fillStyle=`rgba(255,250,225,${.7*(1-ta/.16)})`;x.fillRect(-60,-60,2040,1200)}}};

// ======== BODA
const luzBoda=(x,T)=>{for(let j=0;j<3;j++){const y=40+j*58,f=x=>{for(let i=0;i<=6;i++){const a=-120+i*360;if(i)x.quadraticCurveTo(a-180,y+150+12*sin(T+i+j),a,y);else x.moveTo(a,y)}};li(x,'rgba(30,8,50,.8)',4,f);for(let i=0;i<6;i++)for(let k=1;k<9;k++){const u=k/9,a=-120+(i+u)*360,b=y+(150+12*sin(T+i+1+j))*2*u*(1-u),z=.55+.45*sin(T*5+i*3+k*2+j);x.fillStyle=`rgba(255,${190+40*(k%2)},90,${.28*z})`;x.beginPath();x.arc(a,b+8,19,0,TAU);x.fill();x.fillStyle=`rgba(255,246,190,${.5+.5*z})`;x.beginPath();x.arc(a,b+8,6,0,TAU);x.fill()}}};
const flashes=(x,T,n)=>{for(let i=0;i<n;i++){const z=T*2.3+i*.37,k=Math.floor(z),q=z-k,r=rnd(k*13+i*7),s=sin(clamp(q*2.2)*PI);if(s>.05){const X=r()*1920,Y=330+r()*300;halo(x,X,Y,90*s,'255,255,255',.8);ch(x,X,Y,34*s,0,'#fff',4)}}};
const situa=(V,C,m)=>{for(const k in m)pon(V,C,k,m[k][0],m[k][1])},BODA1={de:[215,145],es:[565,150],in:[950,172],it:[1340,150],gb:[1700,145]};
const invitados={carga,mueve(V,C){situa(V,C,BODA1)},cam:q=>q.k=='c'?{x:960,y:585,z:1.32}:{x:960,y:545,z:1},
 f0(x,C){const{T,ts}=C;luzBoda(x,T);multitud(x,C,{filas:10,r0:12,k:1.23,y0:300,y1:800,ent:C.ts<1?ts*1.5:null});flashes(x,T,7)},
 f1(x,C){petalos(x,C.T,18,31,{v:150,s0:8,s1:15})}};
// ---- novio: todos van de novio
const NOV=[[950,-.1],[395,.34],[1535,.58],[672,.8],[1228,1.0],[125,1.16],[1795,1.28]];
const novio={carga,cam:()=>({x:960,y:545,z:1}),mueve(V,C){situa(V,C,{...BODA1,in:[950,158]});for(const k in V)V[k].mira=[sin(C.T*5+k.charCodeAt(0))*.9,-.9]},
 f0(x,C){const{T,t,d}=C,K=d/2.1;luzBoda(x,T);multitud(x,C,{filas:10,r0:12,k:1.23,y0:300,y1:800});noche(x,'#1c0a3c',.3);
  NOV.forEach(([X,a],i)=>{const q=t-Math.max(.05,a+.12)*K;if(q<=0)return;const k=back(seg(q,0,.28)),y=lerp(650,i==0?372:440+(i%2)*26,k)-bote(T,i*.5)*16,r=i==0?74:66,s=spr(PUEB[(i*5+2)%PUEB.length],{R:110,e:i%2?'smug':'love',tur:'#ffb21e',ri:'#e8254d',kur:'#d81f48',gar:1,novio:1});foco(x,X+(i%2?120:-120),X,y+6,110,'255,236,170',.55*k);
   // tarima de bolas que lo lleva en alto
   for(const g of[-1,0,1])fig(x,spr(PUEB[(i*3+g+5)%PUEB.length],{R:70,e:'laugh',tur:'#8a3df0',kur:'#ff3d8b'}),X+g*58,y+92+abs(g)*6,42,g*.1);
   fig(x,s,X,y,r,sin(T*4+i)*.08,1,.95+.08*bote(T,i*.5));
   G(x,X,y-r*2.75,{r:-.05+.05*sin(T*5+i),s:back(seg(q,.1,.34))*.98+.001},x=>{const f=x=>{x.roundRect(-104,-34,208,66,16)};pz(x,x=>{x.moveTo(-16,26);x.lineTo(16,26);x.lineTo(0,54);x.closePath()},'#ff3d8b',{lw:7});pz(x,f,'#ff3d8b',{lw:8,dx:0,dy:9,lt:.3});txt(x,'GROOM',0,0,46,{sw:.18,sombra:false})})});flashes(x,T,5)},
 f1(x,C){petalos(x,C.T,14,31,{v:150,s0:8,s1:14})}};
// ---- bombilla y perro
const bombi=(x,X,Y,s,luz,g,C)=>{li(x,INK,9,x=>{x.moveTo(X+sin(C.T*2)*10,-400);x.quadraticCurveTo(X+sin(C.T*2)*16,Y-200,X,Y-58*s)});if(luz>.05){halo(x,X,Y+16*s,210*s*luz,'255,226,90',.75*luz);for(let i=0;i<10;i++){const a=i/10*TAU+C.T*1.2;li(x,INK,15*luz,x=>{x.moveTo(X+cos(a)*72*s,Y+22*s+sin(a)*72*s);x.lineTo(X+cos(a)*(92+14*sin(C.T*14+i))*s,Y+22*s+sin(a)*(92+14*sin(C.T*14+i))*s)});li(x,'#ffe14a',8*luz,x=>{x.moveTo(X+cos(a)*72*s,Y+22*s+sin(a)*72*s);x.lineTo(X+cos(a)*(92+14*sin(C.T*14+i))*s,Y+22*s+sin(a)*(92+14*sin(C.T*14+i))*s)})}}
 G(x,X,Y,{s},x=>{pz(x,rc(-24,-66,48,50,8),'#b9bccf',{lw:7,dx:9,dy:0});for(let i=0;i<3;i++)li(x,INK,5,x=>{const o=((g*9)%14+14)%14;x.moveTo(-23,-62+i*14+o*.9);x.lineTo(23,-68+i*14+o*.9)});const f=x=>{x.moveTo(-22,-18);x.bezierCurveTo(-22,2,-54,6,-54,40);x.bezierCurveTo(-54,104,54,104,54,40);x.bezierCurveTo(54,6,22,2,22,-18);x.closePath()};pz(x,f,N.mez('#dfe8f5','#ffe14a',clamp(luz)),{lw:8,dx:10,dy:8});const e=cos(g)*16;li(x,luz>.3?'#ff8a1e':'#7a7a90',6,x=>{x.moveTo(-e*.5,-14);x.lineTo(-e,34);x.lineTo(-e*.4,18);x.lineTo(0,38);x.lineTo(e*.4,18);x.lineTo(e,34);x.lineTo(e*.5,-14)});P(x,el(-28,32,8,14,.3),'rgba(255,255,255,.85)',0)})};
/** fase del paso: b=bombilla 0..1, p=perro 0..1, g=giro. m: liquido, robot, tieso, fino */
const paso=(C,k)=>{const{T,arg}=C;let f=((T*FR/PI/4)%1+1)%1;if(arg=='de'&&k!='in'){const e=[pal(C,/light/i,.05),pal(C,/^dog/i,.3),pal(C,/light/i,.5,1),pal(C,/^dog/i,.75,1)];let n=-1;e.forEach((v,i)=>{if(v>=-.05)n=i});f=n<0?.02:n%2?.5+clamp(e[n]/1.2)*.49:clamp(e[n]/1.2)*.49}
 const q=f<.5?f*2:(f-.5)*2,en=eio(clamp(q/.2))*(1-eio(clamp((q-.85)/.15)));return{b:f<.5?en:0,p:f>=.5?en:0,q,f}};
const ESTI={in:{a:1,g:.3,v:1},de:{a:.55,g:.12,v:1,rob:1},gb:{a:.3,g:.05,v:1},fr:{a:.75,g:.2,v:1}};
const SIT={de:[300,150],in:[770,185],gb:[1230,155],fr:[1660,150]};
const sitio=(C,k)=>C.arg=='de'?{de:[560,190],in:[1210,160]}[k]:C.arg=='gb'&&k=='gb'?[1200,188]:C.arg=='gb'&&k=='in'?[740,165]:SIT[k];
const bombilla={carga,cam:q=>q.arg=='de'?{x:800,y:560,z:1.24}:q.arg=='gb'?{x:975,y:545,z:1.02}:{x:960,y:545,z:1},
 mueve(V,C){const{T,arg,t}=C;for(const k in V){const b=V[k],S=sitio(C,k);if(!S){b.oculta=true;continue}pon(V,C,k,S[0],S[1]);const e={...(ESTI[k]||ESTI.in)},h=paso(C,k);if(arg=='gb'&&k=='gb'){e.a=1.25;e.g=.34}let w=sin(T*FR*2);if(e.rob)w=Math.sign(w);
  b.rot=h.b*(.16*e.a+w*e.g*.35)-h.p*(.24*e.a+w*e.g*.2);b.x+=(h.b*.22-h.p*.2)*b.r*e.a;b.sy*=1+h.b*.12*e.a-h.p*(.12+.06*w)*e.a;b.sx*=1-h.b*.07*e.a+h.p*.08*e.a;if(k=='in'||arg=='gb'&&k=='gb')b.y-=h.b*abs(w)*b.r*.16;
  if(e.rob){b.rot=Math.round(b.rot*12)/12}if(k=='fr'){b.rot+=sin(T*FR/2)*.07}b.mira=h.b>h.p?[.8,-.8]:h.p>.05?[-.8,.8]:null}},
 f0(x,C){const{T,arg}=C;luzBoda(x,T);multitud(x,C,{filas:8,r0:16,k:1.23,y0:330,y1:770,baile:1});noche(x,'#2a0f5a',.3);const cx=arg=='de'?560:arg=='gb'?1200:770;for(let i=0;i<4;i++)foco(x,200+i*500,200+i*500+sin(T*2+i)*200,810,150,['255,90,170','90,220,255','255,210,80','170,110,255'][i],.4);foco(x,cx,cx,S0+4,270,'255,245,200',.6);
  for(const k in C.vis||{}){const S=sitio(C,k);if(!C.vis[k]||!S)continue;const h=paso(C,k),r=S[1];bombi(x,S[0]+r*(arg=='de'?1.56:1.36),S0-r*2.72,r/165,h.b*(.35+.65*(h.q>.35)),h.b*C.T*16,C)}},
 f1(x,C){const{T,arg}=C;for(const k in C.vis||{}){const S=sitio(C,k);if(!C.vis[k]||!S)continue;const h=paso(C,k),r=S[1],w=abs(sin(T*FR)),X=S[0]-r*1.14;sombra(x,X,S0+22,r*.45,12);perro(x,X,S0+22-(h.p?0:w*6),r/168,C,{feliz:h.p,q:h.p*(.4+.6*w),r:sin(T*6)*.06*h.p});if(h.p>.3)for(let i=0;i<3;i++){const z=(T*1.6+i/3)%1;cor(x,X-20+i*22+sin(z*7+i)*14,S0-r*.95-z*110,(1-z)*30,sin(z*6)*.2)}}
  petalos(x,T,arg=='gb'?46:22,41,{v:210,s0:8,s1:16})}};
// ---- las 4 de la manana
const reloj4=(x,C,X,Y,s)=>G(x,X,Y,{s,r:sin(C.T*1.7)*.05},x=>{li(x,INK,11,x=>{x.moveTo(-90,-400);x.lineTo(-90,-60);x.moveTo(90,-400);x.lineTo(90,-60)});const k=Math.floor(C.T*1.6)%2;pz(x,rc(-205,-80,410,168,34),'#ff5f8a',{lw:10,dx:14,dy:12,lt:.25});P(x,rc(-178,-56,356,118,18),'#231a3c',8);txt(x,'4',-92,6,118,{fill:'#8dffb0',sw:0});if(k)for(const d of[-22,24])P(x,el(-28,6+d,9),'#8dffb0',0);txt(x,'00',72,6,118,{fill:'#8dffb0',sw:0})});
const serpentina=(x,X,Y,l,c,T,i)=>{const f=x=>{for(let k=0;k<=10;k++){const a=X+k/10*l,b=Y+sin(k*1.5+i)*14;x[k?'lineTo':'moveTo'](a,b)}};li(x,INK,17,f);li(x,c,9,f)};
const suelo=(x,T)=>{const r=rnd(12);for(let i=0;i<70;i++){const X=-60+r()*2040,Y=800+r()*110,s=6+r()*8;petalo(x,X,Y,s,r()*6,1.2+r(),PET[i%5])}for(let i=0;i<6;i++)serpentina(x,60+i*330,872+(i%2)*26,170,PET[i%5],T,i)};
const FIN4={de:[330,165],it:[710,165],in:[1140,190],es:[1580,170]};
const resaca={carga,cam:()=>({x:960,y:545,z:1}),mueve(V,C){const{T}=C;situa(V,C,FIN4);for(const[k,g]of[['de',-.2],['it',.17],['es',.24]]){const b=V[k];if(!b)continue;const q=Math.pow(Math.max(0,sin(T*1.5+k.charCodeAt(0))),3);b.rot=g+q*.14*Math.sign(g);b.sy*=.95-.04*q;b.sx*=1.03;b.y+=6}const i=V.in;if(i){i.y-=bote(T)*40;i.rot=lado(T)*.14}},
 f0(x,C){const{T,t}=C;multitud(x,C,{filas:8,r0:17,k:1.23,y0:380,y1:780,dorm:1,bruma:false});noche(x,'#120a3e',.5);suelo(x,T);
  // uno sigue bailando solo, al fondo
  const X=((T*150)%2300)-180;fig(x,spr('br',{R:120,e:'laugh',tur:'#ffd23a',ri:'#ff3d6b',kur:'#17c964',gar:1}),X,640-bote(T)*50,72,lado(T)*.22);halo(x,X,560,190,'255,220,120',.3);nota(x,X+70,450-bote(T)*40,1,.2,'#ffe04a');
  for(let i=0;i<9;i++){const z=(T*.42+i*.27)%1,a=120+i*215;txt(x,'Z',a+sin(z*6)*18,420-z*130,26+z*38,{rot:-.2,al:Math.min(1,(1-z)*1.6),fill:'#d9d4ff'})}
  reloj4(x,C,790,lerp(-240,150,back(seg(C.ts,0,.35))),1)},
 f1(x,C){const{T}=C;for(const[k,c]of[['de','#ff3d8b'],['it','#ffc400'],['es','#1aa7ff']]){const b=C.pos(k);if(!C.vis[k])continue;enB(x,b,x=>{const f=x=>{x.moveTo(-.86,-.72);x.quadraticCurveTo(-1.16,-.2,-1.02,.2);x.quadraticCurveTo(-.92,.5,-1.12,.8)};li(x,INK,.14,f);li(x,c,.08,f)});for(let i=0;i<3;i++){const a=T*3+i*TAU/3;if(sin(a)>-.3||1)ch(x,b.x+cos(a)*b.r*.95,b.y-b.r*1.55+sin(a)*b.r*.22,15+5*sin(a),a,'#ffe14a',5)}}}};
const cartelensayo={carga,cam:q=>({x:975,y:505,z:1.08}),mueve(V,C){situa(V,C,FIN4);for(const k of['de','it','es'])if(V[k]){V[k].seq=['dead','shock'];V[k].mira=[k=='es'?-.7:.7,-.9]}if(V.in){V.in.mira=[-.2,-.95]}},
 f0(x,C){const{T,t}=C,q=seg(t,.28,.9);if(q<.5)multitud(x,C,{filas:8,r0:17,k:1.23,y0:380,y1:780,dorm:1,bruma:false});else multitud(x,C,{filas:8,r0:17,k:1.23,y0:380,y1:780,bruma:false});noche(x,'#120a3e',.5*(1-q*.75));suelo(x,T);if(q>.1)rayos(x,960,180,1000,16,T*.5,'255,220,120',.6*q)},
 f1(x,C){const{T,t}=C,k=eo(seg(t,.12,.4)),y=lerp(-170,122,back(seg(t,0,.26))),W=430*Math.max(.06,k);// pancarta que se desenrolla
  for(const s of[-1,1]){li(x,INK,11,x=>{x.moveTo(985+s*W*.9,-300);x.lineTo(985+s*W*.9,y-60)})}
  const f=x=>{x.moveTo(985-W,y-78);for(let i=0;i<=12;i++)x.lineTo(985-W+i/12*2*W,y-78+sin(i*.8+T*5)*6);for(let i=12;i>=0;i--)x.lineTo(985-W+i/12*2*W,y+78+sin(i*.8+T*5)*6);x.closePath()};pz(x,f,'#ffd23a',{lw:10,dx:0,dy:14,lt:.3});En(x,f,x=>{for(const s of[-70,70])li(x,'#ff3d8b',12,x=>{for(let i=0;i<=12;i++)x[i?'lineTo':'moveTo'](985-W+i/12*2*W,y+s*.86+sin(i*.8+T*5)*6)});'REHEARSAL'.split('').forEach((l,i)=>{const q=seg(t,.24+i*.035,.42+i*.035);if(q>0)txt(x,l,985+(i-4)*86,y+4+sin(i*.8+T*5)*6,112*back(q),{fill:'#fff',sw:.2,rot:sin(T*4+i)*.04,sombra:false})})});
  for(const s of[-1,1])G(x,985+s*W,y,{},x=>{pz(x,rc(-15,-100,30,200,14),'#8a4a2a',{lw:8,dx:8,dy:0})});
  if(t>.7)G(x,690,y+118,{r:.07+.03*sin(T*6),s:back(seg(t,.7,.95))},x=>{pz(x,rc(-170,-36,340,72,18),'#ff3d8b',{lw:8,dx:0,dy:9,lt:.3});txt(x,'DAY 1 OF 5',0,1,46,{sw:.16,sombra:false})});
  if(t>.3)petalos(x,T,26,51,{v:240,s0:8,s1:15})}};

// ======== HOLI
const BLAN='#f7f6ff';const VIOL=['#a238ff','#7a2bff','#c05aff','#8d3df5'],ARTE=['#ff2f8e','#1aa7ff','#ffc400','#a238ff','#17c964','#ff6a1a'];
const nivel=C=>{const a=C.arg;return a=='1'?lerp(0,.62,eo(seg(C.ta,.08,1.1))):a=='2'?lerp(.62,.9,eo(seg(C.ta,0,1))):1};
const ropaB=x=>{kurta(x,BLAN,'#dcdaf0');for(const q of[0,1])P(x,el(0,.86+q*.1,.028),'#b9b6d6',.015)};
const CALLE={gb:[290,165],in:[745,188],fr:[1210,168],es:[1640,165]};
/** bola con traje blanco y manchas acumuladas (q._L 0..1) */
const pintaHoli=(x,q,C)=>{const L=q._L||0,s=q.c.charCodeAt(0)+q.c.charCodeAt(1)*3,cols=q.c=='gb'&&q._v?VIOL:q.c=='fr'?ARTE:COLP;viste(x,q,{cuerpo:x=>{ropaB(x);if(q._v&&q.c=='gb'){x.globalAlpha=.86*q._v;x.fillStyle='#9a3bf5';x.fillRect(-1.3,-1.3,2.6,2.6);x.globalAlpha=1}if(L>0)manchas(x,s,L,cols,q.c=='fr'?22:15,q.c=='fr'?.95:.72);if(q.c=='fr'&&!L){for(let i=0;i<6;i++)P(x,el(.76+cos(i*1.05)*.11,.5+sin(i*1.05)*.11,.085),'#ff5fa8',.03);P(x,el(.76,.5,.07),'#ffd23a',.03)}},piel:q._v&&q.c=='gb'?'#9a3bf5':L>.5?cols[1]:null,gorro:(x,r)=>gorroM(x,r,q.c,s,L,cols)})};
const nubeP=(x,X,Y,r,c,al,g,i)=>{x.save();x.globalAlpha*=clamp(al);x.translate(X,Y);x.rotate(g);x.drawImage(mancha(c,i%4),-r,-r,2*r,2*r);x.restore()};
const COMP=[[365,660],[690,660],[1010,660],[205,505],[525,490],[850,505],[1165,540]];
const bolsas=(x,C,n,u0)=>{// complices con bandejas de polvo que asoman por detras
 const{T}=C;for(const i of[3,4,5,6,0,1,2]){const q=back(seg(C.t,u0+i*.07,u0+.3+i*.07));if(q<=0)continue;const X=COMP[i][0],Y=lerp(1000,COMP[i][1]-40,q)-bote(T,i*.7)*10,c=COLP[i%6];fig(x,spr(PUEB[(i*3+1)%PUEB.length],{R:110,e:i%2?'smug':'laugh',tur:BLAN,ri:'#cfcbea',kur:BLAN,gx:.5}),X,Y+40,72,sin(T*4+i)*.06);
  G(x,X,Y-118,{r:sin(T*4+i)*.07},x=>{pz(x,x=>{x.moveTo(-66,0);x.bezierCurveTo(-46,-20,-24,-74,0,-78);x.bezierCurveTo(24,-74,46,-20,66,0);x.closePath()},c,{lw:8,dx:10,dy:6,lt:.35});pz(x,x=>{x.moveTo(-86,-6);x.lineTo(86,-6);x.quadraticCurveTo(70,26,0,26);x.quadraticCurveTo(-70,26,-86,-6);x.closePath()},'#ffc53a',{lw:8,dx:8,dy:6});for(let j=0;j<3;j++){const z=(T*.9+j/3+i*.2)%1;x.globalAlpha=1-z;P(x,el(-26+j*26+sin(z*6)*8,-80-z*50,6*(1-z)+2),c,0);x.globalAlpha=1}})}};
const traje={carga,cam:q=>q.k=='w'?{x:960,y:545,z:1}:q.p.l.sp=='in'?{x:770,y:550,z:1.15}:{x:985,y:545,z:1.03},bola:pintaHoli,
 mueve(V,C){const{T,t,u}=C;situa(V,C,C.p.k=='c'&&C.p.l.sp=='es'?{gb:[205,135],in:[525,142],fr:[850,135],es:[1480,205]}:CALLE);for(const k in V){const b=V[k];b.skin='traje';b._L=0;if(k=='fr'&&C.p.k=='w'){const q=seg(t,.15,.75);b.sx*=q<1?Math.max(.12,abs(cos(q*TAU))):1;b.y-=sin(q*PI)*36}}
  if(C.p.k!='w'&&C.p.l.sp=='es'&&V.es){V.es.x+=lerp(-40,90,u)+abs(sin(T*9))*6;V.es.rot+=.06+sin(T*18)*.012;V.es.mira=[-.95,-.15]}if(C.p.k=='c'&&C.p.l.sp=='es'){for(const k of['in','fr','gb'])if(V[k]){V[k].seq=['smug'];V[k].mira=[.9,0]}}},
 f0(x,C){const{t}=C;if(C.p.k!='w')bolsas(x,C,7,.25)},
 f1(x,C){const{T,t,u}=C;for(const k in C.vis){if(!C.vis[k])continue;const b=C.pos(k);for(let i=0;i<3;i++){const z=(T*1.3+i/3+b.x*.01)%1,a=i*2.3+Math.floor(T*1.3+i/3)*1.7;ch(x,b.x+cos(a)*b.r*1.08,b.y-b.r*.1+sin(a)*b.r*.95,30*sin(z*PI)*(k=='fr'?1.4:.8),z)}}
  if(C.p.k!='w'&&C.p.l.sp=='es'){for(let i=0;i<4;i++){const z=(T*1.3+i/4)%1,b=C.pos('es');gota(x,b.x+b.r*(.7+.5*z),b.y-b.r*(.7+.5*sin(z*PI))+z*40,(1-z)*24,.5)}}}};
const LANZA=(()=>{const r=rnd(63),L=[];for(let i=0;i<46;i++)L.push({x:r()*2000-40,y:420+r()*420,r:150+r()*190,t:Math.pow(i/46,1.3)*1.3,c:COLP[i%6],g:r()*6,v:r()-.5,i});return L})();
const polvos={carga,cam:q=>q.arg=='3'?{x:1040,y:555,z:1.22}:q.arg=='2'?{x:960,y:545,z:1}:{x:960,y:545,z:1},bola:pintaHoli,
 mueve(V,C){const L=nivel(C);situa(V,C,C.arg=='3'?{gb:[330,130],in:[640,150],fr:[1060,225],es:[1490,150]}:C.arg=='2'?{gb:[500,222],in:[990,165],fr:[1365,152],es:[1715,150]}:CALLE);for(const k in V){const b=V[k];b.skin='polvos';b._L=L;if(k=='gb')b._v=C.arg=='1'?0:C.arg=='2'?eo(seg(C.ta,.05,.5)):1}if(C.arg=='2'&&V.gb){V.gb.rot+=lado(C.T)*.14}if(C.arg=='3'&&V.fr){V.fr.rot+=sin(C.T*2.2)*.07;V.fr.mira=[sin(C.T*2.2)*.7,.75*(1-C.u)];if(V.in)V.in.mira=[.9,0]}},
 f0(x,C){const{T,ta,arg,ts}=C,cr=arg=='1';multitud(x,C,{filas:5,r0:34,k:1.2,y0:560,y1:790,baile:1,tela:BLAN,man:cr?ta>.3:1,bruma:false,ent:cr?ta*1.8:null});
  // nubes grandes de fondo
  const r=rnd(21);for(let i=0;i<20;i++){const X=r()*2100-90,Y=150+r()*560,R=170+r()*170,f=r()*6,k=cr?eo(seg(ta,.02+i*.012,.4+i*.012)):1;nubeP(x,X+sin(T*.6+f)*40,Y-((T*26+f*40)%90)*.5+(1-k)*260,R*(.3+.7*k)*(1+.06*sin(T+f)),COLP[i%6],(cr?.95*(1-.3*seg(ta,.8,1.8)):.62)*k,f+T*.1,i)}
  const r2=rnd(91);for(let i=0;i<60;i++){const X=r2()*2000-40,Y0=r2()*1000,v=30+r2()*70,s=4+r2()*9,f=r2()*6;P(x,el(X+sin(T*1.4+f)*30,((Y0+T*v)%1000)-30,s),COLP[i%6],3)}
  if(cr)for(const s of[-1,1])for(let i=0;i<3;i++){const X=960+s*(300+i*330),q=seg(ta,i*.06,.5+i*.06);if(q<1)li(x,COLP[(i*2+(s>0?1:0))%6],60*(1-q)+4,x=>{x.moveTo(X,900);x.quadraticCurveTo(X+s*20,500,X+s*90,900-eo(q)*900)})}},
 f1(x,C){const{T,ta,arg,t}=C,cr=arg=='1',b0=['gb','in','fr','es'];
  // polvo que pasa por delante: estalla deprisa y se abre para dejar ver las caras
  for(const l of LANZA){if(!cr&&l.i%3)continue;const q=cr?(ta-l.t)/.62:((T*.55+l.i*.137)%1);if(q<=0||q>=1)continue;const Y=cr?l.y:l.y+70;if((!cr||l.t>=.25)&&Y>380&&b0.some(k=>C.vis[k]&&abs(l.x-C.pos(k).x)<C.pos(k).r+l.r*.8))continue;const al=cr?(l.t<.25?.95:.36)*Math.pow(1-q,1.3):.2*sin(q*PI);nubeP(x,l.x+l.v*260*q,Y-90*q,l.r*(.35+.9*eo(q))*(cr?1:.7),l.c,al,l.g+q,l.i)}
  // puñados que impactan en cada bola
  if(arg!='3')for(const k of b0){if(!C.vis[k])continue;const b=C.pos(k);for(let i=0;i<3;i++){const z=ta*1.5+i/3+b.x*.0013,n=Math.floor(z),q=z-n,w=rnd(n*7+i*3+b.r+b.x|0),s=w()<.5?-1:1,a=b.x+s*b.r*1.02,h=b.y+(w()-.35)*b.r,c=(k=='gb'&&arg=='2')?VIOL[n%4]:COLP[(n+i*2)%6];if(q<.35){const e=q/.35,X=lerp(a+s*90,a,e),Y=lerp(h-620,h,e);for(let j=0;j<4;j++)nubeP(x,X+s*j*5,Y-j*28,(52-j*9),c,.9-j*.18,j,j)}else{const e=(q-.35)/.65;nubeP(x,a+s*e*40,h-e*30,64+66*eo(e),c,.62*(1-e),e,i);for(let j=0;j<7;j++){const g=j/7*TAU+i;P(x,el(a+cos(g)*150*eo(e),h+sin(g)*120*eo(e)+e*e*70,9*(1-e)+.1),c,e<.7?3:0)}}}}
  // motas suaves
  const r=rnd(90);for(let i=0;i<22;i++){const X=r()*2000-40,Y0=r()*1000,v=30+r()*70,s=3+r()*8,f=r()*6;P(x,el(X+sin(T*1.4+f)*30,((Y0+T*v)%1000)-30,s),COLP[i%6],0)}
  if(arg=='3'){const b=C.pos('fr');for(let i=0;i<8;i++){const a=i/8*TAU+T*.7,z=.5+.5*sin(T*4+i*2);ch(x,b.x+cos(a)*b.r*1.4,b.y-20+sin(a)*b.r*1.25,26*z+4,a)}for(let i=0;i<3;i++){const z=(T*.6+i/3)%1;cor(x,b.x-130+i*130+sin(z*6)*20,b.y-b.r*1.2-z*150,46*sin(z*PI),sin(z*5)*.2,PET[i*2])}}},
 fs(x,C){if(C.arg=='1'&&C.ta<.14){x.fillStyle=`rgba(255,255,255,${.75*(1-C.ta/.14)})`;x.fillRect(-60,-60,2040,1200)}}};

export default {anden,vagon,bici,vaca:vacaE,viento2,baile,invitados,novio,bombilla,resaca,cartelensayo,traje,polvos};
