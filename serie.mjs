// LA GUERRA DE SUSCRIPTORES. Mapa-cartograma: el area de cada pais es proporcional a sus suscriptores (subs.json). Fisica precalculada y determinista.
import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';import * as L from './lib.mjs';import {pintaCara} from './cara.mjs';
const{createCanvas,loadImage}=L.N;const{clamp,lerp,seg,eo,eio,back,rnd,INK,txt,YEL,rr,icon,cara,pais,Path2D}=L;const D_=path.dirname(fileURLToPath(import.meta.url))+'/';const PI2=6.28319;
export const NOM={mx:'MÉXICO',ar:'ARGENTINA',co:'COLOMBIA',pe:'PERÚ',cl:'CHILE',ve:'VENEZUELA',ec:'ECUADOR',br:'BRASIL',gt:'GUATEMALA',bo:'BOLIVIA',do:'R. DOMINICANA',hn:'HONDURAS',py:'PARAGUAY',uy:'URUGUAY',sv:'EL SALVADOR',cr:'COSTA RICA',ni:'NICARAGUA',pa:'PANAMÁ',cu:'CUBA'};
const LIM=[24,388,1056,1415],Z0=11.6,C0=[-76.5,15],O0=[540,975];
function anillos(Path,c){return c}
export async function carga(id='serie'){const J=JSON.parse(fs.readFileSync(D_+'lineas/serie.json')),S=JSON.parse(fs.readFileSync(D_+'subs.json')),dia=J.dia,D=J.dur;const M=JSON.parse(fs.readFileSync(D_+'mapa.json'));
 const cs=Object.keys(NOM),P={};const maxS=Math.max(...cs.map(c=>S[c]||0));const orden=cs.filter(c=>S[c]>0).sort((a,b)=>S[b]-S[a]);
 for(const c of cs){const m=M.find(q=>q.c==(L.COD[c]||c));// solo el trozo principal y los grandes (sin islas lejanas)
  const ar=r=>{let s=0;for(let i=0;i<r.length;i+=2){const j=(i+2)%r.length;s+=r[i]*r[j+1]-r[j]*r[i+1]}return Math.abs(s/2)};const R=m.R.map(r=>[r,ar(r)]).sort((a,b)=>b[1]-a[1]),mx=R[0][1],bb=r=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(let i=0;i<r.length;i+=2){a=Math.min(a,r[i]);c=Math.max(c,r[i]);b=Math.min(b,r[i+1]);d=Math.max(d,r[i+1])}return[a,b,c,d]},b0=bb(R[0][0]);
  const G=R.filter(([r,a])=>{const b=bb(r),dx=Math.max(0,b[0]-b0[2],b0[0]-b[2]),dy=Math.max(0,b[1]-b0[3],b0[1]-b[3]);return a>mx*(c=='cl'?.9:.004)&&Math.hypot(dx,dy)<4}).map(q=>q[0]);const area=G.reduce((s,r)=>s+ar(r),0);let a=1e9,b=1e9,e=-1e9,f=-1e9;for(const r of G){const q=bb(r);a=Math.min(a,q[0]);b=Math.min(b,q[1]);e=Math.max(e,q[2]);f=Math.max(f,q[3])}const cx=(a+e)/2,cy=(b+f)/2;
  const gordo=c=='cl'?2.3:1;// Chile se dibuja mas ancho para que quepan bandera y cara
  let d='';for(const r of G){for(let i=0;i<r.length;i+=2)d+=(i?'L':'M')+((r[i]-cx)*gordo).toFixed(3)+' '+(r[i+1]-cy).toFixed(3);d+='Z'}
  // cuerpo de colision: filas del contorno -> circulos
  const w=(e-a)*gordo,h=f-b,N=40,cv=createCanvas(N*2,N*2),q=cv.getContext('2d'),k=(N*2-4)/Math.max(w,h);q.translate(N,N);q.scale(k,k);q.fill(new Path2D(d));const im=q.getImageData(0,0,N*2,N*2).data,ci=[];const F=[];const dist=(x,y)=>{let r=0;for(;r<N;r++){let ok=true;for(let g=0;g<12;g++){const X=Math.round(x+Math.cos(g/12*PI2)*r),Y=Math.round(y+Math.sin(g/12*PI2)*r);if(X<0||Y<0||X>=N*2||Y>=N*2||im[(Y*N*2+X)*4+3]<90){ok=false;break}}if(!ok)break}return r};
  for(let y=0;y<N*2;y+=2)for(let x=0;x<N*2;x+=2)if(im[(y*N*2+x)*4+3]>90)F.push([x,y,dist(x,y)]);F.sort((a,b)=>b[2]-a[2]);for(const z of F){if(ci.length>=12)break;if(ci.every(o=>Math.hypot(o[0]-z[0],o[1]-z[1])>Math.max(o[2],z[2])*.8))ci.push(z)}
  const cir=ci.map(([x,y,r])=>[(x-N)/k,(y-N)/k,(r+.5)/k]);const m0=cir[0];
  const fl=await loadImage(Buffer.from(fs.readFileSync((fs.existsSync(D_+'banderas')?D_+'banderas/':D_+'node_modules/flag-icons/flags/1x1/')+c+'.svg','utf8').replace('<svg ','<svg width="700" height="700" ')));
  P[c]={c,p:new Path2D(d),area:area*gordo,w,h,cir,cara:m0,geo:[O0[0]+(cx-C0[0])*Z0,O0[1]+(cy-C0[1])*Z0],s0:Z0/Math.sqrt(gordo),n:S[c]??null,fl}}
 // escala final: area en px = K * subs; el lider no pasa de 1130 px de alto ni 760 de ancho
 const li=P[orden[0]];const K=Math.min((1000/li.h)**2,(700/li.w)**2)*li.area/maxS;for(const c of cs){const q=P[c];const min=88/Math.max(q.w,q.h);q.s1=Math.max(min,Math.sqrt(K*(q.n||0)/q.area));q.rk=orden.indexOf(c)}
 const V={D,J,dia,P,cs,orden,K,S};
 // ---- simulacion
 const n=Math.round(D*60),W=J.w;V.W=W;const st={};for(const c of cs)st[c]={x:P[c].geo[0],y:P[c].geo[1],vx:0,vy:0};V.F=[];const esc=(c,t)=>{const q=P[c],r2=q.rk==1||q.rk==2;let k=back(seg(t,.03,1.15));let s=lerp(q.s0,q.s1,k);
   if(r2){const u=seg(t,W[1][0],W[1][0]+.35)*(1-seg(t,W[2][0]+.1,W[2][0]+.6));s*=1+.42*eo(u)+.06*u*Math.sin(t*22)}if(q.rk==0){s*=1-.10*Math.sin(Math.PI*seg(t,W[1][0]+.1,W[2][0]+.3))+.025*Math.sin(t*7)*seg(t,.9,1.2)}
   const cr=seg(t,W[3],W[3]+.25);if(cr>0)s*=1+.30*Math.abs(Math.sin((t-W[3])*5.2+(q.rk==0?0:q.cir.length)))*(q.rk==0?.25:1)*(1-seg(t,D-.5,D-.35));return lerp(s,q.s0,eio(seg(t,D-.38,D-.02)))};V.esc=esc;
 // destino: geografia estirada hacia fuera del lider
 const dest={};for(const c of cs){const g=P[c].geo,l=P[orden[0]],si=Math.sign(g[0]-l.geo[0])||1;dest[c]=c==l.c?[...g]:[g[0]+si*l.w*l.s1*.34,g[1]]}
 {const l=dest[orden[0]];const q=P[orden[0]];l[1]=clamp(l[1],LIM[1]+q.h*q.s1/2,LIM[3]-q.h*q.s1/2);l[0]=clamp(l[0],LIM[0]+q.w*q.s1/2,LIM[2]-q.w*q.s1/2)}
 const cer=t=>eio(seg(t,D-.42,D-.02)),paso=(t,g)=>{const E=Object.fromEntries(cs.map(c=>[c,esc(c,t)])),q=cer(t),suelta=1-q;for(const c of cs){const s=st[c],d=dest[c],k=(P[c].rk==0?.10:.018)*seg(t,.03,.3);s.x+=(d[0]-s.x)*k;s.y+=(d[1]-s.y)*k}
   const act=seg(t,.06,.5)*suelta;if(act>0)for(let it=0;it<26;it++){for(let i=0;i<cs.length;i++)for(let j=i+1;j<cs.length;j++){const A=P[cs[i]],B=P[cs[j]],a=st[cs[i]],b=st[cs[j]],ea=E[cs[i]],eb=E[cs[j]];if(Math.abs(a.x-b.x)>(A.w*ea+B.w*eb)/2+20||Math.abs(a.y-b.y)>(A.h*ea+B.h*eb)/2+20)continue;let px=0,py=0,pm=0;for(const u of A.cir)for(const v of B.cir){const dx=(b.x+v[0]*eb)-(a.x+u[0]*ea),dy=(b.y+v[1]*eb)-(a.y+u[1]*ea),d=Math.hypot(dx,dy)||1,o=u[2]*ea+v[2]*eb+15-d;if(o>pm){pm=o;px=dx/d*o;py=dy/d*o}}for(const[N_,O_,sg]of[[A,B,1],[B,A,-1]]){const en=sg>0?ea:eb,eo2=sg>0?eb:ea;if(Math.max(N_.w,N_.h)*en>210)continue;const nx=(sg>0?a:b).x,ny=(sg>0?a:b).y+N_.h*en/2+14,ob=sg>0?b:a;for(const v of O_.cir){const dx=(ob.x+v[0]*eo2)-nx,dy=(ob.y+v[1]*eo2)-ny,d=Math.hypot(dx,dy)||1,o=30+v[2]*eo2-d;if(o>pm){pm=o;px=dx/d*o*sg;py=dy/d*o*sg}}}if(pm>0){const ma=A.area*ea*ea*(A.rk==0?6:1)+300,mb=B.area*eb*eb*(B.rk==0?6:1)+300,wa=mb/(ma+mb),z=.55*act;a.x-=px*wa*z;a.y-=py*wa*z;b.x+=px*(1-wa)*z;b.y+=py*(1-wa)*z}}
    for(const c of cs){const s=st[c],e=E[c],q=P[c],x0=LIM[0]+q.w*e/2,x1=LIM[2]-q.w*e/2,y0=LIM[1]+q.h*e/2,y1=LIM[3]-q.h*e/2-(Math.max(q.w,q.h)*e<210?30:0);if(x0<x1)s.x+=(clamp(s.x,x0,x1)-s.x)*act;if(y0<y1)s.y+=(clamp(s.y,y0,y1)-s.y)*act}}
   if(g)V.F.push(Object.fromEntries(cs.map(c=>[c,[lerp(st[c].x,P[c].geo[0],q),lerp(st[c].y,P[c].geo[1],q),E[c]]])))};
 for(let f=0;f<=n;f++)paso(f/60,true);
 const fo=createCanvas(1080,1920),x=fo.getContext('2d');let g=x.createLinearGradient(0,0,0,1920);g.addColorStop(0,'#2b8ee0');g.addColorStop(1,'#1a55b0');x.fillStyle=g;x.fillRect(0,0,1080,1920);V.fo=fo;for(const i of['crown','fire','collision','backhand-index-pointing-up','bell'])await L.cargaIcono(i);return V}
const num=n=>n.toLocaleString('es-MX').replace(/\s/g,',');
export function pinta(x,T,V,e0){const{D,P,cs,W,J}=V;T=clamp(T,0,D-1e-4);const f=Math.min(V.F.length-2,Math.floor(T*60)),a=V.F[f],b=V.F[f+1],u=T*60-f;x.setTransform(e0,0,0,e0,0,0);const w=k=>PI2*k/D*T;
 const go=Math.exp(-Math.max(0,T-.55)*6)*(T>.55?14:0)+Math.exp(-Math.max(0,T-W[1][0]-.2)*5)*(T>W[1][0]+.2?12:0);x.save();x.translate(Math.sin(T*80)*go,Math.cos(T*91)*go);const zz=1+.02*Math.sin(w(1))+.012*Math.sin(w(3));x.translate(540,960);x.scale(zz,zz);x.translate(-540,-960);
 x.drawImage(V.fo,-60,-60,1200,2040);L.rayos(x,540,960,w(1)/16*2,16,'rgba(255,255,255,.08)',1700);x.strokeStyle='rgba(255,255,255,.22)';x.lineWidth=5;x.lineCap='round';for(let i=0;i<40;i++){const r=rnd(i+3),X=r()*1080,Y=r()*1920+Math.sin(w(2)+i)*10;x.beginPath();x.arc(X,Y,18,.5,2.64);x.stroke();x.beginPath();x.arc(X+31,Y,18,.5,2.64);x.stroke()}
 const pos=c=>[lerp(a[c][0],b[c][0],u),lerp(a[c][1],b[c][1],u),lerp(a[c][2],b[c][2],u)];const li=V.orden[0];const hb=J.hab[clamp(f,0,J.hab.length-1)]||0;const or=[...cs].sort((p,q)=>P[q].area*a[q][2]**2-P[p].area*a[p][2]**2);
 const cnt=eo(seg(T,.05,1.0)),masUno=seg(T,W[3],D-.45);
 for(const c of or){const q=P[c],[X,Y,s]=pos(c),r2=q.rk==1||q.rk==2;x.save();x.translate(X,Y);const rot=.035*Math.sin(w(4)+q.cir.length+q.rk)*(q.rk==0?.6:1.4);x.rotate(rot);x.save();x.scale(s,s);x.translate(.0,0);x.lineJoin='round';x.save();x.translate(8/s,16/s);x.fillStyle='rgba(8,10,50,.35)';x.fill(q.p,'evenodd');x.restore();x.lineWidth=18/s;x.strokeStyle=INK;x.stroke(q.p);x.save();x.clip(q.p,'evenodd');const k=Math.max(q.w,q.h)*1.02;x.drawImage(q.fl,-k/2,-k/2,k,k);x.restore();x.lineWidth=7/s;x.strokeStyle=INK;x.stroke(q.p);x.restore();
  // cara en el circulo mas ancho
  const[fx,fy,fr]=q.cara,R=clamp(fr*s*(c=='cl'?1.75:1.5),26,230),des=T>W[1][0]-.05;const seq=q.rk==0?(T>W[1][0]&&T<W[2][0]?['laugh','shock']:['laugh']):r2?(des?['shock','furious']:['sleepy']):[['scared','shock','cry','sad','squint'][(q.rk+5)%5]];const ini=q.rk==0?'laugh':r2?'sleepy':['scared','shock','cry','sad','squint'][(q.rk+5)%5],fi=T>D-.36;const ce=fi?[q.rk==0?'laugh':'love',ini]:T>W[3]&&q.rk!=0?['love']:seq;const t=fi?T-D+.36:ce[0]=='love'?T-W[3]:r2&&des?T-W[1][0]:q.rk==0&&T>W[1][0]&&T<W[2][0]?T-W[1][0]:T;
  const cc=cara(ce,t,1.4,T,q.rk==0?0:0,null,q.rk+4,1);x.save();x.translate(fx*s,fy*s);pintaCara(x,R,cc,{piel:L.N.PIEL[c]});x.restore();
  x.restore();q._={X,Y,s,R,fx:X+fx*s,fy:Y+fy*s}}
 // numeros
 const vis=seg(T,.08,.3)*(1-seg(T,D-.42,D-.2));if(vis>0)for(const c of or){const q=P[c],g=q._;let z=clamp(g.R*.95,46,170);const s=q.n==null?'¿?':num(Math.round(q.n*cnt)+(T>W[3]?Math.floor(masUno*9):0)*0);if(q.rk==0)z=g.R*.66;let y=g.fy+g.R*.62+z*.5;if(Math.max(q.w,q.h)*g.s<210)y=g.Y+q.h*g.s/2+z*.34;txt(x,s,g.fx,Math.min(y,1590),z*(q.rk==0?1+.05*Math.sin(T*12):1),{fill:q.rk==0?YEL:'#fff',sw:.27,al:vis})}
 // corona del lider
 {const g=P[li]._,k=back(seg(T,.75,1.05))*(1-seg(T,D-.42,D-.2));if(k>0)icon(x,'crown',g.fx,g.fy-g.R*.95-20+Math.sin(T*8)*8,g.R*1.25*k,.12*Math.sin(T*6))}
 // choque y +1
 for(const c of V.orden.slice(1,3)){const g=P[c]._,l=P[li]._,t=T-W[1][0]-.18;if(t>0&&T<W[2][0]+.1){L.chispas(x,(g.fx+l.fx)/2,(g.fy+l.fy)/2,t%.5,14,230,['#fff','#ffd42e','#ff6b4a'],3+Math.floor(t/.5));const m=(t%.5)/.5;icon(x,'collision',(g.fx+l.fx)/2,(g.fy+l.fy)/2,190*(1-m)+40,m,false,1-m)}}
 if(T>W[3]&&T<D-.35)for(let i=0;i<13;i++){const c=V.orden[i%V.orden.length],g=P[c]._,t=((T-W[3])*1.5+i*.137)%1;txt(x,'+1',g.fx+((i*53)%90)-45,g.fy-g.R*.9-t*150,58,{fill:'#7bff8a',sw:.28,al:clamp((1-t)*2)})}
 x.restore();
 // rotulo fijo
 const b0=1+.03*Math.sin(w(10));x.save();x.translate(505,0);x.scale(b0,b0);txt(x,'GUERRA DE SUSCRIPTORES',0,168,L.ajusta(x,'GUERRA DE SUSCRIPTORES',880,90),{sw:.24,rot:-.02});txt(x,'DÍA '+V.dia,0,285,150,{fill:YEL,sw:.22,rot:-.02});x.restore();
 // marcador del lider, abajo, hasta que llega el boton
 {const kl=back(seg(T,.5,.75))*(1-eo(seg(T,W[2][0]-.1,W[2][0]+.05)));if(kl>.01){const s=NOM[li]+' '+num(Math.round(P[li].n*cnt));x.save();x.translate(490,1500);x.scale(kl,kl);x.rotate(-.015+.01*Math.sin(T*9));rr(x,-400,-72+14,800,160,80,'rgba(10,6,30,.45)',null);rr(x,-400,-80,800,160,80,'#ffc928',INK,14);icon(x,'crown',-310,-4,150,.1*Math.sin(T*6));txt(x,s,62,4,L.ajusta(x,s,600,112),{sw:.2});x.restore()}}
 // boton
 const k=back(seg(T,W[2][0]-.05,W[2][0]+.22))*(1-eo(seg(T,D-.35,D-.15)));if(k>.01){const pu=T-W[2][0]-.55,ap=pu>0&&pu<.16?Math.sin(pu/.16*Math.PI):0,ya=pu>.1;x.save();x.translate(490,1500);x.scale(k*(1-.08*ap),k*(1-.08*ap));x.rotate(Math.sin(T*14)*.012);rr(x,-372,-84+14,744,168,84,'rgba(10,6,30,.45)',null);rr(x,-372,-84,744,168,84,ya?'#34b95a':'#ff3348',INK,14);const s=ya?'¡+1 PARA TU PAÍS!':'SUSCRÍBETE';txt(x,s,0,4,L.ajusta(x,s,640,104),{sw:.18});x.restore();L.chispas(x,490,1500,pu-.1,22,430);if(pu<1.2)icon(x,'backhand-index-pointing-up',720,1600+lerp(160,0,eo(seg(pu,-.35,0)))-ap*16,210*k,-.25)}}
