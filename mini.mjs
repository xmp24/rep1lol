// miniaturas 2560x1440 con los personajes del propio motor. node mini.mjs 1|2|3 salida.png
import {N,P,F,band,INK,lerp,rnd,linea,pol,elip,rect,suave,escrito,lapiz,K,raya,PI,sin,cos,MC,pm,mapaF,huecoF,mano2,brazo,migas,cartel,estrella} from './ayuda.mjs';import {pers,precarga} from './escena.mjs';import {actua} from './cara.mjs';import fs from 'fs';
const n=process.argv[2],cv=N.createCanvas(2560,1440),x=cv.getContext('2d');x.setTransform(4/3,0,0,4/3,0,0);
await precarga([{e:{p:{us:0,gb:0,it:0,fr:0,de:0,br:0,jp:0,au:0}},an:[]}]);
const B=o=>pers(x,{seq:[o.e],hb:0,ph:1,sem:1,...o,cara:(()=>{const c=actua([o.e],1,2,.62+(o.T||0),o.hab||0,o.mira||null,o.sem||1);c.ca=['sleep','squash'].includes(o.e)?1:0;return c})()},.62,1,2);
const T=(s,X,Y,z,c,rot=0)=>{x.save();x.translate(X,Y);x.rotate(rot);x.font=`${z}px M9`;x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.strokeStyle=INK;x.lineWidth=z*.3;x.strokeText(s,0,z*.05);x.lineWidth=z*.24;x.strokeText(s,0,0);const g=x.createLinearGradient(0,-z*.4,0,z*.4);if(c=='am'){g.addColorStop(0,'#ffe94a');g.addColorStop(1,'#ffab12')}else{g.addColorStop(0,'#ffffff');g.addColorStop(1,'#e9eefc')}x.fillStyle=g;x.fillText(s,0,0);x.restore()};
if(n=='1'){// mapa con hueco + Eraser + paises en shock
 x.save();x.translate(960,540);x.scale(1.42,1.42);x.translate(-925,-560);mapaF(x);huecoF(x,1,true);x.restore();
 escrito(x,'?',900,560,360,{c:'#c3c8da'});
 migas(x,1180,800,26,.42,4,1.3);B({c:'er',x:1290,y:690,r:255,e:'shock',rot:.3,som:false});B({c:'us',x:255,y:790,r:225,e:'shock',mira:[.8,-.2]});B({c:'gb',x:1690,y:820,r:205,e:'scared',mira:[-.9,-.2]});lapiz(x,560,870,1.0,-.9);
 T('WHERE IS',560,110,150,'bl',-.02);T('INDIA?',1290,125,205,'am',.02)}
if(n=='2'){// cada pais dibuja a India mal
 P.hojaLineas(x,0,0,1920,1080,{base:'#bfe6ff',margen:false});for(let i=0;i<20;i++){const g=i*PI/10;pol(x,[[960,640],[960+cos(g)*1500,640+sin(g)*1500],[960+cos(g+.157)*1500,640+sin(g+.157)*1500]],'#9fd6f7',{lw:0,paso:70})}
 [['kite',240,610,165,'scared',-.1],['cup',650,800,185,'furious',0],['tooth',1290,800,190,'cry',0],['pizza',1690,620,185,'shock',.1]].forEach(([f,X,Y,r,e,rot])=>B({c:'in',forma:f,x:X,y:Y,r,e,rot,op:{}}));
 B({c:'in',forma:'cone',x:970,y:640,r:255,e:'shock',op:{der:.35}});T('INDIA',560,120,200,'am',-.02);T('FROM MEMORY',1330,130,142,'bl',.01)}
if(n=='3'){// antes/despues: el dibujo malo
 x.fillStyle='#e8505b';x.fillRect(0,0,1920,1080);raya(x,[0,0,1920,1080],'#fff',{s:3,paso:52,al:.2,w:18});
 x.save();x.translate(1190,620);x.rotate(.03);x.shadowColor='rgba(0,0,0,.4)';x.shadowBlur=50;x.fillStyle='#fff';x.fillRect(-470,-420,940,860);x.shadowColor='transparent';P.hojaLineas(x,-470,-420,940,860);linea(x,rect(-470,-420,940,860),{w:12,cerr:true});x.restore();
 B({c:'in',forma:'cup',x:1180,y:690,r:300,e:'furious',op:{te:'#b5713a'}});brazo(x,'gb',640,960,1000,930,62);B({c:'gb',x:360,y:740,r:300,e:'laugh',mira:[.9,-.1],sinmanos:1,rot:-.05});
 T('IS THIS',470,115,160,'bl',-.02);T('INDIA?',1280,125,210,'am',.02)}
fs.writeFileSync(process.argv[3],cv.toBuffer('image/png'));
