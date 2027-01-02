// ESPECIALES B — fiesta, Kevin, aire acondicionado, sala de espera, Eurovisión, vacaciones, vecinos y el recorte de cartón
import {icon,txt,rr,bola,ojos,forma,INK,YEL,clamp,lerp,seg,eo,eio,back,rnd,Path2D} from './nucleo.mjs';
const {PI,sin,cos,abs,max,min,floor}=Math,TAU=PI*2;
const POS={C:[960,628,300],BC:[960,640,395],L:[530,640,250],R:[1390,640,250]};
// posición de una bola del plano; si no está, la del centro
const donde=(C,c)=>{const b=C.plano?.b?.find(q=>q.c==c);return b?[b.x,b.y,b.r]:POS.C};
const texto=C=>C.plano?.l?.sh?.[C.plano.i]||'';
const pop=(C,a=0,b=.35)=>max(0,back(seg(C.t,a,b)));
const args=(C,def)=>{const a=C.at&&C.at.length?C.at:/^-?[\d.]+,/.test(C.arg||'')?C.arg.split(',').map(Number):[];return def.map((d,i)=>Number.isFinite(+a[i])&&a[i]!=null?+a[i]:d)};
const P=d=>typeof d=='string'?new Path2D(d):d;
/** figura pegatina: relleno + sombra interior abajo-derecha + contorno */
function fig(x,d,fill,{lw=9,s=.2,sd=[-13,-13],ink=INK,hl}={}){const p=P(d);x.save();x.lineJoin=x.lineCap='round';x.fillStyle=fill;x.fill(p);
 if(s||hl){x.save();x.clip(p);if(s){const q=new Path2D();q.rect(-3000,-3000,6000,6000);q.addPath(p,{a:1,b:0,c:0,d:1,e:sd[0],f:sd[1]});x.fillStyle=`rgba(20,8,40,${s})`;x.fill(q,'evenodd')}if(hl)hl(x);x.restore()}
 if(lw){x.lineWidth=lw;x.strokeStyle=ink;x.stroke(p)}x.restore()}
const caja=(a,b,w,h,r=0)=>{const p=new Path2D();p.roundRect(a,b,w,h,r);return p};
const circ=(a,b,r,ry=r)=>{const p=new Path2D();p.ellipse(a,b,r,ry,0,0,TAU);return p};
const poli=q=>{const p=new Path2D();q.forEach((v,i)=>i?p.lineTo(...v):p.moveTo(...v));p.closePath();return p};
const lin=(x,pts,c,lw)=>{x.save();x.lineCap=x.lineJoin='round';x.strokeStyle=c;x.lineWidth=lw;x.beginPath();pts.forEach((v,i)=>i?x.lineTo(...v):x.moveTo(...v));x.stroke();x.restore()};
const est=(R,r=.45,n=5)=>poli(Array.from({length:2*n},(_,i)=>{const a=-PI/2+i*PI/n,q=i%2?R*r:R;return[cos(a)*q,sin(a)*q]}));
const en=(x,a,b,k,rot,f)=>{x.save();x.translate(a,b);x.rotate(rot||0);if(Array.isArray(k))x.scale(...k);else x.scale(k,k);f();x.restore()};
const copo=(x,a,b,r,rot,al=1)=>en(x,a,b,1,rot,()=>{x.globalAlpha*=al;for(const[c,w]of[[INK,r*.5],['#fff',r*.24]])for(let i=0;i<3;i++){const g=i*PI/3;lin(x,[[cos(g)*r,sin(g)*r],[-cos(g)*r,-sin(g)*r]],c,w)}});
const velo=(x,c)=>{x.fillStyle=c;x.fillRect(-60,-60,2040,1200)};
const CONF=['#e8323c','#ffd42e','#3f7fe0','#ffffff','#46c46a','#ff8a3c'];

// ---------- KEVIN
function kevin(x,cx,cy,s,t,gaf=false){const m=gaf?.2:1;const ph=cx*.013,N=9,Z=(a,b)=>[a*s,b*s];x.save();x.translate(cx+sin(t*2.3+ph)*s*.05*m,cy);x.rotate(sin(t*1.9+ph)*.05*m);
 const bx=v=>sin(t*4.2-v*4.4+ph)*s*.09*(.35*m+v),hw=v=>s*(.09+.6*Math.pow(1-v,1.25));// v 0=arriba 1=abajo
 const yy=v=>s*(-.78+1.68*v);
 // sombra y polvo del suelo
 x.save();x.globalAlpha*=.28;x.fillStyle='#0a0618';x.beginPath();x.ellipse(0,s*.97,s*.5,s*.07,0,0,TAU);x.fill();x.restore();
 const trozo=(i,del)=>{const r=rnd(i*17+5),v=.36+r()*.48,sp=2.6+r()*1.6,a=t*sp+r()*TAU,fr=sin(a)>0;if(fr!=del)return;const R=hw(v)*1.28+s*.09,px=bx(v)+cos(a)*R,py=yy(v)+sin(a)*s*.09-r()*s*.04,k=s*(.055+r()*.03)*(fr?1:.8);
  en(x,px,py,k/40,a*1.7+i,()=>{const m=i%4;if(m==0)fig(x,caja(-60,-15,120,30,4),'#c98a4b',{lw:11,hl:()=>lin(x,[[-40,-3],[36,-3]],'rgba(60,25,5,.45)',5)});else if(m==1)fig(x,'M-46 0Q0 -44 46 0Q0 44 -46 0Z','#5fbf4c',{lw:11,hl:()=>lin(x,[[-36,0],[36,0]],'#2d7a2c',6)});else if(m==2)fig(x,poli([[-40,22],[0,-40],[42,26]]),'#d8413c',{lw:11});else fig(x,circ(0,0,26,22),'#8d8794',{lw:11})})};
 for(let i=0;i<9;i++)trozo(i,false);
 const poof=(del)=>{for(let i=0;i<7;i++){const a=t*3+i*TAU/7;if((sin(a)>0)!=del)continue;fig(x,circ(cos(a)*s*.33,s*.93+sin(a)*s*.05,s*(.085+.02*sin(t*9+i*2))),'#d9cdbd',{lw:s*.02,s:.16,sd:[-s*.03,-s*.03]})}};poof(false);
 const col=['#b9c3d6','#9eaac2'];
 for(let i=N-1;i>=0;i--){const v=i/(N-1),w=hw(v),h=s*(.085+.075*(1-v)),X=bx(v),Y=yy(v)*1;x.save();x.translate(X,Y);x.rotate(sin(t*4.2-v*4.4+ph+1)*.05);
  const p=new Path2D();p.ellipse(0,0,w,h*1.32,0,0,TAU);fig(x,p,col[i%2],{lw:s*.026,s:.22,sd:[-w*.13,-h*.42],hl:()=>{x.lineCap='round';for(let j=0;j<3;j++){const a=((t*5.2+i*1.3+j*TAU/3)%TAU);if(a<PI){const c0=cos(a);x.strokeStyle=j?'rgba(255,255,255,.75)':'rgba(70,82,115,.55)';x.lineWidth=h*.2;x.beginPath();x.ellipse(0,-h*.2,w*.86,h*1.02,0,max(.12,a-.42),min(PI-.12,a+.42));x.stroke()}}}});
  if(!i){// boca del embudo
   const q=new Path2D();q.ellipse(0,-h*.42,w*.8,h*.62,0,0,TAU);fig(x,q,'#56617e',{lw:s*.02,s:.3,sd:[w*.1,h*.25]});x.strokeStyle='#8f9bb8';x.lineWidth=s*.022;x.lineCap='round';for(let j=0;j<2;j++){x.beginPath();x.ellipse(0,-h*.36,w*(.56-.26*j),h*(.38-.18*j),0,t*7+j*2,t*7+j*2+3.6);x.stroke()}}
  x.restore()}
 poof(true);
 const bl=((t+ph*3)%2.7)>2.56?1:0,ve=.2;x.save();x.translate(bx(ve)+sin(t*1.3+ph)*s*.05*m,-.55*s);x.rotate(sin(t*2.3+ph)*.06);ojos(x,s*(gaf?.62:1.02),'big',bl,t);x.restore();
 for(let i=0;i<9;i++)trozo(i,true);x.restore()}
function viento(x,cx,cy,rx,ry,t,del,n=5){x.save();x.lineCap='round';for(let i=0;i<n;i++){const a=(t*4+i*TAU/n)%TAU,y=cy+(i-(n-1)/2)*ry*1.1;for(const[c,w]of[[INK,20],['#e9f1ff',10]]){x.strokeStyle=c;x.lineWidth=w;x.beginPath();let on=false;for(let j=0;j<=16;j++){const b=a+j*.075;if((sin(b)>0)!=del){on=false;continue}const p=[cx+cos(b)*rx,y+sin(b)*ry];on?x.lineTo(...p):x.moveTo(...p);on=true}x.stroke()}}x.restore()}
function cubo(x,c,t){fig(x,caja(-62,66,34,34,17),'#3a3644',{lw:8});fig(x,caja(28,66,34,34,17),'#3a3644',{lw:8});
 fig(x,'M-78 -62L78 -62L60 86Q59 92 50 92L-50 92Q-59 92 -60 86Z',c,{lw:10,hl:()=>{x.fillStyle='rgba(255,255,255,.35)';x.fillRect(-58,-50,14,120)}});
 for(let i=0;i<3;i++)en(x,0,16,1,i*TAU/3,()=>{lin(x,[[-17,-24],[9,-24]],'#fff',11);x.fillStyle='#fff';x.beginPath();x.moveTo(6,-40);x.lineTo(28,-23);x.lineTo(6,-8);x.fill()});
 en(x,-84,-66,1,-.12-.22*abs(sin(t*9)),()=>{fig(x,'M-6 0Q-6 -34 34 -36L134 -36Q174 -34 174 0Z',c,{lw:10,hl:()=>lin(x,[[30,-24],[110,-24]],'rgba(255,255,255,.55)',7)})})}
const CUB=['#f2c21b','#2f6fd6','#3fae52','#8a5a3a','#5a5c66'];

// ---------- aire acondicionado
function aparato(x,t,on=true){fig(x,caja(-230,-75,460,150,30),'#f4f8fb',{lw:10,hl:()=>{x.fillStyle='rgba(120,170,205,.28)';x.fillRect(-230,20,460,60)}});rr(x,-196,26,392,30,12,'#45596b',INK,7);for(let i=0;i<3;i++)lin(x,[[-170,34+i*7],[170,34+i*7]],'rgba(255,255,255,.35)',2.5);
 rr(x,96,-46,96,42,10,'#1d2a36',INK,6);txt(x,'20°',146,-24,32,{sw:0,fill:'#7df0ff'});x.fillStyle=on?'#48e07a':'#d33';x.beginPath();x.arc(-186,-28,10,0,TAU);x.fill()}
function brisa(x,t,ox,oy,del){x.save();x.lineCap='round';for(let i=0;i<4;i++){const a=((t*.8+i*.25)%1),X=ox-150+i*100;if(!del){x.globalAlpha=.75*sin(a*PI);x.strokeStyle='#d7f4ff';x.lineWidth=13;x.beginPath();for(let j=0;j<=14;j++){const q=j/14,d=a*260+q*190;x.lineTo(X-d*.62+sin(q*7+t*4)*16,oy+30+d*.75)}x.stroke()}}
 for(let i=0;i<16;i++){if((i%3==0)!=del)continue;const r=rnd(i+90),a=(t*(.16+r()*.14)+r())%1,X=ox+120-r()*200-a*(700+r()*900),Y=oy+60+a*(480+r()*260)+sin(t*2+i)*18;copo(x,X,Y,15+r()*12,t*1.5+i,min(1,a*8,(1-a)*5)*(del?seg(X,1270,1370):1))}x.restore()}
function casa(x,i,on,modo,t){const r=rnd(i+3);const b=on?'#58b4f2':modo==9?'#a5a4ad':'#ee5a48',te=on?'#2c62b8':modo==9?'#6c6a77':'#a42c2c';
 fig(x,caja(-92,-40,184,150,8),b,{lw:9});fig(x,poli([[-122,-34],[0,-128],[122,-34]]),te,{lw:9,hl:()=>lin(x,[[-80,-50],[-6,-108]],'rgba(255,255,255,.4)',8)});
 fig(x,caja(-66,-10,56,52,6),on?'#e9fbff':'#ffd98a',{lw:7,s:0});lin(x,[[-38,-10],[-38,42]],INK,5);fig(x,'M-22 110L-22 66Q4 40 30 66L30 110Z',on?'#ffffff':'#6d3a2c',{lw:7,s:.12});
 // aparato
 en(x,92,14,1,0,()=>{fig(x,caja(-34,-32,72,64,8),on?'#ffffff':'#8c8a93',{lw:7,s:.12});fig(x,circ(2,0,22),on?'#bfeaff':'#5d5b66',{lw:5,s:0});for(let j=0;j<3;j++){const a=(on?t*14:.4)+j*TAU/3;lin(x,[[2,0],[2+cos(a)*17,sin(a)*17]],INK,7)}});
 if(on)for(let j=0;j<3;j++){const a=(t*.9+j/3+r())%1;copo(x,128+a*30,10-a*130+j*4,15,t*2+j,sin(a*PI))}
 else{for(let j=0;j<3;j++){const a=(t*1.2+j/3+r())%1;x.save();x.globalAlpha=1-a*a;x.translate([-100,0,104][j],-60+[20,-40,0][j]+a*70);fig(x,'M0 -20Q17 5 0 14Q-17 5 0 -20Z','#8fdcff',{lw:5,s:0});x.restore()}
 }}

// ---------- telaraña de esquina
function tela(x,a,b,k,fx,fy,t){en(x,a,b,[k*fx,k*fy],0,()=>{const n=5,A=i=>i/(n-1)*PI/2,L=i=>330*(1-.12*(i%2))*(1+.01*sin(t*2+i));for(const[c,w,al]of[['#17121f',9,.45],['#f4f1ff',4.5,.95]]){x.globalAlpha=al;x.strokeStyle=c;x.lineWidth=w;x.lineCap='round';x.beginPath();for(let i=0;i<n;i++){x.moveTo(0,0);x.lineTo(cos(A(i))*L(i),sin(A(i))*L(i))}for(let k=1;k<5;k++){for(let i=0;i<n-1;i++){const q=k/4.6,m=(A(i)+A(i+1))/2;x.moveTo(cos(A(i))*L(i)*q,sin(A(i))*L(i)*q);x.quadraticCurveTo(cos(m)*300*q*.8,sin(m)*300*q*.8,cos(A(i+1))*L(i+1)*q,sin(A(i+1))*L(i+1)*q)}}x.stroke()}})}
function arana(x,a,b,l,t){const y=b+l+sin(t*2)*18;lin(x,[[a,b],[a,y]],'#f4f1ff',4);en(x,a,y,1,sin(t*3)*.12,()=>{for(const q of[-1,1])for(let i=0;i<4;i++)lin(x,[[0,4],[q*(26+i*3),-16+i*11+sin(t*8+i)*3],[q*(32+i*3),4+i*11]],INK,5);fig(x,circ(0,4,20,18),'#4a4456',{lw:6});for(const q of[-1,1]){x.fillStyle='#fff';x.beginPath();x.arc(q*7,3,5.5,0,TAU);x.fill()}})}

// ---------- recorte de cartón de USA
function carton(x,R,t){// palo
 fig(x,caja(-R*.075,R*.5,R*.15,R*.95,6),'#d9a765',{lw:R*.03,hl:()=>lin(x,[[-R*.02,R*.6],[-R*.02,R*1.4]],'rgba(110,60,15,.4)',R*.018)});
 // grosor de cartón ondulado
 x.save();x.translate(R*.06,R*.055);forma(x,R);x.fillStyle='#a8743a';x.fill();x.lineWidth=R*.07;x.lineJoin='round';x.strokeStyle=INK;x.stroke();x.restore();
 x.save();forma(x,R);x.fillStyle='#dcb072';x.fill();x.clip();const r=rnd(77);
 x.strokeStyle='rgba(135,85,35,.28)';x.lineWidth=R*.016;x.beginPath();for(let i=-22;i<23;i++){x.moveTo(i*R*.05,-R);x.lineTo(i*R*.05,R)}x.stroke();
 const cera=(a,b,w,h,c,n,al=.95)=>{x.strokeStyle=c;x.lineCap=x.lineJoin='round';x.globalAlpha=al;x.lineWidth=h/n*1.45;x.beginPath();for(let i=0;i<=n;i++){const y=b+h*(i/n);const j=()=>(r()-.5)*R*.05;x.moveTo(a+j(),y+j()*.4);x.quadraticCurveTo(a+w*.5,y+j()*.8,a+w+j(),y+j()*.5)}x.stroke();x.globalAlpha=1};
 for(let i=0;i<7;i++){const y=-R*.86+i*R*.27;cera(-R*1.05,y,R*2.1,R*.1,'#d8323a',4,.93);if(i<6)cera(-R*1.05,y+R*.15,R*2.1,R*.055,'#fbf3e2',2,.8)}
 cera(-R*1.02,-R*.92,R*.98,R*.84,'#2f56b8',15,.97);
 x.fillStyle='#fff8e6';for(let i=0;i<10;i++)en(x,-R*(.86-.24*(i%4)+(i>3&&i<8?-.0:0))+(floor(i/4)%2?R*.1:0),-R*.66+floor(i/4)*R*.24+(r()-.5)*R*.05,1,(r()-.5)*.9,()=>x.fill(est(R*(.075+r()*.03))));
 x.fillStyle='rgba(60,25,5,.16)';x.beginPath();x.ellipse(0,R*1.02,R*1.3,R*.42,0,0,TAU);x.fill();x.restore();
 x.save();forma(x,R);x.lineWidth=R*.07;x.lineJoin='round';x.strokeStyle=INK;x.stroke();x.restore();
 // ojos torcidos pintados
 const ojo=(a,b,w,h,g)=>en(x,a,b,1,g,()=>{x.fillStyle='#fffdf4';x.strokeStyle=INK;x.lineJoin='round';x.lineWidth=R*.05;x.beginPath();for(let i=0;i<=20;i++){const q=i/20*TAU,k=1+.06*sin(q*3+g*9)+.03*sin(q*5);x.lineTo(cos(q)*w*k,sin(q)*h*k)}x.closePath();x.fill();x.stroke();x.lineWidth=R*.022;x.beginPath();x.ellipse(R*.012,-R*.012,w*1.12,h*1.1,.3,.4,4.4);x.stroke()});
 ojo(-R*.27,R*.06,R*.2,R*.22,.2);ojo(R*.27,-R*.05,R*.135,R*.17,-.3);
 // cinta
 for(const[a,b,g]of[[-R*.78,R*.62,-.7],[R*.8,-R*.62,-.65]])en(x,a,b,1,g,()=>{fig(x,`M${-R*.27} ${-R*.085}L${R*.27} ${-R*.085}l${-R*.035} ${R*.057}l${R*.035} ${R*.057}l${-R*.035} ${R*.057}L${-R*.27} ${R*.085}l${R*.035} ${-R*.057}l${-R*.035} ${-R*.057}Z`,'rgba(246,234,178,.88)',{lw:R*.022,s:.08,ink:'rgba(23,18,31,.75)'})})}
function gaviota(x,a,b,k,t,fl=1){const w=sin(t*9)*.55;en(x,a,b,[k*fl,k],sin(t*2)*.08,()=>{en(x,-8,-8,1,-w-.25,()=>fig(x,'M0 14Q-34 -56 -118 -58Q-84 -10 -8 26Z','#c9ced8',{lw:8}));fig(x,'M-92 22Q-56 -22 8 -22Q30 -46 58 -36Q78 -26 70 -4Q46 40 -26 36Q-60 34 -92 22Z','#ffffff',{lw:8});fig(x,'M68 -24L108 -10L68 -4Z','#ffa928',{lw:7});x.fillStyle=INK;x.beginPath();x.arc(52,-20,6.5,0,TAU);x.fill();en(x,2,-6,1,w+.15,()=>fig(x,'M-26 10Q-6 -70 70 -96Q62 -24 20 16Z','#dfe4ec',{lw:8,hl:()=>{x.fillStyle='#4a4d59';x.beginPath();x.arc(74,-96,30,0,TAU);x.fill()}}))})}
const rafaga=(x,t,n=9)=>{x.save();x.lineCap='round';for(let i=0;i<n;i++){const r=rnd(i+40),a=(t*(1.1+r()*.7)+r())%1,X=-300+a*2500,Y=880-r()*800-a*170,L=200+r()*220;for(const[c,w]of[[INK,15],['#f2f8ff',8]]){x.globalAlpha=(c==INK?.4:.9)*sin(a*PI);x.strokeStyle=c;x.lineWidth=w;x.beginPath();x.moveTo(X-L,Y+34);x.quadraticCurveTo(X-L*.4,Y-6,X,Y);if(i%3==0)x.arc(X,Y-32,32,PI/2,-PI*.75,true);x.stroke()}}x.restore()};

// ---------- sala de espera
function silla(x,a,b,c){en(x,a,b,1,0,()=>{for(const q of[-62,62])lin(x,[[q*.85,40],[q,150]],INK,20);for(const q of[-62,62])lin(x,[[q*.85,40],[q,150]],'#aab3bd',9);fig(x,caja(-82,-150,164,150,34),c,{lw:9,hl:()=>lin(x,[[-52,-124],[24,-124]],'rgba(255,255,255,.5)',10)});fig(x,caja(-94,14,188,42,20),c,{lw:9})})}
function ticket(x,n,t){const q=[];for(let i=0;i<=10;i++)q.push([-140+i*28,-190+(i%2?14:-4)]);for(let i=10;i>=0;i--)q.push([-140+i*28,190+(i%2?-14:4)]);en(x,12,14,1,0,()=>{x.fillStyle='rgba(10,6,24,.3)';x.fill(poli(q))});fig(x,poli(q),'#fff6dc',{lw:10,s:.1});rr(x,-112,-150,224,54,12,'#d8323a',INK,6);txt(x,'YOUR NUMBER',0,-122,26,{sw:0});txt(x,n,0,22,n.length>2?120:220,{sw:0,fill:INK});x.setLineDash([14,11]);lin(x,[[-112,136],[112,136]],'#9a8f7a',5);x.setLineDash([]);txt(x,'PLEASE WAIT',0,161,25,{sw:0,fill:'#7a705e',font:'M7'})}
// ---------- barcos
function carguero(x,c,t,parado){const M=c=='ca'?['#e23b3b','#f6f3ee']:['#1f9c5b','#f6f3ee','#d8323a'];const r=rnd(c=='ca'?4:9);
 fig(x,caja(-262,-196,96,150,10),'#fbf6ea',{lw:9});for(let i=0;i<2;i++)fig(x,caja(-250+i*40,-178,30,30,5),'#7cc7f0',{lw:5,s:0});fig(x,caja(-240,-244,44,50,5),M[0],{lw:8});for(let i=0;i<3;i++){const a=(t*.6+i/3)%1;x.save();x.globalAlpha=.8*(1-a);fig(x,circ(-218-a*70,-256-a*70,14+a*22),'#e9e6ee',{lw:5,s:0});x.restore()}
 for(let f=0;f<3;f++)for(let i=0;i<5-f;i++){fig(x,caja(-150+i*82+f*20,-88-f*50,82,50,4),M[(i+f)%M.length],{lw:7,s:.15});for(let k=1;k<5;k++)lin(x,[[-150+i*82+f*20+k*16,-78-f*50],[-150+i*82+f*20+k*16,-48-f*50]],'rgba(20,10,30,.22)',4)}
 bola(x,{c,x:-214,y:-70,r:60,e:parado?'big':'happy',t,hat:'-'});
 fig(x,'M-300 -40L322 -40Q300 50 244 82L-250 82Q-290 40 -300 -40Z',c=='ca'?'#b3262e':'#17774a',{lw:10,hl:()=>{x.fillStyle='rgba(255,255,255,.85)';x.fillRect(-310,-14,640,15)}})}
const olita=(x,y,x0,x1,t,c='#7fb2df',al=1)=>{x.save();x.globalAlpha*=al;const p=new Path2D();p.moveTo(x0,y+14);for(let X=x0;X<=x1;X+=8){const q=sin((X-x0)/(x1-x0)*PI);p.lineTo(X,y+14-abs(sin((X-x0)/(x1-x0)*PI*6+t*2.4))*24*Math.pow(q,.5))}p.bezierCurveTo(x1-60,y+72,x0+60,y+72,x0,y+14);p.closePath();fig(x,p,c,{lw:8,s:0});const m=(x0+x1)/2,a=sin(t*2)*14;for(const[dx,w]of[[-90,60],[60,80]])lin(x,[[m+dx+a,y+34],[m+dx+w/2+a,y+27],[m+dx+w+a,y+34]],'rgba(255,255,255,.85)',6);x.restore()};
const barca=(x,a,y,r,t,del)=>{const dy=sin(t*2.4+a)*5,g=sin(t*1.9+a)*.025;en(x,a,y+dy,r/190,g,()=>{if(!del){fig(x,circ(0,72,262,46),'#6b3d1f',{lw:10,s:.3});return}
 fig(x,'M-268 66Q0 122 268 66Q250 214 168 236L-168 236Q-250 214 -268 66Z','#c07c3f',{lw:11,sd:[-16,-22],hl:()=>{for(const q of[0,46,92])lin(x,[[-270,106+q*.95],[0,150+q*.8],[270,106+q*.95]],'rgba(80,38,10,.5)',6);lin(x,[[-226,104],[-130,124]],'rgba(255,230,180,.7)',9)}});
 fig(x,'M-284 50Q0 112 284 50L280 84Q0 148 -280 84Z','#e0a05c',{lw:10,s:.12})});if(del){olita(x,y+r*1.17,a-r*1.75,a+r*1.75,t+a,'#7fb2df')}};
const TUMB=(C)=>donde(C,'us');

// ---------- salón
const room={f0(x,C){const t=C.t;velo(x,'rgba(120,205,245,.30)');
 // suelo
 x.save();x.fillStyle='#b98350';x.fillRect(-60,690,2040,500);x.strokeStyle='rgba(80,42,15,.35)';x.lineWidth=5;x.beginPath();for(let i=-14;i<15;i++){x.moveTo(960+i*120,690);x.lineTo(960+i*250,1100)}x.stroke();x.restore();rr(x,-80,664,2080,34,0,'#f3ead8',INK,8);
 // lámpara
 fig(x,caja(172,300,16,400,6),'#6b5a4a',{lw:7});x.save();x.globalAlpha=.25;x.fillStyle='#fff3b0';x.beginPath();x.moveTo(110,300);x.lineTo(250,300);x.lineTo(380,690);x.lineTo(-20,690);x.fill();x.restore();fig(x,poli([[120,170],[240,170],[284,306],[76,306]]),'#ffd76a',{lw:9});
 // cuadro
 en(x,560,190,1,sin(t*1.3)*.02,()=>{fig(x,caja(-120,-85,240,170,8),'#8a5630',{lw:9});rr(x,-96,-62,192,124,4,'#8fd0f2',INK,6);x.save();x.beginPath();x.rect(-93,-59,186,118);x.clip();fig(x,poli([[-100,70],[-30,-22],[30,40],[60,4],[110,70]]),'#5aa35a',{lw:6});fig(x,circ(56,-32,16),'#ffd42e',{lw:5,s:0});x.restore()});
 // alfombra
 fig(x,circ(960,925,860,150),'#d8444c',{lw:10,s:.1});for(const[k,c]of[[.86,'#fff3dc'],[.78,'#2f5fb4'],[.5,'#fff3dc'],[.44,'#d8444c']]){x.fillStyle=c;x.beginPath();x.ellipse(960,925,860*k,150*k,0,0,TAU);x.fill()}
 // sofá
 for(const q of[360,1560])fig(x,caja(q-18,860,36,52,6),'#5b3518',{lw:8});
 fig(x,caja(330,400,1260,420,70),'#3f8f9a',{lw:11,hl:()=>lin(x,[[420,432],[900,432]],'rgba(255,255,255,.35)',14)});for(const q of[750,1170])lin(x,[[q,430],[q,700]],'rgba(10,30,45,.45)',8);
 for(let i=0;i<3;i++)fig(x,caja(400+i*374,690,372,120,34),'#55adb6',{lw:10,hl:()=>lin(x,[[440+i*374,716],[620+i*374,716]],'rgba(255,255,255,.4)',10)});fig(x,caja(380,790,1160,82,18),'#3f8f9a',{lw:10});
 for(const q of[258,1512])fig(x,caja(q,560,150,320,60),'#4a9ea9',{lw:11,hl:()=>lin(x,[[q+42,592],[q+88,592]],'rgba(255,255,255,.45)',12)});
 en(x,470,610,1,-.2,()=>fig(x,caja(-75,-75,150,150,26),'#ffcf4a',{lw:9}));en(x,1450,610,1,.2,()=>fig(x,caja(-75,-75,150,150,26),'#f07a5a',{lw:9}));
 en(x,1500,128,.95,sin(t*22)*.004,()=>aparato(x,t));brisa(x,t,1500,170,false)},f1(x,C){brisa(x,C.t,1500,170,true)}};

// ---------- tumbona
const rayas=(x,p,a,w,n,y0,h)=>fig(x,p,'#fff6e6',{lw:11,s:.14,hl:()=>{x.fillStyle='#e8453c';for(let i=0;i<n;i+=2)x.fillRect(a+i*w,y0,w,h)}});
const deck={f0(x,C){const[X,Y,r]=TUMB(C),k=r/330;en(x,X,Y,k,0,()=>{x.save();x.globalAlpha=.25;x.fillStyle='#3a2408';x.beginPath();x.ellipse(20,350,560,60,0,0,TAU);x.fill();x.restore();
 // arena suelta
 fig(x,'M-1200 330Q-900 262 -640 300Q-330 250 0 286Q340 246 620 298Q900 256 1200 326L1200 800L-1200 800Z','#f3d58c',{lw:10,s:0});lin(x,[[-1150,352],[-900,300],[-660,330]],'rgba(255,248,215,.9)',9);lin(x,[[640,330],[880,296],[1150,346]],'rgba(255,248,215,.9)',9);const r2=rnd(8);x.fillStyle='rgba(160,110,40,.55)';for(let i=0;i<80;i++){x.beginPath();x.arc(-1050+r2()*2100,350+r2()*110,4+r2()*3,0,TAU);x.fill()}
 for(const q of[-1,1])en(x,q*392,0,1,-q*.05,()=>fig(x,caja(-24,-440,48,810,20),'#b9743a',{lw:11,hl:()=>lin(x,[[-8,-410],[-8,330]],'rgba(255,225,170,.45)',7)}));
 rayas(x,'M-376 -400Q0 -352 376 -400L392 300Q0 372 -392 300Z',-396,88,9,-460,900);fig(x,caja(-440,-442,880,52,24),'#cf8a48',{lw:11,hl:()=>lin(x,[[-400,-428],[200,-428]],'rgba(255,235,190,.6)',8)})})},
 f1(x,C){const[X,Y,r]=TUMB(C),k=r/330;en(x,X,Y,k,0,()=>{for(const q of[-1,1]){fig(x,caja(q*418-20,176,40,190,14),'#a9652f',{lw:10});en(x,q*408,164,1,q*.05,()=>fig(x,caja(-66,-26,132,56,26),'#cf8a48',{lw:11,hl:()=>lin(x,[[-38,-12],[26,-12]],'rgba(255,235,190,.65)',8)}))}
 rayas(x,'M-398 236Q0 318 398 236L386 312Q0 398 -386 312Z',-396,88,9,200,240)});}};

const LED=['#ff3d8b','#8a4dff','#2fa8ff','#22e0c0','#ffd42e'];
const A={
invite:{z:1,iconos:['party_popper'],f(x,C){const t=C.t,p=pop(C,0,.32);
 const conf=(n,del)=>{for(let i=0;i<n;i++){const r=rnd(i*3+(del?700:20)),a=r()*TAU,v=500+r()*900,q=min(1,t*1.4),X=960+cos(a)*v*eo(q)+sin(t*3+i)*24,Y=(520+sin(a)*v*.62*eo(q)+t*(90+r()*120)+1300)%1300-110;en(x,X,Y,[1,cos(t*(5+r()*5)+i)],a+t*2,()=>{i%5==0?fig(x,est(22),CONF[i%6],{lw:5,s:0}):fig(x,caja(-15,-9,30,18,3),CONF[i%6],{lw:5,s:0})})}};conf(70,false);
 en(x,960,500,p,-.05+sin(t*3)*.025,()=>{en(x,14,20,1,0,()=>{x.fillStyle='rgba(8,4,20,.35)';x.fill(caja(-470,-340,940,680,34))});fig(x,caja(-470,-340,940,680,34),'#fff7e4',{lw:12,s:.1});
  x.save();x.clip(caja(-444,-314,888,628,20));for(let i=0;i<42;i++){const c=i%2?'#d8323a':'#2f56b8';x.fillStyle=c;for(const y of[-314,290]){x.beginPath();x.moveTo(-470+i*48,y);x.lineTo(-446+i*48,y);x.lineTo(-458+i*48,y+24);x.lineTo(-482+i*48,y+24);x.fill()}}x.restore();
  // banderines
  lin(x,[[-430,-262],[-215,-218],[0,-205],[215,-218],[430,-262]],INK,7);for(let i=0;i<9;i++){const X=-384+i*96,Y=-206-Math.pow(abs(X)/430,2)*52;en(x,X,Y,1,sin(t*5+i)*.12,()=>fig(x,poli([[-32,0],[32,0],[0,56]]),CONF[[0,1,2][i%3]],{lw:7}))}
  txt(x,'PARTY!',0,-52,210,{font:'LIL',fill:'#e8323c',sw:.12,rot:-.02+sin(t*6)*.012});txt(x,'7/4',0,122,150,{fill:YEL,sw:.17});txt(x,'MY PLACE',0,240,78,{fill:'#4a8bf0',sw:.18});
  for(const q of[-1,1])for(let i=0;i<2;i++)en(x,q*(250+i*100),126-i*24,1+.12*sin(t*7+i),q*.2+t*q*.6,()=>fig(x,est(44-i*10),i?'#d8323a':'#2f56b8',{lw:8}))});
 icon(x,'party_popper',330,790,270*pop(C,.1,.4),sin(t*8)*.08);icon(x,'party_popper',1590,790,270*pop(C,.15,.45),sin(t*8+1)*.08,true);conf(26,true)}},
kevin:{z:0,f(x,C){const[X,Y,s]=args(C,[960,480,420]);kevin(x,X,Y,s,C.T??C.t,!!C.plano?.ic?.some(i=>i.n=='sunglasses'))}},
flyhat:{z:1,f(x,C){const[X,Y]=args(C,[1450,280]),t=C.t,a=t*5+.6,k=1+.16*sin(a);en(x,X+30+cos(a)*125,Y+190+sin(a)*30-sin(t*2)*18,k,sin(t*7)*.55+.1,()=>{fig(x,'M-78 22Q-92 -104 0 -106Q92 -104 78 22Z','#2c2934',{lw:10,s:.35,hl:()=>{lin(x,[[-50,-20],[-40,-66],[-18,-84]],'rgba(255,255,255,.5)',11)}});fig(x,'M-82 0Q0 26 82 0L80 26Q0 50 -80 26Z','#6a6478',{lw:7});fig(x,'M-128 14Q-138 40 -84 48Q0 66 84 48Q138 40 128 14Q118 30 78 28Q0 46 -78 28Q-118 30 -128 14Z','#2c2934',{lw:10,s:.3})})}},
binsfly:{...(()=>{const g=(x,C,del)=>{const t=C.t;viento(x,960,560,720,95,t,del,4);const L=[];for(let i=0;i<5;i++){const a=t*2.7+i*TAU/5+.5;if((sin(a)>0)!=del)continue;L.push([sin(a),i,a])}L.sort((p,q)=>p[0]-q[0]);for(const[s,i,a]of L)en(x,960+cos(a)*735,(s>0?lerp(520,800,Math.pow(s,.6)):lerp(520,330,-s))+[-20,25,-10,30,0][i]+sin(t*3+i)*14,(1.12+.3*s)*pop(C,0,.25),t*(i%2?2.6:-2.2)+i,()=>cubo(x,CUB[i],t+i))};return{f0(x,C){kevin(x,1600,420,350,C.T??C.t);g(x,C,false)},f1(x,C){g(x,C,true)}}})()},
ac:{z:1,f(x,C){const n=+C.arg||9,t=C.t;velo(x,n==9?'rgba(10,22,60,.55)':'rgba(70,18,10,.5)');for(let i=0;i<10;i++){const on=i<n,k=pop(C,i*.025,.22+i*.025);en(x,270+(i%5)*345,395+floor(i/5)*300+(on?0:sin(t*9+i)*3),k*1.08,on?sin(t*3+i)*.02:0,()=>casa(x,i,on,n,t))}
 en(x,960,135,pop(C,.12,.42)*(1+.02*sin(t*6)),-.02,()=>{txt(x,n+' OUT OF 10',0,0,140,{fill:n==9?'#8fe3ff':'#ff8a6a',sw:.2})})}},
room,
eustars:{z:0,f(x,C){const t=C.t;velo(x,'rgba(20,50,160,.62)');x.save();x.translate(960,490);x.globalAlpha=.16;x.fillStyle='#ffe37a';for(let i=0;i<12;i++){const a=i*TAU/12+t*.35;x.beginPath();x.moveTo(0,0);x.lineTo(cos(a-.09)*1300,sin(a-.09)*1300);x.lineTo(cos(a+.09)*1300,sin(a+.09)*1300);x.fill()}x.restore();
 for(let i=0;i<12;i++){const a=i*TAU/12+t*.55-PI/2,k=pop(C,i*.02,.25+i*.02);en(x,960+cos(a)*690,490+sin(a)*405,k*(1+.08*sin(t*5+i)),sin(t*2.5+i)*.14,()=>fig(x,est(82),'#ffcf2b',{lw:11,s:.18,sd:[-9,-9],hl:()=>{x.fillStyle='rgba(255,255,255,.6)';x.beginPath();x.ellipse(-12,-30,8,19,.35,0,TAU);x.fill()}}))}}},
wait:{z:0,f(x,C){const t=C.t;x.fillStyle='#a9c9b4';x.fillRect(-60,-60,2040,800);x.fillStyle='#93b8a2';x.fillRect(-60,470,2040,250);lin(x,[[-60,470],[1980,470]],INK,8);
 x.fillStyle='#d9d3c4';x.fillRect(-60,720,2040,440);x.save();x.beginPath();x.rect(-60,720,2040,440);x.clip();x.fillStyle='#c4bca9';for(let r=0;r<5;r++)for(let i=-14;i<14;i++)if((i+r)%2==0){const y0=720+[0,42,100,180,280][r],y1=720+[42,100,180,280,410][r],k0=1+(y0-720)*.0042,k1=1+(y1-720)*.0042;x.beginPath();x.moveTo(960+i*130*k0,y0);x.lineTo(960+(i+1)*130*k0,y0);x.lineTo(960+(i+1)*130*k1,y1);x.lineTo(960+i*130*k1,y1);x.fill()}x.restore();rr(x,-80,704,2080,26,0,'#efe6d2',INK,8);
 for(let i=0;i<7;i++)silla(x,390+i*200,690,i%2?'#e58a3c':'#4b86c9');
 // planta seca
 en(x,150,760,1.15,0,()=>{for(let i=0;i<6;i++){const a=-PI/2+(i-2.5)*.33+sin(t*1.6+i)*.03,L=190-abs(i-2.5)*14,X=cos(a)*L,Y=-40+sin(a)*L;lin(x,[[0,-40],[X*.6,Y*.8],[X,Y]],INK,15);lin(x,[[0,-40],[X*.6,Y*.8],[X,Y]],'#9a7440',7);en(x,X,Y,1,(i-2.5)*.55+PI/2+sin(t*2+i)*.1,()=>fig(x,'M-8 0Q34 -34 74 6Q34 26 -8 0Z',i%2?'#b98b45':'#a3793a',{lw:7}))}fig(x,'M-72 -46L72 -46L54 92L-54 92Z','#c4623c',{lw:10});fig(x,caja(-84,-66,168,36,10),'#d9774d',{lw:9});const a=(t*.45)%1;en(x,70+sin(a*9)*22,-160+a*250,.8,a*7,()=>fig(x,'M-20 0Q0 -20 26 0Q0 18 -20 0Z','#b98b45',{lw:8}))});
 // cartel
 en(x,470,0,1,sin(t*1.7)*.022,()=>{for(const q of[-170,170])lin(x,[[q,-80],[q,50]],INK,9);fig(x,caja(-235,34,470,104,18),'#2f5f8f',{lw:11});txt(x,'PLEASE WAIT',0,87,58,{sw:0,fill:YEL})});
 // reloj
 en(x,1560,190,1,0,()=>{fig(x,circ(0,0,125),'#7a5232',{lw:11});fig(x,circ(0,0,100),'#fff8e8',{lw:7,s:.12,sd:[10,10]});for(let i=0;i<12;i++){const a=i*TAU/12;lin(x,[[cos(a)*82,sin(a)*82],[cos(a)*(i%3?74:66),sin(a)*(i%3?74:66)]],INK,i%3?5:9)}const m=t*1.6,h=.9+t*.14;lin(x,[[0,0],[cos(h)*44,sin(h)*44]],INK,14);lin(x,[[0,0],[cos(m)*68,sin(m)*68]],INK,9);const s=floor(t*2)*TAU/20+back(min(1,(t*2%1)*4))*TAU/20;lin(x,[[0,0],[cos(s)*76,sin(s)*76]],'#d8323a',5);x.fillStyle=INK;x.beginPath();x.arc(0,0,10,0,TAU);x.fill();tela(x,-108,-92,.42,1,1,t);tela(x,112,98,.38,-1,-1,t)});
 // dispensador
 en(x,1775,560,1,0,()=>{lin(x,[[0,60],[0,330]],INK,34);lin(x,[[0,60],[0,330]],'#8d97a5',18);fig(x,circ(0,335,80,24),'#8d97a5',{lw:9});fig(x,'M-40 40L40 40L40 122l-13 -11l-13 11l-14 -11l-14 11l-13 -11l-13 11Z','#fff6dc',{lw:7,s:.08});txt(x,'87',0,76,34,{sw:0,fill:INK});fig(x,'M-86 50Q-104 -92 0 -96Q104 -92 86 50Z','#d8323a',{lw:11,hl:()=>lin(x,[[-60,10],[-56,-40],[-26,-68]],'rgba(255,255,255,.55)',11)});rr(x,-54,-44,108,54,10,'#fff',INK,6);txt(x,'TAKE A',0,-28,20,{sw:0,fill:INK});txt(x,'NUMBER',0,-5,20,{sw:0,fill:INK})})}},
ticket:{z:1,f(x,C){const[X,Y]=args(C,[1330,560]),t=C.t;en(x,X,Y+sin(t*3)*8,pop(C,.05,.38)*.98,.08+sin(t*2.6)*.04,()=>ticket(x,/,/.test(C.arg||'')?'1':String(C.arg||'1'),t))}},
web:{z:1,f(x,C){const t=C.t,[X,Y,r]=donde(C,'tr'),k=r/330;tela(x,0,0,.72,1,1,t);tela(x,1920,0,1.05,-1,1,t);arana(x,760,0,150,t);
 en(x,X,Y,k,0,()=>{// polvo encima, telas en el cuerpo
  x.save();forma(x,318);x.clip();x.fillStyle='rgba(205,200,190,.42)';x.beginPath();x.moveTo(-360,-330);x.lineTo(360,-330);x.lineTo(360,-150);for(let i=0;i<=12;i++)x.quadraticCurveTo(360-i*60+30,-120-(i%2)*26,360-i*60,-165+(i%3)*18);x.fill();const r2=rnd(31);x.fillStyle='rgba(240,236,226,.75)';for(let i=0;i<46;i++){x.beginPath();x.arc((r2()-.5)*640,-300+r2()*r2()*560,3+r2()*5,0,TAU);x.fill()}
  tela(x,-325,300,.95,1,-1,t);tela(x,330,-290,.8,-1,1,t);x.restore()});
 for(let i=0;i<14;i++){const q=rnd(i+60),a=(t*.14+q())%1;x.save();x.globalAlpha=.7*sin(a*PI);x.fillStyle='#fffbe8';x.beginPath();x.arc(X+(q()-.5)*r*3+sin(t+i)*26,Y-r*1.1+a*r*2,4+q()*5,0,TAU);x.fill();x.restore()}}},
stage:{f0(x,C){const t=C.t;x.fillStyle='#1a0f3d';x.fillRect(-60,-60,2040,1200);
 for(let i=0;i<24;i++){const h=.5+.5*sin(t*6+i*.7)*cos(t*2.3+i*1.9),X=i*82-14;for(let j=0;j<9;j++){const on=j/9<.25+h*.75;x.globalAlpha=on?.85:.16;x.fillStyle=LED[(floor(i/5)+floor(t*2))%5];x.beginPath();x.roundRect(X,640-j*56,62,42,8);x.fill()}}x.globalAlpha=1;
 x.fillStyle='rgba(26,15,61,.42)';x.fillRect(-60,60,2040,640);
 // focos
 const F=[180,570,960,1350,1740];F.forEach((X,i)=>{const a=PI/2+sin(t*2.1+i*1.3)*.5,L=1200,c=LED[(i+1)%5];x.save();x.globalAlpha=.32;x.fillStyle=c;x.beginPath();x.moveTo(X-16,95);x.lineTo(X+cos(a+.13)*L,95+sin(a+.13)*L);x.lineTo(X+cos(a-.13)*L,95+sin(a-.13)*L);x.lineTo(X+16,95);x.fill();x.globalAlpha=.3;x.fillStyle='#fff';x.beginPath();x.moveTo(X-8,95);x.lineTo(X+cos(a+.04)*L,95+sin(a+.04)*L);x.lineTo(X+cos(a-.04)*L,95+sin(a-.04)*L);x.fill();x.restore()});
 // suelo led
 x.save();x.beginPath();x.moveTo(180,700);x.lineTo(1740,700);x.lineTo(2100,1090);x.lineTo(-180,1090);x.closePath();x.fillStyle='#2a1a5e';x.fill();x.lineWidth=11;x.strokeStyle=INK;x.stroke();x.clip();const ys=[700,740,795,870,970,1100];for(let r=0;r<5;r++)for(let i=-7;i<7;i++){const k=y=>112*(1+(y-700)*.00125),d=Math.hypot(i+.5,r*1.4),v=.5+.5*sin(d*1.1-t*7);x.globalAlpha=.18+.72*v;x.fillStyle=LED[(abs(i+(i<0?1:0))+r)%5];x.beginPath();x.moveTo(960+i*k(ys[r])+4,ys[r]+3);x.lineTo(960+(i+1)*k(ys[r])-4,ys[r]+3);x.lineTo(960+(i+1)*k(ys[r+1])-5,ys[r+1]-4);x.lineTo(960+i*k(ys[r+1])+5,ys[r+1]-4);x.fill()}x.restore();
 // truss
 fig(x,caja(-60,18,2040,56,6),'#6d7285',{lw:9});for(let i=0;i<34;i++)lin(x,[[i*60-30,70],[i*60,22],[i*60+30,70]],INK,6);F.forEach((X,i)=>en(x,X,84,1,sin(t*2.1+i*1.3)*-.5,()=>{fig(x,'M-30 -20L30 -20L42 46L-42 46Z','#3a3b4a',{lw:9});fig(x,circ(0,46,40,13),'#fff7c9',{lw:7,s:0})}))},
 f1(x,C){const t=C.t;const fila=(n,y,r,c,s)=>{for(let i=0;i<n;i++){const q=rnd(i+s),X=(i+.5)*1920/n+(q()-.5)*30,Y=y+(q()-.5)*24-abs(sin(t*(5+q())+q()*6))*16,R=r*(.85+q()*.3),L=q()>.45;if(L){const a=sin(t*4+i)*.35;en(x,X+R*.7,Y-R*.2,1,a,()=>{lin(x,[[0,0],[0,-R*1.05]],INK,13);lin(x,[[0,-R*.35],[0,-R*1.15]],LED[i%5],11);x.globalAlpha=.3;x.fillStyle=LED[i%5];x.beginPath();x.arc(0,-R*.85,R*.5,0,TAU);x.fill()})}en(x,X,Y,1,0,()=>{forma(x,R);x.fillStyle=c;x.fill();x.lineWidth=5;x.strokeStyle='rgba(150,120,255,.55)';x.stroke()})}};fila(17,1040,64,'#1d1238',11);fila(13,1100,80,'#0f0922',51);
 for(let i=0;i<16;i++){const q=rnd(i+300),a=(t*.35+q())%1;en(x,q()*1920+sin(t*2+i)*30,-30+a*950,[1,cos(t*6+i)],t*2+i,()=>{x.fillStyle=LED[i%5];x.fillRect(-11,-7,22,14)})}}},
split:{z:1,bolas:['fr'],f(x,C){const t=C.t,p=eo(seg(t,0,.3)),d=(1-p)*950;x.save();x.translate(d,0);const po=poli([[1260,-60],[2050,-60],[2050,1140],[1020,1140]]);x.save();x.clip(po);
 x.fillStyle='#8fdcff';x.fillRect(900,-60,1100,500);x.fillStyle='#2f9fd8';x.fillRect(900,400,1100,190);for(let i=0;i<9;i++)lin(x,[[1050+((i*170+t*60)%1000),430+(i%4)*34],[1120+((i*170+t*60)%1000),430+(i%4)*34]],'rgba(255,255,255,.75)',7);
 fig(x,`M900 ${585+sin(t*2)*6}Q1200 ${545+sin(t*2)*10} 1480 585T2060 570L2060 1200L900 1200Z`,'#f4d68e',{lw:9,s:0});lin(x,[[900,598+sin(t*2)*6],[1200,566+sin(t*2)*8],[1480,597],[2060,584]],'#fff',10);const r=rnd(3);x.fillStyle='rgba(165,115,45,.5)';for(let i=0;i<50;i++){x.beginPath();x.arc(1040+r()*880,650+r()*420,4+r()*4,0,TAU);x.fill()}
 en(x,1385,140,1,t*.4,()=>{for(let i=0;i<10;i++)en(x,0,0,1,i*TAU/10,()=>fig(x,poli([[-16,-74],[0,-106],[16,-74]]),'#ff9d2e',{lw:7,s:0}));fig(x,circ(0,0,62),'#ffd42e',{lw:9})});
 x.fillStyle='rgba(110,70,20,.28)';x.beginPath();x.ellipse(1480,875,360,50,0,0,TAU);x.fill();
 // sombrilla
 en(x,1700,850,1,.10+sin(t*1.8)*.02,()=>{fig(x,caja(-13,-620,26,640,8),'#f3ead8',{lw:9});const U=new Path2D();U.moveTo(-330,-520);U.quadraticCurveTo(-270,-770,0,-780);U.quadraticCurveTo(270,-770,330,-520);for(let i=0;i<5;i++)U.quadraticCurveTo(264-i*132,-575,198-i*132,-520);U.closePath();fig(x,U,'#fff8ea',{lw:11,hl:()=>{x.fillStyle='#2f56b8';for(const q of[[-330,-198,-120,-40],[66,198,24,120]].slice(0,1)){}for(const[a,b]of[[-330,-198],[-66,66],[198,330]]){x.beginPath();x.moveTo(0,-790);x.quadraticCurveTo(a*.95,-740,a,-510);x.lineTo(b,-510);x.quadraticCurveTo(b*.95,-740,0,-790);x.fill()}}});fig(x,circ(0,-786,16),'#d8323a',{lw:8})});
 const by=690+sin(t*2.4)*5;bola(x,{c:'fr',x:1440,y:by,r:215,e:'flat',t,rot:sin(t*1.6)*.03});en(x,1440,by+6,1.12,sin(t*1.6)*.03,()=>gafas(x));
 x.restore();lin(x,[[1260,-60],[1020,1140]],INK,34);lin(x,[[1260,-60],[1020,1140]],'#fff',16);x.restore()}},
deck,
boat2:{f0(x,C){for(const[X,q]of[[620,0],[1300,1]]){barca(x,X,560,190,C.t,false)}},f1(x,C){for(const X of[620,1300])barca(x,X,560,190,C.t,true)}},
ships:{z:0,bolas:['ca','mx'],f(x,C){const t=C.t,p=eo(seg(t,0,.9)),st=t>.8;for(const[c,X,Y,f]of[['ca',335,345,1],['mx',1520,800,-1]]){const X0=X-f*(1-p)*560,b=sin(t*2.2+X)*7;en(x,X0,Y+b,.86,sin(t*2+X)*.018,()=>{x.scale(f,1);carguero(x,c,t,st)});olita(x,Y+66,X0-310,X0+310,t+X);if(!st)for(let i=0;i<3;i++)lin(x,[[X0-f*(330+i*26),Y+20+i*22],[X0-f*(400+i*30),Y+20+i*22]],'rgba(255,255,255,.8)',9);
  const k=max(0,back(seg(t,.85,1.15)));if(k)for(let i=0;i<2;i++)txt(x,'?',X+i*85+(f>0?-10:25),Y-235-i*14+sin(t*4+i)*9,(120+i*30)*k+.01,{fill:YEL,rot:f*(.1+i*.12)+sin(t*3+i)*.08})}}},
avos:{z:1,iconos:['avocado'],f(x,C){const t=C.t,L=[];for(let i=0;i<78;i++){const r=rnd(i*7+2),q=i/78,u=((i*.618034)%1),X=u*2020-50,e=Math.pow(abs(X-960)/960,1.5),al=(150+430*e),Y=1080-(q*al)+20,t0=abs(X-960)<400?-1:q*1.1-.42+r()*.05,s=150+r()*36;L.push([i,X,Y,t0,s,r()*TAU,r])}
 for(const[i,X,Y,t0,s,g]of L){const f=seg(t,t0-.38,t0);if(f<=0)continue;const y=f<1?Y-(1-f*f)*1150:Y-abs(sin(clamp((t-t0)*9,0,PI)))*22*(t-t0<.35?1:0);icon(x,'avocado',X+sin(t*6+i)*2,y,s,g+(1-f)*4+sin(t*5+i)*.03)}
 for(let i=0;i<9;i++){const r=rnd(i+500),a=(t*(.9+r()*.4)+r())%1,l=i%2,X=l?r()*430:1490+r()*430;icon(x,'avocado',X,-120+a*760,120,t*5+i)}}},
cartel:{z:1,f(x,C){const[X,Y,R]=args(C,[1330,620,270]),t=C.t,k=/cartel[^;]*in=pop/.test(texto(C))?pop(C,0,.4):1;en(x,X,Y+R,k,sin(t*2.6)*.045,()=>{x.translate(0,-R);carton(x,R,t)})}},
cartelfly:{f0(x,C){rafaga(x,C.t)},f1(x,C){const t=C.t,u=C.u??seg(t,0,C.d||1.5),a=seg(u,.12,1),q=a*a*.6+a*.4;const X=1330+q*430+sin(a*7)*70,Y=620-q*560-sin(a*PI)*60;en(x,X,Y,1-.72*q,(a?a*8.5:0)+sin(t*24)*.05*(1-a),()=>carton(x,270,t))}},
cartelfly2:{mapa:C=>({cam:{...C.cam,y:C.cam.y+7}}),f0(x,C){rafaga(x,C.t*.8,4)},f1(x,C){const t=C.t,u=C.u??seg(t,0,C.d||2),a=seg(u,0,.42),X=lerp(790,960,a)+sin(a*9)*30*(1-a),Y=lerp(255,392,a*a*.7+a*.3);x.save();x.translate(935,310);x.scale(1.25,1.25);x.translate(-960,-425);
 // charco de mar
 if(u<.42)en(x,X,Y,1.05-.25*a,a*11,()=>carton(x,72,t));else{const b=u-.42,z=seg(u,.42,.75);for(let i=0;i<3;i++){const q=clamp(b*3-i*.22);if(q>0&&q<1){x.save();x.globalAlpha=1-q;x.lineWidth=9;x.strokeStyle='#eaf6ff';x.beginPath();x.ellipse(960,432,60+q*190,(60+q*190)*.3,0,0,TAU);x.stroke();x.restore()}}
  const hu=seg(u,.6,1)*34;x.save();x.beginPath();x.rect(760,150,400,284);x.clip();en(x,962,424+hu+sin(t*3)*5,.8,.42+sin(t*2.4)*.08,()=>carton(x,72,t));x.restore();
  const p=new Path2D();p.ellipse(960,436,104,20,0,0,TAU);fig(x,p,'#7fb2df',{lw:8,s:0});lin(x,[[895,434],[930,440],[965,434],[1000,440],[1026,434]],'#fff',6);
  if(z<1)for(let i=0;i<13;i++){const r=rnd(i+9),g=-PI/2+(i/12-.5)*2.1,v=230+r()*190,X1=960+cos(g)*v*z*.95,Y1=425+sin(g)*v*z*1.35+430*z*z,k=(1-z*.6)*(.8+r()*.8);en(x,X1,Y1,k,g+PI/2+z*2*(i<6?-1:1),()=>fig(x,'M0 -30Q24 6 0 22Q-24 6 0 -30Z','#a9dcff',{lw:7,s:.12}))}}
 x.restore();gaviota(x,lerp(1860,1600,eo(u)),lerp(110,170,u)+sin(t*3)*14,1.25,t,-1);gaviota(x,lerp(110,330,u),190+sin(t*2.4+1)*16,.85,t+.4,1)}}
};
function gafas(x){lin(x,[[-198,-34],[-110,-22]],INK,20);lin(x,[[198,-34],[110,-22]],INK,20);lin(x,[[-30,-16],[30,-16]],INK,18);for(const q of[-1,1])en(x,q*78,6,[q,1],0,()=>fig(x,'M-66 -40L62 -46Q80 -44 76 -10Q68 46 4 48Q-60 46 -68 -22Z','#2d2a3a',{lw:11,s:0,hl:()=>{x.fillStyle='rgba(255,255,255,.3)';x.beginPath();x.moveTo(-10,-60);x.lineTo(24,-60);x.lineTo(-14,60);x.lineTo(-48,60);x.fill()}}))}
export default A;
