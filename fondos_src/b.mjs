import * as L from './lib.mjs'
import {W,H,R,rr,pick,cam,st,nuevo,mix,dk,lt,al,lerp,L2,ruta,poly,line,hueco,clip,ell,lin,rad,capa,luz,luces,bomb,pr,muro,rect,box,arco,medio,torno,MAR,ROS,fl,hoja,cat,camino,guir,tira,tela,swag,cortina,guirluz,farol,arana,gp,sombra,reflejo,vineta,estrellas,nube,mata,maceta,diya,columna,friso,ladrillos,guarda} from './lib.mjs'
let g
const ini=(s,ink,c)=>{g=nuevo(s,ink);Object.assign(cam,{f:1400,h:1.7,hy:700,cx:1280},c||{})}
const E={}
const setg=()=>{g=L.g}
// pared con arcos labrados: cada vano con contenido propio
function arqueria(M,us,w,v0,vs,va,alto,c,o={}){const t=o.t||.5,hs=[];for(const u of us){const A=arco(u-w/2,v0,u+w/2,vs,va,o.n??4,o.b);const H2=M.m(A);clip(H2,()=>{rect(M,u-w*.8,v0,u+w*.8,va+.3,dk(c,.5),0,0);const B=M.m(A,-t);clip(B,()=>o.dentro&&o.dentro(u));ruta(B);g.strokeStyle=st.ink;g.lineWidth=M.lw(u);g.stroke()});hs.push(H2)}
 luces();const q=M.q(o.u0??0,v0,o.u1??M.L,alto);hueco(q,hs,o.grad||c,M.lw(us[0]));
 for(const u of us){for(const[k,cc,l]of[[1.07,lt(c,.4),2.6],[1.15,dk(c,.3),.9]]){const A=arco(u-w/2*k,v0,u+w/2*k,vs,va+(k-1)*w*.9,o.n??4,o.b);line(M.m(A),M.lw(u)*l*.9,cc)}
  // enjutas con flor
  for(const s of[-1,1]){const fu=u+s*w*.43,fv=lerp(vs,va,.86),r=Math.min(w*.1,(va-vs)*.2);poly(M.m(ell(fu,fv,r,r)),lt(c,.3),M.lw(u)*.6);for(let i=0;i<8;i++){const a=i*.785;poly(M.m(ell(fu+Math.cos(a)*r*.6,fv+Math.sin(a)*r*.6,r*.24,r*.24,0,6.283,9)),dk(c,.22),M.lw(u)*.4)}poly(M.m(ell(fu,fv,r*.25,r*.25,0,6.283,9)),o.gema||'#d92c6e',M.lw(u)*.4)}}}
function balaustrada(M,u0,u1,v,h,d,c,o={}){const n=Math.round((u1-u0)/(o.sp||.3)),k=h*.16;for(let i=0;i<=n;i++){const u=lerp(u0,u1,i/n),p=M.p(u,v+k*.6,d),s=M.s(u,d);torno(p[0],p[1],s*h,[[.1,0],[.1,.06],[.05,.12],[.12,.3],[.1,.42],[.045,.6],[.07,.68],[.1,.74],[.1,.8]],c,{tilt:.12})}
 box(M,u0-.1,v,u1+.1,v+k*.7,d-.14,d+.14,c);box(M,u0-.15,v+h*.84,u1+.15,v+h,d-.18,d+.18,lt(c,.15))
 if(o.pil)for(let u=u0;u<=u1+.01;u+=o.pil){box(M,u-.2,v,u+.2,v+h*1.06,d-.22,d+.22,c);box(M,u-.27,v+h*1.06,u+.27,v+h*1.16,d-.28,d+.28,lt(c,.2));const p=M.p(u,v+h*1.16,d);if(o.bola!==0)torno(p[0],p[1],M.s(u,d)*h*.3,[[.3,0],[.15,.1],[.45,.5],[.3,.85],[.05,1]],lt(c,.1))}}
function ventana(M,u,v,w,h,o={}){const c=o.marco||'#f3e3c4',A=(k,ex)=>o.arco?arco(u-w/2*k,v,u+w/2*k,v+h*.68,v+h*(1+ex),3,.26):[[u-w/2*k,v],[u+w/2*k,v],[u+w/2*k,v+h*(1+ex)],[u-w/2*k,v+h*(1+ex)]];const l=M.lw(u)
 poly(M.m(A(1.3,.14),.05),c,l);const q=M.m(A(1,0),.05);poly(q,dk(c,.5),l*.8);const r=M.m(A(1,0),-.12);clip(q,()=>{poly(r,o.cr||'#3d4a66',l*.6);clip(r,()=>{const p=M.p(u,v+h/2),S=M.s(u)*h;if(o.luz){g.fillStyle=rad(p[0],p[1],0,S*.7,'#fff0b0','#ffb648','#e0761f');g.fillRect(p[0]-S,p[1]-S,2*S,2*S)}else{poly(M.m([[u-w*.1,v+h],[u+w*.2,v+h],[u-w*.15,v],[u-w*.45,v]]),al('#dfefff',.2),0)}
  line(M.m([[u,v],[u,v+h]],-.12),l*1.3,o.mad||'#7a4628');for(const k of[.33,.66])line(M.m([[u-w/2,v+h*k],[u+w/2,v+h*k]],-.12),l*1.1,o.mad||'#7a4628')})})
 if(o.post)for(const s of[-1,1]){const a=u+s*w*.52,b=u+s*w*1.0,x0=Math.min(a,b),x1=Math.max(a,b);box(M,x0,v,x1,v+h*.97,.03,.1,o.post);for(let i=0;i<7;i++)line(M.m([[x0+w*.06,v+h*(.08+i*.125)],[x1-w*.06,v+h*(.08+i*.125)]],.1),l*.5)}
 box(M,u-w*.75,v-h*.07,u+w*.75,v,0,.2,c);if(o.luz)luz(...M.p(u,v+h*.45),M.s(u)*h*1.05,'#ffab45',.4)}
function puerta(M,u,w,h,c,o={}){const l=M.lw(u),A=k=>o.arco===0?[[u-w/2*k,0],[u+w/2*k,0],[u+w/2*k,h*(1+(k-1)*.4)],[u-w/2*k,h*(1+(k-1)*.4)]]:arco(u-w/2*k,0,u+w/2*k,h*.68,h*(1+(k-1)*.5),4,.28);poly(M.m(A(1.45),.06),o.marco||'#f6e6c8',l);poly(M.m(A(1.18),.06),lt(o.marco||'#f6e6c8',.4),l*.7);const q=M.m(A(1),.06);poly(q,dk(c,.5),l);clip(q,()=>{poly(M.m(A(1),-.15),c,l);line(M.m([[u,0],[u,h]],-.15),l*1.3);for(const s of[-1,1])for(let j=0;j<4;j++){const a=u+s*w*.09,b=u+s*w*.4,v0=h*(.05+j*.17);poly(M.m([[a,v0],[b,v0],[b,v0+h*.13],[a,v0+h*.13]],-.15),lt(c,.15),l*.6);poly(M.m(ell((a+b)/2,v0+h*.065,w*.05,h*.03,0,6.283,8),-.15),'#e8b23a',l*.4)}for(const s of[-1,1])poly(M.m(ell(u+s*w*.05,h*.42,w*.03,w*.03,0,6.283,9),-.15),'#f2c14a',l*.5)})}
// jharokha: balcón cerrado labrado
function jharokha(M,u,v,w,h,c,o={}){const d=o.d||.75,l=M.lw(u),t=lt(c,.35);for(let i=0;i<4;i++){const k=.35+.2*i;box(M,u-w/2*k,v-h*(.3-.075*i),u+w/2*k,v-h*(.225-.075*i),0,d*(.3+.22*i),dk(c,.08*(3-i)))}
 box(M,u-w*.56,v,u+w*.56,v+h*.07,0,d*1.12,t);box(M,u-w/2,v+h*.07,u+w/2,v+h*.33,0,d,c);const n=3,W1=w/n;for(let i=0;i<n;i++){const a=u-w/2+W1*i;poly(M.m([[a+W1*.1,v+h*.1],[a+W1*.9,v+h*.1],[a+W1*.9,v+h*.3],[a+W1*.1,v+h*.3]],d),dk(c,.45),l*.6);for(let j=0;j<4;j++)for(let k=0;k<2;k++)poly(M.m([[a+W1*(.2+j*.2),v+h*(.11+k*.1)],[a+W1*(.28+j*.2),v+h*(.15+k*.1)],[a+W1*(.2+j*.2),v+h*(.19+k*.1)],[a+W1*(.12+j*.2),v+h*(.15+k*.1)]],d),t,l*.4)}
 box(M,u-w/2,v+h*.33,u+w/2,v+h*.9,0,d,c);for(let i=0;i<n;i++){const a=u-w/2+W1*i,A=M.m(arco(a+W1*.12,v+h*.36,a+W1*.88,v+h*.62,v+h*.84,3,.3),d);poly(A,o.luz?'#ffb84d':'#4a3550',l);if(o.luz){const p=M.p(a+W1/2,v+h*.55,d);luz(p[0],p[1],M.s(u)*h*.5,'#ffb04a',.5)}line(M.m([[a+W1*.5,v+h*.36],[a+W1*.5,v+h*.84]],d),l*.7,o.mad||'#7a4628')}
 for(let i=0;i<=n;i++){const a=u-w/2+W1*i;line(M.m([[a,v+h*.34],[a,v+h*.9]],d+.02),l*3);line(M.m([[a,v+h*.34],[a,v+h*.9]],d+.02),l*1.6,t)}
 box(M,u-w*.62,v+h*.9,u+w*.62,v+h*.96,0,d*1.35,t);const p=M.p(u,v+h*.96,d*.6),s=M.s(u,d*.6);torno(p[0],p[1],s*w,[[.5,0],[.52,.05],[.5,.16],[.38,.3],[.18,.39],[.05,.44],[.06,.48],[.02,.56]],o.cup||c,{band:[.05],tilt:.05});for(const k of[-.3,-.1,.1,.3])line([[p[0]+k*s*w*1.4,p[1]-s*w*.05],[p[0]+k*s*w*.5,p[1]-s*w*.37]],l*.5)}
function losas(z0,z1,nx,fx,col,lw=.6){for(let i=0;i<z1.length-1;i++);}
function embaldosado(zs,xs,fn){for(let i=zs.length-2;i>=0;i--)for(let j=0;j<xs.length-1;j++){const q=[gp(xs[j],zs[i]),gp(xs[j+1],zs[i]),gp(xs[j+1],zs[i+1]),gp(xs[j],zs[i+1])];if(q[1][0]<-40||q[0][0]>W+40)continue;fn(q,i,j,cam.f/zs[i])}}
const rango=(a,b,s)=>{const o=[];for(let k=a;k<=b+1e-6;k+=s)o.push(k);return o}

// ============================================================ BODA
E.indian_wedding=()=>{ini(11,'#220a1c')
 g.fillStyle=lin(0,0,0,880,'#180c45','#3a1463','#8a2370','#e0567a');g.fillRect(0,0,W,900);estrellas(200,560)
 // palacio lejano
 const pal=(x,w,h,c)=>{poly([[x-w/2,880],[x-w/2,880-h],[x+w/2,880-h],[x+w/2,880]],c,3);for(let i=0;i<w/34;i++)for(let j=0;j<h/60-1;j++){const px=x-w/2+18+i*34,py=880-h+30+j*58;if(R()<.75){poly(arco(px-7,0,px+7,14,28,1).map(q=>[q[0],py+28-q[1]]),'#ffcf6b',1.5);luz(px,py+12,26,'#ffb04a',.35)}}for(let k=-1;k<2;k++)torno(x+k*w*.38,880-h,w*(k?.17:.3),[[.45,0],[.45,.3],[.56,.33],[.56,.4],[.48,.45],[.5,.65],[.36,.88],[.1,1.02],[.03,1.2]],lt(c,.12),{band:[.33,.4]})}
 pal(400,420,330,'#6a2a78');pal(2160,420,330,'#6a2a78');pal(1280,900,480,'#7b2f7c')
 for(let i=0;i<26;i++){const x=i*105+rr(-20,20),r=rr(70,120);mata(x,860-r*.3,r,'#3a3a5e');for(let k=0;k<16;k++)bomb(x+rr(-r,r)*.8,860-r*.3+rr(-r,r)*.6,2.2,pick(['#ffd98a','#ff9ad0','#ffc04a']))}
 luces()
 // suelo marmol
 g.fillStyle=lin(0,840,0,H,'#f0a25e','#d9687a','#8c2f63');g.fillRect(0,840,W,H)
 const zs=rango(3,16,1),xs=rango(-13,13,1);embaldosado(zs,xs,(q,i,j,s)=>{const c=(i+j)%2?'#f6cfa0':'#e9a08a',m=L2(q[0],q[2],.5),f=mix(c,'#a03468',Math.max(0,(m[1]-900)/900));poly(q,f,Math.max(1.4,s*.008),'#7d2b4c');const e=k=>L2(q[k],q[(k+1)%4],.5);poly([0,1,2,3].map(k=>L2(m,e(k),.36)),(i+j)%2?mix(f,'#c43a72',.55):mix(f,'#ffe2b0',.6),Math.max(1,s*.005),'#7d2b4c')})
 // alfombra central
 poly([gp(-1.7,3),gp(1.7,3),gp(1.7,11.6),gp(-1.7,11.6)],lin(0,900,0,H,'#e0245e','#a51350'),5);for(const k of[1.55,1.4]){for(const s of[-1,1])line([gp(s*k,3),gp(s*k,11.6)],k>1.5?7:3,'#f5c542')}
 for(const s of[-1,1])for(let z=3.2;z<11.5;z+=.3){const a=gp(s*1.475,z),r=1400/z*.035;poly(ell(a[0],a[1],r,r*.45,0,6.3,9),'#ffd98a',1.4,'#7a0f3c')}for(let z=3.62;z<11.4;z+=.95)for(const x of[-1.05,-.35,.35,1.05])for(let k=0;k<6;k++){const a=k*1.047,p=gp(x+Math.cos(a)*.1,z+Math.sin(a)*.13),r=1400/z*.045;poly(ell(p[0],p[1],r,r*.45,0,6.3,8),k%2?'#ff8fb5':'#ffd25a',1.2,'#7a0f3c')}
 for(let z=4.1;z<11.4;z+=.95)for(const x of[-.7,0,.7]){const r=.2;poly([gp(x-r,z),gp(x,z-r*1.4),gp(x+r,z),gp(x,z+r*1.4)],'#f5b83a',2,'#7a0f3c');poly([gp(x-r*.5,z),gp(x,z-r*.7),gp(x+r*.5,z),gp(x,z+r*.7)],'#c2185b',0)}
 // ---- fondo: arqueria dorada
 const F=muro(-9,15,9,15),Or='#e6a52e';const u0=9
 arqueria(F,[1.9,16.1],3.0,0,2.5,4.6,5.6,Or,{dentro:u=>{const p=F.p(u,2);g.fillStyle=lin(0,300,0,860,'#4a1566','#b02a78','#ff8a6a');g.fillRect(p[0]-400,0,800,900);for(let i=0;i<9;i++){const x=u-1.5+i*.375,a=F.p(x,4.8,-.5),b=F.p(x,.2,-.5);guirluz([a,b],16,2.4)}cortina(u-1.6,u-.2,4.7,u-1.3,1.9,0,.3,'#ff5fa0',{m:(x,y)=>F.p(x,y,-.4),n:6,lw:3});cortina(u+1.6,u+.2,4.7,u+1.3,1.9,0,.3,'#ff8a2a',{m:(x,y)=>F.p(x,y,-.4),n:6,lw:3})}})
 friso(F,0,18,5.6,6.1,.2,'#c2185b','#f5c542',.5);box(F,0,6.1,18,6.3,0,.5,'#f2bd48')
 // gran arco central (cuerpo saliente)
 const C=muro(-4.6,14.4,4.6,14.4);hueco(C.q(0,0,9.2,7.2),[],lin(0,150,0,880,'#ffd25a','#e8a030','#c9742a'),5)
 const AG=arco(1.25,0,7.95,3.5,6.5,5,.34);poly(C.m(arco(.95,0,8.25,3.6,6.95,5,.34)),'#c2185b',5);poly(C.m(arco(1.1,0,8.1,3.55,6.75,5,.34)),'#ffe08a',4)
 const qa=C.m(AG);poly(qa,'#8f1750',5);clip(qa,()=>{ // muro de flores
  const b=[];const a=C.p(1,6.8),z=C.p(8.2,0);for(let y=z[1]+10;y>a[1];y-=17)for(let x=a[0];x<z[0];x+=19)b.push([x+rr(-6,6),y+rr(-5,5)]);const c=C.p(4.6,2.4);for(const[x,y]of b){const d=Math.hypot(x-c[0],(y-c[1])*1.05);const s=d<150?['#fff3e0','#ffe1ea']:d<215?['#ffb9d2','#ffd0df']:d<275?['#ff6fa5','#f2528e']:d<345?['#ff9a1f','#ffb52b']:['#d9265f','#b5174f'];fl(x,y,rr(13,17),pick(s),R()<.55?1:0);if(R()<.13)hoja(x,y,20,rr(0,6.2),'#3f8f3a',1.8)}
  g.fillStyle=rad(c[0],c[1],40,420,al('#fff0c0',.35),al('#ffb04a',0),[1,al('#3a0630',.5)]);g.fillRect(0,0,W,900)})
 luz(...C.p(4.6,2.6),520,'#ffb95a',.5)
 for(const u of[.45,8.75])columna(C,u,.44,0,7.2,'#f2b53c',{d:.3});friso(C,0,9.2,7.0,7.45,.45,'#d01f62','#ffd25a',.46);box(C,-.2,7.45,9.4,7.65,0,.8,'#ffcf5c')
 // remate almenado con florones
 for(let i=0;i<14;i++){const u=.1+i*.69;poly(C.m([[u,7.65],[u-.05,7.85],[u+.12,8.0],[u+.17,8.2],[u+.22,8.0],[u+.4,7.85],[u+.34,7.65]],.6),i%2?'#ffe08a':'#ff8fb5',3)}
 // guirnaldas del arco grande
 {const pts=C.m(AG.slice(1,-1),.25);guir(pts,15,MAR)}
 for(let i=0;i<9;i++){const u=2.1+i*.625,y=C.p(u,6.9,.3);const t=Math.abs(i-4)/4;}
 // tarima
 const T=muro(-5.4,12.9,5.4,12.9);box(T,0,0,10.8,.55,-1.4,0,'#e9b04a');clip(T.q(0,0,10.8,.55),()=>{for(let i=0;i<27;i++){poly(T.m(arco(.05+i*.4,0,.4+i*.4,.2,.42,2)),'#c2185b',2)}});poly([pr(-5.4,.55,12.9),pr(5.4,.55,12.9),pr(5.4,.55,14.3),pr(-5.4,.55,14.3)],'#b5174f',4);for(let i=0;i<2;i++){const S=muro(-1.9-.2*i,12.5-.5*i,1.9+.2*i,12.5-.5*i);box(S,0,0,S.L,.36-.18*i,-.5,0,i?'#ffd98a':'#ffcb6a')}
 guir(T.m([[0,.55],[3.3,.55]],.05),9);guir(T.m([[7.5,.55],[10.8,.55]],.05),9)
 for(const s of[-1,1])for(let i=0;i<64;i++){const p=gp(s*rr(2.2,5.5),rr(12.3,12.75));if(i%5===0)hoja(p[0],p[1]-6,26,rr(-2.6,-.5),'#4d9a3c',2);fl(p[0],p[1]-rr(4,24),rr(9,13),pick([...ROS,...MAR]),R()<.5?1:0)}
 // sofa dorado
 {const S=muro(-1.35,13.5,1.35,13.5),b=.55;const sh=S.m([[0,b+.35],[0,b+1.15],[.18,b+1.4],[.5,b+1.3],[.9,b+1.6],[1.35,b+1.78],[1.8,b+1.6],[2.2,b+1.3],[2.52,b+1.4],[2.7,b+1.15],[2.7,b+.35]]);poly(sh,'#f5c542',5);poly(S.m([[.2,b+.4],[.2,b+1.15],[.55,b+1.12],[.95,b+1.4],[1.35,b+1.55],[1.75,b+1.4],[2.15,b+1.12],[2.5,b+1.15],[2.5,b+.4]]),lin(0,690,0,800,'#ff5d97','#b0144e'),4);for(let i=0;i<9;i++)for(let j=0;j<3;j++)if(j<2||Math.abs(i-4)<3){const p=S.p(.45+i*.225+(j%2)*.1,b+.68+j*.28);poly(ell(p[0],p[1],4.5),'#ffd25a',1.6)}box(S,.05,b+.15,2.65,b+.45,0,.7,'#e0246a');for(const u of[-.05,2.5])box(S,u,b+.1,u+.25,b+.85,0,.75,'#f5c542');for(const u of[0,2.5]){const p=S.p(u+.1,b,.7);torno(p[0],p[1],20,[[.3,0],[.5,.3],[.3,.7]],'#f5c542')}for(const[u,c]of[[.5,'#ffb52b'],[1.35,'#2fa7a0'],[2.2,'#ffb52b']]){const p=S.p(u,b+.72,.35);poly([[p[0]-24,p[1]-22],[p[0],p[1]-27],[p[0]+24,p[1]-22],[p[0]+27,p[1]+22],[p[0]-27,p[1]+22]],c,3);line(ell(p[0],p[1]-2,9),2.5,'#fff0c0')}}
 // jarrones en la tarima
 for(const x of[-4.3,-2.7,2.7,4.3]){const p=pr(x,.55,13.3),s=Math.abs(x)>3?78:60;sombra(p[0],p[1],s*.6,12);torno(p[0],p[1],s,[[.3,0],[.14,.12],[.42,.5],[.36,.8],[.2,.95],[.3,1.05]],'#f2b53c',{band:[.5,.95]});const cs=Math.abs(x)>3?['#ff7fae','#ffe1ea','#f0468a']:MAR;for(let i=0;i<46;i++){const a=rr(0,6.28),q=Math.sqrt(R())*s*.78;fl(p[0]+Math.cos(a)*q,p[1]-s*1.5+Math.sin(a)*q,s*.17,pick(cs),R()<.5?1:0)}}
 // ---- arquerias laterales
 for(const s of[-1,1]){const M=muro(s*7.3,5.5,s*7.3,15),n=4,us=[1.3,3.55,5.8,8.05];
  arqueria(M,us,1.72,0,2.9,4.5,5.3,'#e3a02f',{t:.45,grad:lin(s<0?0:W,0,s<0?900:W-900,0,'#c9762b','#f0b03c','#ffd066'),dentro:u=>{const a=M.p(u-1.4,5,-2),b=M.p(u+1.4,0,-2);g.fillStyle=lin(0,a[1],0,b[1],'#3b1262','#8c2076','#ff7a72');g.fillRect(0,0,W,1100);for(let i=0;i<12;i++){const x=u-1.3+i*.24;guirluz([M.p(x,5,-1.2),M.p(x,.1,-1.2)],Math.max(13,M.s(u)*.13),Math.max(2,M.s(u)*.018),pick(['#ffd98a','#ffd98a','#ffb0d8']))}const c2=us.indexOf(u)%2?['#ff7a1f','#ff4f93']:['#ff4f93','#ff7a1f'];cortina(u-.9,u-.05,4.5,u-.66,1.75,0,.26,c2[0],{m:(x,y)=>M.p(x,y,-.3),n:6});cortina(u+.9,u+.05,4.5,u+.66,1.75,0,.26,c2[1],{m:(x,y)=>M.p(x,y,-.3),n:6});const q=M.p(u,3.05,-.2);farol(q[0],q[1],M.s(u)*.42,pick(['#ff8a1f','#e0307a','#ffb52b']),{cad:M.s(u)*1.5})}})
  friso(M,0,9.5,4.85,5.3,.12,'#c2185b','#ffd25a',.44);box(M,0,5.3,9.5,5.5,0,.45,'#ffcf5c');for(let i=0;i<14;i++){const u=.1+i*.69;poly(M.m([[u,5.5],[u-.05,5.7],[u+.12,5.85],[u+.17,6.05],[u+.22,5.85],[u+.4,5.7],[u+.34,5.5]],.3),i%2?'#ffe08a':'#ff8fb5',M.lw(u)*.7)}
  for(const u of[9.2,6.92,4.67,2.42])columna(M,u,.3,0,4.85,'#f6bd45',{d:.2})
  for(let i=3;i>=0;i--){const a=2.42+2.25*(i-1),b=a+2.25,r=M.s((a+b)/2)*.075;const A=M.p(a,4.78,.35),B=M.p(b,4.78,.35);guir(cat(A,B,M.s((a+b)/2)*.62),r,MAR);guir(cat(A,B,M.s((a+b)/2)*.34),r*.8,['#fff0d8','#ffd9e6']);for(const t of[0]){const P=M.p(b,4.75,.45);tira(P[0],P[1],M.s(b)*1.35,r*.95,MAR)}for(const t of[.25,.5,.75]){const q=cat(A,B,M.s((a+b)/2)*.62,4)[t*4];tira(q[0],q[1],M.s((a+b)/2)*(t===.5?.42:.3),r*.7,t===.5?['#f0468a']:['#fff0d8'],{cf:'#ff9a1f'})}}}
 // pedestales del pasillo
 for(const z of[12,10.4,9])for(const s of[-1,1]){const p=gp(s*3,z),k=cam.f/z;sombra(p[0],p[1]+4,k*.45,k*.1,.5);torno(p[0],p[1],k,[[.32,0],[.32,.1],[.2,.16],[.16,.5],[.2,.86],[.34,.95],[.34,1.02]],'#f2b53c',{recto:1,band:[.1,.16,.86,.95],top:'#ffe08a'});const cs=z===10.4?MAR:ROS;const B=[];for(let i=0;i<70;i++){const a=rr(0,6.28),q=Math.sqrt(R())*k*.43;B.push([p[0]+Math.cos(a)*q,p[1]-k*1.42+Math.sin(a)*q])}for(let i=0;i<9;i++){const a=rr(-3.4,.3);hoja(p[0]+Math.cos(a)*k*.34,p[1]-k*1.42+Math.sin(a)*k*.34,k*.24,a,'#4d9a3c')}B.forEach(q=>fl(q[0],q[1],k*.085,pick(cs),R()<.5?1:0));const d=gp(s*2.35,z-.2);diya(d[0],d[1],k*.11)}
 for(let z=12.2;z>7.6;z-=.52)for(const s of[-1,1]){const p=gp(s*1.95,z);diya(p[0],p[1],1400/z*.075)}
 // ---- toldo de luces y telas
 const top=[1280,-60];for(const s of[-1,1]){const M=muro(s*7.3,5.5,s*7.3,15);const cs=['#ff8a2a','#f0468a','#ffb52b','#e0307a'];
  for(let i=0;i<4;i++){const ua=9.4-i*1.9,ub=ua-1.5,a=M.p(ua,5.5,.2),b=M.p(ub,5.5,.2);const A=t=>{const q=L2(top,a,t);return[q[0]+s*i*26*(1-t),q[1]+(90+i*10)*4*t*(1-t)*.7]},B=t=>{const q=L2(top,b,t);return[q[0]+s*(i*26+26)*(1-t),q[1]+(90+i*10)*4*t*(1-t)*.55]};tela(A,B,5,cs[i],{lw:4,trim:2})}
  for(let i=0;i<9;i++){const q=M.p(9.4-i*.95,5.45,.3);guirluz(cat([1280+s*i*12,-10],q,150+i*9),21+i*1.4,3+i*.32)}}
 arana(1280,262,190,{cad:300});arana(700,215,105,{cad:300});arana(1860,215,105,{cad:300})
 // reflejo
 const r0=reflejo(905,.6,6),q0=r0.getContext('2d');q0.globalCompositeOperation='destination-in';q0.fillStyle=lin(0,905,0,985,'rgba(0,0,0,0)','#000000');q0.fillRect(0,0,W,H);const rf=r0;g.save();ruta([gp(-7.2,15),gp(7.2,15),gp(7.2,2.8),gp(-7.2,2.8)]);g.clip();g.globalCompositeOperation='screen';g.globalAlpha=.8;g.drawImage(rf,0,0);g.restore()
 // petalos
 for(let i=0;i<170;i++){const z=rr(3.9,11),x=rr(-6,6);if(Math.abs(x)<1.3&&R()<.7)continue;const p=gp(x,z),k=1400/z*.05;g.save();g.translate(...p);g.scale(1,.5);g.rotate(rr(0,6.2));hoja(0,0,k*2.9,0,pick(['#ff5f9a','#ffb52b','#ff8a2a','#ffd0df']),1.5);g.restore()}
 // luz ambiente
 capa('multiply',lin(0,0,0,H,'#c9b4f0','#ffe4d4','#fff0e0','#d79ac4'));capa('soft-light',rad(1280,560,80,1100,al('#ffd070',.75),al('#ff7a5a',.2),al('#30105a',.5)))
 luces()
 // primer plano: telones y guirnaldas en las esquinas
 for(const s of[-1,1]){const X=x=>s<0?x:W-x;sombra(X(30),1186,210,30,.6);cortina(X(-60),X(560),-30,X(20),760,1180,120,s<0?'#d81e66':'#d81e66',{n:9,lw:6,trim:2});for(let i=0;i<7;i++)tira(X(60+i*84),-20,[560,430,330,262,200,150,105][i],21,i%2?['#ffe9d6','#ffd9e6']:MAR)}
 swag([-20,-20],[900,-40],40,150,6,'#ff8a2a',{lw:6,trim:1});swag([W+20,-20],[W-900,-40],40,150,6,'#ff8a2a',{lw:6,trim:1});guir(cat([-20,-6],[900,-30],165),19,MAR);guir(cat([W+20,-6],[W-900,-30],165),19,MAR)
 for(const s of[-1,1])for(let i=0;i<5;i++)bomb(s<0?40+i*9:W-40-i*9,0,1)
 capa('screen',rad(1280,640,100,1300,al('#ffb45a',.22),al('#ff6a8a',.06),al('#000000',0)));luces();vineta(.55,'#2a0a3a')}

// ============================================================ BUFFET
E.indian_buffet=()=>{ini(23,'#240d14',{hy:640});const z=12.5
 g.fillStyle='#7a2440';g.fillRect(0,0,W,H)
 // techo de madera + telas
 for(let i=-9;i<9;i++)poly([pr(i,6.2,3),pr(i+1,6.2,3),pr(i+1,6.2,z),pr(i,6.2,z)],i%2?'#a04a2c':'#8c3e28',3);for(let k=4;k<z;k+=1.4)box(muro(-9,k,9,k),0,5.95,18,6.2,-.15,.15,'#b85c30')
 // suelo alfombra
 g.fillStyle='#b3264a';g.fillRect(0,820,W,H);poly([gp(-9,2),gp(9,2),gp(9,z),gp(-9,z)],lin(0,820,0,H,'#d63a5c','#8f1a44'),5)
 const mot=(x,zz,r,a,b)=>{const e=(q,n,w)=>{const p=[];for(let i=0;i<=n*6;i++){const t=i/(n*6)*6.283,k=q*(1+w*Math.cos(t*n));p.push(gp(x+Math.cos(t)*k,zz+Math.sin(t)*k))}return p};const l=Math.max(1,1400/zz*.008);poly(e(r,8,.16),a,l,'#5a0e2c');poly(e(r*.66,8,.2),b,l,'#5a0e2c');poly(e(r*.3,6,.15),'#ffd98a',l*.8,'#5a0e2c')}
 for(let q=3.1;q<z-1.6;q+=1.45)for(let x=-7;x<=7;x++){const r=Math.round((q-3.1)/1.45),X=x*1.35+(r%2?.67:0);if(Math.abs(X)>5.3)continue;const cd=mix('#f0a040','#8f1a44',Math.max(0,.5-(q-3)*.1));for(const s of[-1,1]){const p=[];for(let i=0;i<=16;i++){const t=i/16;p.push(gp(X+s*(.675*t+.12*Math.sin(t*6.283)),q+1.45*t))}line(p,Math.max(1.6,1400/q*.016),cd);for(const t of[.3,.5,.7]){const a=gp(X+s*(.675*t+.12*Math.sin(t*6.283)),q+1.45*t),k=1400/q*.05;if(t===.5){for(let j=0;j<6;j++){const b=j*1.047;poly(ell(a[0]+Math.cos(b)*k*1.3,a[1]+Math.sin(b)*k*.5,k*.75,k*.3,0,6.3,8),j%2?'#1f8a86':cd,1.6,'#5a0e2c')}poly(ell(a[0],a[1],k*.7,k*.28,0,6.3,8),'#ffd98a',1.6,'#5a0e2c')}else poly(ell(a[0],a[1],k*.8,k*.33,0,6.3,8),'#3f9a5a',1.4,'#5a0e2c')}}const z9=gp(X,q+.72),k9=1400/(q+.72)*.07;}
 for(let q=3.1;q<z-1.6;q+=1.45)for(let x=-7;x<=7;x++)if(Math.abs(x*1.35)<5)mot(x*1.35+(Math.round((q-3.1)/1.45)%2?.67:0),q,.36,mix('#f09a3a','#8f1a44',Math.max(0,.55-(q-3)*.12)),mix('#a5164a','#5a0e2c',.3));
 for(const[x,w,c]of[[5.6,.5,'#f5b83a'],[5.5,.3,'#1f8a86'],[5.44,.12,'#f5b83a']])for(const s of[-1,1])poly([gp(s*x,2),gp(s*(x+w-(5.6-x)*.2),2),gp(s*(x+w-(5.6-x)*.2),z),gp(s*x,z)],c,2.5)
 for(const s of[-1,1])for(let q=3;q<z-.5;q+=.42){const a=gp(s*6.5,q),k=1400/q*.1;poly([[a[0]-k,a[1]],[a[0],a[1]-k*.36],[a[0]+k,a[1]],[a[0],a[1]+k*.36]],'#f5b83a',1.8,'#5a0e2c')}poly([gp(-5.9,z-1.15),gp(5.9,z-1.15),gp(5.9,z-.75),gp(-5.9,z-.75)],'#f5b83a',2.5)
 // pared del fondo
 const F=muro(-7.6,z,7.6,z),us=[1.5,4.55,7.6,10.65,13.7];
 arqueria(F,us,2.15,0,3,4.55,5.3,'#f0a848',{t:.5,grad:lin(0,150,0,830,'#ffc566','#f2a04a','#d9743f'),gema:'#1f9a94',dentro:u=>{const p=F.p(u,2.6,-.5),i=us.indexOf(u);g.fillStyle=rad(p[0],p[1],10,260,'#ffd98a','#f07f4a','#9c2450');g.fillRect(p[0]-300,0,600,900);/*celosia*/for(let a=-8;a<9;a++)for(let b=0;b<14;b++){const q=F.p(u+a*.16+(b%2)*.08,.9+b*.28,-.5);line(ell(q[0],q[1],9,15,0,6.283,8),2,'#8f2a3c')}const c=i%2?'#ff4f93':'#ff8a1f';cortina(u-1.15,u+.1,4.6,u-.85,1.9,0,.3,c,{m:(x,y)=>F.p(x,y,-.3),n:6,trim:2,lw:3.5});cortina(u+1.15,u-.1,4.6,u+.85,1.9,0,.3,c,{m:(x,y)=>F.p(x,y,-.3),n:6,trim:2,lw:3.5})}})
 friso(F,0,15.2,4.85,5.3,.12,'#1f8a86','#ffd25a',.44);box(F,0,5.3,15.2,5.5,0,.4,'#ffcf5c');for(const u of[3.02,6.07,9.12,12.17])columna(F,u,.32,0,4.85,'#ffd07a',{d:.2})
 for(let i=0;i<5;i++){const a=i*3.05-.02,b=a+3.05,A=F.p(a,4.7,.4),B=F.p(b,4.7,.4);guir(cat(A,B,78),11,MAR);guir(cat(A,B,42),8.5,['#fff0d8','#ffd9e6']);tira(B[0],B[1],150,10);const m=cat(A,B,78,2)[1];tira(m[0],m[1],52,8,['#f0468a'],{cf:'#ffb52b'})}
 // paredes laterales
 for(const s of[-1,1]){const M=muro(s*7.6,5,s*7.6,z);poly(M.q(0,0,7.5,6.2),lin(s<0?0:W,0,s<0?800:W-800,0,'#a8433c','#e88a48'),5);const U=[1.6,4,6.3];for(const u of U){poly(M.m(arco(u-.95,.9,u+.95,2.9,4.3,4)),'#ffd98a',M.lw(u));const q=M.m(arco(u-.8,1,u+.8,2.9,4.1,4));poly(q,'#2b1a58',M.lw(u));clip(q,()=>{const p=M.p(u,3);g.fillStyle=lin(0,p[1]-300,0,p[1]+300,'#1b1450','#5a2280','#e0567a');g.fillRect(p[0]-400,0,800,1000);for(let k=0;k<14;k++){const w=M.p(u+rr(-.8,.8),rr(2,4),-.3);bomb(w[0],w[1],rr(1.5,2.6),'#fff0cc')}mata(...M.p(u-.4,1,-.3),M.s(u)*.55,'#2f5a52');mata(...M.p(u+.5,.9,-.3),M.s(u)*.5,'#376a52');for(const k of[-.26,.26])line(M.m([[u+k,1],[u+k,4]]),M.lw(u)*1.3,'#8a4a24')});cortina(u-1,u-.1,4.4,u-.85,2,.5,.24,'#ff6aa4',{m:(x,y)=>M.p(x,y,.12),n:5,trim:2});cortina(u+1,u+.1,4.4,u+.85,2,.5,.24,'#ff9a2a',{m:(x,y)=>M.p(x,y,.12),n:5,trim:2})}
  box(M,0,.0,7.5,.75,0,.1,'#1f7a78');for(let i=0;i<13;i++)poly(M.m([[.1+i*.57,.15],[.55+i*.57,.15],[.55+i*.57,.6],[.1+i*.57,.6]],.1),'#2fa09a',M.lw(i*.57)*.5);friso(M,0,7.5,4.85,5.3,.1,'#1f8a86','#ffd25a',.44);box(M,0,5.3,7.5,5.5,0,.35,'#ffcf5c');for(let u=7.5;u>0;u-=2.4){const A=M.p(u,4.75,.3),B=M.p(u-2.4,4.75,.3),S=M.s(u-1.2);guir(cat(A,B,S*.5),S*.08);tira(A[0],A[1],S*1.1,S*.072)}}
 // telas del techo
 for(const s of[-1,1]){const cs=['#ff8a2a','#f0468a','#ffc23a','#e0307a','#ff8a2a'];for(let i=0;i<5;i++){const a=pr(s*7.4,5.75,12-i*1.45),b=pr(s*7.4,5.75,10.9-i*1.45),c=[1280,70];tela(t=>{const q=L2(c,a,t);return[q[0],q[1]+(60+i*16)*4*t*(1-t)]},t=>{const q=L2(c,b,t);return[q[0],q[1]-i*10*(1-t)+(50+i*12)*4*t*(1-t)]},5,cs[i],{trim:2})}for(let i=0;i<6;i++)guirluz(cat([1280,70],pr(s*7.3,5.5,12-i*1.2),110+i*18),24,3.4)}
 // mesas
 const olla=(x,y,s,c,t)=>{const Cu=t===2?'#f0b63e':'#d9773a';if(t===1){/*chafing*/poly([[x-s*.75,y-s*.34],[x+s*.75,y-s*.34],[x+s*.7,y-s*.12],[x-s*.7,y-s*.12]],'#e8b23a',3);for(const k of[-.6,.6])line([[x+k*s,y-s*.12],[x+k*s*1.1,y+s*.1]],5,'#8a5a1c');torno(x,y-s*.36,s,[[.78,0],[.76,.12],[.55,.42],[.15,.58],[.08,.6],[.13,.7],[.02,.78]],'#f0c25a',{tilt:.1});return}
  sombra(x,y+2,s*.75,s*.18,.45);const q=torno(x,y,s,[[.42,0],[.6,.1],[.78,.38],[.74,.68],[.56,.84],[.68,.98]],Cu,{band:[.38,.84],top:lt(Cu,.35),tilt:.2});for(const k of[-1,1])line(ell(x+k*s*.79,y-s*.5,s*.1,s*.14),5,'#8a3f1c');for(let i=-3;i<4;i++)poly(ell(x+i*s*.19,y-s*.52+Math.abs(i)*-s*.012,s*.055,s*.08,0,6.3,8),lt(Cu,.4),1.6)
  poly(ell(q.x,q.y+1,q.r*.84,q.ry*.78),c,3);clip(ell(q.x,q.y+1,q.r*.84,q.ry*.78),()=>{for(let i=0;i<11;i++){const a=rr(0,6.3),k=Math.sqrt(R())*.7;poly(ell(q.x+Math.cos(a)*q.r*k,q.y+Math.sin(a)*q.ry*k,s*.085,s*.05,0,6.3,9),pick([lt(c,.3),dk(c,.15),lt(c,.5)]),1.4)}for(let i=0;i<8;i++)hoja(q.x+rr(-.5,.5)*q.r,q.y+rr(-.4,.4)*q.ry,s*.09,rr(0,6),'#4fae3c',1)})
  line([[x+s*.22,q.y],[x+s*.72,q.y-s*.52]],7);line([[x+s*.22,q.y],[x+s*.72,q.y-s*.52]],3.6,'#ffd98a');g.save();g.globalAlpha=.3;for(const k of[-.2,.12]){const p=[];for(let i=0;i<=14;i++)p.push([x+k*s+Math.sin(i*.7+k*9)*s*.07,q.y-s*.1-i*s*.06]);line(p,7,'#fff4e0')}g.restore()}
 const plato=(x,y,s,c,n)=>{sombra(x,y+3,s*1.1,s*.25,.4);poly(ell(x,y,s,s*.26),'#e8b23a',3);poly(ell(x,y-3,s*.84,s*.2),'#ffe08a',2);for(let j=0;j<n;j++)for(let i=0;i<n-j;i++)poly(ell(x+(i-(n-j-1)/2)*s*.36,y-s*.14-j*s*.25,s*.2,s*.18),pick([c,lt(c,.15),dk(c,.08)]),2.4)}
 const mesa=(x0,x1,zz,cf,c2)=>{const M=muro(x0,zz,x1,zz),l=M.L,S=M.s(0);sombra((M.p(0,0)[0]+M.p(l,0)[0])/2,M.p(0,0)[1]+6,S*l*.55,S*.22,.55);box(M,0,.04,l,1.0,-1.1,0,cf);const q=M.q(0,.04,l,1);clip(q,()=>{const n=Math.round(l*5);for(let i=0;i<n;i++){const u=i/n*l;poly(M.m([[u,.04],[u+.07,.04],[u+.05,1],[u+.02,1]]),al(dk(cf,.45),.55),0);poly(M.m([[u+.11,.04],[u+.15,.04],[u+.13,1],[u+.11,1]]),al(lt(cf,.5),.45),0);line(M.m([[u+.07,.04],[u+.05,.8]]),1.8)}rect(M,0,.04,l,.16,'#f5c542',.01,.6)});ruta(q);g.lineWidth=5;g.strokeStyle=st.ink;g.stroke();const n=Math.round(l/1.15);for(let i=0;i<n;i++){const a=M.p(i/n*l,1,.03),b=M.p((i+1)/n*l,1,.03);swag(a,b,2,S*.3,4,c2,{lw:3.5,st:16,trim:1});}for(let i=0;i<n;i++){const a=M.p(i/n*l,1,.03),b=M.p((i+1)/n*l,1,.03);guir(cat(a,b,S*.36),S*.062);if(i)tira(a[0],a[1],S*.38,S*.055,ROS)}poly([M.p(-.06,1,.05),M.p(l+.06,1,.05),M.p(l+.06,1,-1.15),M.p(-.06,1,-1.15)],lt(cf,.45),4);return M}
 const CU=['#f08a1c','#c9341c','#f2c230','#3f8f3a','#e8642a','#fff0d0','#b3471e','#f5a53a'];let k=0
 for(const[x0,x1,cf,c2]of[[-6.3,-1.15,'#d81e66','#ff9a2a'],[1.15,6.3,'#d81e66','#ff9a2a']]){const M=mesa(x0,x1,10.4,cf,c2);const S=M.s(0);for(let i=0;i<5;i++){const p=M.p(.55+i*1.02,1,-.8);if(i%2)olla(p[0],p[1],S*.5,CU[k++%8],1);else{const s=S*.36;torno(p[0],p[1],s,[[.5,0],[.2,.15],[.16,.9],[.5,1.1],[.55,1.2]],'#e8b23a',{band:[.9]});for(let j=0;j<24;j++){const a=rr(0,6.3),q=Math.sqrt(R())*s*.75;fl(p[0]+Math.cos(a)*q,p[1]-s*1.6+Math.sin(a)*q*.8,s*.19,pick(i===2?ROS:MAR),R()<.5?1:0)}}}
  for(let i=0;i<5;i++){const p=M.p(.55+i*1.02,1,-.25);if(i===1||i===3)plato(p[0],p[1],S*.36,pick(['#c9772a','#f2c76a','#fff0dc']),4);else olla(p[0],p[1],S*.43,CU[k++%8],i===2?2:0)}for(let i=0;i<4;i++){const p=M.p(1.06+i*1.02,1,-.12);diya(p[0],p[1],S*.085)}}
 // mesa de postres central al fondo
 {const M=mesa(-.95,.95,11.5,'#1f8a86','#ffc23a'),p=M.p(.95,1,-.5);for(let j=0;j<4;j++){const r=[92,70,48,28][j],y=p[1]-j*50;torno(p[0],y,10,[[1.2,0],[.9,2],[1.2,4.6]],'#e8b23a');poly(ell(p[0],y-46,r,r*.2),'#ffe08a',3);const n=[8,6,4,2][j];for(let i=0;i<n;i++)poly(ell(p[0]+(i-(n-1)/2)*r*1.75/n,y-56,13,12),pick(['#f2a53a','#c9642a','#fff0dc','#ff9ab8']),2.4)}}
 // plantas en esquinas
 for(const s of[-1,1]){const p=gp(s*6.75,8.6);maceta(p[0],p[1],118,'#e0a23a',{tipo:'palma'})}
 // faroles colgados a distinta altura
 const fa=['#ff8a1f','#e0307a','#2fb0a6','#ffc23a','#8a4fd0'];[[250,300,72],[520,205,54],[790,285,60],[1010,190,44],[1550,190,44],[1770,285,60],[2040,205,54],[2310,300,72]].forEach(([x,y,s],i)=>farol(x,y,s,fa[i%5],{cad:y+20}));arana(1280,235,150,{cad:300})
 capa('multiply',lin(0,0,0,H,'#d9b8d0','#fff0e0','#fff4e6','#d090a8'));capa('soft-light',rad(1280,600,80,1250,al('#ffd880',.7),al('#ff9a5a',.15),al('#3a0a4a',.55)));luces()
 swag([-30,-30],[760,-50],40,140,6,'#d81e66',{lw:6,trim:1});swag([W+30,-30],[W-760,-50],40,140,6,'#d81e66',{lw:6,trim:1});guir(cat([-20,-10],[760,-40],155),19);guir(cat([W+20,-10],[W-760,-40],155),19);for(let i=0;i<4;i++){tira(40+i*70,-10,[420,300,210,160][i],19,i%2?ROS:MAR);tira(W-40-i*70,-10,[420,300,210,160][i],19,i%2?ROS:MAR)}
 vineta(.5,'#3a0a30')}

// ============================================================ HOLI
E.holi_street=()=>{ini(37,'#2a1620',{hy:800,h:1.6})
 g.fillStyle=lin(0,0,0,820,'#3fa9e8','#8fd3f5','#ffe9c4');g.fillRect(0,0,W,900);luz(1500,170,520,'#fff2b8',.6)
 const nb=(x,y,s)=>{g.fillStyle=al('#ffffff',.95);const c=[[0,0,1],[-.9,.25,.7],[.9,.2,.75],[1.6,.42,.45],[-1.6,.45,.45],[.3,.35,.9]];g.beginPath();for(const[a,b,r]of c){g.moveTo(x+a*s+r*s,y+b*s);g.ellipse(x+a*s,y+b*s,r*s*.75,r*s*.55,0,0,7)}g.fill();g.fillStyle=al('#bfe0f2',.7);g.beginPath();g.ellipse(x+.2*s,y+.62*s,s*1.5,s*.2,0,0,7);g.fill()};nb(1130,250,70);nb(1560,380,54);nb(1330,120,46)
 // palacio al fondo
 {const B=muro(-9,46,9,46);poly(B.q(0,0,18,10),'#f0b79a',3);for(let i=0;i<8;i++)for(let j=0;j<3;j++)if(!((i>1&&i<6&&j<2)||i===3||i===4))poly(B.m(arco(1+i*2.1,1+j*3,2.3+i*2.1,2.2+j*3,3+j*3,2)),'#b9727a',2);{const q=B.m(arco(6.2,0,11.8,4.2,7.4,4));poly(B.m(arco(5.6,0,12.4,4.3,8.3,4)),'#fff0dc',4);poly(q,lin(0,560,0,840,'#9fdcf5','#ffe9c4'),4);clip(q,()=>{for(let i=0;i<7;i++){const p=B.p(6+i,0);mata(p[0],p[1]-14,34,'#7fbf7a')}})}for(const x of[2,6,9,12,16]){const p=B.p(x,10),s=x===9?84:52;torno(p[0],p[1],s,[[.5,0],[.5,.35],[.62,.38],[.62,.45],[.52,.5],[.52,.72],[.34,.98],[.05,1.12],[.02,1.3]],'#f7cbb0',{band:[.38,.45]})}}
 capa('source-over',lin(0,450,0,830,al('#ffe9c4',.05),al('#ffe9c4',.32)),1,0,450,W,400)
 // arco puerta
 // suelo
 g.fillStyle=lin(0,830,0,H,'#f5dfb8','#f2d3a4','#e2b988');g.fillRect(0,838,W,H)
 const zs=[2.9,3.35,3.9,4.55,5.3,6.2,7.2,8.4,9.8,11.5,13.5,16,19,23,28,35,44];embaldosado(zs,rango(-8,8,1),(q,i,j,s)=>{const o=(i%2)*.5,w=[L2(q[0],q[1],o),L2(q[0],q[1],1+o),L2(q[3],q[2],1+o),L2(q[3],q[2],o)];poly(w,pick(['#f4dcb2','#f7e3bd','#efd3a5','#f5dcb0']),Math.max(1,s*.006),'#b98e68')})
 // manchas suaves de polvo de color
 const CP=['#ff3f8e','#ffc21f','#27b8e8','#7ac93a','#ff7f1f','#9a4fe0'];for(let i=0;i<46;i++){const s=i%2?1:-1,z=rr(4.2,22),x=s*rr(1.9,4.9),p=gp(x,z),r=1400/z*rr(.3,.8),c=pick(CP);g.save();g.translate(...p);g.scale(1,.24);g.fillStyle=rad(0,0,0,r,al(c,.6),[.5,al(c,.3)],al(c,0));g.fillRect(-r,-r,2*r,2*r);g.restore();for(let k=0;k<9;k++){g.fillStyle=al(c,.75);ruta(ell(p[0]+rr(-1.1,1.1)*r,p[1]+rr(-.26,.26)*r,rr(1,4.5)*9/z+1,rr(1,3)*6/z+1,0,6.3,7));g.fill()}}
 // casas
 const PAL=[['#f7a6b4','#fff0e0'],['#8fd0cf','#fff6e0'],['#f9cf7c','#fff3df'],['#b9a6e0','#fff0e6'],['#f5a07a','#fff0dc'],['#9ccf9a','#fff6e0'],['#f0a0c4','#fff0e0']]
 for(const s of[-1,1]){const zz=[[22,40],[16,22],[11.4,16],[7.6,11.4],[3.6,7.6]];zz.forEach(([a,b],i)=>{const M=muro(s*5.4,a,s*5.4,b),L=M.L,[c,t]=PAL[(i*2+(s>0?3:0))%7],hh=[8.6,7.4,8.4,7.2,8.8][(i+(s>0?2:0))%5],C=mix(c,'#ffe6c8',i===0?.35:i===1?.15:0),lz=M.lw(L/2);
   // costado visible
   poly(M.q(0,0,L,hh),lin(...M.p(0,hh).slice(0,1),0,M.p(L,0)[0],0,s>0?dk(C,.16):C,s>0?dk(C,.06):lt(C,.14)),lz);
   if(i>3-0&&i<5||i===3){} 
   ladrillos(M,.2,1,L-.4,hh-1,i?9:0,dk(C,.35))
   box(M,0,0,L,.55,0,.12,mix(t,C,.3));const n=i===0?4:Math.max(1,Math.round(L/2.1)),w=L/n
   friso(M,0,L,3.35,3.7,.1,t,dk(C,.18),.4);box(M,0,3.7,L,3.86,0,.35,t)
   for(let k=n-1;k>=0;k--){const u=(k+.5)*w;if((k+i)%2)puerta(M,u,1.15,2.5,pick(['#2a8a96','#c8502f','#3a5fb0','#8a4a2a']),{marco:t});else ventana(M,u,1.1,.85,1.5,{arco:1,marco:t,post:pick(['#2a8a96','#3a9a6a','#c8502f'])})
    if((k+i)%2===0&&i)jharokha(M,u,4.7,1.55,2.5,mix(C,t,.55),{cup:pick(['#e8823a','#d9566a','#3a9aa0']),d:.7});else{ventana(M,u,4.45,.8,1.7,{arco:1,marco:t,post:i?pick(['#2a8a96','#3a9a6a']):0});if(i){box(M,u-.85,4.0,u+.85,4.14,0,.75,t);balaustrada(M,u-.78,u+.78,4.14,.62,.62,t,{sp:.2});for(const q of[-.5,.45]){const p=M.p(u+q,4.8,.68);mata(p[0],p[1],M.s(u)*.2,'#4d9a3c',{fl:['#ff5f9a','#ffc93a'],nf:9})}}}}
   box(M,-.05,hh-.35,L+.05,hh-.1,0,.45,t);for(let k=0;k<L/.34;k++){const u=k*.34+.05;poly(M.m([[u,hh-.1],[u,hh+.18],[u+.13,hh+.38],[u+.26,hh+.18],[u+.26,hh-.1]],.4),k%2?t:lt(C,.25),M.lw(u)*.7)}
   if(i>1){const A=M.p(.2,3.6,.4),B=M.p(L-.2,3.6,.4),S=M.s(L/2);guir(cat(B,A,S*.4),Math.max(5,S*.065))}
   const pp=M.p(L*.96,3.0,.55);if(i>1)farol(pp[0],pp[1],M.s(L)*.26,'#ffb52b',{cad:M.s(L)*.5})})}
 // sombra de la acera izquierda sobre la calle
 g.save();g.globalCompositeOperation='multiply';g.fillStyle=al('#a88fc0',.55);ruta([gp(5.4,3),gp(5.4,44),gp(3.3,44),gp(3.3,3)]);g.fill();g.restore()
 // mesas de polvo
 const mesa=(s,z)=>{const M=muro(s*4.7,z,s*4.7,z+2.5),l=2.5,cf=pick(['#e0307a','#2a9aa6','#ff8a1f','#8a4fd0']),S=M.s(1);const p0=gp(s*4.1,z+1.2);sombra(p0[0],p0[1],S*1.1,S*.26,.45);
  box(M,0,0,l,.85,0,1.0,cf);for(let i=0;i<9;i++){const d=i*.112;poly([M.p(0,0,d),M.p(0,0,d+.045),M.p(0,.85,d+.03),M.p(0,.85,d+.01)],al(dk(cf,.45),.5),0);line([M.p(0,0,d+.045),M.p(0,.7,d+.035)],2)}{const a=M.p(0,.85,.02),b=M.p(0,.85,1);guir(cat(a,b,M.s(0)*.22),M.s(0)*.05)}const q=M.q(0,0,l,.85,1);clip(q,()=>{for(let i=0;i<9;i++){const u=i*.28;poly(M.m([[u,0],[u+.1,0],[u+.08,.85],[u+.03,.85]],1),al(dk(cf,.4),.5),0);line(M.m([[u+.1,0],[u+.08,.7]],1),2)}});for(let i=0;i<3;i++){const a=M.p(i*l/3,.85,1.02),b=M.p((i+1)*l/3,.85,1.02);if(Math.abs(a[0]-b[0])>6)guir(cat(a,b,S*.24),S*.05)}
  for(let j=0;j<2;j++)for(let i=3;i>=0;i--){const P=M.p(.34+i*.6,.87,.3+j*.42),k=1400/M.p3(.34+i*.6,0,0)[2]*.25,c=CP[(i+j*2+Math.round(z))%6];poly(ell(P[0],P[1],k,k*.3),'#d08a3c',3);poly(ell(P[0],P[1]-k*.06,k*.9,k*.24),'#f2b866',2);const h=[];for(let a=0;a<=16;a++){const t=a/16*2-1;h.push([P[0]+t*k*.82,P[1]-k*.05-k*1.0*Math.pow(1-t*t,.9)*(1-.35*Math.abs(t))+rr(-1,1)])}h.push(...ell(P[0],P[1]-k*.05,k*.82,k*.2,0,Math.PI,10));poly(h,c,3);clip(h,()=>{g.fillStyle=al(dk(c,.4),.45);ruta([[P[0]+k*.1,P[1]-k*1.1],[P[0]+k,P[1]-k],[P[0]+k,P[1]+k*.3],[P[0]-k*.1,P[1]+k*.3],[P[0]+k*.3,P[1]-k*.3]]);g.fill();g.fillStyle=al(lt(c,.7),.6);ruta(ell(P[0]-k*.28,P[1]-k*.5,k*.13,k*.26));g.fill()})}}
 for(const z of[15.5,12.2,8.9])for(const s of[-1,1])mesa(s,z)
 for(const[s,z]of[[-1,8.15],[1,8.15],[-1,11.7],[1,15]]){const p=gp(s*4.6,z);maceta(p[0],p[1],1400/z*.55,'#c8643a',{fl:['#ff5f9a','#ffc93a','#ffffff'],r:.6})}
 for(const[x,z,c]of[[-3.3,9.6,0],[-2.9,12.5,1],[3.2,10.2,2],[2.7,13.4,0],[-2.5,17,5],[3.4,17,3]]){const p=gp(x,z),k=1400/z;for(let i=0;i<15;i++){const a=rr(0,6.3),q=rr(0,.75)*k,r=rr(.25,.6)*k,X=p[0]+Math.cos(a)*q,Y=p[1]-k*.95+Math.sin(a)*q*.75;g.fillStyle=rad(X,Y,0,r,al(CP[c],.34),[.6,al(CP[c],.14)],al(CP[c],0));g.fillRect(X-r,Y-r,2*r,2*r)}for(let i=0;i<34;i++){g.fillStyle=al(CP[c],.85);ruta(ell(p[0]+rr(-1,1)*k,p[1]-k*.95+rr(-.8,.8)*k,rr(1.5,5),undefined,0,6.3,7));g.fill()}}
 // banderines en capas
 const ban=(a,b,sg,s,n)=>{const p=cat(a,b,sg,60);line(p,Math.max(2,s*.06));camino(p,s*1.05).forEach((q,i)=>{const c=[...CP,'#ffffff'][i%6];const sw=rr(-.12,.12)*s;if(n)poly([[q[0]-s*.44,q[1]],[q[0]+s*.44,q[1]],[q[0]+sw,q[1]+s]],c,Math.max(2,s*.055));else{const w=s*.42,t=[[q[0]-w,q[1]],[q[0]+w,q[1]],[q[0]+w+sw,q[1]+s*1.1]];for(let k=4;k>=0;k--)t.push([q[0]-w+k*w*.5+sw,q[1]+s*(k%2?1.0:1.18)]);poly(t,c,Math.max(2,s*.055));for(let k=-1;k<2;k++)poly(ell(q[0]+k*w*.5+sw*.4,q[1]+s*.45,s*.07,s*.1,0,6.3,8),al('#ffffff',.75),0)}})}
 for(const[z,v,sg,t]of[[22,7.2,40,1],[17,7,60,0],[13,6.8,80,1],[10,6.3,105,0],[8,6,125,1]]){ban(pr(-5.2,v,z),pr(5.2,v+.3,z*1.06),sg,1400/z*.36,t)}
 for(const s of[-1,1])for(let i=0;i<5;i++)tira(s<0?30+i*62:W-30-i*62,-10,[360,270,190,130,80][i],20,i%2?['#ffe9d6','#ffd9e6']:MAR)
 ban([-30,70],[W+30,60],120,84,0)
 capa('multiply',lin(0,0,0,H,'#f2f0ff','#fff6e6','#fff2dc','#f2d8c8'));capa('soft-light',rad(1450,300,80,1500,al('#fff0a0',.7),al('#ffd9a0',.2),al('#5a3a90',.4)));luces();vineta(.32,'#5a2a50')}

// ============================================================ LONDRES INUNDADO
E.london_flood=()=>{ini(41,'#0e1119',{hy:800,h:1.7})
 g.fillStyle=lin(0,0,0,860,'#232c3e','#3d4c60','#7c93a3');g.fillRect(0,0,W,900)
 const caps=[[650,'#a3b6c2',90],[530,'#8a9fb0',115],[410,'#73889c',140],[295,'#5d7087',165],[190,'#4a5a72',190],[85,'#3a4760',220]];for(const[y,c,p]of caps){const q=[];let x=-60;while(x<W+200){q.push([x,y+rr(-38,38)+Math.sin(x/420+y)*45]);x+=p*rr(.7,1.4)}q.push([W+300,y]);nube(q,c);g.save();g.globalAlpha=.55;const q2=q.map(a=>[a[0]-18,a[1]-30]);nube(q2,dk(c,.2));g.restore()}
 // relámpago tenue detras de nubes
 luz(1700,330,420,'#bcd8ff',.32)
 // skyline + torre del reloj
 for(let i=0;i<34;i++){const x=780+i*34,h=rr(50,150);poly([[x,830],[x,830-h],[x+17,830-h-rr(0,26)],[x+40,830-h],[x+40,830]],'#5f7485',2,'#3d4f60')}
 {const B=muro(.6,64,4.6,64),c='#b9a97e',m=q=>mix(q,'#6f8797',.28);const C=m(c);box(B,0,0,4,20,-3,0,C);for(let i=0;i<4;i++)for(let j=0;j<7;j++)poly(B.m(arco(.35+i*.9,1+j*2.6,.95+i*.9,2.4+j*2.6,3+j*2.6,1)),m('#5d5348'),1.6);for(let j=0;j<8;j++)line(B.m([[0,.6+j*2.6],[4,.6+j*2.6]]),2);box(B,-.25,20,4.25,24.6,-3.2,.3,m('#cdbb8c'));
  box(B,0,24.6,4,26.8,-3,0,C);for(let i=0;i<6;i++)poly(B.m(arco(.2+i*.63,24.8,.65+i*.63,25.8,26.5,1)),m('#4a4540'),1.5);for(const u of[-.1,3.8])poly(B.m([[u,24.6],[u,27.5],[u+.15,28.7],[u+.3,27.5],[u+.3,24.6]],.2),C,2);poly(B.m([[-.2,26.8],[4.2,26.8],[3.1,29.4],[.9,29.4]]),m('#3f5a5c'),3);poly(B.m([[1,29.4],[3,29.4],[3,30.4],[1,30.4]]),m('#d0b260'),2.5);poly(B.m([[.9,30.4],[3.1,30.4],[2,34.4]]),m('#3f5a5c'),3);line(B.m([[2,34.4],[2,35.6]]),3.5);const k=B.p(2,22.3,.3);poly(ell(k[0],k[1],41),m('#8a7440'),3);poly(ell(k[0],k[1],35),'#fff0b8',3);for(let i=0;i<12;i++){const a=i*.5236;line([[k[0]+Math.cos(a)*27,k[1]+Math.sin(a)*27],[k[0]+Math.cos(a)*32,k[1]+Math.sin(a)*32]],2.6)}line([k,[k[0]+13,k[1]-11]],4.5);line([k,[k[0]-6,k[1]-25]],3);luz(k[0],k[1],210,'#ffd98a',.75)}
 capa('source-over',lin(0,500,0,850,al('#8fa6b4',0),al('#8fa6b4',.6)),1,0,500,W,360)
 // suelo calle
 g.fillStyle=lin(0,836,0,H,'#5d6f7e','#3d4a58','#262f3d');g.fillRect(0,836,W,H)
 for(const s of[-1,1]){poly([gp(s*3.9,2.8),gp(s*6,2.8),gp(s*6,40),gp(s*3.9,40)],'#56636f',3);for(let z=3.2;z<36;z*=1.13)line([gp(s*3.9,z),gp(s*6,z)],Math.max(1,11/z),'#232c38');line([gp(s*4.9,2.8),gp(s*4.9,40)],2,'#232c38');const K=muro(s*3.9,2.8,s*3.9,40);poly([pr(s*3.9,.14,2.8),pr(s*4.15,.14,2.8),pr(s*4.15,.14,40),pr(s*3.9,.14,40)],'#8b98a2',3);poly([gp(s*3.9,2.8),pr(s*3.9,.14,2.8),pr(s*3.9,.14,40),gp(s*3.9,40)],'#414d59',3)}
 for(let z=3.3;z<34;z*=1.36)poly([gp(-.09,z),gp(.09,z),gp(.09,z*1.17),gp(-.09,z*1.17)],'#a9b4ba',2)
 // casas
 const BR=['#8f3a32','#7c2f30','#9a4636','#84383a'];
 for(const s of[-1,1]){const w=4.6;for(let i=6;i>=0;i--){const a=3.2+i*w,M=muro(s*6,a,s*6,a+w),hz=i/9,c=mix(mix(BR[(i+(s>0?1:0))%4],'#2c3448',.25),'#8096a6',hz*.75),t=mix('#c9c6bc','#8096a6',.15+hz*.6),tj=mix('#39404f','#8096a6',hz*.7),hh=6.9+(i%2)*.25;
   poly([M.p(0,hh,.1),M.p(w,hh,.1),M.p(w,hh+2.6,-3),M.p(0,hh+2.6,-3)],tj,M.lw(1));for(let k=1;k<7;k++)line([M.p(0,hh+k*.37,-k*.44),M.p(w,hh+k*.37,-k*.44)],M.lw(1)*.4);
   {const K=(u,d)=>box(M,u,hh+.9,u+1.1,hh+3.5,-2.6,-1.7,dk(c,.1));K(w-1.2);for(let k=0;k<3;k++){const p=M.p(w-1+k*.36,hh+3.5,-2.1);torno(p[0],p[1],M.s(w,-2.1)*.6,[[.2,0],[.16,.15],[.14,.7],[.2,.8]],'#8a5040',{recto:1})}}
   poly(M.q(0,0,w,hh),c,M.lw(1));ladrillos(M,.1,.5,w-.1,hh-.4,Math.round(40-i*5),mix(c,'#14060c',.72));box(M,0,hh-.3,w,hh,0,.35,t);rect(M,0,3.45,w,3.65,t,.04)
   const V=(u,v,ww,h,d=0,lzz)=>{const N={...M,p:(a,b,e=0)=>M.p(a,b,e+d),lw:a=>M.lw(a)};N.m=(p,e=0)=>p.map(q=>N.p(q[0],q[1],e));N.q=(a,b,e,f,dd=0)=>[N.p(a,b,dd),N.p(e,b,dd),N.p(e,f,dd),N.p(a,f,dd)];N.p3=(a,b,e=0)=>M.p3(a,b,e+d);N.s=(a,e=0)=>M.s(a,e+d);ventana(N,u,v,ww,h,{marco:t,mad:lt(t,.3),cr:'#3a4a5e',luz:lzz});box(N,u-ww*.7,v+h*1.14,u+ww*.7,v+h*1.25,0,.14,t)};const f=()=>R()<.5
   V(3.55,4.3,.8,1.6,0,f());puertaL(M,3.5,1.0,2.35,pick(['#1f4a42','#2a3a6a','#5a1f2a']),t)
   // mirador
   box(M,.55,0,2.55,6.1,0,.75,c);box(M,.45,3.35,2.65,3.6,0,.88,t);box(M,.45,6.1,2.65,6.35,0,.9,t);poly([M.p(.45,6.35,.9),M.p(2.65,6.35,.9),M.p(2.1,7.5,0),M.p(1,7.5,0)],tj,M.lw(1));const L1=f(),L2b=f();V(1.1,1.15,.62,1.75,.75,L1);V(2.0,1.15,.62,1.75,.75,L1);V(1.1,4.1,.62,1.6,.75,L2b);V(2.0,4.1,.62,1.6,.75,L2b);ladrillos(M,.6,.1,2.5,.8,3,mix(c,'#14060c',.7));if(i<5)for(let k=0;k<22-i*4;k++){const v=.3+Math.floor(rr(0,48))*.115,d=rr(.05,.4),e=Math.min(.72,d+rr(.12,.3)),lw=M.lw(.5)*.5,cc=mix(c,'#14060c',.72);if(v>3.1&&v<3.7)continue;for(let r=0;r<Math.ceil(rr(1,3));r++){line([M.p(.55,v+r*.115,d),M.p(.55,v+r*.115,e)],lw,cc);const m=rr(d,e);line([M.p(.55,v+r*.115,m),M.p(.55,v+r*.115+.115,m)],lw,cc)}}
   // verja
   for(let k=0;k<13;k++){const u=.3+k*.2,l=M.lw(u,1.3)*1.1;line([M.p(u,0,1.25),M.p(u,1,1.25)],l,'#10131b')}for(const v of[.25,.85])line([M.p(.2,v,1.25),M.p(2.8,v,1.25)],M.lw(1,1.25)*1.3,'#10131b')}}
 function puertaL(M,u,w,h,c,t){for(let k=2;k>=0;k--)box(M,u-w*.8,0,u+w*.8,.16*(3-k),0,.35+k*.3,mix(t,'#3a4656',.3));const N={...M};const D=.48;poly(M.q(u-w*.75,D,u+w*.75,D+h+.5,.06),t,M.lw(u));poly(M.q(u-w*.5,D,u+w*.5,D+h*.84,.06),c,M.lw(u));poly(M.q(u-w*.5,D+h*.87,u+w*.5,D+h*1.06,.06),'#ffcf78',M.lw(u));luz(...M.p(u,D+h*.96),M.s(u)*.6,'#ffb552',.5);for(const a of[-.25,.25])for(const[b,e]of[[.08,.36],[.46,.78]])poly(M.q(u+w*a-w*.17,D+h*b,u+w*a+w*.17,D+h*e,.06),lt(c,.1),M.lw(u)*.6);poly(M.m(ell(u+w*.38,D+h*.42,.05,.05,0,6.3,8),.06),'#e8b23a',M.lw(u)*.5);box(M,u-w*.9,D+h+.5,u+w*.9,D+h+.7,0,.5,t)}
 // farolas
 const faro=(x,z)=>{const p=gp(x,z),k=1400/z;sombra(p[0],p[1],k*.3,k*.07,.5);torno(p[0],p[1],k,[[.17,0],[.17,.08],[.12,.14],[.11,.7],[.14,.76],[.06,.84],[.045,1.6],[.04,2.95],[.09,3.0],[.05,3.1],[.1,3.2]],'#1c2634',{recto:1,band:[.14,.7,.76,3],tilt:.14});const y=p[1]-k*3.2,a=k*.17,b=k*.28;line([[p[0]-k*.24,y+k*.35],[p[0]+k*.24,y+k*.35]],k*.045);const q=[[p[0]-a,y],[p[0]+a,y],[p[0]+b,y-k*.6],[p[0]-b,y-k*.6]];poly(q,rad(p[0],y-k*.3,0,k*.4,'#fff6c8','#ffd05a','#e8942a'),k*.025);line([[p[0],y],[p[0],y-k*.6]],k*.02);poly([[p[0]-b*1.15,y-k*.6],[p[0]+b*1.15,y-k*.6],[p[0]+a*.5,y-k*.82],[p[0]-a*.5,y-k*.82]],'#1c2634',k*.025);torno(p[0],y-k*.82,k*.2,[[.3,0],[.5,.3],[.1,.7],[.03,1]],'#1c2634');luz(p[0],y-k*.3,k*1.9,'#ffb040',.85);luz(p[0],y-k*.3,k*.7,'#ffe9a8',.7);return p}
 for(const z of[26,18,12.5,8.8]){faro(-4.25,z);if(z!==8.8)faro(4.25,z)}
 // setos
 for(const[x,z,r]of[[-5.4,10.5,.5],[-5.3,7.4,.55],[5.3,15,.45]]){const p=pr(x,.5,z);mata(p[0],p[1],1400/z*r*1.2,'#2f5a4a')}
 // cabina roja
 {const z=8.1,M=muro(3.15+.9,z,4.1+.9,z),c='#d42a2e',X=muro(4.05,z,5.05,z);const p=gp(4.55,z+.4),k=1400/z;sombra(p[0],p[1]+6,k*.9,k*.2,.6);box(X,0,0,1,.14,-1,0.04,'#3a1a20');box(X,0,.14,1,2.55,-1,0,c);const cara=(f)=>{for(let i=0;i<3;i++)for(let j=0;j<6;j++){const a=.13+i*.25,b=.45+j*.29;poly([f(a,b),f(a+.22,b),f(a+.22,b+.25),f(a,b+.25)],mix('#ffe9a8','#9fb6bd',j/9+.1*i),k*.016)}poly([f(.1,2.24),f(.9,2.24),f(.9,2.45),f(.1,2.45)],'#fff0cc',k*.018)};cara((a,b)=>X.p(a,b,.0));cara((a,b)=>X.p(0,b,-a));const q=[];box(X,-.05,2.5,1.05,2.62,-1.05,.05,dk(c,.08));poly([X.p(-.04,2.62,.04),...ell(0,0,1,1,Math.PI,0,14).map(e=>X.p(.5+e[0]*.54,2.62+e[1]*-0+.3*Math.sin(Math.acos(Math.max(-1,Math.min(1,e[0])))),.04)),X.p(1.04,2.62,.04)],c,k*.024);poly([X.p(-.04,2.62,.04),X.p(-.04,2.62,-1.04),X.p(.25,2.88,-.9),X.p(.25,2.88,.04)],dk(c,.25),k*.022);luz(...X.p(.5,1.4,0),k*1.5,'#ffcf78',.5)}
 capa('multiply',lin(0,0,0,H,'#c4cfe2','#d6dfe8','#bccadb','#8a9ab2'));luces()
 // charcos con reflejo
 const rf=reflejo(905,.95,3,.9);const pud=[[-.6,20,2.3,2.6],[1.6,13.6,1.7,1.5],[-1.9,11.2,1.6,1.2],[.9,8.9,2.3,.95],[-1.75,7.3,1.75,.62],[1.5,6.1,1.9,.5],[-.9,5.15,1.9,.36],[1.75,4.45,1.2,.22]]
 for(const[x,z,a,b]of pud){const q=[];const f=rr(0,6);for(let i=0;i<=90;i++){const t=i/90*6.283,k=1+.1*Math.sin(t*3+f)+.07*Math.sin(t*5+f*2);q.push(gp(x+Math.cos(t)*a*k,z+Math.sin(t)*b*k))}const ys=q.map(v=>v[1]),y0=Math.min(...ys),y1=Math.max(...ys),c=gp(x,z),A=1400/z*a,S=1400/z;poly(q,lin(0,y0,0,y1,'#8fa6b6','#50657c'),Math.max(2,S*.018),'#1a2230');clip(q,()=>{g.globalAlpha=.78;g.drawImage(rf,0,0);g.globalAlpha=1;for(let i=0;i<A/34;i++){const px=c[0]+rr(-A,A),py=rr(y0,y1);line([[px,py],[px+rr(20,80),py]],rr(1.3,3),al('#dbe8f0',.4))}});line(q.slice(50,86).map(v=>[v[0]+2,v[1]-5]),2.6,al('#e4f0f6',.6))
  for(let i=0;i<Math.min(9,A/44);i++){const t=rr(0,6.28),k=Math.sqrt(R())*.75,p=gp(x+Math.cos(t)*a*k,z+Math.sin(t)*b*k),r=S*.075*rr(.6,1.2);for(const e of[1,.5])line(ell(p[0],p[1],r*e,r*e*.28),1.9,al('#e4f0f6',.55));for(const e of[-.5,0,.5])line([[p[0]+e*r*.5,p[1]-r*.1],[p[0]+e*r*.95,p[1]-r*(.7-Math.abs(e)*.4)]],2.1,al('#f2f9ff',.65))}}
 // reflejos de farolas en el asfalto
 for(const[x,z]of[[-4.25,8.8],[-4.25,12.5],[4.25,12.5]]){const p=gp(x*.84,z);for(let i=0;i<9;i++){const w=rr(14,40)*9/z;g.fillStyle=al('#ffb552',.5-i*.045);ruta(ell(p[0]+rr(-9,9),p[1]+24+i*19,w,5,0,6.3,12));g.fill()}}
 for(let i=0;i<160;i++){const z=rr(3.6,16),p=gp(rr(-5.5,5.5),z),k=60/z;line([[p[0]-k,p[1]-k*1.3],[p[0]-k*.3,p[1]]],2,al('#e6f2fa',.7));line([[p[0]+k,p[1]-k*1.3],[p[0]+k*.3,p[1]]],2,al('#e6f2fa',.7))}
 // lluvia
 for(const[n,l,w,a]of[[900,46,1.5,.28],[520,95,2.4,.36],[150,170,3.8,.34]])for(let i=0;i<n;i++){const x=rr(-60,W+120),y=rr(-120,H),k=l*rr(.6,1.3);g.strokeStyle=al('#dfeaf5',a*rr(.6,1.2));g.lineWidth=w;g.beginPath();g.moveTo(x,y);g.lineTo(x-k*.2,y+k);g.stroke()}
 capa('source-over',lin(0,760,0,960,al('#a9bccb',0),al('#a9bccb',.24),al('#a9bccb',0)),1,0,760,W,200);vineta(.5,'#0a1024')}

// ============================================================ OBSERVATORIO
E.observatory=()=>{ini(53,'#0c1024',{hy:820,h:1.8})
 g.fillStyle=lin(0,0,0,900,'#0b1040','#16246e','#2f4aa0','#7a78c8');g.fillRect(0,0,W,920)
 // via lactea
 g.save();g.translate(1250,380);g.rotate(-.5);for(let i=0;i<70;i++){const x=rr(-1500,1500),y=rr(-80,80),r=rr(70,190);g.fillStyle=rad(x,y,0,r,al(pick(['#8a7ae0','#5f8ae8','#c58ae0']),.16),al('#5f8ae8',0));g.fillRect(x-r,y-r,2*r,2*r)}for(let i=0;i<700;i++){const x=rr(-1500,1500),y=(R()+R()+R()-1.5)*120;g.fillStyle=al('#ffffff',rr(.3,.9));g.fillRect(x,y,rr(1,3),rr(1,3))}g.restore();estrellas(330,800)
 for(const[a,b]of[[[2330,90],[2110,170]]]){g.strokeStyle=lin(a[0],a[1],b[0],b[1],al('#ffffff',0),'#ffffff');g.lineWidth=5;g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke();luz(b[0],b[1],40,'#dfeaff',.8)}
 // luna
 const mx=1640,my=400,mr=318;luz(mx,my,1250,'#9fb4ff',.55);luz(mx,my,720,'#fff0c8',.5);for(const[k,a]of[[1.42,.08],[1.24,.12],[1.1,.16]]){g.fillStyle=al('#fff4d0',a);ruta(ell(mx,my,mr*k,mr*k,0,6.283,80));g.fill()}
 const mo=ell(mx,my,mr,mr,0,6.283,90);poly(mo,rad(mx-90,my-90,40,mr*1.3,'#fffbe6','#fff0c0','#ecd394'),7,'#4a4470');clip(mo,()=>{g.fillStyle=al('#d0b47c',.5);ruta([...ell(mx,my,mr,mr,-.9,2.5,40),...ell(mx-62,my-58,mr*1.02,mr*1.02,2.35,-.75,40)]);g.fill();for(const[x,y,a,b]of[[-90,-110,110,74],[60,-60,80,56],[-30,70,120,70],[120,110,66,44],[-170,30,56,70]]){const q=[];for(let i=0;i<=40;i++){const t=i/40*6.283,k=1+.14*Math.sin(t*3+x)+.08*Math.sin(t*5+y);q.push([mx+x+Math.cos(t)*a*k,my+y+Math.sin(t)*b*k])}g.fillStyle=al('#d9be88',.62);ruta(q);g.fill()}for(let i=0;i<34;i++){const a=rr(0,6.28),q=Math.sqrt(R())*mr*.9,r=Math.pow(R(),2)*30+7,x=mx+Math.cos(a)*q,y=my+Math.sin(a)*q;poly(ell(x,y,r,r*.92),'#e6cf9a',2.6,'#a08a60');line(ell(x+r*.12,y+r*.14,r*.72,r*.68,-.6,2.2,14),3,al('#b89c66',.9));line(ell(x,y,r*.98,r*.92,2.6,4.6,12),3,'#fff8dc')}});
 for(const[y,x0,x1,n]of[[560,1120,1560,7],[640,1750,2420,9],[470,1880,2150,5]]){const q=[];for(let i=0;i<=n;i++)q.push([lerp(x0,x1,i/n),y+rr(-10,10)]);g.beginPath();g.moveTo(x0,y+16);for(let i=0;i<n;i++){const r=(x1-x0)/n/2;g.ellipse(q[i][0]+r,y+10,r,r*.75*(1+.5*Math.sin(i*2.1+y)),0,Math.PI,0)}g.lineTo(x1,y+16);g.quadraticCurveTo((x0+x1)/2,y+36,x0,y+16);g.fillStyle=lin(0,y-40,0,y+30,'#b9b8ec','#6f78c4');g.fill();g.strokeStyle=al('#1a2050',.8);g.lineWidth=3.5;g.stroke()}
 // montañas
 const mon=(y,a,c,c2,s)=>{const q=[[-20,960]];let x=-20,up=1;while(x<W+80){q.push([x,y-(up?rr(.55,1):rr(.05,.4))*a]);x+=rr(.5,1)*s;up=!up}q.push([W+80,960]);poly(q,c,4);clip(q,()=>{for(let i=1;i<q.length-1;i++)if(q[i][1]<q[i-1][1]&&q[i][1]<(q[i+1]?.[1]??0)){const p=q[i],e=q[i+1];g.fillStyle=al(c2,.75);ruta([p,[p[0]+a*.1,p[1]+a*.3],[p[0]-a*.02,p[1]+a*.5],[p[0]+a*.12,960],[e[0],960],e]);g.fill();g.fillStyle=al('#dfe6ff',.9);ruta([[p[0],p[1]+3],[lerp(p[0],q[i-1][0],.24),lerp(p[1],q[i-1][1],.24)],[p[0]-a*.05,p[1]+a*.1],[p[0]+a*.02,p[1]+a*.2],[lerp(p[0],e[0],.28),lerp(p[1],e[1],.28)]]);g.fill()}})}
 mon(880,260,'#5a68b8','#42509c',230);capa('source-over',lin(0,640,0,900,al('#a0a8ec',0),al('#a0a8ec',.55)),1,0,640,W,260);mon(905,170,'#36448c','#27336e',200)
 for(let i=0;i<150;i++){const x=rr(700,W),y=rr(858,905);bomb(x,y,rr(1.2,2.6),pick(['#ffd98a','#ffc04a','#fff0cc']),.6)}
 for(let i=0;i<46;i++){const x=rr(640,W),h=rr(110,190),y=985+rr(-10,40);const q=[[x,y-h]];for(let k=1;k<5;k++)q.push([x+h*.07*k+4,y-h+h*.22*k],[x+h*.045*k,y-h+h*.2*k]);q.push([x+h*.3,y],[x-h*.3,y]);for(let k=4;k>0;k--)q.push([x-h*.045*k,y-h+h*.2*k],[x-h*.07*k-4,y-h+h*.22*k]);poly(q,pick(['#1d2a5c','#22316a','#182350']),3)}
 luces();capa('source-over',lin(0,930,0,1045,al('#141c48',0),'#141c48'),1,0,930,W,120)
 // terraza
 g.fillStyle=lin(0,1030,0,H,'#7f86b8','#565c92','#33386a');g.fillRect(0,1038,W,H);const zs=[2.9,3.3,3.8,4.4,5.1,6,7.1,8.4,9.8,11.5];embaldosado(zs,rango(-14,14,1.15),(q,i,j,s)=>{const o=(i%2)*.5,w=[L2(q[0],q[1],o),L2(q[0],q[1],1+o),L2(q[3],q[2],1+o),L2(q[3],q[2],o)],y=w[0][1];poly(w,mix(pick(['#8a90c0','#8389b8','#9297c6','#7d83b4']),'#33386a',Math.max(0,(y-960)/620)),Math.max(1.3,s*.007),'#23274e');if(R()<.16){const m=L2(w[0],w[2],.5);line([m,[m[0]+rr(10,30),m[1]+rr(-5,5)],[m[0]+rr(30,50),m[1]+rr(2,9)]],1.8,'#23274e')}})
 // rosa de los vientos incrustada + luz de luna suave
 {const cz=6.3,P=(r,t)=>gp(Math.cos(t)*r,cz+Math.sin(t)*r),C=(r,w,c)=>line(Array.from({length:81},(_,i)=>P(r,i/80*6.283)),w,c);poly(Array.from({length:80},(_,i)=>P(1.75,i/80*6.283)),al('#4a5194',.75),4,'#23274e');C(1.62,5,'#c9a95a');C(1.2,3,'#aab0dc');for(let i=0;i<48;i++){const t=i/48*6.283;line([P(1.5,t),P(1.6,t)],2.4,'#c9a95a')}for(const[n,r,ph,w]of[[4,1.1,.785,.2],[4,1.5,0,.2]])for(let i=0;i<n;i++){const t=i/n*6.283+ph;poly([P(0,0),P(.34,t-.785),P(r,t)],'#e3cf96',2.4,'#23274e');poly([P(0,0),P(.34,t+.785),P(r,t)],'#9a7d42',2.4,'#23274e')}}
 g.save();g.globalCompositeOperation='screen';g.translate(1660,1190);g.scale(1,.3);g.fillStyle=rad(0,0,0,900,al('#ffeebc',.42),[.5,al('#c4c8ff',.18)],al('#b8c4ff',0));g.fillRect(-900,-900,1800,1800);g.restore()
 const B=muro(-11,11.4,13,11.4);balaustrada(B,7.2,23.6,0,1.15,0,'#aab0dc',{sp:.34,pil:2.73,bola:0});for(let i=0;i<7;i++){const p=B.p(7.2+i*2.73,1.335,0);if(i%2)torno(p[0],p[1],42,[[.3,0],[.15,.1],[.45,.5],[.3,.85],[.05,1]],'#c4c9ee');else{torno(p[0],p[1],44,[[.5,0],[.2,.25],[.14,.9],[.3,1]],'#3a3f70');farol(p[0],p[1]-88,54,'#ffc04a',{metal:'#3a3f70',borla:0})}}
 // cupula
 {const x=470,y=1010;sombra(x+40,y+14,620,60,.6);const c='#c9cdea';poly([[x-430,y-20],[x-430,560],[x+430,560],[x+430,y-20],...ell(x,y-20,430,46,0,Math.PI,24)],lin(x-430,0,x+430,0,'#8f95c8','#d3d6f2','#eceaf6','#8c92c4'),6);
  for(let j=0;j<7;j++){const yy=600+j*58;line(ell(x,yy-14,430,34,.05,Math.PI-.05,30),2.4,'#6a70a6');for(let i=0;i<11;i++){const a=(i+(j%2)*.5)/11*Math.PI,px=x-Math.cos(a)*430,py=yy-14+Math.sin(a)*34;if(R()<.75)line([[px,py],[px,py+56]],2,'#6a70a6')}}
  poly([...ell(x,560,470,46,0,Math.PI,30),[x-470,520],...ell(x,520,470,40,Math.PI,0,30).map(q=>[q[0],520+(q[1]-520)*-1]),[x+470,560]],'#e8c26a',6);for(let i=0;i<22;i++){const a=(i+.5)/22*Math.PI;const px=x-Math.cos(a)*470,py=541+Math.sin(a)*43;poly(ell(px,py,6),'#9c7430',2.4)}
  const D=ell(x,528,450,470,Math.PI,Math.PI*2,50);const dome=[...D,...ell(x,528,450,40,0,Math.PI,30)];poly(dome,rad(x+130,200,40,720,'#f6f4ff','#c3c8ec','#7f86c0','#5a61a0'),6);clip(dome,()=>{for(let i=1;i<12;i++){const k=-Math.cos(i/12*Math.PI);const p=[];for(let j=0;j<=24;j++){const a=j/24*Math.PI/2;p.push([x+k*450*Math.cos(a),528+40*Math.sqrt(1-k*k)*Math.cos(a)-470*Math.sin(a)])}line(p,3,'#5d64a0')}for(const a of[.3,.62,.94,1.2])line(ell(x,528-470*Math.sin(a),450*Math.cos(a),40*Math.cos(a),0,Math.PI,24),2.4,'#6a70a6')
   // ranura
   const sl=(k0,k1)=>{const o=[],r=[];for(let j=0;j<=24;j++){const a=.12+j/24*1.5;const P=k=>[x+k*450*Math.cos(a),528+40*Math.sqrt(1-k*k)*Math.cos(a)-470*Math.sin(a)];o.push(P(k0));r.push(P(k1))}return[...o,...r.reverse()]};poly(sl(.2,.78),'#e8c26a',5);poly(sl(.27,.71),'#2a1f4a',5);clip(sl(.27,.71),()=>{g.fillStyle=rad(x+220,430,10,300,'#ffcf78','#a85a4a','#2a1f4a');g.fillRect(x,40,460,500);for(let i=0;i<8;i++)line([[x+60,480-i*50],[x+460,470-i*50]],3,'#6a3a4a')})})
  // telescopio asomando
  const tb=(x0,y0,x1,y1,w0,w1,c)=>{const a=Math.atan2(y1-y0,x1-x0)+Math.PI/2,X=Math.cos(a),Y=Math.sin(a);const q=[[x0-X*w0,y0-Y*w0],[x1-X*w1,y1-Y*w1],[x1+X*w1,y1+Y*w1],[x0+X*w0,y0+Y*w0]];poly(q,c,5.5);poly([L2(q[0],q[3],.12),L2(q[1],q[2],.12),L2(q[1],q[2],.3),L2(q[0],q[3],.3)],al('#ffffff',.55),0);poly([L2(q[0],q[3],.68),L2(q[1],q[2],.68),q[2],q[3]],al('#20204a',.4),0)};tb(640,470,905,215,58,62,'#eef0fb');tb(700,412,722,391,70,70,'#e8b84a');tb(820,297,842,276,72,72,'#e8b84a');tb(890,229,965,157,76,84,'#3d4a94');{const a=-.766;g.save();g.translate(968,154);g.rotate(a);poly(ell(0,0,24,82),'#9fd0ff',5.5);poly(ell(-2,-18,10,34),al('#ffffff',.8),0);g.restore();luz(968,154,150,'#9fd0ff',.5)}tb(660,392,830,228,16,16,'#e8b84a')
  // puerta y ventanas de la base
  const d=muro(0,10,1,10);poly(medio(x+40,0,x+210,0).map(q=>[q[0],810-(q[1]-0)*1]).map((q,i,a)=>[q[0],i===0||i===a.length-1?1020:q[1]+0]),'#8a8fc0',6);poly(medio(x+58,0,x+192,0).map((q,i,a)=>[q[0],i===0||i===a.length-1?1020:820-q[1]]),'#9a5a34',5);for(const k of[92,125,158])line([[x+k,k===125?756:775],[x+k,1020]],3);for(const yy of[850,960])line([[x+60,yy],[x+190,yy]],9,'#3a3348');poly(ell(x+172,915,8),'#ffd25a',3)
  for(const px of[x-270,x-90]){poly(ell(px,760,58),'#8a8fc0',6);poly(ell(px,760,44),rad(px,760,0,46,'#fff3b8','#ffc04a','#e8842a'),5);line([[px-44,760],[px+44,760]],6,'#6a4630');line([[px,716],[px,804]],6,'#6a4630');luz(px,760,190,'#ffb040',.6)}
  // farol pared
  for(const px of[x+10,x+250]){line([[px,730],[px,690]],6);farol(px,760,42,'#ffb52b',{metal:'#8a6a3a',borla:0});}
  for(const[hx,hn]of[[x-415,15],[x+405,11],[x-180,7]])for(let i=0;i<hn;i++){const yy=1005-i*23,w=Math.max(12,46-i*2.4);for(let k=0;k<4;k++)hoja(hx+rr(-w,w),yy+rr(-10,10),rr(26,40),rr(-3,0),pick(['#3a7a6a','#2f6a60','#4a8f78']),2.4)}}
 // escalones
 for(let i=2;i>=0;i--){const y=1028+(2-i)*-0+i*16;poly([...ell(595,y,150+i*26,14+i*3,0,Math.PI,20),[595-150-i*26,y-16],[595+150+i*26,y-16]],mix('#b8bce0','#7a80b4',i*.25),5)}
 // esfera armilar a la derecha
 {const p=[2290,1030],s=150;sombra(p[0],p[1]+4,130,24,.55);torno(p[0],p[1],s,[[.62,0],[.62,.12],[.46,.18],[.38,.5],[.34,1.0],[.5,1.1],[.5,1.2]],'#b9bfe6',{recto:1,band:[.12,.18,1.1],top:'#d8dcf5'});torno(p[0],p[1]-s*1.2,s*.5,[[.5,0],[.16,.2],[.2,.5],[.1,.7]],'#e8b84a');const cx=p[0],cy=p[1]-s*2.15;const aro=(rx,ry,a,w)=>{g.save();g.translate(cx,cy);g.rotate(a);line(ell(0,0,rx,ry),w+6);line(ell(0,0,rx,ry),w,'#f0c04e');g.restore()};aro(s*.62,s*.16,-.4,8);poly(ell(cx,cy,s*.2),'#4f8fe0',5);poly(ell(cx-9,cy-10,9,6),'#cfe6ff',0);aro(s*.66,s*.66,0,10);aro(s*.24,s*.62,.4,7);line([[cx-s*.45,cy+s*.6],[cx+s*.45,cy-s*.6]],9);line([[cx-s*.45,cy+s*.6],[cx+s*.45,cy-s*.6]],4,'#fff0b0')}
 maceta(2045,1012,86,'#8088c0',{r:.62,v:'#3a7a6a'});maceta(2500,1050,112,'#8088c0',{r:.68,v:'#3a7a6a',fl:['#cfd4ff','#ffffff']});maceta(1010,1000,80,'#8088c0',{r:.6,v:'#35705f'})
 capa('multiply',lin(0,0,0,H,'#dfe2ff','#ffffff','#e4e4ff','#a8a8d8'));luces();vineta(.55,'#080a2c')}

// ============================================================ DIWALI
E.diwali_home=()=>{ini(67,'#1c0c1c',{hy:745,h:1.9})
 g.fillStyle=lin(0,0,0,700,'#1a0f4c','#3f1a7a','#8a2f8a','#e0708a');g.fillRect(0,0,W,760);estrellas(260,420)
 const fue=(x,y,r,c)=>{for(let i=0;i<30;i++){const a=i/30*6.283,k=r*(i%2?1:.72);const p=[];for(let j=3;j<=10;j++){const t=j/10;p.push([x+Math.cos(a)*k*t,y+Math.sin(a)*k*t+t*t*r*.14])}g.save();g.globalAlpha=.75;line(p,3,c);g.restore();const e=p[p.length-1];bomb(e[0],e[1],2.6,c,.9)}luz(x,y,r*1.7,c,.4)};fue(905,95,92,'#ffc04a');fue(1680,105,92,'#ff7ab8');fue(1290,72,66,'#8ae0ff');luces()
 const z=15,A1='#e58a4a',A2='#f6b25e'
 // edificio del fondo: dos plantas
 const F=muro(-7,z,7,z);const us=[1.5,4.1,7,9.9,12.5];
 // suelo
 g.fillStyle='#b8643f';g.fillRect(0,880,W,H);const zs=[2.8,3.3,3.9,4.6,5.4,6.3,7.4,8.6,10,11.5,13.2,z];embaldosado(zs,rango(-13,13,1),(q,i,j,s)=>{const y=q[0][1];poly(q,mix(pick(['#d98450','#d27b4a','#df8c58','#cc7646']),'#6a2f4a',Math.max(0,(y-900)/780)),Math.max(1.5,s*.008),'#5a2430')})
 // luz del interior: planta baja
 arqueria(F,us,1.75,0,2.05,3.1,3.7,A1,{t:.5,grad:lin(0,500,0,900,'#f7b868','#e08a4a','#c46a40'),gema:'#1f9a94',dentro:u=>{const p=F.p(u,1.5,-.8),i=us.indexOf(u);g.fillStyle=rad(p[0],p[1]-30,10,230,'#fff0b0','#ffb648','#c4562c');g.fillRect(p[0]-260,300,520,700);if(i===2){const N=muro(-7,z+1.2,7,z+1.2);puerta(N,7,1.15,2.45,'#8a3a24',{marco:'#ffd98a'});guir(N.m(arco(6.3,0,7.7,1.75,2.75,4,.28).slice(1,-1),.15),9)}else if(i%2){const N=muro(-7,z+1.2,7,z+1.2);ventana(N,u,.95,.75,1.25,{arco:1,luz:1,marco:'#ffe2a8',post:'#2a8a86'})}else{const c=i?'#e0307a':'#e0307a';cortina(u-.95,u,3.2,u-.7,1.3,0,.24,c,{m:(x,y)=>F.p(x,y,-.7),n:5,lw:3});cortina(u+.95,u,3.2,u+.7,1.3,0,.24,'#ff9a2a',{m:(x,y)=>F.p(x,y,-.7),n:5,lw:3});const q=F.p(u,0,-.9);maceta(q[0],q[1],58,'#c8643a',{tipo:'palma'})}const q=F.p(u,2.35,-.3);farol(q[0],q[1],30,['#ff8a1f','#e0307a','#ffc23a','#2fb0a6','#8a4fd0'][i],{cad:70})}})
 friso(F,0,14,3.4,3.75,.12,'#a8324a','#ffd25a',.4);
 // planta alta
 poly(F.q(0,3.75,14,7.3),lin(0,80,0,460,'#8c4a6a','#d9804f'),5);ladrillos(F,.3,4.2,13.7,7,26,'#7a3a44');for(const u of us){if(u===7){jharokha(F,7,4.75,2.0,2.35,'#f0a85c',{luz:1,cup:'#c2444a',d:.8})}else ventana(F,u,4.55,.95,1.7,{arco:1,luz:1,marco:'#ffd9a0',post:'#2a8a86'})}
 box(F,0,3.75,14,3.9,0,1.0,'#ffcf8a');balaustrada(F,0,5.6,3.9,.75,.85,'#ffd9a0',{sp:.27});balaustrada(F,8.4,14,3.9,.75,.85,'#ffd9a0',{sp:.27});balaustrada(F,5.6,8.4,3.9,.6,.95,'#ffd9a0',{sp:.27})
 box(F,-.1,7.1,14.1,7.3,0,.5,'#ffcf8a');for(let i=0;i<36;i++){const u=i*.395;poly(F.m([[u,7.3],[u,7.5],[u+.14,7.7],[u+.29,7.5],[u+.29,7.3]],.4),i%2?'#ffd9a0':'#d9704f',2.6)}
 // diyas en la barandilla
 for(let i=0;i<26;i++){const p=F.p(.25+i*.54,i>10&&i<15?4.5:4.66,.88);diya(p[0],p[1],11)}for(let i=0;i<22;i++){const p=F.p(.145+i*.79,7.68,.4);if(i<18&&(i<7||i>10))diya(p[0],p[1],10)}
 for(const u of[2.8,5.55,8.45,11.2])columna(F,u,.28,0,3.4,'#f6b866',{d:.2})
 for(let i=0;i<5;i++){const a=[0.1,2.8,5.55,8.45,11.2][i],b=[2.8,5.55,8.45,11.2,13.9][i],A=F.p(a,3.42,.35),B=F.p(b,3.42,.35);guir(cat(A,B,62),10);guir(cat(A,B,34),7.5,['#fff0d8']);tira(B[0],B[1],120,9);const m=cat(A,B,62,2)[1];tira(m[0],m[1],36,7.5,['#f0468a'],{cf:'#ffb52b'})}
 for(let i=0;i<7;i++){const a=F.p(i*2,3.75,1.02),b=F.p(i*2+2,3.75,1.02);guirluz(cat(a,b,30),17,3.2,['#ffd98a','#ff8ac0','#8ae0c8','#ffc04a'])}
 // laterales: muro con arcos + escalera
 for(const s of[-1,1]){const M=muro(s*7,4.6,s*7,z),L=M.L,U=[2.2,4.45,6.7,8.95];arqueria(M,U,1.5,0,2.05,3.1,3.7,A1,{t:.45,grad:lin(s<0?0:W,0,s<0?760:W-760,0,'#8c4440','#d97f48','#f2ac5c'),gema:'#1f9a94',dentro:u=>{const p=M.p(u,1.6,-.6);g.fillStyle=rad(p[0],p[1],10,M.s(u)*1.9,'#ffe49a','#f59a3c','#9c3c34');g.fillRect(0,0,W,1200);const N=muro(s*8.2,4.6,s*8.2,z);if(u===4.45)puerta(N,u+.5,1.1,2.4,'#2a7a80',{marco:'#ffd98a'});else ventana(N,u+(u>6?.2:.6),1,.7,1.2,{arco:1,luz:1,marco:'#ffe2a8'});const q=M.p(u,2.4,-.15);farol(q[0],q[1],M.s(u)*.24,pick(['#ff8a1f','#e0307a','#ffc23a']),{cad:M.s(u)*.6})}})
  friso(M,0,L,3.4,3.75,.1,'#a8324a','#ffd25a',.4);poly(M.q(0,3.75,L,7),lin(s<0?0:W,0,s<0?760:W-760,0,'#4a2050','#9c5060','#d98050'),5);ladrillos(M,.4,4.3,L-.2,6.7,14,'#6a3040');for(const u of U){if(u===4.45)jharokha(M,u,4.7,1.5,2.0,'#f0a85c',{luz:1,cup:'#c2444a',d:.7});else ventana(M,u,4.6,.8,1.5,{arco:1,luz:1,marco:'#ffd9a0',post:'#2a8a86'})}
  box(M,0,3.75,L,3.9,0,.35,'#ffcf8a');box(M,0,6.9,L,7.1,0,.4,'#ffcf8a');for(let i=25;i>=0;i--){const u=i*.395;poly(M.m([[u,7.1],[u,7.3],[u+.14,7.5],[u+.29,7.3],[u+.29,7.1]],.3),i%2?'#ffd9a0':'#d9704f',M.lw(u)*.7)}
  for(const u of[10.1,7.82,5.57,3.32,1.1])columna(M,u,.25,0,3.4,'#f6b866',{d:.15});for(const[a,b]of[[10.1,7.82],[7.82,5.57],[5.57,3.32],[3.32,1.1]]){const A=M.p(a,3.42,.3),B=M.p(b,3.42,.3),S=M.s((a+b)/2);guir(cat(A,B,S*.5),S*.075);tira(B[0],B[1],M.s(b)*1,M.s(b)*.07);guirluz(cat(M.p(a,3.75,.4),M.p(b,3.75,.4),S*.28),S*.14,S*.022,['#ffd98a','#ff8ac0','#8ae0c8'])}
  // bancada con macetas y lámparas
  for(let k=0;k<2;k++)box(M,1.4,0,L-.2,.5-.25*k,0,.45+.4*k,mix('#e8a060','#b8643f',k*.3));for(let i=17;i>=0;i--){const u=2.3+i*.44,a=M.p(u,.5,.25),b=M.p(u+.2,.25,.68);diya(a[0],a[1],M.s(u)*.09);diya(b[0],b[1],M.s(u)*.09)}}
 // escalones centrales con diyas
 for(let k=0;k<3;k++){const S=muro(-1.5-.35*k,z-.3-.35*k,1.5+.35*k,z-.3-.35*k);box(S,0,0,S.L,.54-.18*k,-.35,0,['#ffc27a','#f2ae68','#e59c5a'][k]);for(let i=0;i<14+k*3;i++){const w=S.L/(14+k*3),v=.45-.18*k;poly(S.m([[w*(i+.5),v-.055],[w*(i+.9),v],[w*(i+.5),v+.055],[w*(i+.1),v]]),i%2?'#1f9a94':'#c2305a',1.5)}for(let i=0;i<8+k;i++){const p=S.p((i+.5)*S.L/(8+k),.54-.18*k,-.12);if(Math.abs(p[0]-1280)>56)diya(p[0],p[1]+4,10+k*1.5)}}
 // macetas
 for(const s of[-1,1]){for(const[x,zz,k,o]of[[4.9,13.6,.7,{fl:['#ff5f9a','#ffc93a']}],[3.5,13.8,.58,{fl:['#ffffff','#ffd9e6']}],[5.1,11.6,.78,{tipo:'palma'}]]){const p=gp(s*x,zz);maceta(p[0],p[1],1400/zz*k,zz>13.7?'#2a8a86':'#c8643a',o)}}
 // rangoli
 {const cz=10.1,P=(r,t)=>gp(Math.cos(t)*r,cz+Math.sin(t)*r),C=(r,c,l=2.4)=>poly(Array.from({length:61},(_,i)=>P(r,i/60*6.283)),c,l,'#5a1434'),pet=(n,r0,r1,w,c,ph=0)=>{for(let i=0;i<n;i++){const a=(i+ph)/n*6.283,q=[];for(let j=0;j<=10;j++){const t=j/10;q.push(P(lerp(r0,r1,t),a+w*Math.sin(t*Math.PI)*(1-.35*t)))}for(let j=10;j>=0;j--){const t=j/10;q.push(P(lerp(r0,r1,t),a-w*Math.sin(t*Math.PI)*(1-.35*t)))}poly(q,typeof c==='string'?c:c[i%c.length],2.2,'#5a1434')}}
  pet(24,1.72,2.06,.1,['#ff8a1f','#ffd23a']);C(1.8,'#fff4e0');C(1.72,'#e0246a');pet(24,1.36,1.7,.105,'#ffd23a');C(1.38,'#1f9a94');pet(16,.8,1.36,.17,['#ffffff','#ff9ac0']);pet(16,.78,1.2,.12,['#8a4fd0','#ff7f1f'],.5);C(.82,'#ffc23a');pet(12,.3,.8,.2,['#e0246a','#ff7f1f']);C(.36,'#fff4e0');pet(8,.05,.34,.34,'#2f9ae0');C(.1,'#ffd23a');for(let i=0;i<48;i++){const q=P(1.76,i/48*6.283);poly(ell(q[0],q[1],4.5,2.4,0,6.3,8),'#8a4fd0',0)}for(let i=0;i<16;i++){const q=P(2.28,(i+.5)/16*6.283);diya(q[0],q[1],1400/(cz+Math.sin((i+.5)/16*6.283)*2.28)*.085)}diya(...P(0,0),15)}
 for(let i=0;i<150;i++){const zz=rr(4,13),x=rr(-5.2,5.2);if(Math.hypot(x,zz-10.1)<2.5)continue;const p=gp(x,zz),k=1400/zz*.1;g.save();g.translate(...p);g.scale(1,.5);g.rotate(rr(0,6.2));hoja(0,0,k*1.3,0,pick(['#ff9a1f','#ffc93a','#ff7f16','#f0468a']),1.4);g.restore()}
 // luces que cruzan el patio
 for(const[a,b,s]of[[pr(-7,6.9,13.5),pr(7,6.9,11),150],[pr(-7,6.9,9.6),pr(7,6.9,13),215],[pr(-7,6.9,11.5),pr(7,6.9,9),180]])guirluz(cat(a,b,s,60),30,4.6,['#ffd98a','#ffd98a','#ff9ac8','#9ae8d0','#ffb04a'])
 farol(760,262,56,'#ff8a1f',{cad:270});farol(1800,262,56,'#e0307a',{cad:270});farol(1030,175,42,'#ffc23a',{cad:190});farol(1530,175,42,'#2fb0a6',{cad:190})
 capa('multiply',lin(0,0,0,H,'#b8a4e8','#f2d0d8','#ffe2c4','#b87a9c'));capa('soft-light',rad(1280,820,60,1150,al('#ffd070',.85),al('#ff9a4a',.3),al('#28105a',.4)));luces()
 for(const s of[-1,1])for(let i=0;i<6;i++)tira(s<0?36+i*66:W-36-i*66,-14,[520,400,300,220,150,95][i],20,i%2?['#ffe9d6','#ffd9e6']:MAR);guir(cat([-20,0],[700,-30],120),19);guir(cat([W+20,0],[W-700,-30],120),19)
 vineta(.45,'#1a0838')}

const q=process.argv.slice(2);const fs=await import('fs');fs.mkdirSync('salida',{recursive:true})
for(const n of q.length?q:Object.keys(E)){const t=Date.now();try{E[n]();await guarda(`salida/${n}.jpg`);console.log(n,(Date.now()-t)/1e3)}catch(e){console.log('ERR',n,e.stack);try{await guarda(`salida/${n}.jpg`)}catch{}}}
