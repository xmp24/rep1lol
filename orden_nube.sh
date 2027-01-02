export COLS=4 ANCHO=620; node hoja.mjs salida/a.jpg t:3.55 t:3.75 t:3.9 t:4.05 t:4.15 t:4.3 t:4.45 t:4.7 7@.12 7@.35 7@.5 259@.6 8@.15 8@.6 10@.3 10@.12 2>&1; cat > pv.mjs <<"E"
import {createCanvas} from "./nucleo.mjs";import {PL,pinta,precarga} from "./escena.mjs";import {readFileSync} from "fs";
const M=Object.keys((await import("./anim/b1_viaje.mjs")).default),P=PL.filter(p=>p.an.some(a=>M.includes(a.n)));await precarga(P);const cv=createCanvas(2560,1440),x=cv.getContext("2d");let mal=0;
for(const p of P){let t=0,mx=0;for(let i=0;i<=16;i++){const T=p.t0+(p.t1-p.t0)*Math.min(.999,i/16+.0005);const a=performance.now();try{pinta(x,T,2560/1920)}catch(e){mal++;console.log("FALLO",p.l.id,p.i,i,e.message)}cv.data?.();const b=performance.now()-a;t+=b;mx=Math.max(mx,b)}console.log(p.l.id+"."+p.i,p.an.map(a=>a.n+":"+a.arg).join(),(t/17).toFixed(0)+"ms",mx.toFixed(0))}
console.log("fallos",mal)
E
node pv.mjs > salida/pv.txt 2>&1
