import {createCanvas} from './nucleo.mjs';import {pinta,precarga,CFG} from './main.mjs';import {spawn} from 'child_process';
const[,,k,out]=process.argv,N=CFG[k].L*60,cv=createCanvas(1080,1920),x=cv.getContext('2d');await precarga(k);
const p=spawn('ffmpeg',['-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-tune','animation','-crf','17','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
let a0,prev;const D=(a,b)=>{let s=0;for(let i=0;i<a.length;i+=41)s+=Math.abs(a[i]-b[i]);return s/(a.length/41)};let mx=0,sm=0,mn=9,d1;
for(let f=0;f<N;f++){pinta(x,k,f/60,1);const d=Buffer.from(cv.data());if(!f)a0=d;else{const e=D(d,prev);if(f==1)d1=e;sm+=e;if(e>mx)mx=e;if(e<mn)mn=e}prev=d;if(!p.stdin.write(d))await new Promise(r=>p.stdin.once('drain',r))}
console.log(k,N,'dif media',(sm/(N-1)).toFixed(2),'min',mn.toFixed(2),'max',mx.toFixed(2),'| costura ultimo->primero',D(prev,a0).toFixed(2),'primero->segundo',d1.toFixed(2));
await new Promise(r=>{p.on('close',c=>{if(c)process.exit(1);r()});p.stdin.end()});
