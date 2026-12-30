// Fondos dibujados a mano (SVG → PNG con transparencia). Lienzo lógico 1920x1080, salida a 1.5x
import sharp from 'sharp';import fs from 'fs';
const K='#1b1430',O=new URL('../public/f/',import.meta.url).pathname;
const h=i=>{let x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const S=(w,hh,b,defs='')=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${hh}" width="${w}" height="${hh}"><defs>${defs}</defs>${b}</svg>`;
const sal=async(n,svg,z=1.5,jpg)=>{const m=svg.match(/width="(\d+)" height="(\d+)"/);let q=sharp(Buffer.from(svg),{density:72*z,limitInputPixels:false}).resize(Math.round(m[1]*z),Math.round(m[2]*z));await (jpg?q.jpeg({quality:92}):q.png({compressionLevel:9})).toFile(O+n+(jpg?'.jpg':'.png'));console.log(n)};
const R=(x,y,w,hh,f,o={})=>`<rect x="${x}" y="${y}" width="${w}" height="${hh}" rx="${o.r||0}" fill="${f}" ${o.s===0?'':`stroke="${o.c||K}" stroke-width="${o.s||6}"`} ${o.o?`opacity="${o.o}"`:''} ${o.t?`transform="${o.t}"`:''}/>`;
const P=(d,f,s=6,o='')=>`<path d="${d}" fill="${f}" ${s?`stroke="${K}" stroke-width="${s}" stroke-linejoin="round" stroke-linecap="round"`:''} ${o}/>`;
const L=(d,c,s,o='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${s}" stroke-linecap="round" stroke-linejoin="round" ${o}/>`;
const C=(x,y,r,f,s=6,o='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${s?`stroke="${K}" stroke-width="${s}"`:''} ${o}/>`;
const lg=(id,a,b,v=1)=>`<linearGradient id="${id}" x1="0" y1="0" x2="${v?0:1}" y2="${v?1:0}"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
// ---------- piezas
const cactus=(x,y,s,c='#3f8f5a',c2='#2f6f49')=>`<g transform="translate(${x},${y}) scale(${s})">${P('M-22,0 V-190 Q-22,-222 0,-222 Q22,-222 22,-190 V0 Z',c)}${P('M-22,-70 H-52 Q-78,-70 -78,-96 V-140 Q-78,-158 -61,-158 Q-44,-158 -44,-140 V-106 H-22 Z',c)}${P('M22,-100 H48 Q76,-100 76,-126 V-170 Q76,-188 59,-188 Q42,-188 42,-170 V-136 H22 Z',c)}${L('M-6,-200 V-10 M10,-195 V-10 M-62,-140 V-100 M60,-170 V-128',c2,5)}${C(0,-226,11,'#ff6f91',4)}</g>`;
const roca=(x,y,s,c='#b9735a')=>`<g transform="translate(${x},${y}) scale(${s})">${P('M-70,0 Q-76,-40 -38,-52 Q-10,-84 28,-62 Q72,-50 70,0 Z',c)}${L('M-30,-38 Q-10,-56 14,-46','#ffffff',5,'opacity=".25"')}</g>`;
const mata=(x,y,s,c='#5b9a4f')=>`<g transform="translate(${x},${y}) scale(${s})">${P('M0,0 Q-40,-10 -46,-52 Q-20,-44 -12,-24 Q-14,-62 2,-80 Q16,-58 12,-24 Q24,-46 48,-50 Q40,-8 0,0 Z',c,5)}</g>`;
const papel=(x0,x1,y,n,cae=46)=>{const CO=['#ff4f79','#ffc53d','#35c5a4','#4aa8ff','#b06bff','#ff8a3d'];let s=L(`M${x0},${y} Q${(x0+x1)/2},${y+cae*2} ${x1},${y}`,K,4);for(let i=0;i<n;i++){const t=(i+.5)/n,x=x0+(x1-x0)*t,yy=y+cae*4*t*(1-t),w=(x1-x0)/n*.42;s+=`<g transform="translate(${x},${yy}) rotate(${(t-.5)*-10})">${P(`M${-w},0 H${w} V${w*1.5} L${w*.66},${w*1.25} L${w*.33},${w*1.5} L0,${w*1.25} L${-w*.33},${w*1.5} L${-w*.66},${w*1.25} L${-w},${w*1.5} Z`,CO[i%6],4)}${C(0,w*.6,w*.26,'#fff',0,'opacity=".55"')}${C(-w*.55,w*.35,w*.12,'#fff',0,'opacity=".55"')}${C(w*.55,w*.35,w*.12,'#fff',0,'opacity=".55"')}</g>`}return s};
const madera=(x,y,w,hh,c,c2,paso=60)=>{let s=R(x,y,w,hh,c);for(let i=paso;i<w;i+=paso)s+=L(`M${x+i},${y+4} V${y+hh-4}`,c2,4);return s};
// ---------- vagón exterior (reutilizable): 0,0 = esquina sup izq del techo; ancho w
const vagonExt=(w,{puerta=-1,vent=4,col='#1f7a5c',col2='#155c45',abierta=0}={})=>{let s='';
 s+=P(`M10,70 Q14,14 70,10 H${w-70} Q${w-14},14 ${w-10},70 Z`,'#e8b04a');s+=L(`M50,36 H${w-50}`,'#fff',7,'opacity=".35"');s+=R(0,64,w,26,'#c98a2e',{r:8});
 s+=R(14,88,w-28,330,col,{r:6});s+=R(14,300,w-28,26,'#e8b04a');s+=R(14,330,w-28,88,col2);for(let x=60;x<w-40;x+=70)s+=C(x,374,7,'#e8b04a',3);
 const sl=(w-60)/vent;for(let i=0;i<vent;i++){const x=30+i*sl+sl*.12,ww=sl*.76;if(i==puerta){s+=R(x-6,104,ww+12,314,'#e8b04a',{r:14});s+=R(x+8,120,ww-16,298,abierta?'url(#cal)':'#a8622f',{r:8});if(!abierta){s+=R(x+24,140,ww-48,120,'url(#vid)',{r:8});s+=C(x+ww-34,300,9,'#ffd76a',4)}else{s+=R(x-58,118,60,300,'#a8622f',{r:6});s+=R(x-46,140,36,110,'url(#vid)',{r:6,s:5})}}else{s+=R(x,120,ww,150,'#e8b04a',{r:16});s+=R(x+12,132,ww-24,126,'url(#vid)',{r:10});s+=L(`M${x+30},${150+90} L${x+70},148`,'#fff',9,'opacity=".35"')}}
 s+=R(-6,414,w+12,26,'#3b3350',{r:6});return s};
const DV=lg('vid','#ffe9a8','#ffbf5e')+lg('cal','#fff0b8','#ffb347');
const rueda=(x,y,r)=>`${C(x,y,r,'#3b3350',7)}${C(x,y,r*.68,'#6a6088',4)}${C(x,y,r*.2,'#e8b04a',4)}`;
// ================= PAISAJE en capas repetibles (ancho 2400)
const T=2400;
{let s='';const mk=(y,a,c,sd,n)=>{let d=`M-30,730 V${y} H0`;const p=[];for(let i=0;i<=n;i++)p.push([i*T/n,y-(i%n==0?0:h(sd+i)*a)]);for(let i=1;i<=n;i++){const[x0,y0]=p[i-1],[x1,y1]=p[i];const m=(x0+x1)/2;d+=` L${m-40},${Math.min(y0,y1)-a*.5*h(sd+i*7)} L${m+50},${Math.min(y0,y1)-a*.45*h(sd+i*7)} L${x1},${y1}`}return P(d+` H${T+30} V730 Z`,c,6)};
 s=mk(330,190,'#8d6bb0',3,7);await sal('lejos',S(T,700,s),1.2);
 s=mk(420,150,'#b0668f',31,9);for(let i=0;i<26;i++)s+=L(`M${h(i)*T},${470+h(i*3)*150} q30,-14 60,4`,'#8d4c78',5,'opacity=".6"');await sal('medio',S(T,700,s),1.2);
 s=P(`M-30,330 V96 H0 Q300,60 600,92 T1200,88 T1800,92 T2400,96 H2430 V330 Z`,'#e0985e',6);for(let i=0;i<30;i++)s+=L(`M${h(i*5)*T},${130+h(i*2)*140} h${30+h(i)*60}`,'#c67c46',6);
 let q='';for(let i=0;i<9;i++)q+=cactus(130+i*265+h(i)*80,170+h(i*4)*40,.6+h(i*9)*.45);for(let i=0;i<8;i++)q+=roca(60+i*300+h(i*8)*90,190+h(i)*50,.6+h(i*3)*.4)+mata(230+i*290,200+h(i*6)*50,.7);
 await sal('cerca',S(T,300,`<g transform="translate(0,0)">${s}${q.replace(/translate\((\d+\.?\d*),(\d+\.?\d*)\)/g,(m,a,b)=>`translate(${a},${b})`)}</g>`).replace('viewBox="0 0 2400 300"','viewBox="0 -160 2400 460"').replace('height="300"','height="460"'),1.2)}
// ================= VAGÓN INTERIOR (ventanas recortadas)
{const V=[[150,170],[600,170],[1050,170],[1500,170]],vw=330,vh=300;let d=lg('pa','#b9703c','#8f4f2a')+lg('te','#5a2f22','#7c4129')+lg('al','#a8233f','#7c1734');
 const hueco=V.map(([x,y])=>`M${x+34},${y} H${x+vw-34} Q${x+vw},${y} ${x+vw},${y+34} V${y+vh} H${x} V${y+34} Q${x},${y} ${x+34},${y} Z`).join(' ');
 let s=`<path fill-rule="evenodd" d="M-300,-200 H2220 V760 H-300 Z ${hueco}" fill="url(#pa)"/>`;for(let x=-300;x<2220;x+=75){if(!V.some(([a])=>x>a-10&&x<a+vw+10))s+=L(`M${x},110 V600`,'#8a4b28',4,'opacity=".6"')}
 s+=P('M-300,-200 H2220 V96 H-300 Z','url(#te)');for(let x=-280;x<2220;x+=250)s+=P(`M${x},-200 Q${x+20},40 ${x+60},96 H${x+100} Q${x+60},40 ${x+40},-200 Z`,'#93532f',5);
 s+=R(-300,96,2520,22,'#e0a13c');
 // portaequipajes
 s+=L('M-300,128 H2220','#e0a13c',10);const ma=[['#3a7fb8',80,110,64],['#c0474f',250,84,56],['#6c9a4a',470,130,62],['#d08a35',700,90,70],['#7a57b5',930,120,56],['#3a9a8c',1190,100,66],['#b5503f',1400,140,58],['#4a6fc0',1660,96,70],['#c98b3a',1800,110,52]];
 for(const[c,x,w,hh]of ma){s+=R(x,120-hh,w,hh,c,{r:12});s+=L(`M${x+w*.35},${120-hh} q${w*.15},-20 ${w*.3},0`,K,7);s+=L(`M${x+16},${122-hh} v${hh-8} M${x+w-16},${122-hh} v${hh-8}`,'#fff',5,'opacity=".35"')}
 // marcos y cortinas
 for(const[x,y]of V){const f=`M${x+34},${y} H${x+vw-34} Q${x+vw},${y} ${x+vw},${y+34} V${y+vh} H${x} V${y+34} Q${x},${y} ${x+34},${y} Z`;s+=`<path d="${f}" fill="none" stroke="${K}" stroke-width="34"/><path d="${f}" fill="none" stroke="#e0a13c" stroke-width="22"/>`;s+=L(`M${x+vw/2},${y+8} V${y+vh}`,K,16)+L(`M${x+vw/2},${y+8} V${y+vh}`,'#e0a13c',8);s+=R(x-26,y+vh,vw+52,24,'#c98a2e',{r:8});
  for(const m of[0,1]){const cx=m?x+vw+6:x-6,g=m?-1:1;s+=P(`M${cx-g*18},${y-14} H${cx+g*92} Q${cx+g*70},${y+110} ${cx+g*14},${y+168} L${cx+g*22},${y+vh+6} H${cx-g*18} Z`,'#c22f52',6);s+=L(`M${cx+g*20},${y} Q${cx+g*22},${y+100} ${cx},${y+160} M${cx+g*55},${y} Q${cx+g*50},${y+90} ${cx+g*10},${y+160}`,'#8f1f3d',5);s+=P(`M${cx-g*20},${y+158} L${cx+g*24},${y+166} L${cx+g*24},${y+184} L${cx-g*20},${y+178} Z`,'#ffd05a',4)}
  s+=L(`M${x-44},${y-16} H${x+vw+44}`,K,16)+L(`M${x-44},${y-16} H${x+vw+44}`,'#ffd05a',8)}
 // lámparas
 for(const x of[90,540,990,1440,1890]){s+=R(x-10,300,20,60,'#c98a2e',{r:6});s+=P(`M${x-34},300 L${x-22},244 H${x+22} L${x+34},300 Z`,'#ffe7a0',6)}
 // zócalo y bancos
 s+=R(-300,560,2520,200,'#6e3a22');for(let x=-280;x<2200;x+=140)s+=R(x,584,110,110,'#84472a',{r:8,s:5});
 for(const x of[-140,310,760,1210,1660]){s+=R(x,470,380,190,'#1f8a63',{r:34});s+=R(x+20,490,340,120,'#28a376',{r:24,s:0});for(let i=0;i<4;i++)for(let j=0;j<2;j++)s+=C(x+62+i*85,520+j*50,6,'#146a4a',0);s+=R(x-14,600,408,70,'#176f50',{r:22});s+=R(x-26,560,34,150,'#c98a2e',{r:14});s+=R(x+372,560,34,150,'#c98a2e',{r:14})}
 // suelo
 s+=P('M-300,716 H2220 V1300 H-300 Z','url(#al)');s+=L('M-300,752 H2220','#ffd05a',8)+L('M-300,772 H2220','#ffd05a',4);for(let i=0;i<14;i++)s+=`<path d="M${-220+i*180},900 l46,-34 l46,34 l-46,34 Z" fill="none" stroke="#d4556f" stroke-width="7" opacity=".55"/><path d="M${-130+i*180},1010 l46,-34 l46,34 l-46,34 Z" fill="none" stroke="#d4556f" stroke-width="7" opacity=".45"/>`;
 await sal('vagon',S(1920,1080,s,d).replace('viewBox="0 0 1920 1080"','viewBox="-160 -90 2240 1260"').replace('width="1920" height="1080"','width="2240" height="1260"'))}
// ================= TÚNELES
{const MO='M-200,700 L-160,330 L-20,250 L60,120 L240,40 L330,-60 L620,-120 L800,-40 L960,-110 L1180,-150 L1420,-60 L1600,30 L1760,90 L1880,240 L2060,320 L2120,700 Z';let d=`<clipPath id="mc"><path d="${MO}"/></clipPath>`+lg('mo','#c98262','#8d4f56')+lg('ar','#efb67a','#d08a52')+DV,s='';
 s+=P('M-200,700 L-160,330 L-20,250 L60,120 L240,40 L330,-60 L620,-120 L800,-40 L960,-110 L1180,-150 L1420,-60 L1600,30 L1760,90 L1880,240 L2060,320 L2120,700 Z','url(#mo)',8);
 s+='<g clip-path="url(#mc)">';for(let i=0;i<46;i++){const x=-60+h(i*3)*2040,y=30+h(i*11)*560,w=60+h(i)*110;s+=P(`M${x},${y} l${w*.5},${-26-h(i*5)*26} l${w*.6},${16} l${w*.1},${40} l${-w*.7},${18} Z`,i%2?'#b9735c':'#a8635a',5,'opacity=".75"')}
 for(let i=0;i<26;i++){const x=h(i*17)*1900,y=20+h(i*7)*560;s+=L(`M${x},${y} l${20+h(i)*30},${40+h(i*2)*50} l${-14},${30}`,'#7c424c',5,'opacity=".7"')}
 s+='</g>';s+=P('M-200,668 Q400,640 960,662 T2120,664 V1300 H-200 Z','url(#ar)',8);
 for(let i=0;i<60;i++)s+=L(`M${-100+h(i*13)*2100},${710+h(i*5)*480} h${20+h(i)*60}`,'#c07a45',6,'opacity=".7"');
 for(const[x,c,c2]of[[500,'#e63e4d','#a3222f'],[1420,'#2f80f0','#1c50a6']]){
  // vías
  s+=P(`M${x-120},670 L${x-330},1300 H${x+330} L${x+120},670 Z`,'#b98259',0,'opacity=".6"');for(let i=0;i<9;i++){const t=i/9,k=t*t,y=684+k*560,w=130+k*250;s+=R(x-w,y,w*2,14+k*26,'#6e4630',{r:4,s:5})}s+=L(`M${x-76},672 L${x-215},1300 M${x+76},672 L${x+215},1300`,K,20)+L(`M${x-76},672 L${x-215},1300 M${x+76},672 L${x+215},1300`,'#b9b4cf',10);
  // boca
  s+=P(`M${x-215},680 V480 A215,215 0 0 1 ${x+215},480 V680 Z`,c,9);for(let i=0;i<=10;i++){const a=Math.PI+i/10*Math.PI;s+=L(`M${x+Math.cos(a)*160},${480+Math.sin(a)*160} L${x+Math.cos(a)*212},${480+Math.sin(a)*212}`,c2,7)}for(const g of[-1,1])for(const y of[530,585,640])s+=L(`M${x+g*160},${y} H${x+g*212}`,c2,7);
  s+=P(`M${x-160},684 V480 A160,160 0 0 1 ${x+160},480 V684 Z`,'#0f0a20',8);s+=P(`M${x-128},684 V488 A128,128 0 0 1 ${x+128},488 V684 Z`,'#1d1538',0);
  // cartel
  s+=R(x-250,150,28,120,'#8a5530',{r:4})+R(x+222,150,28,120,'#8a5530',{r:4});s+=R(x-290,116,580,122,'#c98a50',{r:14,s:8});s+=L(`M${x-270},158 H${x+270} M${x-270},198 H${x+270}`,'#a86c38',4,'opacity=".6"');s+=R(x-272,132,544,90,'#fff4d8',{r:10,s:5});for(const g of[-1,1])s+=C(x+g*278,130,6,K,0)+C(x+g*278,224,6,K,0);
  for(const g of[-1,1]){s+=L(`M${x+g*250},400 V440`,K,6);s+=P(`M${x+g*250-20},440 h40 l8,46 h-56 Z`,'#ffe08a',6);s+=R(x+g*250-26,430,52,12,c2,{r:4,s:5})}}
 s+=cactus(130,720,1.05)+cactus(1800,730,1.1)+cactus(960,690,.8)+roca(870,700,.7)+roca(1060,705,.9)+mata(1110,712,.8)+roca(1680,740,.7)+mata(230,742,.9)+mata(790,712,.7);
 await sal('tuneles',S(1920,1080,s,d).replace('viewBox="0 0 1920 1080"','viewBox="-160 -90 2240 1260"').replace('width="1920" height="1080"','width="2240" height="1260"'))}
// ================= INTERIOR DE TÚNEL (repetible 1600)
{const W=1600;let s=R(-10,-10,W+20,1100,'#4a3560',{s:0});for(let j=0;j<13;j++)for(let i=-1;i<13;i++){const x=i*133.33+(j%2)*66.66,y=j*62;s+=R(x+4,y+4,125,54,['#5c4274','#64497e','#553c6c','#6b4f86'][(i*7+j*3+70)%4],{r:8,s:0})}
 for(const x of[0,800]){s+=P(`M${x+350},-10 V820 H${x+450} V-10 Z`,'#7d5c9a',7);for(let y=20;y<800;y+=90)s+=L(`M${x+352},${y} H${x+448}`,'#5f4478',6);s+=L(`M${x+800-0},-10 V150`,K,0);s+=L(`M${x+700},-10 V150`,K,8);s+=P(`M${x+650},206 Q${x+650},150 ${x+700},150 Q${x+750},150 ${x+750},206 Z`,'#2f8f78',7);s+=C(x+700,214,22,'#fff0b0',6)}
 s+=R(-10,800,W+20,300,'#3a2a4e',{s:0});s+=L(`M-10,800 H${W+10}`,K,9);for(let i=0;i<16;i++)s+=R(i*100+18,900,56,70,'#7a4f38',{r:5,s:6});s+=L(`M-10,896 H${W+10}`,K,26)+L(`M-10,894 H${W+10}`,'#c4bfda',13);s+=L(`M-10,980 H${W+10}`,K,30)+L(`M-10,978 H${W+10}`,'#d6d1ea',15);
 await sal('tunelint',S(W,1080,s),1.25,1)}
// ================= ANDÉN (vagón a la derecha con puerta abierta)
const anden=async(n,fiesta)=>{let d=DV+lg('su','#d9a58a','#a86f74')+lg('ca','#f6c98a','#e09a62'),s='';
 // edificio
 s+=R(-220,170,620,520,'url(#ca)',{r:0,s:8});s+=P('M-260,180 L-240,96 H420 L450,180 Z','#c2473f',8);for(let x=-230;x<430;x+=44)s+=L(`M${x+8},102 L${x},176`,'#94302e',5);s+=R(-260,176,716,20,'#8a3a30',{r:4});
 s+=R(60,330,170,360,'#8a5230',{r:12,s:8});s+=R(80,354,130,120,'url(#vid)',{r:10});s+=C(208,540,9,'#ffd76a',4);s+=R(-110,330,130,150,'#fff0c8',{r:10,s:8});s+=R(-98,342,106,126,'url(#vid)',{r:6,s:4});s+=L('M-45,342 V468 M-98,404 H8',K,6);s+=R(270,330,110,130,'#fff0c8',{r:10,s:8});s+=R(281,341,88,108,'url(#vid)',{r:6,s:4});
 for(const x of[-110,270]){s+=R(x-8,480-(x>0?20:0),x>0?126:146,30,'#b5613a',{r:6});for(let i=0;i<5;i++)s+=C(x+12+i*24,474-(x>0?20:0),14,['#ff5f8a','#ffd05a','#ff8a3d'][i%3],4)}
 // reloj de estación
 s+=L('M560,690 V250',K,26)+L('M560,690 V250','#2f8f78',14);s+=C(560,196,82,'#2f8f78',9)+C(560,196,62,'#fffaf0',6);for(let i=0;i<12;i++){const a=i*Math.PI/6;s+=L(`M${560+Math.cos(a)*50},${196+Math.sin(a)*50} L${560+Math.cos(a)*57},${196+Math.sin(a)*57}`,K,i%3?4:8)}
 // tren
 s+=`<g transform="translate(1010,${230})">${vagonExt(980,{puerta:1,abierta:1,vent:4})}</g>`;s+=R(990,690,1200,30,'#2a2140',{s:0});for(const x of[1110,1220,1760,1870])s+=rueda(x,686,38);
 // andén
 s+=P('M-300,690 H980 L1010,716 H2220 V1300 H-300 Z','url(#su)',8);s+=L('M-300,742 H2220',K,26)+L('M-300,742 H2220','#ffd05a',14,'stroke-dasharray="60 26"');for(let j=0;j<5;j++){const y=790+j*j*22+j*40;s+=L(`M-300,${y} H2220`,'#8a5561',5,'opacity=".7"');for(let i=0;i<14;i++)s+=L(`M${-300+i*190+(j%2)*95},${y} l${(i-7)*3},${40+j*44}`,'#8a5561',5,'opacity=".7"')}
 // farolas y papel picado
 for(const x of[760]){s+=L(`M${x},716 V240`,K,22)+L(`M${x},716 V240`,'#3b3350',11);s+=P(`M${x-40},240 L${x-26},176 H${x+26} L${x+40},240 Z`,'#ffe7a0',7);s+=P(`M${x-48},176 L${x},140 L${x+48},176 Z`,'#3b3350',7)}
 s+=papel(-180,560,92,12,40)+papel(560,1240,92,11,46)+papel(1240,2080,92,13,40);
 if(fiesta){for(let i=0;i<15;i++){const x=[-60,20,-20,690,740,840,800,940,1000,1960,2010,1900][i%12],y=430+h(i*3)*120-(i>8?160:0),c=['#ff4f79','#ffc53d','#35c5a4','#4aa8ff','#b06bff'][i%5];s+=L(`M${x},${y+50} q10,60 -6,150`,K,3);s+=`<ellipse cx="${x}" cy="${y}" rx="40" ry="50" fill="${c}" stroke="${K}" stroke-width="6"/><ellipse cx="${x-13}" cy="${y-18}" rx="8" ry="14" fill="#fff" opacity=".6"/>`}}
 s+=cactus(690,700,.6)+`<g transform="translate(900,700)">${R(-60,-70,120,70,'#a8622f',{r:6})}${R(-46,-120,92,52,'#3a7fb8',{r:8})}${L('M-16,-120 q16,-20 32,0',K,6)}</g>`;
 await sal(n,S(1920,1080,s,d).replace('viewBox="0 0 1920 1080"','viewBox="-160 -90 2240 1260"').replace('width="1920" height="1080"','width="2240" height="1260"'))};
await anden('anden',0);await anden('andenfiesta',1);
// ================= BANCO en el extremo del andén
{let d=lg('su','#7f78b0','#4e477e'),s='';s+=P('M-300,700 H2220 V1300 H-300 Z','url(#su)',8);s+=L('M-300,742 H2220',K,24)+L('M-300,742 H2220','#ffd05a',12,'stroke-dasharray="60 26"');for(let j=0;j<5;j++){const y=790+j*j*22+j*40;s+=L(`M-300,${y} H2220`,'#3d3768',5);for(let i=0;i<14;i++)s+=L(`M${-300+i*190+(j%2)*95},${y} l${(i-7)*3},${40+j*44}`,'#3d3768',5)}
 for(let x=-280;x<2220;x+=120)s+=R(x,560,26,150,'#8a5a3a',{r:6});s+=R(-300,590,2520,24,'#a8703f',{r:6})+R(-300,650,2520,24,'#a8703f',{r:6});
 s+=L('M1390,760 V190 Q1390,130 1330,130 H1290',K,28)+L('M1390,760 V190 Q1390,130 1330,130 H1290','#3b3350',15);s+=P('M1240,186 L1258,130 H1322 L1340,186 Z','#2f8f78',7);s+=P('M1254,186 H1326 Q1322,214 1290,216 Q1258,214 1254,186 Z','#fff0b0',6);
 for(const x of[700,1220]){s+=P(`M${x-14},640 L${x-26},900 H${x+4} L${x+10},780 H${x+40} L${x+52},900 H${x+80} L${x+58},640 Z`,'#3b3350',7)}for(let i=0;i<3;i++)s+=R(610,560+i*52,770,38,['#c98a50','#b97a42','#c98a50'][i],{r:12,s:7});s+=R(596,730,798,40,'#d69a5e',{r:12,s:7});s+=R(604,766,782,26,'#a86c38',{r:10,s:7});
 s+=cactus(190,716,1)+cactus(1740,720,1.15)+roca(330,722,.7)+mata(1620,726,.9);
 await sal('banco',S(1920,1080,s,d).replace('viewBox="0 0 1920 1080"','viewBox="-160 -90 2240 1260"').replace('width="1920" height="1080"','width="2240" height="1260"'))}
// ================= TREN (vagón, locomotora sin ruedas) y vagoneta
await sal('wagon',S(760,470,`<g transform="translate(10,10)">${vagonExt(740,{vent:4})}</g>`,DV),1.3);
{let d=DV+lg('cu','#2a9470','#155c45'),s='';// locomotora mirando a la derecha, 1000x560
 s+=R(20,110,250,340,'#1f7a5c',{r:10,s:8});s+=P('M0,114 Q10,70 60,66 H250 Q290,70 292,114 Z','#e8b04a',8);s+=R(58,150,150,130,'#e8b04a',{r:14});s+=R(72,164,122,102,'url(#vid)',{r:8});s+=R(20,360,250,24,'#e8b04a');
 s+=R(262,230,520,190,'url(#cu)',{r:16,s:8});s+=L('M280,262 H770','#fff',12,'opacity=".25"');for(const x of[360,500,640])s+=R(x,226,24,198,'#e8b04a',{r:6});s+=P('M380,232 Q380,170 420,170 Q460,170 460,232 Z','#e8b04a',7);s+=P('M520,232 Q520,186 552,186 Q584,186 584,232 Z','#c98a2e',7);
 s+=P('M660,232 L648,110 H748 L736,232 Z','#3b3350',8);s+=P('M630,112 L646,70 H750 L766,112 Z','#e8b04a',8);
 s+=P('M770,222 Q836,230 836,325 Q836,420 770,428 Z','#3b3350',8);s+=C(800,325,66,'#e8b04a',8)+C(800,325,42,'#fff4c0',7);s+=C(838,236,30,'#ffe08a',7);
 s+=R(20,420,800,34,'#3b3350',{r:8,s:7});s+=P('M812,440 L930,520 H770 L760,452 Z','#c2473f',8);s+=L('M800,460 L800,512 M832,470 L850,512 M860,480 L890,512','#8e2f2c',7);
 await sal('loco',S(960,560,s,d),1.3)}
{let s=R(20,60,560,44,'#c98a50',{r:12,s:8})+L('M40,82 H560','#a86c38',5)+R(60,100,480,26,'#3b3350',{r:8,s:7});await sal('vagoneta',S(600,140,s),1.4)}
