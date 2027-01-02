import {createCanvas} from './nucleo.mjs';import {PL,pinta,precarga} from './escena.mjs';import {spawn} from 'child_process';
const[,,a,b,out]=process.argv,F0=+a,F1=+b,FPS=60,W_=+(process.env.AN||2560),H_=W_*9/16,cv=createCanvas(W_,H_),x=cv.getContext('2d');await precarga(PL.filter(p=>p.t1>=F0/FPS-.1&&p.t0<=F1/FPS+.1));
const p=spawn('ffmpeg',['-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',W_+'x'+H_,'-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-tune','animation','-crf',process.env.CRF||'18','-g','120','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let f=F0;f<F1;f++){x.setTransform(1,0,0,1,0,0);pinta(x,(f+.5)/FPS,W_/1920);const d=Buffer.from(cv.data());if(!p.stdin.write(d))await new Promise(r=>p.stdin.once('drain',r))}
await new Promise(r=>{p.on('close',c=>{if(c)process.exit(1);r()});p.stdin.end()});
