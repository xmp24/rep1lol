// utilidades de escena compartidas
import * as E from './eng.mjs';import * as F from './fondos.mjs';import {geoOrthographic,geoPath,geoDistance} from 'd3-geo';
const{c,W,H,cl,mix,ss,sm,pop,txt,ic,caja,TAU,S2,INK,YEL,GO,WG,hs,Path2D}=E;
// gestor de escenas: [idLinea,desfase,fn,tipo]  tipo distinto => transicion iris
export function escenas(T,L){const s=L.map(([k,d,f,o={}])=>({t:T.a(k)+d,f,o})).sort((a,b)=>a.t-b.t);
 return t=>{let i=0;while(i+1<s.length&&s[i+1].t<=t)i++;const q=s[i],d=(s[i+1]?.t??T.total)-q.t,u=t-q.t;const tr=i&&!(q.o.sin)?.34:0;
  if(u<tr){const p=s[i-1];c.save();p.f(t,t-p.t,q.t-p.t);c.restore();const z=sm(u/tr);c.save();if(q.o.lado){const X=W*(1-z)*(q.o.lado);c.beginPath();c.rect(q.o.lado>0?X:0,0,q.o.lado>0?W-X:W+X,H);c.clip();q.f(t,u,d);c.restore();c.fillStyle=YEL;c.fillRect((q.o.lado>0?X:W+X)-9,0,18,H)}else{const r=z*1180;c.beginPath();c.arc(W/2,H/2,r,0,TAU);c.clip();q.f(t,u,d);c.restore();c.strokeStyle=YEL;c.lineWidth=18*(1-z)+2;c.beginPath();c.arc(W/2,H/2,r,0,TAU);c.stroke()}}
  else{c.save();q.f(t,u,d);c.restore()}}}
export const titulo=(s,t,d,{y=250,z=150,g=GO,sub='',x=W/2,rot=0}={})=>{const k=pop(t,d,.3,.22);if(k<=0)return;let q=z;const w=E.an(s,z);const hu=titulo.hud&&y<340&&x==W/2;if(hu)x=W/2+262;const mw=hu?1290:1700;if(w>mw)q=z*mw/w;txt(s,x,y,q,{g,k,rot:rot+S2(t*2)*.012});if(sub)txt(sub,x,y+q*.72,q*.4,{k:pop(t-.18,d-.18)})};
export const ciudad=(M,n,lo,la,t,d=1e9,{col='#fff',dx=0,dy=-46,z=44,ico='round-pushpin'}={})=>{const k=pop(t,d);if(k<=0)return;const[x,y]=M.pl(lo,la);c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=5;c.beginPath();c.arc(x,y,11*k,0,TAU);c.fill();c.stroke();if(t<.8){c.strokeStyle=YEL;c.globalAlpha=1-t/.8;c.lineWidth=6;c.beginPath();c.arc(x,y,20+t*90,0,TAU);c.stroke();c.globalAlpha=1}txt(n,x+dx,y+dy,z,{k,f:col})};
// ---- globo
const G=E.J('data/globo.json').features.filter(f=>f.id!='KAS');for(const f of G){f.d=E.iso(f.id);f.P=f.geometry.coordinates.map(k=>{const r=k[0],n=r.length;let x=0,y=0,z=0;for(const[a,b]of r){const l=a*Math.PI/180,h=b*Math.PI/180;x+=Math.cos(h)*Math.cos(l);y+=Math.cos(h)*Math.sin(l);z+=Math.sin(h)}const m=Math.hypot(x,y,z)||1,ce=[Math.atan2(y,x)*180/Math.PI,Math.asin(z/m)*180/Math.PI];let R=0;for(const q of r)R=Math.max(R,geoDistance(q,ce));return{k,ce,R}})}
// solo los poligonos visibles: los pequenos junto al horizonte se descartan (d3 los invierte)
const visG=(f,lo,la)=>({type:'MultiPolygon',coordinates:f.P.filter(q=>q.R>.12||geoDistance(q.ce,[lo,la])<Math.PI/2-q.R-.02).map(q=>q.k)});
export class Globo{constructor(){this.p=geoOrthographic().clipAngle(90).precision(.4);this.col={}}
 colores(){this.col=E.J('assets/colores.json')}
 pon(cx,cy,r,lo,la,ro=0){this.p.translate([cx,cy]).scale(r).rotate([-lo,-la,ro]);this.r=r;this.cx=cx;this.cy=cy;this.lo=lo;this.la=la}
 pt(lo,la){return geoDistance([lo,la],[this.lo,this.la])<Math.PI/2*.985?this.p([lo,la]):null}
 dib(t,{frente=null,bandera='f_mx',caras=true,moods={},fuera=[],luz=0,rad=0}={}){const{cx,cy,r}=this,g=geoPath(this.p,c);
  const h=c.createRadialGradient(cx,cy,r*.96,cx,cy,r*1.16);h.addColorStop(0,'rgba(130,205,255,.75)');h.addColorStop(1,'rgba(130,205,255,0)');c.fillStyle=h;c.beginPath();c.arc(cx,cy,r*1.16,0,TAU);c.fill();
  const o=c.createRadialGradient(cx-r*.35,cy-r*.4,r*.1,cx,cy,r);o.addColorStop(0,'#5db7ea');o.addColorStop(.65,'#2b78b4');o.addColorStop(1,'#17487a');c.fillStyle=o;c.beginPath();c.arc(cx,cy,r,0,TAU);c.fill();
  for(const f of G){f.v=visG(f,this.lo,this.la);c.beginPath();g(f.v);c.fillStyle=this.col[f.id];c.fill();c.lineWidth=2;c.strokeStyle='rgba(16,26,44,.7)';c.stroke()}
  if(frente){c.save();c.beginPath();g(frente);c.save();c.clip();c.globalAlpha=.9;c.drawImage(E.img(bandera),cx-r*1.15,cy-r,r*2.3,r*2);c.globalAlpha=1;for(const f of G){c.beginPath();g(f.v);c.fillStyle='rgba(10,24,50,.13)';c.fill();c.lineWidth=1.6;c.strokeStyle='rgba(16,26,44,.42)';c.stroke()}c.restore();c.lineJoin='round';c.strokeStyle='rgba(255,226,90,.55)';c.lineWidth=20+4*S2(t*5);c.stroke();c.strokeStyle='#fff';c.lineWidth=6;c.stroke();c.restore()}
  c.save();c.beginPath();c.arc(cx,cy,r,0,TAU);c.clip();const s=c.createRadialGradient(cx-r*.4,cy-r*.45,r*.2,cx,cy,r*1.05);s.addColorStop(0,'rgba(255,255,255,.2)');s.addColorStop(.5,'rgba(255,255,255,0)');s.addColorStop(1,'rgba(4,12,40,.55)');c.fillStyle=s;c.fillRect(cx-r,cy-r,2*r,2*r);c.restore();c.lineWidth=5;c.strokeStyle=INK;c.beginPath();c.arc(cx,cy,r,0,TAU);c.stroke();
  if(caras)for(const[k,lo,la,q]of CG){if(fuera.includes(k))continue;const p=this.pt(lo,la);if(!p)continue;const z=Math.cos(geoDistance([lo,la],[this.lo,this.la]));if(z<.3)continue;const R=q*r*(.55+.45*z);const v=E.mov(k,t);E.cara(p[0]+v.x*R,p[1]+v.y*R,R,t,k,{m:moods[k]||'normal',rot:v.r*.6})}}
}
const CG=[['br',-52,-9,.13],['ar',-65,-36,.07],['us',-99,40,.14],['ca',-105,60,.13],['mx',-102,24,.07],['ru',95,63,.17],['cn',103,35,.13],['in',78,22,.09],['au',134,-25,.13],['dz',3,28,.09],['cd',23,-3,.08],['za',24,-30,.065],['sa',45,24,.075],['kz',67,48,.08],['es',-4,40,.045],['id',114,0,.05],['jp',138,37,.04],['gl',-42,73,.09],['co',-73,4,.05],['pe',-75,-10,.05],['mn',103,47,.05],['ir',54,32,.06],['eg',30,26,.05],['fr',2.5,47,.045],['ng',8,9.5,.05]];
// frente a D km desde un borde [lon,lat][] : poligono esferico por acimut (exacto a partir de D grande)
export function frenteDe(borde,lon0,lat0){const R=6371.0088,r=Math.PI/180;const v=(lo,la)=>[Math.cos(la*r)*Math.cos(lo*r),Math.cos(la*r)*S2(lo*r),S2(la*r)];const B=borde.map(p=>v(...p));const dist=(lo,la)=>{const q=v(lo,la);let m=-2;for(const b of B){const d=q[0]*b[0]+q[1]*b[1]+q[2]*b[2];if(d>m)m=d}return Math.acos(Math.min(1,m))*R};
 const dest=(az,d)=>{const f=lat0*r,l=lon0*r,e=d/R,la=Math.asin(S2(f)*Math.cos(e)+Math.cos(f)*S2(e)*Math.cos(az)),lo=l+Math.atan2(S2(az)*S2(e)*Math.cos(f),Math.cos(e)-S2(f)*S2(la));return[((lo/r+540)%360)-180,la/r]};
 const N=180,cache={};const uno=D=>{const o=[];for(let i=0;i<N;i++){const az=i/N*TAU;let a=D*.9,b=Math.min(D+2300,Math.PI*R*.9999);for(let k=0;k<12;k++){const m=(a+b)/2;dist(...dest(az,m))<D?a=m:b=m}o.push((a+b)/2)}return o};
 return D=>{const k=Math.round(D/40);cache[k]??=uno(k*40);const o=cache[k].map((x,i)=>dest(i/N*TAU,x));o.push(o[0]);return{type:'Polygon',coordinates:[o]}}}
