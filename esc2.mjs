// ESCENAS DE DUELO (2a tanda)
import {W,H,TAU,INK,clamp,lerp,seg,eo,eio,back,rnd,mod,sn,cara,bola,pum,humo,cinta,fig,circ,brazo,icon,txt,publico,lluvia,sombra,BRILLO,YEL} from './lib.mjs';
import {fz} from './esc1.mjs';const G=1490;const E={};
const suelo=(x,c1,c2,y=G-40)=>{x.fillStyle=c1;x.fillRect(-60,y,W+120,H-y+60);x.fillStyle=c2;x.fillRect(-60,y,W+120,16);x.fillStyle=INK;x.fillRect(-60,y-10,W+120,10)};
// ---------- 6 GUATEMALA-EL SALVADOR: duelo de baile en pista de luces
E.baile={golpes:[0,2,4,6,8,10,12],pinta(x,q){const b=Math.floor(q.beat);
 // focos de colores
 const C=['#ff4fa0','#ffd42e','#3fe0ff','#7dff6a','#b07bff'];x.save();x.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const a=.25+i*.52+.2*sn(q,3,i*.17);x.globalAlpha=.3;x.fillStyle=C[(i+b)%5];x.beginPath();x.moveTo(540,905);x.lineTo(540+Math.cos(a)*1500,905+Math.sin(a)*1500);x.lineTo(540+Math.cos(a+.13)*1500,905+Math.sin(a+.13)*1500);x.fill()}x.restore();
 // pista en perspectiva
 const Y0=1330;const px=(i,y)=>540+i*(84+(y-Y0)*.36);x.save();x.beginPath();x.rect(-60,Y0,W+120,700);x.clip();x.fillStyle='#1c1038';x.fillRect(-60,Y0,W+120,700);let y=Y0;for(let j=0;j<7;j++){const y1=y+44+j*22;for(let i=-8;i<8;i++){const on=mod(i*3+j*5+b*(i%2?2:3),5);x.fillStyle=C[on];x.globalAlpha=.35+.6*(mod(i+j+b,2)?1:.12)*(1-.4*(q.beat-b));x.beginPath();x.moveTo(px(i,y)+4,y+4);x.lineTo(px(i+1,y)-4,y+4);x.lineTo(px(i+1,y1)-5,y1-4);x.lineTo(px(i,y1)+5,y1-4);x.fill()}y=y1}x.globalAlpha=1;x.fillStyle=INK;x.fillRect(-60,Y0-6,W+120,12);x.restore();
 // altavoces
 for(const l of[1,-1]){const a=l>0?92:988,p=Math.exp(-(q.beat-b)*5);for(const[yy,r]of[[1010,50],[1170,72]]){if(r==50)fig(x,'#2f2a40',x=>x.roundRect(a-98,930,196,410,18),12);fig(x,'#6a6484',circ(a,yy,r*(1+.16*p)),10);fig(x,'#2f2a40',circ(a,yy,r*.45*(1+.3*p)),8)}for(let k=0;k<2;k++){const u=mod(q.beat+k*.5,1);x.save();x.globalAlpha=.6*(1-u);x.lineWidth=10;x.strokeStyle='#fff';x.beginPath();x.arc(a,1170,80+u*100,l>0?-.9:2.24,l>0?.9:4.04);x.stroke();x.restore()}}
 // bola de espejos
 cinta(x,'#cfd4ee',8,x=>{x.moveTo(540,700);x.lineTo(540,850)},8);icon(x,'mirror-ball',540,890+6*sn(q,3.5*2),190,.1*sn(q,2));for(let i=0;i<5;i++){const p=mod(q.t/q.L*10+i/5,1);BRILLO(x,540+Math.cos(i*2.4)*85,890+Math.sin(i*2.4)*80,44*Math.sin(p*Math.PI),p)}
 lluvia(q,9,4,3,(i,p,X,_,g,r)=>icon(x,i%2?'musical-note':'musical-notes',X+40*Math.sin(p*9),1500-p*720,92*Math.sin(p*Math.PI),Math.sin(p*8)*.4));
 // bailarines: cada 2 tiempos uno se luce. movimientos distintos por pais
 const tu=Math.floor(q.beat/2)%2==0?1:-1,u=mod(q.beat,2)/2,e=eio(clamp(u*1.15));const orden=[-tu,tu];
 for(const l of orden){const mio=l==tu,base=(l>0?262:818)+q.pu*40,k=mio?Math.sin(clamp(u*1.05)*Math.PI):0,n=Math.floor(q.beat/4);let X=base+l*k*110,Y=G-196,rot=.16*sn(q,7,l*.25),sx=1,sy=1,cen=false,o={};const rb=Math.abs(sn(q,7,0));
  if(mio){const mv=mod(n+(l>0?0:1),3);if(l>0){if(mv==0){cen=true;rot=e*TAU;Y-=230*Math.sin(u*Math.PI)}else if(mv==1){sx=Math.cos(e*TAU*1);sx=Math.abs(sx)<.28?.28*Math.sign(sx||1):sx;Y-=60*k}else{X+=Math.sin(u*TAU*2)*70;rot=Math.sin(u*TAU*2)*.42;Y-=rb*60}}
   else{if(mv==0){cen=true;rot=Math.PI*eo(clamp(u*5))*(1-seg(u,.82,1))+Math.sin(u*TAU*3)*.3*(u<.82&&u>.15?1:0);Y-=10+60*Math.sin(seg(u,.8,1)*Math.PI)+90*Math.sin(seg(u,0,.2)*Math.PI)+(u>.1&&u<.86?-4:0)}else if(mv==1){Y-=Math.abs(Math.sin(u*TAU))*190;rot=Math.sin(u*TAU)*.3;sy=1+.12*Math.cos(u*TAU*2)}else{cen=true;rot=-e*TAU;X+=-l*Math.sin(u*TAU)*60;Y-=120*Math.sin(u*Math.PI)}}}
  else{Y-=rb*26;sy=1-.06*rb;X-=l*24*k}
  sombra(x,X,G,200);if(mio){x.save();x.globalAlpha=.55;for(let i=0;i<10;i++){const a=i/10*TAU+TAU*u;cinta(x,'#fff6a0',12,x=>{x.moveTo(X+Math.cos(a)*250,Y+Math.sin(a)*250);x.lineTo(X+Math.cos(a)*300,Y+Math.sin(a)*300)},0)}x.restore()}
  bola(q,x,{c:l>0?q.A:q.B,x:X,y:Y,r:206,rot,sx,sy,cen,cara:cara(q,{w:mio?[[1,mod(n,2)?'laugh':'smug'],[1,'happy']]:[[1,'angry'],[1.5*seg(u,.3,.7),'shock']],hab:q.hab(l),gx:mio?0:l*.7,sem:l>0?11:23})})}
 lluvia(q,26,5,12,(i,p,X,_,g,r)=>{x.save();x.translate(X,780+p*1180);x.rotate(g);x.scale(1,Math.cos(p*20+i));x.fillStyle=C[i%5];x.fillRect(-13,-8,26,16);x.restore()});
}};
// ---------- 7 INDIA-USA: pulso sobre montañas de aperitivos
const samosa=(x,X,Y,s,g)=>{x.save();x.translate(X,Y);x.rotate(g);x.scale(s/100,s/100);fig(x,'#e0973a',x=>{x.moveTo(0,-54);x.quadraticCurveTo(10,-50,54,30);x.quadraticCurveTo(54,44,40,44);x.lineTo(-40,44);x.quadraticCurveTo(-54,44,-54,30);x.quadraticCurveTo(-10,-50,0,-54);x.closePath()},9);x.fillStyle='#f6c26a';x.beginPath();x.moveTo(-4,-36);x.lineTo(14,18);x.lineTo(-34,22);x.fill();x.lineWidth=5;x.strokeStyle='rgba(120,60,10,.7)';for(let i=-3;i<4;i++){x.beginPath();x.moveTo(i*12,30);x.lineTo(i*12+5,40);x.stroke()}x.restore()};
E.pulso={golpes:[1,3.5,6,8.5,11,13],pinta(x,q){
 publico(x,q,890,3,['#ff9a48','#ffffff','#3c5cc4','#e04a5a','#2aa05a'],6,38);
 // montones de aperitivos que crecen y botan
 for(const l of[1,-1])for(let i=0;i<9;i++){const f=Math.floor(i/3),a=(l>0?70:1010)+l*((i%3)*78-10+f*20),y=1250-f*66-Math.abs(sn(q,7,i*.11))*16;(l>0)?samosa(x,a,y,104,.2*sn(q,3,i*.2)):icon(x,['hamburger','popcorn','doughnut'][i%3],a,y,104,.2*sn(q,3,i*.2))}
 lluvia(q,8,3,21,(i,p,X,_,g)=>{const y=780+p*p*1100;i%2?samosa(x,X,y,84,g):icon(x,i%4?'hamburger':'french-fries',X,y,88,g)});
 const mx=540-q.pu*26,ang=q.pu*1.02+.03*Math.sin(q.t*44),MY=1330;
 // jugadores detras de la mesa
 const gm=Math.min(q.hit(1),q.hit(-1)),tr=.02*Math.sin(q.t*51);
 for(const l of[1,-1]){const X=(l>0?232:848)+(-ang)*-0*l+ (-q.pu)*34,Y=1215+Math.abs(q.pu)*12,p=l*q.pu;sombra(x,X,1408,190);bola(q,x,{c:l>0?q.A:q.B,x:X,y:Y,r:212,rot:-ang*-.16*1+tr*l,sx:1+.02*Math.sin(q.t*49),sy:1-.03*Math.abs(Math.sin(q.t*25)),cara:cara(q,{w:[[1,'furious'],[2.4*seg(p,.2,.6),'laugh'],[1.6*seg(-p,.1,.4),'squint'],[2*seg(-p,.5,.8),'scared']],hab:q.hab(l),gx:l*.5,gy:.25,sem:l>0?11:23})});
  // vapor de esfuerzo
  for(let i=0;i<2;i++){const u=mod(q.t/q.L*12+i*.5+(l>0?0:.25),1);x.save();x.globalAlpha=.8*(1-u);x.fillStyle='#fff';x.beginPath();x.arc(X-l*(150+u*90),Y-150-u*70,26+u*26,0,TAU);x.fill();x.restore()}}
 // mesa
 const vib=Math.exp(-gm*8)*Math.sin(gm*50)*12;x.save();x.translate(0,vib);fig(x,'#8a4c22',x=>{x.moveTo(190,1480);x.lineTo(890,1480);x.lineTo(850,H+40);x.lineTo(230,H+40);x.closePath()},12);fig(x,'#c9793a',x=>x.roundRect(20,1404,1040,104,26),13);x.fillStyle='#e59a55';x.fillRect(44,1416,992,20);x.strokeStyle='rgba(70,30,10,.4)';x.lineWidth=6;for(const[a,b,c]of[[90,1462,300],[460,1478,260],[780,1458,210]]){x.beginPath();x.moveTo(a,b);x.quadraticCurveTo(a+c/2,b-12,a+c,b);x.stroke()}
 for(let i=0;i<7;i++){const a=262+i*92;fig(x,i%2?'#3c5cc4':'#f0802a',x=>{x.moveTo(a-44,1512);x.lineTo(a+44,1512);x.lineTo(a+10*sn(q,7,i*.13),1606);x.closePath()},9)}icon(x,'trophy',540,1740,230*(1+.05*sn(q,7)),.08*sn(q,7,.2));
 // grietas
 x.strokeStyle=INK;x.lineWidth=9;const gr=.5+.5*Math.abs(q.pu);x.beginPath();x.moveTo(540,1408);x.lineTo(560,1440);x.lineTo(536,1466);x.lineTo(556+20*gr,1500);x.moveTo(560,1440);x.lineTo(560+70*gr,1452);x.moveTo(536,1466);x.lineTo(536-80*gr,1476);x.stroke();x.restore();
 // brazos musculosos: codo en la mesa, manos juntas en lo alto
 const hx=mx+Math.sin(ang)*-1*-235,hy=1404-Math.cos(ang)*235+10;for(const l of[1,-1]){const ex=540-l*205,ey=1398+vib,c=l>0?'#f0802a':'#3c5cc4',sh=(l>0?270:810)-q.pu*34;const mus=(x0,y0,x1,y1,w0,w1,h)=>{const a=Math.atan2(y1-y0,x1-x0),L=Math.hypot(x1-x0,y1-y0);x.save();x.translate(x0,y0);x.rotate(a);fig(x,c,x=>{x.moveTo(-w0*.5,-w0);x.bezierCurveTo(L*.3,-w0-h,L*.6,-w1-h*.8,L,-w1);x.quadraticCurveTo(L+w1,0,L,w1);x.bezierCurveTo(L*.6,w1+h*.4,L*.3,w0+h*.4,-w0*.5,w0);x.quadraticCurveTo(-w0*1.5,0,-w0*.5,-w0);x.closePath()},12);x.fillStyle='rgba(255,255,255,.28)';x.beginPath();x.ellipse(L*.45,-w0*.6-h*.3,L*.24,w0*.24,-.04,0,TAU);x.fill();x.restore()};
  mus(sh-l*10,1330,ex,ey-30,34,30,10);mus(ex,ey-34,hx-l*16,hy+10,38,28,20+8*Math.sin(q.t*40+l))}
 // manoplas entrelazadas
 x.save();x.translate(hx,hy);x.rotate(ang*.8);fig(x,'#ffb066',circ(-26,0,62,58),12);fig(x,'#6c8af0',circ(28,2,62,58),12);for(let i=0;i<4;i++){fig(x,i%2?'#ffb066':'#6c8af0',x=>x.roundRect(-46+i*24,-48+Math.abs(i-1.5)*6,28,58,14),8)}x.restore();
 // chispas de tension
 for(let i=0;i<9;i++){const p=mod(q.t/q.L*13+i/9,1),a=i*2.4;BRILLO(x,hx+Math.cos(a)*(80+p*120),hy+Math.sin(a)*(70+p*110),34*(1-p),a,i%2?'#ffd42e':'#fff')}
 pum(x,540+(q.hit(1)<q.hit(-1)?190:-190),1400,gm,1.1,['#ffd42e','#fff'],Math.floor(q.beat));
}};
// ---------- 8 INDONESIA-INDIA: duelo de aliento de fuego picante
E.chile={golpes:[1,3,5,7,9,11,13],pinta(x,q){
 // colinas de guindillas
 x.save();x.globalAlpha=.9;for(let i=0;i<9;i++){const a=mod(i*135,1215)-60,y=1400-Math.sin(i*1.7)*36+10*sn(q,5,i*.2);x.save();x.translate(a,y);x.rotate(.5*Math.sin(i*2.3)+.12*sn(q,5,i*.17));icon(x,'hot-pepper',0,-150,330,0,i%2==0);x.restore()}x.restore();
 suelo(x,'#8a2a1a','#ff8a3a',1440);for(let i=0;i<8;i++){const w=mod(q.t/q.L*4+i*.3,1);cinta(x,['#ffb02e','#ff6a2e'][i%2],10+6*Math.sin(w*TAU),x=>{const a=40+i*142;x.moveTo(a,1530+(i%3)*90);x.lineTo(a+40,1560+(i%3)*90);x.lineTo(a+10,1610+(i%3)*90);x.lineTo(a+70,1660+(i%3)*90)},10)}
 lluvia(q,10,4,31,(i,p,X,_,g)=>icon(x,'hot-pepper',X,770+p*p*1150,76+i%3*20,g));
 const Y=1215,c=540-(-q.pu)*-175*1,cx=540+(q.pu)*120;const gA=q.hit(1),gB=q.hit(-1);
 const P={};for(const l of[1,-1]){const u=l>0?gA:gB,p=l*q.pu,X=(l>0?182:898)+Math.sin(q.t*53+l)*4+l*18*Math.exp(-u*7),Yb=G-176-8*Math.abs(Math.sin(q.t*18));P[l]=[X,Yb];sombra(x,X,G,190)}
 // chorros
 const chorro=(l,x0,x1)=>{const n=16;const f=(k,w,col)=>{x.beginPath();const pt=[];for(let i=0;i<=n;i++){const v=i/n,X=lerp(x0,x1,v),hh=w*(.3+.95*Math.pow(v,.7))*(1+.2*Math.sin(v*13-q.t/q.L*TAU*26+k)+.1*Math.sin(v*29-q.t/q.L*TAU*44));pt.push([X,hh])}pt.forEach(([X,h],i)=>x[i?'lineTo':'moveTo'](X,Y+70-h));pt.reverse().forEach(([X,h])=>x.lineTo(X,Y+70+h));x.closePath();x.fillStyle=col;x.fill();return 0};x.lineJoin='round';const big=1+.22*Math.max(0,l*q.pu);f(0,152*big,INK);f(0,138*big,l>0?'#ff3b1e':'#ff6a00');f(1.3,104*big,l>0?'#ff7a1e':'#ffa21a');f(2.1,70*big,'#ffd42e');f(3,36*big,'#fff8d0')};
 chorro(1,P[1][0]+80,cx);chorro(-1,P[-1][0]-80,cx);
 // choque
 x.save();x.translate(cx,Y+70);for(let k=0;k<3;k++){x.rotate(.5+q.t/q.L*TAU*(k%2?3:-3));const R=[176,134,84][k]*(1+.07*Math.sin(q.t/q.L*TAU*31+k));x.beginPath();for(let i=0;i<24;i++){const z=(i%2?.66:1)*R*(1+.1*Math.sin(i*2.7+q.t/q.L*TAU*20)),a=i/24*TAU;x[i?'lineTo':'moveTo'](Math.cos(a)*z,Math.sin(a)*z)}x.closePath();if(!k){x.lineWidth=18;x.strokeStyle=INK;x.stroke()}x.fillStyle=['#ff4a1e','#ffc02e','#fffbe0'][k];x.fill()}x.restore();
 for(let i=0;i<16;i++){const p=mod(q.t/q.L*15+i/16,1),a=i*2.39,d=120+p*330;fig(x,i%2?'#ffd42e':'#ff7a1e',circ(cx+Math.cos(a)*d*.7,Y+70+Math.sin(a)*d-60*p,20*(1-p)+1),6)}
 for(const l of[1,-1]){const p=l*q.pu,[X,Yb]=P[l],u=l>0?gA:gB;bola(q,x,{c:l>0?q.A:q.B,x:X,y:Yb,r:184,rot:l*(-.06+.1*Math.exp(-u*7)),sx:1+.03*Math.sin(q.t*41),sy:1-.03*Math.sin(q.t*41),cara:{...cara(q,{w:[[1,'furious'],[1.2*seg(-p,.3,.7),'scared'],[1*seg(p,.3,.7),'angry']],gx:l*.8,gy:.2,sem:l>0?11:23}),o:1.25,mw:.25}});
  // cara roja de picante
  x.save();x.globalCompositeOperation='multiply';x.globalAlpha=.34+.22*Math.max(0,-p);x.fillStyle='#ff5a3a';x.beginPath();x.ellipse(X,Yb+40,184*1.02,184*.86,0,0,TAU);x.fill();x.restore();
  for(let i=0;i<3;i++){const s=mod(q.t/q.L*10+i/3+(l>0?0:.15),1);x.save();x.globalAlpha=.85*(1-s);x.fillStyle='#fff';for(const o of[-1,1]){x.beginPath();x.arc(X+o*(150+s*100),Yb-120-s*130,20+s*34,0,TAU);x.fill()}x.restore()}
  // nariz de fuego: tapa la union boca-chorro
  x.save();x.globalCompositeOperation='lighter';x.globalAlpha=.55;const g=x.createRadialGradient(X+l*120,Y+70,5,X+l*120,Y+70,120);g.addColorStop(0,'#ffe9a0');g.addColorStop(1,'rgba(255,120,20,0)');x.fillStyle=g;x.fillRect(X+l*120-130,Y-60,260,260);x.restore();
  if(u<.5)for(let i=0;i<3;i++)icon(x,'hot-pepper',X-l*(40+i*60)*eo(u/.5),Yb-170-Math.sin(u/.5*Math.PI)*120-i*30,96*(1-u),l*u*9)}
 lluvia(q,18,6,41,(i,p,X)=>{x.globalAlpha=1-p;fig(x,i%2?'#ffd42e':'#ff8a2e',circ(X+30*Math.sin(p*9),1560-p*720,11*(1-p*.5)),0);x.globalAlpha=1});
}};
// ---------- 9 ALEMANIA-FRANCIA: esgrima de baguette contra salchicha
E.pan={golpes:[...Array(14).keys()],pinta(x,q){
 // pueblo aleman / panaderia francesa
 for(let i=0;i<3;i++){const a=-30+i*178,y=1420,h=[330,420,290][i];x.save();x.translate(a,y+5*sn(q,7,i*.2));fig(x,'#fff2d8',x=>x.rect(0,-h,164,h+30),10);x.strokeStyle='#7a4526';x.lineWidth=14;x.beginPath();x.moveTo(6,-h*.5);x.lineTo(158,-h*.5);x.moveTo(82,-h);x.lineTo(82,0);x.moveTo(8,-h*.5);x.lineTo(80,-h+6);x.moveTo(156,-h*.5);x.lineTo(84,-h+6);x.stroke();fig(x,'#d8483a',x=>{x.moveTo(-20,-h+4);x.lineTo(82,-h-120);x.lineTo(184,-h+4);x.closePath()},11);for(const k of[28,100])fig(x,mod(q.beat+i+k,2)<1?'#ffe26a':'#ffc23a',x=>x.roundRect(k,-h*.4,38,52,6),7);x.restore()}
 x.save();x.translate(930,1430);x.rotate(.02*sn(q,7));cinta(x,'#8fa0d8',20,x=>{x.moveTo(-120,0);x.quadraticCurveTo(-46,-190,-14,-560);x.moveTo(120,0);x.quadraticCurveTo(46,-190,14,-560)},13);for(const[y,w]of[[-150,70],[-300,44]])fig(x,'#c6d0f6',x=>x.roundRect(-w-16,y,2*w+32,24,8),9);x.strokeStyle='#8fa0d8';x.lineWidth=9;for(let i=0;i<5;i++){const y=-i*90-30,w=92-i*17;x.beginPath();x.moveTo(-w,y);x.lineTo(w-10,y-70);x.moveTo(w,y);x.lineTo(-w+10,y-70);x.stroke()}cinta(x,'#c6d0f6',10,x=>{x.moveTo(0,-560);x.lineTo(0,-640)},10);x.restore();
 lluvia(q,8,3,51,(i,p,X,_,g)=>icon(x,['pretzel','croissant','baguette-bread','hot-dog'][i%4],X,770+p*p*1150,96,g));
 suelo(x,'#c9a070','#f2d9a8',1440);for(let j=0;j<5;j++)for(let i=-6;i<7;i++){const y=1470+j*92,w=130+j*26;fig(x,(i+j)%2?'#d9b482':'#bd9262',x=>x.roundRect(540+i*w+(j%2)*w/2-w/2+5,y,w-10,80,22),6)}
 const i=Math.floor(q.beat),u=(q.beat-i)*.5,imp=Math.exp(-u*9),pr=Math.max(0,1-(.5-u)/.14),alt=mod(i,2)?1:-1,sube=mod(i,4)==3;
 const C={};for(const l of[1,-1]){const k=Math.max(imp,pr*pr*.9),X=(l>0?226:854)+q.pu*70+l*(k*40-16),salto=mod(i,7)==(l>0?4:1)?Math.sin(u/.5*Math.PI):0,Y=G-196-salto*150-10*Math.abs(sn(q,7,l*.2));sombra(x,X,G,196*(1-salto*.35));bola(q,x,{c:l>0?q.A:q.B,x:X,y:Y,r:204,rot:l*(.06+k*.14-imp*.1),sx:1-imp*.05,sy:1+imp*.05,cara:fz(q,l,mod(i,2)==(l>0?0:1)?u:9)});C[l]=[X,Y];if(k>.6)humo(x,X-l*150,G,u,.9,'#f4deb8')}
 // armas: chocan en el centro
 const cx=540+q.pu*70,cy=1130+alt*56-(sube?60:0);for(const l of[1,-1]){const[X,Y]=C[l],hx=X+l*176,hy=Y+50,k=Math.max(Math.exp(-u*5),pr),a0=Math.atan2(cy+40-hy,(cx+l*130)-hx),off=-l*(1-k)*(l*alt>0?1.15:.6),a=a0+off;x.save();x.translate(hx,hy);x.rotate(a);if(l>0){// salchicha en panecillo-empuñadura
   fig(x,'#b5482a',x=>{x.moveTo(-60,-34);x.bezierCurveTo(40,-62,260,-60,330,-30);x.quadraticCurveTo(372,0,330,30);x.bezierCurveTo(260,56,40,58,-60,34);x.quadraticCurveTo(-92,0,-60,-34);x.closePath()},12);x.fillStyle='rgba(255,190,140,.75)';x.beginPath();x.ellipse(130,-26,170,10,-.01,0,TAU);x.fill();x.strokeStyle='rgba(80,20,10,.75)';x.lineWidth=9;for(let j=0;j<5;j++){x.beginPath();x.moveTo(40+j*58,-20);x.lineTo(62+j*58,24);x.stroke()}x.strokeStyle='#ffd42e';x.lineWidth=13;x.beginPath();for(let j=0;j<=18;j++)x.lineTo(30+j*15,Math.sin(j*1.3)*13);x.stroke()}
   else{x.scale(1,-1);fig(x,'#e2a14a',x=>{x.moveTo(-64,-30);x.bezierCurveTo(60,-58,300,-54,376,-18);x.quadraticCurveTo(400,0,376,18);x.bezierCurveTo(300,50,60,54,-64,30);x.quadraticCurveTo(-90,0,-64,-30);x.closePath()},12);x.fillStyle='#f6cf86';for(let j=0;j<5;j++){x.beginPath();x.ellipse(36+j*70,-2,38,13,-.62,0,TAU);x.fill();x.lineWidth=6;x.strokeStyle='rgba(120,60,10,.75)';x.stroke()}}
   x.restore();fig(x,'#fff',circ(hx,hy,46),11);fig(x,l>0?'#3fa04c':'#2c50c0',circ(hx+l*16,hy,18),8)}
 // migas
 const r=rnd(i*7+1);for(let j=0;j<16;j++){const a=-Math.PI*r(),v=260+r()*520,X=cx+Math.cos(a)*v*u,Y=cy+Math.sin(a)*v*u+900*u*u;x.save();x.translate(X,Y);x.rotate(u*12+j);fig(x,j%2?'#f6cf86':'#c98a3a',x=>x.roundRect(-11,-8,22,16,5),5);x.restore()}
 pum(x,cx,cy-30,u,1.05+(sube?.3:0),['#ffd42e','#fff'],i);
 // trofeos de pan que vuelan
}};
// ---------- 10 POLONIA-ITALIA: tira y afloja de espagueti sobre piscina de tomate
E.espagueti={golpes:[0,2,4,6,8,10,12],pinta(x,q){
 // cocina-plaza: toldos
 for(let i=0;i<10;i++){const a=i*118-30,y=846+6*sn(q,3.5*2,i*.1);fig(x,i%2?'#fff':'#e8384e',x=>{x.moveTo(a,800);x.lineTo(a+118,800);x.lineTo(a+118,y+40);x.quadraticCurveTo(a+59,y+100,a,y+40);x.closePath()},10)}
 // la amenaza: pizza con piña que se acerca al que pierde
 const px=540+q.pu*190,py=1010+22*sn(q,7);x.save();x.translate(px,py);x.rotate(.12*sn(q,7,.2));const s=1+.06*sn(q,14);x.scale(s,s);for(let i=0;i<12;i++){x.save();x.globalAlpha=.5;x.rotate(i/12*TAU+TAU/12*4*q.t/q.L);x.fillStyle='#fff6a0';x.beginPath();x.moveTo(0,0);x.lineTo(230,-26);x.lineTo(230,26);x.fill();x.restore()}icon(x,'pizza',0,0,230);icon(x,'pineapple',52,-74,136,.35);x.restore();
 lluvia(q,7,3,61,(i,p,X,_,g)=>icon(x,['tomato','dumpling','cheese-wedge'][i%3],X,770+p*p*1150,88,g));
 suelo(x,'#e9c27c','#fff0c8',1440);
 // piscina
 fig(x,'#fff',circ(540,1620,330,120),13);x.save();x.beginPath();circ(540,1624,302,100)(x);x.clip();x.fillStyle='#d8261c';x.fillRect(200,1480,700,300);x.fillStyle='#f0503a';for(let i=0;i<5;i++){x.beginPath();x.ellipse(540+(i-2)*120+30*sn(q,4,i*.2),1586+i%2*60,80,16,0,0,TAU);x.fill()}for(let i=0;i<7;i++){const p=mod(q.t/q.L*6+i/7,1);fig(x,'#ff6a4a',circ(330+i*70,1650-p*36,(10+i%3*6)*Math.sin(p*Math.PI)+.5),5)}x.restore();x.beginPath();circ(540,1624,302,100)(x);x.lineWidth=10;x.strokeStyle=INK;x.stroke();for(const[a,b]of[[430,1600],[640,1648],[560,1580]])fig(x,'#8a4a2c',circ(a,b+8*sn(q,7,a*.01),40,34),9);
 // jugadores: tirones alternos
 const ub=mod(q.beat,2)*.5,tir=mod(Math.floor(q.beat/2),2)?-1:1,kk=Math.exp(-ub*3.2)*Math.min(1,ub/.07);const C={};
 for(const l of[1,-1]){const mio=l==tir,X=(l>0?252:828)-q.pu*56-l*(mio?kk*30:-kk*40),res=Math.sin(q.t*38+l)*3,Y=G-181;C[l]=[X,Y];sombra(x,X,G,196);for(let i=0;i<3;i++)humo(x,X+l*(mio?60:-120),G,mod(ub+i*.17,.5),.9,'#fff0cc');bola(q,x,{c:l>0?q.A:q.B,x:X+res,y:Y,r:190,rot:-l*(.3+(mio?kk*.2:-kk*.24)),sx:1+(mio?-.05:.07)*kk,sy:1+(mio?.06:-.07)*kk,cara:cara(q,{w:[[1,mio?'furious':'angry'],[2*seg(l*q.pu,.2,.6),'laugh'],[2.2*seg(-l*q.pu,.2,.6),'scared']],hab:q.hab(l),gx:l*.6,gy:-.1,sem:l>0?11:23})})}
 // cuerda de espagueti: haz de hebras tensas
 const A=[C[1][0]+140,C[1][1]+70],B=[C[-1][0]-140,C[-1][1]+70],ten=Math.sin(q.t*46)*7*(1-kk*.5);for(let k=0;k<7;k++){const o=(k-3)*13;cinta(x,k%2?'#ffe08a':'#f4c04a',13,x=>{x.moveTo(A[0],A[1]+o*.5);for(let i=1;i<=14;i++){const v=i/14;x.lineTo(lerp(A[0],B[0],v),lerp(A[1],B[1],v)+o+Math.sin(v*16+k*1.3+q.t/q.L*TAU*8)*6+Math.sin(v*Math.PI)*(18+ten))}},9)}
 for(const l of[1,-1]){const[a,b]=l>0?A:B;for(let i=0;i<4;i++)cinta(x,i%2?'#ffe08a':'#f4c04a',13,x=>{x.moveTo(a-l*10,b+i*8-14);x.bezierCurveTo(a-l*60,b+60+i*12,a-l*(20+i*26),b+120,a-l*(54+i*20)+12*sn(q,7,i*.1),b+150+i*10)},9);fig(x,'#fff',circ(a,b,44),11)}
 // nudo central con albondiga
 const m=[(A[0]+B[0])/2,(A[1]+B[1])/2+18+ten];fig(x,'#9a4f2c',circ(m[0],m[1],58,54),12);x.fillStyle='rgba(255,200,150,.6)';x.beginPath();x.ellipse(m[0]-18,m[1]-22,20,11,-.5,0,TAU);x.fill();fig(x,'#d8261c',x=>{x.moveTo(m[0]-54,m[1]-12);x.quadraticCurveTo(m[0],m[1]-78,m[0]+54,m[1]-12);x.quadraticCurveTo(m[0]+34,m[1]+14,m[0]+16,m[1]-8);x.quadraticCurveTo(m[0],m[1]+26,m[0]-18,m[1]-6);x.quadraticCurveTo(m[0]-36,m[1]+12,m[0]-54,m[1]-12);x.closePath()},8);
 for(let i=0;i<8;i++){const p=mod(q.t/q.L*9+i/8,1),a=(i-3.5)*.4;fig(x,'#e8301e',circ(m[0]+a*200*p,m[1]-60*Math.sin(p*Math.PI)+p*p*260,15*(1-p*.6)),6)}
 pum(x,C[tir][0]+tir*130,C[tir][1]-150,ub,.9,['#ffd42e','#fff'],Math.floor(q.beat/2));
}};
// ---------- 11 ITALIA-ALEMANIA: carrera de coches hacia camara
function coche(x,q,X,Y,s,c1,c2,lado,giro){x.save();x.translate(X,Y);x.rotate(giro);x.scale(s,s);const v=3*Math.sin(q.t*58+lado);x.translate(0,v);
 // ruedas
 for(const d of[-1,1]){fig(x,'#2a2436',x=>x.roundRect(d*226-44,-14,88,150,26),12);x.strokeStyle='#7a7490';x.lineWidth=8;const g=mod(q.t/q.L*70,1)*30;for(let i=0;i<5;i++){const y=mod(i*30+g,150)-10;x.beginPath();x.moveTo(d*226-34,y);x.lineTo(d*226+34,y);x.stroke()}}
 // aleron trasero
 fig(x,c2,x=>x.roundRect(-250,-176,500,44,14),11);for(const d of[-1,1])fig(x,c1,x=>x.rect(d*190-12,-140,24,70),9);
 return ()=>{// carroceria delantera
  fig(x,c1,x=>{x.moveTo(-236,-30);x.bezierCurveTo(-232,-100,-150,-96,-120,-104);x.lineTo(120,-104);x.bezierCurveTo(150,-96,232,-100,236,-30);x.lineTo(246,66);x.quadraticCurveTo(244,100,206,100);x.lineTo(-206,100);x.quadraticCurveTo(-244,100,-246,66);x.closePath()},14);
  x.fillStyle='rgba(255,255,255,.35)';x.beginPath();x.ellipse(-90,-74,110,12,-.06,0,TAU);x.fill();for(const d of[-34,34]){x.fillStyle=c2;x.fillRect(d-15,-98,30,112)}
  for(const d of[-1,1]){fig(x,'#fff6c0',circ(d*168,-22,46,40),11);fig(x,INK,circ(d*168+lado*12,-18,19),0);fig(x,'#fff',circ(d*168+lado*12-6,-26,7),0);cinta(x,INK,10,x=>{x.moveTo(d*210,-76);x.lineTo(d*126,-58)},0)}
  fig(x,'#2a2436',x=>{x.moveTo(-104,30);x.lineTo(104,30);x.lineTo(84,84);x.lineTo(-84,84);x.closePath()},10);for(let i=0;i<6;i++)fig(x,'#fff',x=>{x.moveTo(-94+i*32,32);x.lineTo(-66+i*32,32);x.lineTo(-80+i*32,58);x.closePath()},5);x.restore()}}
E.coches={golpes:[1,3,5,7,9,11,13],pinta(x,q){const HZ=1010,v=k=>mod(q.t/q.L*k,1);
 // horizonte: castillo y toscana
 fig(x,'#5f8f6a',x=>{x.moveTo(-60,HZ+20);x.lineTo(-60,900);x.lineTo(90,800);x.lineTo(230,930);x.lineTo(360,850);x.lineTo(520,HZ+20);x.closePath()},10);fig(x,'#fff',x=>{x.moveTo(40,836);x.lineTo(90,800);x.lineTo(136,842);x.lineTo(100,856);x.lineTo(80,842);x.closePath()},7);x.save();x.translate(330,965);for(const[a,h]of[[-50,70],[0,110],[46,80]]){fig(x,'#f4f0ff',x=>x.rect(a-17,-h,34,h+20),7);fig(x,'#3f58c0',x=>{x.moveTo(a-24,-h);x.lineTo(a,-h-50);x.lineTo(a+24,-h);x.closePath()},7)}x.restore();
 fig(x,'#c9b04a',x=>{x.moveTo(500,HZ+20);x.quadraticCurveTo(700,860,860,940);x.quadraticCurveTo(1000,840,1200,920);x.lineTo(1200,HZ+20);x.closePath()},10);
 x.fillStyle='#7fc25a';x.fillRect(-60,HZ,W+120,H);
 // bandas de cesped y carretera en perspectiva
 const prof=z=>HZ+ (H+60-HZ)/z;for(let i=12;i>=0;i--){const z0=1+(i+v(28)*-1+1)*.9,z1=z0+.45;if(z1<1)continue;const y0=prof(Math.max(1,z0)),y1=prof(z1);x.fillStyle='#6ab048';x.fillRect(-60,y1,W+120,y0-y1)}
 const an=(y,k)=>540+k*(60+(y-HZ)*1.02);fig(x,'#55506a',x=>{x.moveTo(an(HZ,-1),HZ);x.lineTo(an(HZ,1),HZ);x.lineTo(an(H+60,1),H+60);x.lineTo(an(H+60,-1),H+60);x.closePath()},10);
 for(let i=14;i>=0;i--){const z0=1+(i-v(28)+1)*.6,z1=z0+.3;const y0=prof(Math.max(1,z0)),y1=prof(z1);if(z1<1)continue;x.fillStyle=(i%2==0)==(Math.floor(mod(q.t/q.L*28,2))==0)?'#ff4a4a':'#fff';for(const k of[-1,1]){x.beginPath();x.moveTo(an(y0,k),y0);x.lineTo(an(y0,k*1.09),y0);x.lineTo(an(y1,k*1.09),y1);x.lineTo(an(y1,k),y1);x.fill()}x.fillStyle='#fff';x.beginPath();const w0=(y0-HZ)*.028,w1=(y1-HZ)*.028;x.moveTo(540-w0,y0);x.lineTo(540+w0,y0);x.lineTo(540+w1,y1);x.lineTo(540-w1,y1);x.fill()}
 // arboles que pasan
 for(let i=7;i>=0;i--){const z=.75+(i-v(14)*1+1)*.75,s=1/z,y=prof(z);if(z<.8)continue;for(const k of[-1,1]){const a=540+k*(160+ (y-HZ)*1.5),h=520*s;if(k<0){fig(x,'#7a4a26',x=>x.rect(a-16*s,y-60*s,32*s,60*s),7*s+2);for(let j=0;j<3;j++)fig(x,'#2f8a4a',x=>{x.moveTo(a-(120-j*26)*s,y-(50+j*100)*s);x.lineTo(a,y-(240+j*100)*s);x.lineTo(a+(120-j*26)*s,y-(50+j*100)*s);x.closePath()},8*s+2)}else{fig(x,'#7a4a26',x=>x.rect(a-12*s,y-50*s,24*s,50*s),7*s+2);fig(x,'#3f8a3a',x=>{x.moveTo(a,y-h);x.bezierCurveTo(a+80*s,y-h*.6,a+70*s,y-60*s,a,y-40*s);x.bezierCurveTo(a-70*s,y-60*s,a-80*s,y-h*.6,a,y-h);x.closePath()},8*s+2)}}}
 const gA=q.hit(1),gB=q.hit(-1),o=[];for(const l of[1,-1]){const ud=l>0?gA:gB,ur=l>0?gB:gA,k=Math.max(0,1-Math.abs(ud-.02)*9),r=ur<.5?Math.exp(-ur*6)*Math.cos(ur*16):0,p=l*q.pu;o.push({l,X:(l>0?276:804)+l*(k*74-r*60)+10*sn(q,5,l*.2),Y:1575+p*90,s:.96+p*.1,g:l*(-k*.05+r*.13)+.02*sn(q,7,l*.3),ur,ud})}o.sort((a,b)=>a.Y-b.Y);
 for(const c of o){sombra(x,c.X,c.Y+118*c.s,280*c.s,.12,.4);for(const d of[-1,1])for(let i=0;i<2;i++)humo(x,c.X+d*240*c.s,c.Y+120*c.s,mod(q.t+i*.25+(d>0?.1:0),.5),1.1*c.s,'#f2ecff');
  const cap=coche(x,q,c.X,c.Y,c.s,c.l>0?'#e8283a':'#d5d9e6',c.l>0?'#fff':'#ffd42e',c.l,c.g);
  bola(q,x,{c:c.l>0?q.A:q.B,x:0,y:-216,r:186,rot:-c.g*1.6,sy:1+.03*Math.sin(q.t*40),cara:fz(q,c.l,c.ud,c.ur)});cap()}
 pum(x,540-q.pu*10,1600,Math.min(gA,gB),1.25,['#ffd42e','#fff'],Math.floor(q.beat));
 // pompas: el que pierde lava
 lluvia(q,16,3,71,(i,p,X,_,g,r)=>{const R=(16+r*40);x.save();x.globalAlpha=.85*Math.sin(p*Math.PI);x.beginPath();x.arc(X+40*Math.sin(p*7+i),1700-p*960,R,0,TAU);x.fillStyle='rgba(190,235,255,.35)';x.fill();x.lineWidth=6;x.strokeStyle='#e8f8ff';x.stroke();x.fillStyle='#fff';x.beginPath();x.ellipse(X+40*Math.sin(p*7+i)-R*.35,1700-p*960-R*.4,R*.22,R*.13,-.6,0,TAU);x.fill();x.restore()});
 icon(x,'sponge',540+q.pu*150,930+16*sn(q,7),150,.2*sn(q,7,.1));
 const r=rnd(8);x.lineCap='round';for(let i=0;i<18;i++){const a=r()*TAU,p=mod(q.t/q.L*Math.round(14+r()*10)+r(),1),d=300+p*900;x.globalAlpha=.55*p;x.strokeStyle='#fff';x.lineWidth=4+p*8;x.beginPath();x.moveTo(540+Math.cos(a)*d,HZ+Math.sin(a)*d);x.lineTo(540+Math.cos(a)*(d+120*p),HZ+Math.sin(a)*(d+120*p));x.stroke()}x.globalAlpha=1;
}};
export default E;
