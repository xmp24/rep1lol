import re
def ed(f,L):
    s=open('copia3/'+f).read()
    for a,b in L:
        n=s.count(a)
        if n<1:print('NO',f,a[:90]);continue
        s=s.replace(a,b)
    open(f,'w').write(s)
ed('cara.mjs',[("ov();x.lineWidth=lw;x.strokeStyle=INK;x.stroke()}","ov();x.lineWidth=lw;x.strokeStyle=INK;x.stroke()}"),
# halo claro alrededor de cada ojo: se lee sobre cualquier bandera
("  else{ov();x.fillStyle='#fff';x.fill();","  else{ov();x.lineWidth=(o.fino?.17:.12)*R;x.strokeStyle='rgba(255,255,255,.92)';x.stroke();ov();x.fillStyle='#fff';x.fill();")])
S=[("const K={FO,hab,LT,esc:1};","const K={FO,hab,LT,esc:1};\n/** encuadre de primer plano sin bolas cortadas: cada vecina entra entera o no sale */\nconst ENC={};const encuadra=(s,sp,mudo,key)=>ENC[key]??=(()=>{const[sx,r]=s.p[sp],ot=Object.entries(s.p).filter(([k])=>k!=sp).map(([,v])=>v);let m=null,mc=1e9;const obj=clamp(232/r,1.15,1.62);for(let z=1.04;z<=(s.id=='t2'?1.3:1.72);z+=.03)for(let X=300;X<=1620;X+=12){const h=960/z,h2=960/(z*1.08);if(X-h<0||X+h>1920)continue;const M=1.52;if(sx-r*M<X-h2||sx+r*M+(mudo?430:0)>X+h2)continue;let ok=1,n=0;for(const[a,b]of ot){const d=(a-b*M>=X-h2&&a+b*M<=X+h2),f=(a+b*M<=X-h||a-b*M>=X+h);if(!d&&!f){ok=0;break}if(d)n++}if(!ok)continue;const c=Math.abs(z-obj)*(z>obj?1.3:2.2)+Math.abs(sx-X)*z/960*.55;if(c<mc){mc=c;m=[z,X]}}return m||[1.04,960]})();"),
("z=clamp(232/s0[1],1.15,1.62);X=s0[0]+(960-s0[0])*.34;","[z,X]=encuadra(s,sp,A.some(a=>a.g=='mudo'),s.id+sp+(A.some(a=>a.g=='mudo')?'m':''));"),
# vida: saltitos, balanceo y golpe al empezar a hablar
("y:SU-R*.95-h*R*pe[2]-Math.max(0,Math.sin(T*2.2*pe[1]+ph))*R*.02+(1-e0)*0,","y:SU-R*.95-h*R*pe[2]-Math.max(0,Math.sin(T*2.2*pe[1]+ph))*R*.03-salta(k,T,ph,pe,s)*R*.2-(k==sp?Math.sin(seg(tv,0,.26)*3.1416)*R*.13:0),"),
("rot:Math.sin(T*pe[1]+ph)*pe[0]","rot:Math.sin(T*pe[1]+ph)*pe[0]*1.7+(k!=sp&&s.p[sp]?Math.sign(s.p[sp][0]-X)*.045*eo(seg(t,.1,.4)):0)"),
("const ENT={};","const ENT={};\nconst salta=(k,T,ph,pe,s)=>{const P=3.1/Math.max(.7,pe[1]*.7),u=((T+ph*.9)%P)/.34;return u<1&&!['va','gb'].includes(k)?Math.sin(u*3.1416):u<1?Math.sin(u*3.1416)*.45:0};\nconst REA={shock:'look',furious:'shock',angry:'shock',scared:'scared',cry:'sad',laugh:'happy',love:'happy',cold:'look'};"),
("seq:k==sp?[l.f]:","seq:k==sp?[l.f]:REA[l.f]&&k!='gb'&&l.c!='N'?[prevF[k]=='squash'?'sad':prevF[k]||VEC[k]||'neutral',REA[l.f]]:"),
# camara con algo de mano
("let sh=0;if(A.some","X=clamp(X+Math.sin(T*.9)*5,960/z,1920-960/z);Y=clamp(Y+Math.cos(T*.7)*4,540/z,1080-540/z);let sh=0;if(A.some"),
# velo bajo los letreros en los planos de planeta
("if(s.k=='mundo')pintaMundo(x,Zs[s.id],T,esc,K);","if(s.k=='mundo'){pintaMundo(x,Zs[s.id],T,esc,K);x.setTransform(esc,0,0,esc,0,0);const g=x.createLinearGradient(0,890,0,1080);g.addColorStop(0,'rgba(10,6,34,0)');g.addColorStop(.45,'rgba(10,6,34,.62)');g.addColorStop(1,'rgba(10,6,34,.8)');x.fillStyle=g;x.fillRect(0,890,1920,190)}"),
("{sw:.25,rot:gr?-.02:0}","{sw:.3,rot:gr?-.02:0}")]
S+=[("SU-s0[1]*.95)+s0[1]*.5-100}","SU-s0[1]*.95)+s0[1]*.5-100;const f_=A.some(a=>a.g=='paraguas')?4.4:3.3,rm=Math.max(s0[1],...Object.values(s.p).filter(v=>Math.abs(v[0]-X)<960/z).map(v=>v[1])),sb=A.some(a=>a.g=='buceo')?300:0;Y=Math.min(Y,SU-sb-f_*rm+540/(z*1.08))}")]
ed('escena.mjs',S)
ed('gags.mjs',[("sombrilla(x,250,SU+10","sombrilla(x,925,SU+4"),("b.y-=Math.sin(u*3.14159)*430","b.y-=Math.sin(u*3.14159)*375"),("sombrilla(x,1200,SU+20","sombrilla(x,722,SU+20"),("rgba(4,24,60,.30)","rgba(4,24,60,.10)"),
("f1(x,C){if(C.arg=='1')return;const k=C.arg=='2'","f1(x,C){if(C.arg!='2'&&C.arg!='3')return;const k=C.arg=='2'"),("L=C.V.in.x+300;","L=C.V.in.x-345;"),("x.moveTo(X,SU-340-h+150)","x.moveTo(X+5,SU-340-h+150)"),
("x.scale(.86,.86);x.translate(0,-34);","x.scale(.8,.8);x.translate(0,-16);")])
M=[("COL=1530","COL=1490"),("z,w/(x.measureText(s).width+20)*100)","z,w/(x.measureText(s).width+45)*100)"),
("tam,700)","tam,640)"),("cabe(x,ms,62,660)","cabe(x,ms,62,620)"),("cabe(x,n,190,700)","cabe(x,n,190,640)"),("cabe(x,s_,104,680)","cabe(x,s_,104,630)"),("150,700)","150,630)"),("110,700)","110,630)"),
("s:e.f=='record'?'COUNTRIES. NEW RECORD!'","s:e.f=='record'?'NEW RECORD!'"),
# salidas limpias: encoger, nunca apagarse
("x.save();x.globalAlpha=1-o_;const tam=","x.save();x.translate(COL,420);x.scale(1-o_*o_,1-o_*o_);x.translate(-COL,-420);if(o_>.95){x.restore();continue}const tam="),
("x.save();x.globalAlpha=1-o_;let mt=","x.save();x.translate(COL,420);x.scale(Math.max(.01,1-o_*o_),Math.max(.01,1-o_*o_));x.translate(-COL,-420);let mt="),
("x.save();x.globalAlpha=1-o_;const n=ti","x.save();x.translate(COL,470);x.scale(Math.max(.01,1-o_*o_),Math.max(.01,1-o_*o_));x.translate(-COL,-470);const n=ti"),
("x.save();x.globalAlpha=1-u/.5;x.translate(hX-px*.25,hY);","x.save();x.translate(hX-px*.25,hY);{const q=1-Math.pow(u/.5,3);x.scale(q,q)}"),
# caras: dentro del disco, grandes y con expresion abierta
("if(z<.3)continue;if(Math.hypot(X-V.cx,Y-V.cy)+rr_*.5*z>V.R*1.0)continue;","if(z<.42)continue;{const mx=(V.R-Math.hypot(X-V.cx,Y-V.cy))*1.15;if(mx<Math.min(rr_,165)*.5)continue;rr_=Math.min(rr_,mx)}if(rr_<(Z.tierra?24:19))continue;"),
("Z.id=='h1'?170:125","Z.id=='h1'?185:165"),("['happy','neutral','smug','happy','look','squash','laugh','sleepy'][s%8]","['happy','neutral','look','happy','love','laugh','happy','neutral'][s%8]"),
# las banderas llegan desde donde no hay letreros
("const ang=l.big?-2.1:","let ang=l.big?-2.1:"),
(",D=Z.id=='h1'&&l.k=='RU'?760:1350,",",D=Z.id=='h1'&&l.k=='RU'?760:1350;if(!l.big){let p=Math.cos(ang),s=Math.sin(ang);if(s>.18)s=-s*.7;if(V.cx<900&&p>.15)p=-p;ang=Math.atan2(s,p)}const "),
("k=u*u*1500+u*260,px=","k=u*u*2100+u*380,px="),("x.translate(X+Math.cos(a)*k,Y+Math.sin(a)*k-u*80)","x.translate(X+Math.cos(a)*(V.cx<900?-Math.abs(k)*Math.sign(Math.cos(a)):k),Y+(Math.sin(a)>.15?-.55:1)*Math.sin(a)*k-u*120)"),
("rr(x,26,20,388,212,26,'rgba(14,10,40,.78)',INK,8)","rr(x,26,20,388,212,26,'#1b1545',INK,8)"),
# planeta ya en pantalla al acabar la cortinilla
("const ent=Z.id=='h1'?1:back(seg(T,Z.t0,Z.t0+.45));","const ent=Z.id=='h1'?1:back(seg(T,Z.t0-.22,Z.t0+.26));"),
("const e=back(seg(t,X0>900?.9:0,(X0>900?.9:0)+.35));","const e=back(seg(t,X0>900?.9:-.25,(X0>900?.9:-.25)+.35));"),
# golpe de camara en cada frase
("(1+.03*clamp(t/Math.max(1,l.d)))*","(1+.035*clamp(t/Math.max(1,l.d))+.03*Math.exp(-Math.max(0,t)*7)*(t>=0?1:0))*")]
M+=[("(e.f!='titulo'||t<l.t0+2.9)","true"),("rebota','seis','regla','titulo'","rebota','seis','regla','titulo','num'"),("back(seg(t,2.0+a*.35,2.35+a*.35))","back(seg(t,2.75+a*.3,3.05+a*.3))"),("s_.length>8?100:132","s_.length>8?84:132"),("54,194,44,","54,194,cabe(x,n+(n==1?' COUNTRY':' COUNTRIES'),44,325),"),
("back(seg(t,.05+i*.16,.4+i*.16))","back(seg(t,.05+i*(preg?.07:.16),.35+i*(preg?.07:.16)))"),
("txt(x,n,","txt(x,n,"),("w=Z.tierra?0:5","w=Z.tierra?0:5"),("let w=8;if(l){","let w=13;if(l){"),
("carita(x,f.x,f.y,92,actua(['smug']","carita(x,f.x,f.y,110,actua(['happy']")]
ed('mundo.mjs',M)
s=open('mundo.mjs').read()
# comparacion junto al titulo: nada de planeta solo
a=" const td=fxl('todos');";assert a in s
s=s.replace(a,""" const co=ti&&{p1:['RU','\\u2248 RUSSIA',1.5],y1:['moon','2\\u00d7 THE MOON',1.3],a1:['earth','\\u2248 ALL LAND',1.9],m1:['europa','> EUROPA',1.5]}[Z.id];if(co&&T<l.s1){const e=back(seg(t,co[2],co[2]+.3)),X=COL-190,Y=770+Math.sin(T*3)*8;if(e>0){x.save();x.translate(X,Y);x.scale(e,e);if(co[0]=='RU'){x.rotate(Math.sin(T*4)*.06);const g=E.silueta(x,'RU',250,esc);carita(x,g.x,g.y,66,actua(['happy'],1,2,T,0,[-.6,-.3],3),E.pielDe('RU'))}x.restore();if(co[0]!='RU'){const v={cx:X,cy:Y,R:95*e,M:mira(ll(15+T*14,12)),esc};E.planeta(x,v,co[0],{t:T});if(co[0]=='earth')E.paises(x,v,K.tierra,new Array(256),{hueco:[122,190,98],borde:1.2});E.luz(x,v,co[0]);carita(x,X,Y,62*e,actua([Z.id=='a1'?'shock':'happy'],1,2,T,0,[-.6,-.3],3),{moon:'#a9adc2',earth:'#2561b0',europa:'#9fc3d8'}[co[0]])}sombraTxt(x,co[1],COL+95,Y,cabe(x,co[1],66,380)*e,{fill:'#7fd6ff'})}}
 const td=fxl('todos');""")
open('mundo.mjs','w').write(s)
s=open('escena.mjs').read();a="if(s.id=='t1'||s.arg.startsWith('earth'))";assert a in s
s=s.replace(a,"if(['t1','v1','a1'].includes(s.id)||s.arg.startsWith('earth'))");s=s.replace("LT.L[i].w.length","LT.L[i].w.length");open('escena.mjs','w').write(s)
s=open('esfera.mjs').read();s=s.replace("process.env.PACKS||3","process.env.PACKS||4");open('esfera.mjs','w').write(s)
