import {createCanvas} from './nucleo.mjs';import * as N from './nucleo.mjs';import fs from 'fs';import {CAM} from './escena.mjs';
const K=Object.keys(CAM),w=620,h=349,S=createCanvas(w*4,h*Math.ceil(K.length/4)),q=S.getContext('2d'),cv=createCanvas(w,h),x=cv.getContext('2d');
K.forEach((k,i)=>{const c=CAM[k];N.setBase([w/1920,0,0,w/1920,0,0]);x.setTransform(1,0,0,1,0,0);N.mapa(x,{x:c.p[0],y:c.p[1],z:c.z},{k:1,...c.o});x.setTransform(w/1920,0,0,w/1920,0,0);N.txt(x,k,200,80,70);q.drawImage(cv,(i%4)*w,Math.floor(i/4)*h)});fs.writeFileSync(process.argv[2],S.toBuffer('image/jpeg',88));
