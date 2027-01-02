// vuelca cuándo aterriza cada país (para los efectos)
import fs from 'fs';import {prepara} from './mundo.mjs';const J=JSON.parse(fs.readFileSync('lin.json')),LT=JSON.parse(fs.readFileSync('linea.json')),o=[];
for(const s of J.S)if(s.k=='mundo'){const Z=await prepara(s,J.L,LT);for(const q of Z.ins)for(const l of q.lands)if(l.t1>0)o.push([+l.t1.toFixed(3),s.id,l.k,+l.c.rad.toFixed(3)])}
o.sort((a,b)=>a[0]-b[0]);fs.writeFileSync('salida/aterrizajes.json',JSON.stringify(o));
