// CARA: ojos con pupila, parpados, cejas y boca; todo por parametros interpolables (cambia de expresion sin cortes)
import {INK,clamp,lerp,eio,rnd} from './nucleo.mjs';
// w,h ojo; lt parpado arriba 0..1; ti inclinacion del parpado (+ enfado, - pena); lb parpado abajo (sonrisa); p pupila; gx,gy mirada; b altura ceja; bt inclinacion ceja (+ enfado); m curva boca (+ sonrisa); o apertura; mw ancho; ca cerrado 0..1; sm sonrisa torcida; br brillo; la lagrimas
const Z={w:.2,h:.235,lt:.14,ti:0,lb:0,p:1,gx:0,gy:0,b:0,bt:0,m:.25,o:0,mw:.2,ca:0,sm:0,br:0,la:0,asim:0,fr:0,te:0};
const E=o=>({...Z,...o});
export const EX={
 neutral:E({}),flat:E({lt:.44,m:0,b:-.25,mw:.16}),happy:E({h:.245,lt:.05,lb:.2,m:1,b:.35,mw:.25,o:.1}),laugh:E({h:.24,lt:.1,lb:.55,m:1,b:.7,mw:.31,o:.75,te:1}),
 smug:E({lt:.42,lb:.14,m:.7,sm:1,b:.15,bt:.12,gx:.35,mw:.22,asim:.5}),wink:E({lt:.25,lb:.15,m:.9,sm:.8,b:.4,asim:1,mw:.24,o:.1}),
 shock:E({w:.225,h:.29,lt:-.1,p:.55,m:-.1,o:.9,b:1.1,mw:.13}),scared:E({w:.215,h:.27,lt:-.05,p:.6,m:-.75,o:.18,b:.8,bt:-.55,mw:.22,te:1}),
 angry:E({lt:.3,ti:.55,lb:.1,m:-.7,b:-.35,bt:1,mw:.21,o:.05}),furious:E({w:.215,h:.25,lt:.22,ti:.7,lb:.1,p:.72,m:-.8,o:.6,b:-.3,bt:1.35,mw:.29,te:1}),
 sad:E({lt:.3,ti:-.5,m:-.75,b:.25,bt:-.9,gy:.3,mw:.18}),cry:E({h:.25,lt:.25,ti:-.55,lb:.15,p:1.12,m:-.85,o:.42,b:.45,bt:-1.1,br:1,la:1,mw:.24}),
 sleep:E({ca:1,lt:1,m:.3,b:.1,bt:-.15,mw:.1,o:.12}),sleepy:E({lt:.64,m:.1,b:-.05,bt:-.2,gy:.3,mw:.13,o:.05}),
 squint:E({lt:.6,lb:.35,m:-.5,b:-.3,bt:-.3,p:.8,mw:.22,te:1,o:.12}),squash:E({ca:1,lt:1,m:-.6,b:-.4,bt:.8,mw:.24,te:1,o:.2}),dead:E({lt:.5,p:.42,m:-.3,b:-.1,bt:-.35,mw:.15,gy:.05}),
 love:E({w:.22,h:.28,lt:-.05,lb:.12,p:1.42,m:1,o:.22,b:.75,bt:-.3,br:1,mw:.2}),think:E({lt:.3,m:-.15,sm:.9,b:.3,bt:.25,gx:-.55,gy:-.45,asim:.55,mw:.16}),cold:E({lt:.22,lb:.2,p:.7,m:-.6,o:.16,b:.3,bt:-.6,mw:.25,te:1,fr:1}),
 look:E({lt:.15,m:-.1,b:.4,mw:.14})};
EX.melt=EX.sad;EX.big=EX.shock;EX.dot=EX.scared;
const K=Object.keys(Z);export const mezcla=(a,b,t)=>{const o={};for(const k of K)o[k]=a[k]+(b[k]-a[k])*t;return o};
/** cara actuada: seq=['flat','shock'], t,d del plano; hab 0..1 voz; mira [x,y] hacia quien habla; sem semilla */
export function actua(seq,t,d,T,hab,mira,sem,rap){const n=seq.length,dd=Math.max(.5,d);let i=0,ini=0;const cor=seq.map((_,k)=>k?(rap?.1:dd*(.12+.76*k/n)):0);for(let k=1;k<n;k++)if(t>=cor[k]){i=k;ini=cor[k]}
 let c=EX[seq[i]]||EX.neutral;if(i){const u=clamp((t-ini)/.16),e=eio(u);c=mezcla(EX[seq[i-1]]||EX.neutral,c,e);const q=Math.sin(u*Math.PI);c.ca=Math.max(c.ca,q*.55);c.b+=q*.25}else c={...c};
 // vida: miradas, cejas y parpadeo
 const r=rnd(sem),f1=r()*6.28,f2=r()*6.28,f3=r()*3;const sac=Math.floor(T*.9+f3),rs=rnd(sem*7+sac),q=eio(clamp(((T*.9+f3)%1)/.12)),rp=rnd(sem*7+sac-1);const sx=lerp(rp()-.5,rs()-.5,q)*.5,sy=lerp(rp()-.5,rs()-.5,q)*.25;
 if(!c.ca){c.gx+=sx+(mira?mira[0]*.75:0);c.gy+=sy+(mira?mira[1]*.5:0);c.b+=Math.sin(T*1.7+f1)*.1+hab*.28;c.bt+=Math.sin(T*1.3+f2)*.06}
 c.gx=clamp(c.gx,-1,1);c.gy=clamp(c.gy,-1,1);
 const per=2.1+r()*1.7,bp=((T+f3)%per)/.17;if(bp<1&&c.ca<.5)c.ca=Math.max(c.ca,Math.sin(bp*Math.PI));
 if(hab>0){c.o=clamp(Math.max(c.o*.35,hab*(.55+.45*Math.abs(Math.sin(T*23+f1)))+.06));c.mw*=1+.14*Math.sin(T*17+f2)*hab;if(c.m<-.5)c.m=-.45}
 c.T=T;c.hab=hab;c.sem=sem;return c}
export function pintaCara(x,R,c,o={}){const L=o.fino?.8:1,ex=.3*R,ey=-.03*R,lw=.05*R*L;c={...c,w:c.w*1.17,h:c.h*1.16,p:c.p*1.14,mw:c.mw*1.16,o:c.o*1.12};x.save();x.lineJoin=x.lineCap='round';
 for(const q of[-1,1]){const w=c.w*R,h=c.h*R;let lt=c.lt,ca=c.ca;if(q>0&&c.asim){if(c.asim>.9)ca=1;else lt+=c.asim*.22}else if(c.asim)lt-=c.asim*.1;
  x.save();x.translate(q*ex,ey);const ov=()=>{x.beginPath();x.ellipse(0,0,w,h,0,0,7)};
  if(ca>.93){x.beginPath();const fe=c.m>.5&&c.ca<.99?-1:1;x.moveTo(-w*.95,0);x.quadraticCurveTo(0,fe*h*.62,w*.95,0);x.lineWidth=.14*R;x.strokeStyle='#fff';x.stroke();x.lineWidth=.062*R;x.strokeStyle=INK;x.stroke();if(c.lt>=1)for(const a of[-.55,0,.55]){x.beginPath();x.moveTo(w*a,h*(.3-.12*Math.abs(a)*2));x.lineTo(w*a*1.25,h*(.56-.12*Math.abs(a)*2));x.lineWidth=.04*R;x.stroke()}}
  else{ov();x.lineWidth=(o.fino?.17:.12)*R;x.strokeStyle='rgba(255,255,255,.92)';x.stroke();ov();x.fillStyle='#fff';x.fill();x.save();x.clip();
   let g=x.createLinearGradient(0,-h,0,h);g.addColorStop(0,'rgba(72,84,170,.38)');g.addColorStop(.42,'rgba(72,84,170,0)');g.addColorStop(1,'rgba(72,84,170,.10)');x.fillStyle=g;x.fillRect(-w,-h,2*w,2*h);
   const pr=.112*R*c.p,px=c.gx*(w-pr*.8)*.72-q*w*.1,py=c.gy*(h-pr)*.62+h*.04;
   // iris + pupila
   g=x.createRadialGradient(px,py+pr*.3,pr*.1,px,py,pr*1.15);g.addColorStop(0,'#5a4a86');g.addColorStop(.55,'#2a2147');g.addColorStop(1,INK);x.fillStyle=g;x.beginPath();x.ellipse(px,py,pr,pr*1.13,0,0,7);x.fill();x.lineWidth=.016*R;x.strokeStyle=INK;x.stroke();
   x.fillStyle='#fff';x.beginPath();x.ellipse(px-pr*.34,py-pr*.42,pr*.36,pr*.4,-.3,0,7);x.fill();x.beginPath();x.arc(px+pr*.38,py+pr*.45,pr*.17,0,7);x.fill();
   if(c.br>.05){x.globalAlpha=c.br*(.75+.25*Math.sin(c.T*9+q));x.beginPath();x.arc(px+pr*.35,py-pr*.5,pr*.16,0,7);x.arc(px-pr*.45,py+pr*.42,pr*.13,0,7);x.fill();x.globalAlpha=1}
   if(c.la>.05){x.fillStyle='rgba(122,205,255,.85)';x.beginPath();x.moveTo(-w,h*(.62-.1*c.la));for(let i=0;i<=8;i++)x.lineTo(-w+i*w/4,h*(.62-.12*c.la)+Math.sin(c.T*6+i)*h*.04);x.lineTo(w,h);x.lineTo(-w,h);x.fill()}
   // parpados con el color de la bola (sombra translucida + borde)
   const pa=(a,inc,ar)=>{x.beginPath();x.moveTo(-w*1.3,ar?-h*1.5:h*1.5);x.lineTo(w*1.3,ar?-h*1.5:h*1.5);x.lineTo(w*1.3,a+inc);x.quadraticCurveTo(0,a+(ar?-h*.16:h*.1)*(1-Math.min(1,Math.abs(inc)/h)),-w*1.3,a-inc);x.closePath();x.fillStyle=o.piel||'#3a3350';x.fill();x.lineWidth=lw*.95;x.strokeStyle=INK;x.stroke()};
   const t=lerp(lt,1.02,ca);if(t>.01)pa(-h+2*h*t*.98,-q*c.ti*h*.62,true);if(c.lb>.01)pa(h-2*h*c.lb*.5,0,false);
   x.restore();ov();x.lineWidth=lw;x.strokeStyle=INK;x.stroke()}
  // ceja
  const by=-h-.085*R-c.b*.075*R-(q>0?c.asim*.07*R:0),in_=c.bt*.085*R;x.beginPath();x.moveTo(-.165*R,by+(q<0?-in_:in_)*1);x.quadraticCurveTo(0,by-.055*R-Math.max(0,c.b)*.03*R,.165*R,by+(q<0?in_:-in_));x.lineWidth=.105*R;x.strokeStyle='rgba(255,255,255,.9)';x.stroke();x.lineWidth=.07*R;x.strokeStyle=INK;x.stroke();x.restore()}
 // boca
 const mw=c.mw*R*(1+.12*c.o),my=.42*R,o1=c.o*.27*R,cu=c.m*.085*R,sm=c.sm*.05*R,tem=c.fr?Math.sin(c.T*70)*.012*R:0;x.translate(0,tem);
 if(c.o>.07){const b=()=>{x.beginPath();x.moveTo(-mw,my-cu*.55+sm);x.quadraticCurveTo(0,my+cu*.5-o1*.18,mw,my-cu*.55-sm);x.bezierCurveTo(mw*.98,my+o1*.95+cu*.3,mw*.42,my+o1*1.12+cu*.9,0,my+o1*1.12+cu*.9);x.bezierCurveTo(-mw*.42,my+o1*1.12+cu*.9,-mw*.98,my+o1*.95+cu*.3,-mw,my-cu*.55+sm);x.closePath()};
  b();x.lineWidth=.1*R;x.strokeStyle='rgba(255,255,255,.55)';x.stroke();b();x.fillStyle='#5a0f22';x.fill();x.save();x.clip();x.fillStyle='#ff6f88';x.beginPath();x.ellipse(0,my+o1*1.15+cu*.9,mw*.62,o1*.55+.01*R,0,0,7);x.fill();if(c.te>.3||c.m>.4){x.fillStyle='#fff';x.beginPath();x.moveTo(-mw*1.1,my-.2*R);x.lineTo(mw*1.1,my-.2*R);x.lineTo(mw*1.1,my-cu*.3+o1*.16);x.quadraticCurveTo(0,my+cu*.75+o1*.14,-mw*1.1,my-cu*.3+o1*.16);x.fill();if(c.fr||c.te>.3&&c.m<0){x.lineWidth=.018*R;x.strokeStyle='rgba(23,18,31,.5)';for(let i=-3;i<4;i++){x.beginPath();x.moveTo(i*mw*.3,my-.1*R);x.lineTo(i*mw*.3,my+.05*R);x.stroke()}}}x.restore();b();x.lineWidth=.045*R;x.strokeStyle=INK;x.stroke()}
 else{x.beginPath();x.moveTo(-mw,my-cu*.6+sm);x.quadraticCurveTo(sm*.6,my+cu*1.5,mw,my-cu*.6-sm);x.lineWidth=.1*R;x.strokeStyle='rgba(255,255,255,.85)';x.stroke();x.lineWidth=.055*R;x.strokeStyle=INK;x.stroke()}
 x.translate(0,-tem);
 // lagrimas que caen
 if(c.la>.3)for(const q of[-1,1])for(let i=0;i<2;i++){const z=((c.T*1.25+i*.5+(q>0?.25:0))%1);x.save();x.globalAlpha*=(1-z*z)*c.la;x.translate(q*(ex+.13*R),ey+c.h*R*.8+z*.62*R);x.beginPath();x.moveTo(0,-.12*R);x.quadraticCurveTo(.1*R,.03*R,0,.07*R);x.quadraticCurveTo(-.1*R,.03*R,0,-.12*R);x.fillStyle='#7fd0ff';x.fill();x.lineWidth=.026*R;x.strokeStyle=INK;x.stroke();x.restore()}
 if(c.fr){x.fillStyle='rgba(120,190,255,.28)';for(const q of[-1,1]){x.beginPath();x.ellipse(q*.5*R,.24*R,.13*R,.08*R,0,0,7);x.fill()}}else if(c.m>.55&&c.ca<.9){x.fillStyle='rgba(255,90,120,.26)';for(const q of[-1,1]){x.beginPath();x.ellipse(q*.52*R,.25*R,.12*R,.07*R,0,0,7);x.fill()}}
 x.restore()}
