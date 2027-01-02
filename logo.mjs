import * as N from './nucleo.mjs';import './escena.mjs';import fs from 'fs';const{txt,bola,mapa}=N;
const O='/mnt/user-data/outputs/226_canal_nuevo/';fs.mkdirSync(O,{recursive:true});for(const b of['us','pt','fr','gb','de','es','it','mx','ca','jp','br'])await N.cargaBola(b);
const fondo=(x,c)=>{const g=x.createRadialGradient(500,470,60,500,500,720);g.addColorStop(0,c[0]);g.addColorStop(1,c[1]);x.fillStyle=g;x.fillRect(0,0,1000,1000);x.save();x.translate(500,520);x.fillStyle=c[2];for(let i=0;i<14;i++){x.rotate(Math.PI/7);x.beginPath();x.moveTo(0,0);x.lineTo(-95,-900);x.lineTo(95,-900);x.fill()}x.restore()};
const AM=['#ffe56a','#ffb21c','rgba(255,255,255,.2)'];
export const logo=(e,S,bg=AM,r=292)=>{const c=N.createCanvas(S,S),x=c.getContext('2d');x.scale(S/1000,S/1000);if(bg)fondo(x,bg);bola(x,{c:'us',x:500,y:618,r,e:'none',rot:-.07});x.save();x.translate(500,632);x.rotate(-.07);N.ojos(x,r*1.5,e);x.restore();return c};
if(process.argv[2]=='prueba'){const E=process.argv.slice(3),c=N.createCanvas(420*E.length,620),x=c.getContext('2d');x.fillStyle='#181818';x.fillRect(0,0,9999,999);E.forEach((e,i)=>{const l=logo(e,800);x.save();x.beginPath();x.arc(210+420*i,210,200,0,7);x.clip();x.drawImage(l,10+420*i,10,400,400);x.restore();x.save();x.beginPath();x.arc(120+420*i,500,40,0,7);x.clip();x.drawImage(l,80+420*i,460,80,80);x.restore();x.save();x.beginPath();x.arc(230+420*i,500,18,0,7);x.clip();x.drawImage(l,212+420*i,482,36,36);x.restore()});fs.writeFileSync('/dev/shm/lg/p.jpg',c.toBuffer('image/jpeg',92))}
else{fs.writeFileSync(O+'logo.png',logo(process.argv[2],1600).toBuffer('image/png'));fs.writeFileSync(O+'logo_sin_fondo.png',logo(process.argv[2],1600,null).toBuffer('image/png'));}
{const c=N.createCanvas(2560,1440),x=c.getContext('2d');const k=4/3;N.setBase([k,0,0,k,0,0]);x.save();x.scale(k,k);mapa(x,{x:-12,y:-43,z:21},{k:1});x.restore();const v=x.createRadialGradient(1280,720,420,1280,720,1500);v.addColorStop(0,'rgba(8,10,50,.12)');v.addColorStop(1,'rgba(8,6,40,.38)');x.fillStyle=v;x.fillRect(0,0,2560,1440);
 const b=(c,X,Y,r,e,o={})=>bola(x,{c,x:X,y:Y,r,e,...o});
 b('ca',118,800,98,'big');b('mx',342,812,100,'happy',{rot:.06});b('fr',2200,812,106,'angry',{rot:-.05});b('es',2425,800,98,'big');
 b('jp',500,1190,135,'big');b('br',850,1230,140,'happy');b('it',1710,1230,140,'angry');b('de',2060,1190,135,'flat');
 b('us',684,790,125,'smug',{rot:-.06});b('gb',1888,790,120,'angry',{rot:.05});
 txt(x,'WE BREAK',1280,590,142,{sw:.2});txt(x,'THE MAP',1280,735,158,{sw:.2,fill:'#ffb300'});txt(x,'ONE CRAZY "WHAT IF" AT A TIME',1280,868,45,{sw:.24});
 fs.writeFileSync(O+'banner.jpg',c.toBuffer('image/jpeg',93));
 const g=N.createCanvas(1280,1000),y=g.getContext('2d');y.drawImage(c,0,0,1280,720);y.strokeStyle='#f0f';y.lineWidth=2;y.strokeRect(253.5,254.5,773,211);y.strokeRect(0,254.5,1280,211);y.drawImage(c,507,508,1546,423,0,735,900,246);fs.writeFileSync('/dev/shm/lg/b.jpg',g.toBuffer('image/jpeg',90))}
