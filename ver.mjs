import * as N from './nucleo.mjs';import fs from 'fs';const c=N.createCanvas(1920,1080),x=c.getContext('2d');
N.mapa(x,{x:-14,y:-50,z:24},{k:1});
const S={NYC:[-73.9,40.7],Maine:[-67,44.8],Boston:[-70.9,42.3],CapeCod:[-70,41.7],NJ:[-74.2,39.5],Delaware:[-75.2,38.8],Virginia:[-76,37],NC:[-75.6,35.3],SC:[-79.3,33],Georgia:[-81,31.5],Miami:[-80.2,25.8],Jax:[-81.4,30.3],NH_VT:[-71.5,45],NYn:[-75,45],Michigan:[-84,46.3],MainN:[-69,47.3]};
for(const k in S){const p=N.pr({x:-14,y:-50,z:24},N.usP(...S[k],1));x.fillStyle='#ff0';x.beginPath();x.arc(...p,7,0,7);x.fill();N.txt(x,k,p[0],p[1]-18,22)}
fs.writeFileSync('/dev/shm/e2/map.jpg',c.toBuffer('image/jpeg',88));
