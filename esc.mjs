import * as B from './base.mjs';import fs from 'fs';export const TL=B.TL;const S={};for(const f of fs.readdirSync(B.D).filter(f=>/^s_\w+\.mjs$/.test(f)))Object.assign(S,(await import('./'+f)).default);
const ini=[];for(const l of TL.L)if(!ini.length||ini.at(-1)[0]!=l.id[0])ini.push([l.id[0],ini.length?l.a-.3:0]);
export const prepara=B.prepara;export function cuadro(x,T,w,h){x.setTransform(w/1920,0,0,h/1080,0,0);x.globalAlpha=1;globalThis.__neg=false;let s=ini[0];for(const q of ini)if(T>=q[1])s=q;x.save();if(S[s[0]])S[s[0]](x,T);else{B.fondo(x,T);B.sol(x,T,{})}x.restore();x.setTransform(w/1920,0,0,h/1080,0,0);x.save();B.hud(x,T,s[0]);x.restore();
 const d=T-s[1];if(s!=ini[0]&&d<.16){x.fillStyle=`rgba(255,236,160,${.55*(1-d/.16)})`;x.fillRect(0,0,1920,1080)}}
