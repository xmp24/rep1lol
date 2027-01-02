import {createCanvas} from './nucleo.mjs';import {pinta,precarga} from './escena.mjs';import {spawn} from 'child_process';
const[,,a,b,o1,o2]=process.argv,F0=+a,F1=+b,W=2560,H=1440,cv=createCanvas(W,H),x=cv.getContext('2d');await precarga(F0/60,F1/60);
const C=['-pix_fmt','yuv420p','-c:v','libx264','-tune','animation','-g','120','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709'];
const p=spawn('ffmpeg',['-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',W+'x'+H,'-r','60','-i','-','-filter_complex','[0]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[q][w];[w]scale=1920:1080:flags=lanczos[s]','-map','[q]',...C,'-preset','medium','-crf','18','-maxrate','22M','-bufsize','44M',o1,'-map','[s]',...C,'-preset','medium','-crf','18','-maxrate','4700k','-bufsize','9400k',o2],{stdio:['pipe','inherit','inherit']});
for(let f=F0;f<F1;f++){x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;pinta(x,(f+.5)/60,W/1920);if(!p.stdin.write(Buffer.from(cv.data())))await new Promise(r=>p.stdin.once('drain',r))}
await new Promise(r=>{p.on('close',c=>{if(c)process.exit(1);r()});p.stdin.end()});
