// node prueba_gorros.mjs [salida] [pais|pais+gorro,...] [COLS] : hoja de bolas con gorro x expresiones
import * as N from './nucleo.mjs';import {pintaCara,actua} from './cara.mjs';import fs from 'fs';
const G=await import(process.env.GORROS||'./gorros.mjs');N.setHats((x,h,c,R,t)=>G.hat(x,h,c,R,t));N.setCara(pintaCara);
const sal=process.argv[2]||'/dev/shm/e2/g7.jpg',L=(process.argv[3]||'in,pk,bd,np,lk,za,ch,ad,eg,in+boda,in+baile1,in+baile2,in+baile3,in+baile4,in+baile5,lu').split(',').map(s=>s.split('+'));
const E=(process.env.EXP||'happy,shock,angry,sleep').split(','),COL=+(process.argv[4]||2),w=+(process.env.CEL||210),h=w*1.28,n=E.length;for(const[p]of L)await N.cargaBola(p);
const F=Math.ceil(L.length/COL),c=N.createCanvas(COL*n*w,Math.ceil(F*h)),x=c.getContext('2d');x.fillStyle='#8fb6dd';x.fillRect(0,0,c.width,c.height);
L.forEach(([p,g],i)=>E.forEach((e,j)=>{const X=(i%COL*n+j+.5)*w,Y=Math.floor(i/COL)*h+h*.665;N.bola(x,{c:p,x:X,y:Y,r:w*.335,t:1+j*.45,hat:g,cara:actua([e],1,2,3.3+j*.45,0,null,i+5)});if(!j)N.txt(x,p+(g?'+'+g:''),X-w*.3,Y-h*.6,w*.08,{align:'left'})}));
fs.writeFileSync(sal,c.toBuffer('image/jpeg',90));
