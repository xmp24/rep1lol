// node play.mjs V foto dir t1 t2 .. | node play.mjs V render f0 f1 out.mp4 | node play.mjs V sfx | dur
import * as E from './eng.mjs';import fs from 'fs';import {spawn,execFileSync} from 'child_process';
const[V,modo,...R]=process.argv.slice(2);const TL=E.J(V+'/tl.json');
const by=Object.fromEntries(TL.L.map(l=>[l.id,l]));const T={TL,L:TL.L,total:TL.total,a:k=>by[k].a,b:k=>by[k].b,l:k=>by[k],w:(k,i)=>by[k].w[Math.min(i,by[k].w.length-1)],q:(k,n)=>{const x=by[k].q_[n];if(x==null)throw new Error('marca '+k+' '+n);return x},hay:k=>!!by[k],
 cur:t=>TL.L.find(l=>t>=l.a-.05&&t<l.b+.05)};
// voz en curso de un personaje: {talk,l}
T.hab=(id,t)=>{const l=TL.L.find(l=>l.q==id&&t>=l.a-.12&&t<l.b+(l.b-l.a<.9?.55:.34));if(!l)return{talk:0,l:null};let k=0;if(t>=l.a&&t<l.b){const e=TL.env[Math.floor(t*50)]||0;k=Math.min(1,e*1.25);if(k<.12)k=0}return{talk:k,l}};
T.boc=(id,t,x,y,o={})=>{const{l}=T.hab(id,t);if(!l)return;let n=0;for(let i=0;i<l.w.length;i++)if(t>=l.w[i]-.06)n=i+Math.min(1,(t-l.w[i]+.06)/.12);E.bocad(l.s,x,y,{k:E.pop(t-l.a+.12,l.b-l.a+(l.b-l.a<.9?.66:.45),.26,.16),vis:n,...o})};
const CF=(await import('./'+V+'/conf.mjs')).default;const M=(await import('./escg.mjs')).default;const D=await M(T,CF);
if(modo=='dur'){console.log(TL.total)}else if(modo=='sfx'){fs.writeFileSync(V+'/sfx.json',JSON.stringify(D.sfx.sort((a,b)=>a[0]-b[0])));console.log(D.sfx.length,'efectos')}
else if(modo=='foto'){const d=R[0];fs.mkdirSync(d,{recursive:true});for(const x of R.slice(1)){const t=isNaN(+x)?T.a(x.split('+')[0])+(+(x.split('+')[1]||.9)):+x;const s=Date.now();try{D.draw(t)}catch(e){console.log("ERR",x,e.message,String(e.stack).split("\n").slice(1,5).join("|"));continue}fs.writeFileSync(`${d}/${String(Math.round(t*100)).padStart(6,'0')}.jpg`,E.cv.toBuffer('image/jpeg',82));if(process.env.MS)console.log(x,Date.now()-s,'ms')}}
else if(modo=='render'){const[f0,f1,out]=[+R[0],+R[1],R[2]];const p=spawn('ffmpeg',`-v error -y -f rawvideo -pix_fmt rgba -s ${1920*E.SC}x${1080*E.SC} -r 60 -i - -an -c:v libx264 -preset ${process.env.PR||'medium'} -crf ${process.env.CRF||17} -maxrate ${E.SC>1?20:14}M -bufsize ${E.SC>1?40:28}M -pix_fmt yuv420p -g 120 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart ${out}`.split(' '),{stdio:['pipe','inherit','inherit']});
 for(let f=f0;f<f1;f++){D.draw(f/60);await new Promise(r=>p.stdin.write(E.cv.data(),r));if(f%20==0&&global.gc)gc();if(f%600==0)console.log(f)}p.stdin.end();await new Promise(r=>p.on('close',r));console.log('hecho',f0,f1)}
