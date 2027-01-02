// ESCENAS DE DUELO (1a tanda). Cada una: {golpes:[beats], fondo(x,q), pinta(x,q)}  q: t,L,b(beat .5s),pu(-1..1 quien gana, + = izquierda),A,B paises, hit(i)->seg desde el ultimo golpe a favor de A/B
import {W,H,TAU,INK,clamp,lerp,seg,eo,eio,back,rnd,mod,sn,cara,bola,pum,humo,cinta,fig,circ,brazo,icon,txt,publico,lluvia,sombra,BRILLO,mitades,YEL,rr} from './lib.mjs';
const G=1490;
/** cara de duelo segun quien gana, golpe recibido y si le nombran */
export function fz(q,lado,dado=9,rec=9,extra=[]){const p=lado*q.pu,sem=lado>0?11:23;const w=[[1,'furious'],[2.2*seg(p,.12,.5),lado>0?'laugh':'smug'],[2.4*seg(-p,.15,.55),'scared'],...extra];if(dado<.22)w.push([5*(1-dado/.22),'laugh']);if(rec<.3)w.push([12*(1-seg(rec,.16,.3)),'squash']);return cara(q,{w,hab:q.hab(lado),gx:lado*.55,gy:0,sem})}
const suelo=(x,c1,c2,y=G-40)=>{x.fillStyle=c1;x.fillRect(-60,y,W+120,H-y+60);x.fillStyle=c2;x.fillRect(-60,y,W+120,16);x.fillStyle=INK;x.fillRect(-60,y-10,W+120,10)};
const E={};
// ---------- 1 MEXICO-ARGENTINA: ring con guantes de muelle
E.ring={golpes:[0,1,2,3,4,5,6,7,8,9,10,11,12,13],pinta(x,q){
 publico(x,q,905,3,['#6a3fb0','#3f58c0','#b03f7a','#3f9a8a','#c07a2f'],4,38);
 // focos
 for(const s of[-1,1]){x.save();x.globalAlpha=.3;x.fillStyle='#fff6b0';x.beginPath();const a=540+s*420,d=sn(q,2,s*.2)*200;x.moveTo(a-20,780);x.lineTo(a+20,780);x.lineTo(540+d+230,1500);x.lineTo(540+d-230,1500);x.fill();x.restore()}
 // lona
 fig(x,'#e9e2f6',x=>{x.moveTo(70,1290);x.lineTo(1010,1290);x.lineTo(1180,1600);x.lineTo(-100,1600);x.closePath()},12);x.save();x.beginPath();x.moveTo(70,1290);x.lineTo(1010,1290);x.lineTo(1180,1600);x.lineTo(-100,1600);x.clip();x.fillStyle='#ffd42e';x.globalAlpha=.55;x.beginPath();x.ellipse(540,1450,300,90,0,0,TAU);x.ellipse(540,1450,230,64,0,0,TAU);x.fill('evenodd');x.restore();
 fig(x,'#c22a4a',x=>x.rect(-100,1600,1280,400),12);for(let i=0;i<9;i++){x.save();x.translate(-20+i*140,1750+10*Math.abs(sn(q,7,i*.1)));icon(x,'star',0,0,96,TAU*q.t/q.L*(i%2?1:-1));x.restore()}
 const gA=q.hit(1),gB=q.hit(-1),vib=u=>Math.exp(-u*7)*Math.sin(u*40)*34;
 // cuerdas
 for(const[i,c]of[[0,'#ff4a5a'],[1,'#fff'],[2,'#3f7bff']]){const y=1010+i*92,d=vib(Math.min(gA,gB));cinta(x,c,18,x=>{x.moveTo(40,y);x.quadraticCurveTo(540,y+10+d*(1-i*.25),1040,y)},12)}
 for(const s of[0,1]){const a=s?1040:40;fig(x,s?q.cB[1]:q.cA[1],x=>x.roundRect(a-34,950,68,360,20),11);fig(x,'#ffd42e',circ(a,950,42),10)}
 // taco trofeo
 const tx=540-q.pu*120,ty=985-46*Math.abs(sn(q,7));x.save();x.globalAlpha=.7;for(let i=0;i<10;i++)BRILLO(x,tx+Math.cos(i/10*TAU+TAU*q.t/q.L)*135,ty+Math.sin(i/10*TAU+TAU*q.t/q.L)*105,18+12*Math.sin(q.t/q.L*TAU*7+i),0,'#fff6b0');x.restore();icon(x,'taco',tx,ty,190,sn(q,3.5*2)*.14);
 // boxeadores
 const pega=(l,u)=>{const e=u<.09?eo(u/.09):1-eio(clamp((u-.09)/.24));return clamp(e)};
 for(const l of[1,-1]){const ud=l>0?gA:gB,ur=l>0?gB:gA,k=pega(l,ud),r=ur<.5?Math.exp(-ur*7)*Math.cos(ur*17):0,X0=(l>0?262:818)+q.pu*46,X=X0+l*(k*70-r*84),Y=G-200-26*Math.abs(sn(q,7,l*.1))*(1-k);const rot=l*(.05+k*.2-r*.34);sombra(x,X,G,210);
  bola(q,x,{c:l>0?q.A:q.B,x:X,y:Y,r:212,rot,sx:1-r*.16,sy:1+r*.12,cara:fz(q,l,ud,ur)});
  // guantes de muelle: salen de los costados
  const col=l>0?'#ff3148':'#2f6bff';const gu=(gx,gy,R,a)=>{x.save();x.translate(gx,gy);x.scale(l,1);x.rotate(a);fig(x,col,x=>{x.moveTo(-R*.9,-R*.5);x.bezierCurveTo(-R*.5,-R*1.15,R*.9,-R*1.1,R*1.05,-R*.1);x.bezierCurveTo(R*1.1,R*.8,R*.1,R*1.05,-R*.9,R*.55);x.closePath()},12);fig(x,col,circ(-R*.05,R*.5,R*.5,R*.34,.3),9);x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.ellipse(R*.25,-R*.55,R*.42,R*.18,.25,0,TAU);x.fill();fig(x,'#fff',x=>x.roundRect(-R*1.2,-R*.56,R*.42,R*1.14,12),9);x.restore()};
  const mu=(x0,y0,x1,y1)=>{const n=11;cinta(x,'#d5d9ea',13,x=>{x.moveTo(x0,y0);for(let i=1;i<n;i++){const u=i/n;x.lineTo(lerp(x0,x1,u),lerp(y0,y1,u)+(i%2?26:-26))}x.lineTo(x1,y1)},10)};
  const par=Math.floor(q.beat/2)%2;for(const m of[1,0]){const act=m==par,kk=act?k:0,ix=X+l*(150+10*sn(q,7,m*.5)),iy=Y+(m?70:-10)+16*sn(q,7,m*.3),ex=ix+l*(40+kk*260),ey=iy-kk*40;if(kk>.05)mu(ix-l*30,iy,ex-l*50,ey);gu(ex,ey,78+kk*26,-.25+kk*.3)}}
 pum(x,690+q.pu*46,1130,gA,1.1,['#ffd42e','#fff'],Math.floor(q.beat));pum(x,390+q.pu*46,1130,gB,1.1,['#ff8a1f','#fff'],Math.floor(q.beat)+40);
 if(gA<.5||gB<.5){const l=gA<gB?-1:1,u=Math.min(gA,gB);for(let i=0;i<3;i++)icon(x,'sweat-droplets',(l<0?900:180)+-l*(40+i*60)*eo(u/.5),1010-i*50*eo(u/.5)+u*u*260,70*(1-u/.5),l*.5)}
}};
// ---------- 2 COLOMBIA-VENEZUELA: la arepa que no se rompe
E.arepa={golpes:[3.5,7,10.5,14-.001],pinta(x,q){
 // cocina: azulejos y estante
 x.save();x.globalAlpha=.28;x.strokeStyle='#fff';x.lineWidth=6;for(let y=850;y<1460;y+=102){x.beginPath();x.moveTo(-40,y);x.lineTo(W+40,y);x.stroke()}for(let i=-1;i<12;i++){x.beginPath();x.moveTo(i*102,850);x.lineTo(i*102,1460);x.stroke()}x.restore();
 // banderines
 for(let i=0;i<11;i++){const a=-20+i*112,y=846+Math.sin((i/10)*Math.PI)*56;fig(x,['#ffd42e','#2f6bff','#ff3148'][i%3],x=>{x.moveTo(a-44,y);x.lineTo(a+44,y);x.lineTo(a+12*sn(q,5,i*.13),y+96);x.closePath()},9)}
 suelo(x,'#fff','#ffd9a0',1452);x.save();x.beginPath();x.rect(-60,1452,W+120,520);x.clip();for(let j=0;j<6;j++)for(let i=-7;i<8;i++)if((i+j)%2==0){const a=y=>540+(i)*(110+y*.22),b=y=>540+(i+1)*(110+y*.22),y0=j*86,y1=y0+86;x.fillStyle='#e23b4f';x.beginPath();x.moveTo(a(y0),1452+y0);x.lineTo(b(y0),1452+y0);x.lineTo(b(y1),1452+y1);x.lineTo(a(y1),1452+y1);x.fill()}x.restore();
 const ph=mod(q.beat,3.5)/3.5,sn_=ph>.9?eio((ph-.9)/.1):0,ten=eo(clamp(ph/.55))*(1-sn_),u=mod(q.beat,3.5)*.5;// ten: 0 juntos, 1 estirado
 const sep=70+ten*118+ten*8*Math.sin(q.t*60),cx=540-q.pu*58,cy=1262;
 const r0=u<.5?Math.exp(-u*7)*Math.cos(u*20):0;
 for(const l of[1,-1]){const X=cx-l*(sep+168),Y=G-196,tiem=.02*Math.sin(q.t*47+l)*ten;sombra(x,X,G,200);bola(q,x,{c:l>0?q.A:q.B,x:X,y:Y-(r0>0?r0*40:0),r:206,rot:-l*(ten*.32-r0*.15)+tiem,sx:1-.06*ten+r0*.1,sy:1+.05*ten-r0*.12,cara:cara(q,{w:[[1,'furious'],[3*ten*seg(l*q.pu,.1,.5),'laugh'],[2.5*ten*seg(-l*q.pu,.15,.5),'scared'],[6*(u<.28?1-u/.28:0),'squash']],hab:q.hab(l),gx:l*.6,gy:-.1,sem:l>0?11:23})});for(let i=0;i<3;i++)if(ten>.5)humo(x,X-l*150,G,mod(q.t+i*.17,.5),.8,'#ffe9c8')}
 // queso
 const L0=cx-sep,R0=cx+sep;for(let i=0;i<7;i++){const y=cy-72+i*24,sg=(20+ten*64*(1+.4*Math.sin(i*2.1)))*(1+.12*Math.sin(q.t*12+i)),w=clamp(28-ten*12+(i%3)*4,9,40);cinta(x,i%2?'#ffe26a':'#ffd03a',w,x=>{x.moveTo(L0,y);x.quadraticCurveTo(cx,y+sg,R0,y)},12)}
 for(let i=0;i<5;i++){const p=mod(q.t/q.L*9+i/5,1);if(ten>.3)fig(x,'#ffd03a',circ(cx+(i-2)*52,cy+120+p*p*240,13*(1-p*.5),18*(1-p*.5)),7)}
 // mitades de arepa
 for(const l of[1,-1]){x.save();x.translate(cx-l*sep,cy);x.scale(l*.74,.74);x.rotate(-.06*ten+.02*Math.sin(q.t*50)*ten);const m=x=>{x.moveTo(20,-168);x.bezierCurveTo(-170,-180,-212,-70,-206,0);x.bezierCurveTo(-212,80,-170,178,20,168);for(let i=0;i<6;i++)x.lineTo(i%2?28:-6,168-(i+1)*48);x.closePath()};fig(x,'#f6dc9a',m,13);x.save();x.beginPath();m(x);x.clip();x.fillStyle='#e0b25e';x.beginPath();x.ellipse(-90,80,190,130,0,0,TAU);x.fill();x.fillStyle='#f9e6b4';x.beginPath();x.ellipse(-80,-10,150,138,0,0,TAU);x.fill();x.fillStyle='rgba(120,60,20,.62)';for(const[a,b,r]of[[-120,-60,26],[-60,40,32],[-150,40,20],[-70,-110,18],[-110,110,22],[-20,-30,16]]){x.beginPath();x.ellipse(a,b,r,r*.7,.4,0,TAU);x.fill()}x.restore();x.restore()}
 // tension
 if(ten>.55){x.save();x.globalAlpha=(ten-.55)*2;for(let i=0;i<8;i++){const a=i/8*TAU+.2,z=250+20*Math.sin(q.t*40+i);cinta(x,'#fff',9,x=>{x.moveTo(cx+Math.cos(a)*z*.7,cy-10+Math.sin(a)*z);x.lineTo(cx+Math.cos(a)*(z*.7+50),cy-10+Math.sin(a)*(z+60))},9)}x.restore()}
 pum(x,cx,cy-150,u,1.3,['#ffe26a','#fff'],Math.floor(q.beat/3.5));for(let i=0;i<4;i++){x.save();x.globalAlpha=.5;const p=mod(q.t/q.L*6+i/4,1);x.strokeStyle='#fff';x.lineWidth=14*(1-p);x.lineCap='round';x.beginPath();const a=cx+(i-1.5)*90;for(let j=0;j<8;j++)x.lineTo(a+Math.sin(j*.9+q.t/q.L*TAU*8+i)*16,1020-p*120-j*12);x.stroke();x.restore()}
}};
// ---------- 3 CHILE-PERU: guerra de comida con torre de platos
E.comida={golpes:[...Array(14).keys()],pinta(x,q){
 x.save();x.globalAlpha=.22;x.fillStyle='#fff';for(let j=0;j<7;j++)for(let i=0;i<11;i++)if((i+j)%2)x.fillRect(i*102-10,830+j*94,102,94);x.restore();
 // estante con ollas que tiemblan
 const z=Math.min(q.hit(1),q.hit(-1)),tb=Math.exp(-z*8)*Math.sin(z*50)*.12;fig(x,'#a5652f',x=>x.roundRect(200,930,680,34,10),10);for(let i=0;i<4;i++){x.save();x.translate(290+i*166,930);x.rotate(tb*(i%2?1:-1));fig(x,['#ff5a6a','#3f9aff','#ffd42e','#3fc08a'][i],x=>{x.moveTo(-52,-78);x.lineTo(52,-78);x.lineTo(44,0);x.lineTo(-44,0);x.closePath()},9);fig(x,'#eef1fb',x=>x.roundRect(-60,-96-6*Math.abs(tb)*60,120,22,10),8);fig(x,INK,circ(0,-106-6*Math.abs(tb)*60,9),0);x.restore()}
 suelo(x,'#c98a4a','#ffd9a0',1452);for(let i=-1;i<9;i++){x.strokeStyle='rgba(70,30,10,.35)';x.lineWidth=7;x.beginPath();x.moveTo(540+(i-4)*130,1470);x.lineTo(540+(i-4)*260,H+40);x.stroke()}
 const C=['tomato','fish','potato','lemon','ear-of-corn','broccoli','shrimp'];
 // torres de platos
 for(const l of[1,-1]){const a=l>0?118:962,u=l>0?q.hit(-1):q.hit(1),n=8;for(let i=0;i<n;i++){const d=(Math.sin(TAU*(q.t/q.L*4)+i*.35)*i*3.4+Math.exp(-u*6)*Math.sin(u*30+i*.6)*i*5);fig(x,i%2?'#fff':'#e4ecff',x=>x.roundRect(a+d-104,1700-i*34-20,208,26,13),9);x.fillStyle=l>0?q.cA[1]:q.cB[1];x.fillRect(a+d-60,1700-i*34-10,120,7)}}
 const P=[];for(const l of[1,-1]){const ud=l>0?q.hit(1):q.hit(-1),ur=l>0?q.hit(-1):q.hit(1),r=ur<.5?Math.exp(-ur*7)*Math.cos(ur*18):0,lanz=mod(q.beat+(l>0?0:1)+.9,2)/2,k=Math.max(0,1-Math.abs(lanz-.02)*7)+Math.max(0,1-Math.abs(lanz-1.02)*7),X=(l>0?258:822)+q.pu*40+l*(k*36-r*70),Y=G-198-40*Math.abs(sn(q,7,.25*(l>0)));sombra(x,X,G,205);bola(q,x,{c:l>0?q.A:q.B,x:X,y:Y,r:210,rot:l*(k*.24-r*.3),sx:1-r*.13,sy:1+r*.12,cara:fz(q,l,9,ur)});
  // pringue que resbala por la cara
  const bt=Math.floor((q.beat-(l>0?1:0))/2);const ix=mod(bt*2+(l>0?1:0),14),cc=['#ff4030','#7fb8e8','#d9a860','#ffe03a','#ffd03a','#49b04a','#ff8a70'][ix%7];if(ur<.95){x.save();x.globalAlpha=1-seg(ur,.7,.95);const gy=ur*95;const SX=X+l*40,SY=Y-20;fig(x,cc,x=>{for(let i=0;i<=16;i++){const a=i/16*TAU,R=(i%2?86:52)*back(clamp(ur/.1+.3));x[i?'lineTo':'moveTo'](SX+Math.cos(a)*R,SY+Math.sin(a)*R*.85+(Math.sin(a)>0?gy*Math.abs(Math.sin(a*3)):0))}x.closePath()},10);x.fillStyle='rgba(255,255,255,.5)';x.beginPath();x.ellipse(SX-24,SY-24,18,10,-.5,0,TAU);x.fill();x.restore()}}
 // proyectiles: salen .46 s antes del golpe
 for(let i=0;i<14;i++){const l=i%2==0?1:-1,u=mod(q.t-(i*.5-.44)*1,q.L)/.44;if(u>1)continue;const a=(l>0?330:750)+q.pu*40,b=(l>0?760:320)+q.pu*40,X=lerp(a,b,u),Y=1240-Math.sin(u*Math.PI)*210-20;x.save();x.globalAlpha=.55;cinta(x,'#fff',16*(1-u*.4),x=>{for(let j=0;j<=5;j++){const v=Math.max(0,u-j*.05);x[j?'lineTo':'moveTo'](lerp(a,b,v),1240-Math.sin(v*Math.PI)*210-20)}},0);x.restore();icon(x,C[i%7],X,Y,150,l*u*9)}
 pum(x,720+q.pu*40,1150,q.hit(1),1.15,['#ffd42e','#fff'],Math.floor(q.beat));pum(x,360+q.pu*40,1150,q.hit(-1),1.15,['#ffd42e','#fff'],Math.floor(q.beat)+9);
}};
// ---------- 4 ARGENTINA-BRASIL: partido de cabezazos
E.futbol={golpes:[...Array(14).keys()],pinta(x,q){
 publico(x,q,880,4,['#74c0f2','#ffffff','#ffd42e','#22b35e','#3467d6'],8,40);
 // pantalla VAR
 x.save();x.translate(540,884+6*sn(q,3));x.rotate(.02*sn(q,2));x.scale(.72,.72);fig(x,'#2b2438',x=>x.roundRect(-190,-112,380,224,26),12);fig(x,mod(q.beat,2)<1?'#22324f':'#3a2450',x=>x.roundRect(-164,-88,328,176,14),7);for(let i=0;i<5;i++){x.fillStyle='rgba(255,255,255,.14)';x.fillRect(-160,-84+mod(i*40+q.t/q.L*14*40,172),320,9)}txt(x,'VAR',0,-4,128*(1+.06*sn(q,14)),{fill:YEL,sw:.2});x.restore();
 // cesped
 fig(x,'#36b04a',x=>x.rect(-60,1300,W+120,700),10);for(let i=0;i<8;i++){x.fillStyle=i%2?'#36b04a':'#2c9a40';x.beginPath();x.moveTo(540+(i-4)*110,1305);x.lineTo(540+(i-3)*110,1305);x.lineTo(540+(i-3)*330,H+40);x.lineTo(540+(i-4)*330,H+40);x.fill()}x.strokeStyle='#fff';x.lineWidth=14;x.globalAlpha=.85;x.beginPath();x.ellipse(540,1560,330,100,0,0,TAU);x.stroke();x.beginPath();x.moveTo(540,1305);x.lineTo(540,H+40);x.stroke();x.globalAlpha=1;
 // porterias
 for(const l of[1,-1]){const a=l>0?-10:W+10,s=l;x.save();x.globalAlpha=.75;x.strokeStyle='#fff';x.lineWidth=4;for(let i=0;i<7;i++){x.beginPath();x.moveTo(a+s*i*24,1060);x.lineTo(a+s*i*24,1420);x.stroke();x.beginPath();x.moveTo(a,1060+i*56);x.lineTo(a+s*160,1060+i*56);x.stroke()}x.restore();cinta(x,'#fff',20,x=>{x.moveTo(a,1050);x.lineTo(a+s*165,1050);x.lineTo(a+s*165,1440)},14)}
 // balon: golpe i lo da A si par. va de un lado a otro en .5 s
 const i=Math.floor(q.beat),u=q.beat-i,l=i%2==0?1:-1,alto=[190,120,260,90,210,150,300][mod(i,7)];const pA=[372+q.pu*46,1010],pB=[708+q.pu*46,1010],a=l>0?pA:pB,b=l>0?pB:pA,bx=v=>lerp(a[0],b[0],v),by=v=>lerp(a[1],b[1],v)-Math.sin(v*Math.PI)*alto*.55;
 for(const s of[1,-1]){const ud=s>0?q.hit(1):q.hit(-1),lle=mod((s>0?0:1)-q.beat,2)*.5,salto=lle<.3?Math.sin((1-lle/.3)*Math.PI/2):ud<.28?Math.cos(ud/.28*Math.PI/2):0,ch=ud<.16?Math.sin(ud/.16*Math.PI):0,X=(s>0?250:830)+q.pu*46+s*(salto*46+ch*30),Y=G-198-salto*80;const giro=(mod(i-(s>0?0:1),14)==(s>0?6:8)&&ud<.9)?-s*TAU*eio(clamp(ud/.8)):0;sombra(x,X,G,200*(1-salto*.3));bola(q,x,{c:s>0?q.A:q.B,x:X,y:Y-(giro?Math.sin(clamp(ud/.8)*Math.PI)*120:0),r:208,cen:!!giro,rot:giro||s*(salto*.16+ch*.26),sx:1+ch*.1-salto*.05,sy:1-ch*.12+salto*.06,cara:fz(q,s,ud,9,[[2.5*(lle<.2?1:0),'angry']])});if(salto<.1)humo(x,X,G,mod(ud-.28,9),.9,'#d8f5c0')}
 // estela de fuego
 for(let j=9;j>0;j--){const v=u-j*.05;if(v<0)continue;x.globalAlpha=.75*(1-j/10);x.fillStyle=j<3?'#fff2a0':j<6?'#ffb02e':'#ff5a2e';x.beginPath();x.arc(bx(v),by(v),62*(1-j/12),0,TAU);x.fill()}x.globalAlpha=1;icon(x,'soccer-ball',bx(u),by(u),150+10*Math.sin(u*Math.PI),l*u*7);
 pum(x,a[0],a[1]-10,q.t-i*.5,.9,['#fff','#ffe26a'],i);
 for(let j=0;j<4;j++){const e=mod(q.t/q.L*6+j/4,1);if(j%2)icon(x,'collision',[90,980,160,920][j],[1000,930,860,1020][j],70*Math.sin(e*Math.PI),0,false,.9);else BRILLO(x,[120,960,200,880][j],[960,990,880,870][j],46*Math.sin(e*Math.PI),.2)}
}};
// ---------- 5 BOLIVIA-ECUADOR: carrera de llamas por los Andes
function llama(x,q,X,Y,s,c1,manta,fase,cabeza=0,esc=0){const g=TAU*(q.t/q.L*14+fase),b=Math.sin(g)*.5+.5;x.save();x.translate(X,Y-b*34*s);x.scale(s,s);x.rotate(Math.sin(g+.6)*.07);
 const pata=(a,f,o)=>{const w=Math.sin(g+f),z=Math.cos(g+f);cinta(x,o?'#d8c09a':c1,34,x=>{x.moveTo(a,40);x.lineTo(a+w*44,104);x.lineTo(a+w*66-10*z,168-Math.max(0,z)*44)},15);fig(x,'#4a3040',x=>x.roundRect(a+w*66-10*z-20,160-Math.max(0,z)*44,42,26,9),8)};
 pata(-96,.5,1);pata(100,2.7,1);
 // cola
 fig(x,c1,circ(-178,-44+10*Math.sin(g),40,30,-.5),11);
 // cuerpo lanudo
 const cu=x=>{for(let i=0;i<=18;i++){const a=i/18*TAU,m=(i-.5)/18*TAU;const p=(a,k)=>[Math.cos(a)*165*k,Math.sin(a)*92*k];if(!i)x.moveTo(...p(a,1));else x.quadraticCurveTo(...p(m,1.14),...p(a,1))}x.closePath()};fig(x,c1,cu,13);x.save();x.beginPath();cu(x);x.clip();x.fillStyle='rgba(90,50,40,.22)';x.beginPath();x.ellipse(0,92,200,70,0,0,TAU);x.fill();x.restore();
 pata(-64,2.2,0);pata(70,4.3,0);
 // cuello y cabeza
 x.save();x.translate(128,-40);x.rotate(.16+Math.sin(g+1)*.09+cabeza);fig(x,c1,x=>{x.moveTo(-44,30);x.bezierCurveTo(-46,-60,-40,-120,-26,-176);x.lineTo(44,-176);x.bezierCurveTo(44,-110,54,-40,50,40);x.closePath()},12);for(const d of[-14,26])fig(x,c1,x=>{x.moveTo(d-15,-226);x.quadraticCurveTo(d-26,-290,d+2,-306);x.quadraticCurveTo(d+22,-270,d+14,-222);x.closePath()},9);
 fig(x,c1,x=>{x.moveTo(-36,-222);x.bezierCurveTo(-30,-262,50,-262,66,-226);x.bezierCurveTo(118,-224,134,-202,128,-178);x.bezierCurveTo(120,-154,70,-158,40,-154);x.bezierCurveTo(-20,-150,-44,-180,-36,-222);x.closePath()},12);fig(x,'#f2c9a8',circ(108,-190,26,21),8);fig(x,INK,circ(118,-198,5),0);fig(x,'#fff',circ(36,-210,22),8);fig(x,INK,circ(43,-208,10),0);x.fillStyle='#fff';x.beginPath();x.arc(46,-212,4,0,TAU);x.fill();
 if(esc>0)fig(x,'#8a2a3a',circ(112,-172,16*esc,13*esc),6);else{x.beginPath();x.moveTo(88,-172);x.quadraticCurveTo(108,-164,122,-174);x.lineWidth=7;x.strokeStyle=INK;x.stroke()}
 cinta(x,manta[0],12,x=>{x.moveTo(-34,-150);x.lineTo(46,-146)},9);for(const d of[-20,10,36])fig(x,manta[1],circ(d,-138+6*Math.sin(g+d),9),5);x.restore();
 // manta
 fig(x,manta[0],x=>{x.moveTo(-76,-96);x.lineTo(66,-96);x.lineTo(80,42);x.lineTo(-90,42);x.closePath()},11);for(let i=0;i<4;i++){x.fillStyle=[manta[1],'#fff',manta[2],manta[1]][i];x.fillRect(-84,-74+i*29,160,13)}x.strokeStyle=INK;x.lineWidth=11;x.beginPath();x.moveTo(-76,-96);x.lineTo(66,-96);x.lineTo(80,42);x.lineTo(-90,42);x.closePath();x.stroke();for(let i=0;i<7;i++)cinta(x,manta[i%2+1],7,x=>{x.moveTo(-84+i*26,46);x.lineTo(-88+i*26+8*Math.sin(g+i),66)},7);x.restore()}
E.llamas={golpes:[1,3,5,7,9,11,13],carrera:1,pinta(x,q){const v=k=>q.t/q.L*k;
 // montañas en parallax (periodicas)
 const mt=(n,y,h,c,ni,k)=>{const a=W/2;for(let i=-1;i<n+3;i++){const X=(i-mod(v(k),1)*1)*a+ (0);const hh=h*(.94);fig(x,c,x=>{x.moveTo(X-a*.72,y);x.lineTo(X,y-hh);x.lineTo(X+a*.72,y);x.closePath()},11);if(ni)fig(x,'#fff',x=>{x.moveTo(X-a*.2,y-hh*.72);x.lineTo(X,y-hh);x.lineTo(X+a*.2,y-hh*.72);x.lineTo(X+a*.1,y-hh*.64);x.lineTo(X+a*.03,y-hh*.74);x.lineTo(X-a*.07,y-hh*.63);x.closePath()},9)}};
 mt(2,1160,300,'#8f7ad0',1,2);mt(2,1190,170,'#6a9a5a',0,6);
 // papel de fiesta
 for(let i=0;i<12;i++){const a=mod(i*108-v(7)*216,1296)-108;fig(x,['#ff5a7a','#ffd42e','#3fc0ff','#5fd06a'][i%4],x=>{x.moveTo(a-38,838);x.lineTo(a+38,838);x.lineTo(a,912+8*sn(q,10,i*.2));x.closePath()},8)}
 // pistas
 fig(x,'#e8b25a',x=>x.rect(-60,1180,W+120,330),11);fig(x,'#d8923f',x=>x.rect(-60,1510,W+120,500),11);
 for(const[y,k]of[[1186,28],[1516,42]])for(let i=-1;i<8;i++){const a=i*180-mod(v(k),1)*180;x.fillStyle='rgba(110,55,20,.35)';x.beginPath();x.ellipse(a,y+60,40,9,0,0,TAU);x.ellipse(a+90,y+200,52,11,0,0,TAU);x.fill()}
 for(let i=-1;i<6;i++){const a=i*270-mod(v(28),1)*270;fig(x,'#fff',x=>x.roundRect(a-22,1430,44,110,8),9);fig(x,i%2?'#ff4a5a':'#ff4a5a',x=>x.rect(a-22,1452,44,26),6)}cinta(x,'#fff',14,x=>{x.moveTo(-40,1470);x.lineTo(W+40,1470)},11);
 // corredores
 for(const[l,y,s]of[[1,1395,.92],[-1,1700,1.14]]){const c=l>0?q.A:q.B,X=455+l*q.pu*185+ (l<0?20:0),f=l>0?0:.45,g=TAU*(v(14)+f),b=(Math.sin(g)*.5+.5)*34*s;const esp=Math.min(q.hit(l),9);for(let i=0;i<4;i++)humo(x,X-170*s-i*38,y+10,mod(q.t+i*.125,.5),.9*s,'#ffe9c0');sombra(x,X,y+4,190*s,.13);
  llama(x,q,X,y-176*s,s,l>0?'#fff3dc':'#e9c9a0',l>0?['#d8303e','#ffd42e','#2aa05a']:['#2f6fe0','#ffd42e','#e0303e'],f,esp<.3?-.12:0,esp<.25?1:0);
  const R=128*s*1.06;bola(q,x,{c,x:X-22*s,y:y-176*s-b-92*s-R*.72,r:R,rot:.1*Math.sin(g+1)+.06,sy:1+.06*Math.sin(g+2.2),cara:cara(q,{w:[[1,'furious'],[2.5*seg(l*q.pu,.08,.4),'laugh'],[2*seg(-l*q.pu,.15,.5),'scared'],],hab:q.hab(l),gx:.5*(l*q.pu<0?1:-.6),sem:l>0?4:8})});
  // escupitajo
  if(esp<.45)for(let i=0;i<4;i++){const e=esp/.45;fig(x,'#9fe0ff',circ(X+(300+e*(200+i*95))*s,y-(390-e*e*150-i*30)*s,(20-i*3)*(1-e*.4)),7)}}
 // lineas de velocidad
 const r=rnd(5);x.lineCap='round';for(let i=0;i<16;i++){const y=850+r()*700,w=160+r()*240,a=mod(r()*1700-v(Math.round(14+r()*14))*1700,1700)-400;x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=5+r()*6;x.beginPath();x.moveTo(a,y);x.lineTo(a+w,y);x.stroke()}
}};
export default E;
