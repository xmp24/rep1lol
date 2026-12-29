import * as A from './per.mjs';import * as E from './eng.mjs';import * as D from './sets.mjs';import fs from 'fs';
const{c,per,TX,S2,TAU,INK,ORO,brillo}=A;await A.cargaPer(Object.keys(A.P),A.IDS);
if(E.SC!=1)c.scale(E.SC,E.SC);
for(const v of[1,2]){c.save();const g=c.createRadialGradient(960,620,80,960,620,1250);g.addColorStop(0,v==1?'#5a2fa8':'#c2265f');g.addColorStop(1,v==1?'#0d1240':'#2a0a35');c.fillStyle=g;c.fillRect(0,0,1920,1080);for(let i=0;i<24;i++){c.beginPath();c.moveTo(960,640);c.arc(960,640,1500,i/24*TAU,(i+.5)/24*TAU);c.closePath();c.fillStyle='rgba(255,220,130,.10)';c.fill()}
 c.save();c.translate(960,700);D.dial(560,11,57,{});c.restore();c.fillStyle='rgba(10,15,44,.25)';c.fillRect(0,0,1920,1080);
 const L=[['co',118,945,112,.05,'s',1],['ec',350,945,112,-.04,'m',1],['mx',582,945,112,0,'s',1],['ve',1345,945,112,0,'m',1],['cl',1577,945,112,.04,'d',1],['br',1806,945,112,-.05,'s',1]];
 for(const[id,x,y,r,ro,m]of L)per(id,x,y,r,3.3,{cub:true,m1:m,rot:ro,look:[(960-x)/700,-.35]});
 if(v==1){per('es',330,510,195,2.2,{m1:'s',look:[.95,.1],arriba:.6});per('it',1130,600,290,1.1,{cub:true,m1:'e',look:[-.9,0]})}
 else{per('it',960,625,300,1.1,{cub:true,m1:'d',look:[0,-.1]});per('es',1630,500,185,2.2,{m1:'e',look:[-.95,.2]})}
 const T=v==1?'SOBRA UNO':'¿QUIÉN SOBRA?';TX(T,960,v==1?140:138,v==1?240:195,{g:['#ffffff','#fff3c0','#ffc928','#ff8a1e'],lw:.2,rot:-.02});for(const[x,y,z]of[[90,330,60],[1840,360,50],[820,330,40],[1490,300,46]])brillo(x,y,z);
 c.restore();fs.writeFileSync(`/tmp/mini_${v}.png`,E.cv.toBuffer('image/png'))}
