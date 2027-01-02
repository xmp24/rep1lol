// node hoja.mjs salida.jpg k:t k:t ... | TODO=k (cada 0.25 s) ; ANCHO, COLS
import {createCanvas} from './nucleo.mjs';import fs from 'fs';import {pinta,precarga,CFG} from './main.mjs';
let a=process.argv.slice(3);if(process.env.TODO){const k=process.env.TODO,n=CFG[k].L*4;a=[...Array(n)].map((_,i)=>k+':'+(i/4+.11).toFixed(2))}
const w=+(process.env.ANCHO||270),h=w*16/9,co=+(process.env.COLS||7),S=createCanvas(co*(w+4),Math.ceil(a.length/co)*(h+4)),q=S.getContext('2d');q.fillStyle='#000';q.fillRect(0,0,S.width,S.height);const cv=createCanvas(w,h),x=cv.getContext('2d');const vis={};
for(let i=0;i<a.length;i++){const[k,t]=a[i].split(':');if(!vis[k]){await precarga(k);vis[k]=1}try{pinta(x,k,+t,w/1080)}catch(e){console.log('FALLO',a[i],e.stack.split('\n').slice(0,4).join(' | '))}q.drawImage(cv,(i%co)*(w+4),Math.floor(i/co)*(h+4))}
fs.writeFileSync(process.argv[2],S.toBuffer('image/jpeg',88));
