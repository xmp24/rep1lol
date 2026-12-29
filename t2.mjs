import * as A from './per.mjs';import * as E from './eng.mjs';import {SET} from './sets.mjs';import './set2.mjs';import DIR from './dir.mjs';
const D=DIR(E.J('tl.json'));await A.cargaPer(Object.keys(A.P),A.IDS);await SET.mapa.carga();for(const i of D.iconos)await E.icono(i);
const[f0,f1,p]=process.argv.slice(2).map(Number);for(let f=f0;f<f1;f+=p){const s=Date.now();D.draw(f/60);E.cv.data();const d=Date.now()-s;if(d>400||(f-f0)%200==0)console.log(f,d)}
