COLS=4 ANCHO=620 node hoja.mjs salida/h.jpg 196@.5 197@.5 198@.4 198@.9 210@.3 210@.9 211@.25 212@.3 212@.6 213@.5 215@.9 143@.95 141@.9 220@.06 220@.12 220@.25
echo '{"219.0":"c; *traje; in:smug>laugh; z","199.0":"c; *invitados; in:think","142.0":"c; *bici:nl; in:smug","144.0":"c; *bici:in; nl:shock>love"}' > ajustes.json
COLS=4 ANCHO=620 node hoja.mjs salida/h2.jpg 217@.3 217@.7 218@.25 218@.9 219@.7 220@.5 220@.9 221@.1 221@.5 221@.9 222@.2 222@.8 199@.5 142@.5 144@.5 154@.8
cat > m.mjs <<'X'
import {createCanvas} from './nucleo.mjs';import {PL,pinta,precarga} from './escena.mjs';const cv=createCanvas(2560,1440),x=cv.getContext('2d');
for(const id of [20,139,140,151,153,154,196,198,210,213,218,220,221]){const p=PL.find(q=>q.l.id==id);await precarga([p]);pinta(x,p.t0+.4,4/3);cv.getContext('2d').getImageData(0,0,1,1);const t=Date.now();for(let i=0;i<20;i++){pinta(x,p.t0+.5+i*.04,4/3);x.getImageData(0,0,1,1)}console.log(id,((Date.now()-t)/20).toFixed(0)+'ms')}
console.log(process.memoryUsage().rss/1e6|0)
X
node m.mjs > salida/tiempos.txt 2>&1
