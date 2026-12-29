import * as A from './per.mjs';import * as E from './eng.mjs';import fs from 'fs';
const{c,per}=A;await A.cargaPer(Object.keys(A.P),A.IDS);c.fillStyle='#23307a';c.fillRect(0,0,1920,1080);const M=[...'nferdtmsoz'];
Object.keys(A.P).forEach((k,i)=>{per(k,150+(i%7)*265,150+(i/7|0)*250,95,3.1,{m1:M[i%9],talk:i%3==1?.7:0});if(k!='es'&&k!='bb')per(k,150+(i%7)*265,660+(i/7|0)*250,95,3.1,{cub:true,m1:M[i%9],talk:i%3==1?.7:0})});
A.rota('ve',960,560,90,.35);fs.writeFileSync('/tmp/t1.jpg',E.cv.toBuffer('image/jpeg',88));const s=Date.now();for(let i=0;i<20;i++)per('co',400,400,95,i,{cub:true});console.log((Date.now()-s)/20,'ms');
