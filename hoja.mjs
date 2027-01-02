// node hoja.mjs salida.jpg ANCHO id@t ...   (t='sol' solucion, 'bien' mapa correcto)
import {createCanvas} from './nucleo.mjs';import {crea} from './motor.mjs';import fs from 'fs';const[o,A,...F]=process.argv.slice(2),w=+A,h=Math.round(w*16/9),C=Math.min(F.length,Math.floor(2000/w)),k=w/1080,cv=createCanvas(w*C,h*Math.ceil(F.length/C)),x=cv.getContext('2d'),M={};
for(let i=0;i<F.length;i++){const[id,t]=F[i].split('@'),b=t=='bien',m=M[id+b]??=await crea(id,b);const c=createCanvas(1080,1920),q=c.getContext('2d');t=='sol'?m.solucion(q):m.dibuja(q,b?2.34:+t);x.drawImage(c,i%C*w,Math.floor(i/C)*h,w,h)}
fs.writeFileSync(o,o.endsWith('png')?cv.toBuffer('image/png'):cv.toBuffer('image/jpeg',90));
