// FORMATO A: el trono que nadie conserva. 10 campeones en 5 s (uno cada 0,5 s)
import {W,H,TAU,INK,clamp,lerp,seg,eo,eio,back,rnd,mod,sn,cara,bola,pum,humo,cinta,fig,circ,icon,txt,sombra,BRILLO,YEL,N,num,rr} from './lib.mjs';
export const REG={
 latam:{ch:['mx','br','ar','co','pe','cl','ve','gt','ec','do'],ot:['bo','uy','py','cu','pr','hn','sv','ni','cr','pa'],cam:{x:-72,y:4,z:15.2},mar:'#3f8fd8',osc:1,nom:{mx:'MÉXICO',br:'BRASIL',ar:'ARGENTINA',co:'COLOMBIA',pe:'PERÚ',cl:'CHILE',ve:'VENEZUELA',gt:'GUATEMALA',ec:'ECUADOR',do:'REP. DOMINICANA'}},
 eu:{ch:['de','fr','it','pl','es','gb','nl','pt','gr','ie'],ot:['ua','ro','se','be','ch','at','cz','hu','no','dk','fi','hr'],cam:{x:13,y:-56,z:25},mar:'#3f8fd8',nom:{de:'GERMANY',fr:'FRANCE',it:'ITALY',pl:'POLAND',es:'SPAIN',gb:'UK',nl:'NETHERLANDS',pt:'PORTUGAL',gr:'GREECE',ie:'IRELAND'}},
 mundo:{ch:['in','us','br','id','mx','jp','de','ph','pk','fr'],ot:['gb','it','es','tr','kr','vn','th','bd','ar','eg','ng','za','ca','au'],cam:{x:0,y:-12,z:10.4},giro:1,mar:'#3f8fd8',nom:{in:'INDIA',us:'USA',br:'BRAZIL',id:'INDONESIA',mx:'MEXICO',jp:'JAPAN',de:'GERMANY',ph:'PHILIPPINES',pk:'PAKISTAN',fr:'FRANCE'}}};
// casas: [x,y,r,capa]
const CASA=[[300,1185,88,1],[782,1185,88,1],[172,1345,104,2],[908,1345,104,2],[120,1120,74,0],[960,1120,74,0],[40,1235,80,0],[1040,1235,80,0],[90,1560,118,3],[330,1590,122,3],[560,1640,126,4],[780,1590,122,3],[1000,1560,118,3],[200,1765,136,5],[470,1810,140,5],[740,1810,140,5],[960,1765,136,5],[-20,1400,92,1],[1100,1400,92,1],[10,1700,120,4],[1075,1700,120,4],[335,1890,128,6],[620,1930,128,6],[880,1900,128,6]];
const TOP=1085,RT=166,CX=540;
export function escenaA(x,q,cfg){const R=REG[cfg.reg],c=R.cam;
 const cam={x:c.x+(R.giro?360*q.t/q.L:1.1*sn(q,1)),y:c.y+(R.giro?0:1.2*sn(q,1,.25)),z:c.z*(1+(R.giro?0:.035*sn(q,2)))};N.mapaV(x,cam,R.mar);
 // rayos desde el trono
 x.save();x.translate(CX,930);for(let i=0;i<14;i++){const a=i/14*TAU+TAU/14*2*q.t/q.L;x.fillStyle=i%2?'rgba(255,240,140,.30)':'rgba(30,10,70,.16)';x.beginPath();x.moveTo(0,0);x.lineTo(Math.cos(a)*1700,Math.sin(a)*1700);x.lineTo(Math.cos(a+TAU/14)*1700,Math.sin(a+TAU/14)*1700);x.fill()}const g=x.createRadialGradient(0,0,20,0,0,520);g.addColorStop(0,'rgba(255,246,170,.85)');g.addColorStop(1,'rgba(255,230,120,0)');x.fillStyle=g;x.fillRect(-540,-540,1080,1080);x.restore();
 const n=Math.floor(q.beat),u=(q.beat-n)*.5,sq=Math.exp(-u*13);
 const todos=[...R.ch,...R.ot],casa={};// campeones en casas repartidas
 const ord=[8,12,9,11,13,16,2,3,14,15,10,0,1,4,5,6,7,17,18,19,20,21,22,23];todos.slice(0,24).forEach((k,i)=>casa[k]=CASA[ord[i]]);
 const reposo=(k,i)=>{const[X,Y,r,l]=casa[k],s=rnd(i*17+4),f=Math.round(q.L*(1+s()*1.3)),ph=s(),b=Math.abs(Math.sin(Math.PI*(f*q.t/q.L+ph))),emp=Math.sin(TAU*(Math.round(q.L*.8)*q.t/q.L+s()));return{X:X+emp*12,Y:Y-b*(28+s()*40),rot:emp*.16,sy:1-(b<.15?.1*(1-b/.15):0)+.04*b,r,l,b}};
 // pedestal
 const peld=(w,y,h,c1,c2)=>{fig(x,c1,x=>x.roundRect(CX-w/2,y,w,h,18),13);x.fillStyle=c2;x.fillRect(CX-w/2+14,y+12,w-28,20);x.fillStyle='rgba(120,50,0,.22)';x.fillRect(CX+w/2-58,y+34,50,h-34)};
 const pinta1=(k,i)=>{const s=reposo(k,i);sombra(x,s.X,casa[k][1]+s.r*.92,s.r*.95,.16,.3);const w=[[1,['angry','furious','shock','laugh','smug'][i%5]],[1,'laugh']];bola(q,x,{c:k,x:s.X,y:s.Y,r:s.r,rot:s.rot,sy:s.sy,cara:cara(q,{w:[w[0]],gx:clamp((CX-s.X)/500),gy:-.6,sem:i+3,hab:i%3==0?.6*s.b:0})})};
 // tiempo relativo de cada campeon: salta .27 s antes; expulsado a los .5
 const est={};R.ch.forEach((k,i)=>{let d=mod(q.t-i*.5,q.L);if(d>q.L-.27)d-=q.L;est[k]=d});
 const enCasa=k=>!(k in est)||est[k]>=1.0;
 const capas=l=>todos.slice(0,24).forEach((k,i)=>{if(casa[k][3]==l&&enCasa(k))pinta1(k,i)});
 capas(0);peld(820,1440,560,'#f0a41e','#ffd86a');capas(1);peld(560,1268,200,'#ffb92e','#ffe48a');capas(2);peld(300,TOP+10+sq*10,200,'#ffd03a','#fff2b0');icon(x,'star',CX,1186+sq*10,120*(1+.25*sq),.2*sn(q,5));
 for(let i=0;i<5;i++)icon(x,'star',CX-320+i*160,1540,88*(1+.18*Math.abs(sn(q,5,i*.1))),.3*sn(q,5,i*.2));
 capas(3);capas(4);capas(5);capas(6);
 const yT=TOP-RT*.95+12;
 // expulsado y campeon
 const vuela=k=>{const i=R.ch.indexOf(k),d=est[k],s=reposo(k,i),lado=i%2?1:-1;// entra por su lado
  if(d<0){const v=(d+.27)/.27,X=lerp(s.X,CX,eio(v)*.3+v*.7),Y=lerp(s.Y,yT,v)-Math.sin(v*Math.PI)*210;return bola(q,x,{c:k,x:X,y:Y,r:lerp(s.r,RT,v),cen:1,rot:lado*(1-v)*1.1,sy:1.12,sx:.92,cara:cara(q,{w:[[1,'furious']],sem:i})})}
  if(d<.5){const r=Math.exp(-d*9)*Math.cos(d*24),pr=seg(d,.36,.5);return bola(q,x,{c:k,x:CX+6*Math.sin(q.t*30),y:yT+sq*10,r:RT,hat:'-',sx:1+r*.2,sy:1-r*.22,rot:.07*Math.sin(d*18),cara:cara(q,{w:[[1,'laugh'],[1.2*seg(d,.12,.2)*(1-pr),'smug'],[4*pr,'shock']],gy:-.5*pr,sem:i})})}
  const v=clamp((d-.5)/.5),sl=-(((i+1)%10)%2?1:-1)*-1,px=CX+sl*-1*560*Math.sin(Math.min(1,v*1.25)*Math.PI*.5),X=lerp(px,s.X,eio(seg(v,.45,1))),Y=lerp(yT,s.Y,v*v)-Math.sin(v*Math.PI)*170;bola(q,x,{c:k,x:X,y:Y,r:lerp(RT,s.r,v),cen:1,rot:sl*-1*v*TAU*1,cara:cara(q,{w:[[1,'squash'],[3*seg(v,.3,.6),'scared']],sem:i})})};
 pum(x,CX-175,TOP-8,u,.8,['#ffd42e','#fff'],n);pum(x,CX+175,TOP-8,u,.8,['#ffd42e','#fff'],n+5);
 const act=R.ch[mod(n,10)];for(const k of R.ch)if(est[k]>=.5&&est[k]<1)vuela(k);vuela(act);for(const k of R.ch)if(est[k]<0)vuela(k);
 // corona: bota en cada cambio
 const cy=yT-RT*.95-38-Math.sin(clamp(u/.3)*Math.PI)*150+sq*16,gi=(n%2?1:-1)*eo(clamp(u/.3))*TAU;icon(x,'crown',CX,cy,196*(1+.12*Math.sin(clamp(u/.3)*Math.PI)),u<.3?gi:.08*Math.sin(u*26));
 for(let i=0;i<7;i++){const p=mod(q.t/q.L*10+i/7,1);BRILLO(x,CX+Math.cos(i*2.3+.4)*240,870+Math.sin(i*2.3+.4)*210,44*Math.sin(p*Math.PI),p)}
humo(x,CX-175,TOP+20,u,1);humo(x,CX+175,TOP+20,u,1);
 // tarjeta de comentario del campeon con sus likes subiendo
 return()=>{const z=.72+.28*back(clamp(u/.13)),y=482;x.save();x.translate(CX,y);x.rotate((n%2?.018:-.018)*(1-seg(u,0,.4)*.5));x.scale(z,z);const b=x=>{x.roundRect(-440,-76,880,152,46)};x.fillStyle='rgba(12,4,34,.35)';x.beginPath();x.roundRect(-434,-62,880,152,46);x.fill();fig(x,'#fff',b,13);fig(x,'#fff',x=>{x.moveTo(-40,70);x.lineTo(0,128);x.lineTo(40,70)},11);x.fillStyle='#fff';x.fillRect(-46,56,92,18);
  N.bola(x,{c:act,x:-352,y:-2,r:60,hat:'-',cara:cara(q,{w:[[1,'laugh']],sem:n})});let s=62;x.font='100px M9';const nm=R.nom[act];s=Math.min(62,100*300/x.measureText(nm).width);txt(x,nm,-268,2,s,{align:'left',fill:INK,sw:0});icon(x,'thumbs-up',112,-6-10*Math.abs(Math.sin(q.t/q.L*TAU*5)),112*(1+.25*Math.exp(-u*8)),-.1);const v=q.t>4.72?lerp(99900,900,eo((q.t-4.72)/.28)):900+99000*Math.pow(q.t/4.72,1.35);txt(x,num(v,q.es),178,2,60,{align:'left',fill:'#2f6bff',sw:0});x.restore()}}
