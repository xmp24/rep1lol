"""Stickers and stages of section 6. Every maker is cached as assets/s6_<name>.png."""
import os,glob,json,numpy as np,cv2
from functools import lru_cache
from artkit import *
import artkit as ak
MS='/home/claude/microsoft/fluentui-emoji/assets/'
INK='#1c2233'
def _save(fn,im): t=fn+f'.{os.getpid()}.png'; cv2.imwrite(t,im,[cv2.IMWRITE_PNG_COMPRESSION,3]); os.replace(t,fn)
@lru_cache(None)
def img(name):
    fn=f'{A}/s6_{name}.png'
    if not os.path.exists(fn): _save(fn,MK[name]())
    return cv2.imread(fn,-1)
@lru_cache(None)
def ms(name,ol=7):
    """Microsoft 3D icon with the film's die-cut outline"""
    g=glob.glob(f'{MS}{name}/3D/*.png') or glob.glob(f'{MS}{name}/Default/3D/*.png'); im=trim(cv2.imread(g[0],-1)); im=cv2.resize(im,None,fx=1.7,fy=1.7,interpolation=cv2.INTER_CUBIC); return finish(im,outline=ol)
R=lambda x,y,w,h,f,s=INK,sw=3,r=0:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
# ---------------------------------------------------------------- navy
def _ship():
    g,u=grad([(0,'#a9bccd'),(.6,'#6f879d'),(1,'#4a6076')]); g2,u2=grad([(0,'#dbe5ee'),(1,'#93a8bb')]); l=[]
    l.append((L('M420,150 V28 M392,58 H452 M420,34 L330,150 M420,34 L520,150','#33435a',5)+P('M420,30 h-62 l12,18 l-12,18 h62Z','#e23a2a','#7a120a',2.5),dict(bevel=3)))
    l.append((g2+P('M300,205 V150 H372 V120 H470 V150 H508 V205Z',u2,INK,3.5)+R(380,128,82,16,'#26364c')+''.join(R(312+i*22,166,13,13,'#26364c',INK,1,3) for i in range(9)),dict(bevel=9)))
    l.append((g2+P('M214,205 L222,112 H282 L290,205Z','#7c92a8',INK,3.5)+P('M220,128 L222,108 H282 L284,128Z','#d8402c',INK,3)+P('M221,112 L222,100 H282 L283,112Z','#22303f',INK,3),dict(bevel=11)))
    l.append((g2+R(536,178,58,30,u2,INK,3.5,8)+L('M590,186 L668,166',INK,13)+L('M590,186 L666,167','#8ea4b8',7)+R(120,182,54,26,u2,INK,3.5,8)+L('M124,190 L56,172',INK,12)+L('M124,190 L58,173','#8ea4b8',6),dict(bevel=8)))
    l.append((g+P('M28,204 H700 Q716,200 744,190 Q722,262 676,300 H92 Q46,270 28,204Z',u,INK,4)+P('M250,206 L330,206 L250,298 L176,298Z M470,206 L566,206 L520,298 L410,298Z','#3d5570',None,0,'opacity=".55"')+P('M50,264 L700,264 Q690,286 676,300 H92 Q64,284 50,264Z','#c23a2c',INK,3)+L('M34,214 H730','#e6eff6',4,'opacity=".8"')+''.join(E(x,238,6,6,'#22303f') for x in range(110,640,48)),dict(bevel=15,k=.4)))
    return finish(paint(l,770,320),outline=8)
def _plane():
    g,u=grad([(0,'#6f8a5a'),(1,'#3f5a3c')]); l=[]; o='#1f2c1e'
    l.append((g+P('M300,300 L36,336 Q18,340 20,360 L24,378 L300,392 L576,378 L580,360 Q582,340 564,336Z',u,o,4)+P('M60,350 L150,338 L190,384 L80,378Z M380,330 L470,342 L440,384 L350,388Z','#8a7a4e',None,0,'opacity=".75"')+P('M300,556 L212,574 V596 L300,602 L388,596 V574Z',u,o,4),dict(bevel=12)))
    for x in(130,212,388,470): l.append((P(f'M{x-15},378 L{x-14},292 Q{x},262 {x+14},292 L{x+15},378Z','#4d6848',o,3.5)+E(x,272,8,10,'#d9b545',o,2),dict(bevel=8)))
    l.append((g+P('M300,130 Q334,140 336,220 L330,420 L314,600 H286 L270,420 L264,220 Q266,140 300,130Z',u,o,4)+P('M282,178 Q300,160 318,178 L316,214 H284Z','#bfe6f4',o,3)+E(300,146,16,14,'#bfe6f4',o,3)+E(300,300,17,17,'#cfe6f2',o,3),dict(bevel=20,k=.45)))
    for x in(76,524): l.append((E(x,360,20,20,'#28509a','#fff',0)+E(x,360,14,14,'#fff')+E(x,360,8,8,'#e23a2a'),dict(bevel=0,sh=0)))
    return finish(paint(l,600,630),outline=8)
# ---------------------------------------------------------------- the bomb
def _rock():
    g,u=grad([(0,'#7a8270'),(.5,'#4c5548'),(1,'#262c27')]); r=np.random.default_rng(4); f=''
    for p,c in(('M120,300 L190,130 L300,190 L250,330Z','#8b9480'),('M190,130 L330,70 L420,150 L300,190Z','#a3ab94'),('M300,190 L420,150 L500,290 L380,350Z','#5d6757'),('M250,330 L300,190 L380,350 L330,410Z','#6f7a68'),('M120,300 L250,330 L330,410 L170,410Z','#424a40'),('M330,410 L380,350 L500,290 L470,400Z','#343b34')): f+=P(p,c,'#1b211b',3)
    v=''.join(L(d,'#eaffb0',5)+L(d,'#a6ff3a',14,'opacity=".45"') for d in('M170,200 L226,236 L214,300 L262,330','M330,90 L344,150 L392,196 L384,260 L430,300','M230,400 L262,350 L318,336')); c=''
    for x,y,s in((226,236,20),(344,150,24),(384,262,20),(262,342,22),(430,300,15),(180,360,16)): c+=P(f'M{x},{y-s} L{x+s*.7},{y-s*.1} L{x+s*.35},{y+s} L{x-s*.4},{y+s*.9} L{x-s*.7},{y-s*.1}Z','#c8ff5e','#4f8a12',3)
    return finish(paint([(f,dict(bevel=16,k=.5,tex=.07)),(v,dict(bevel=0,sh=0)),(c,dict(bevel=8,k=.6))],600,470),outline=10)
def _board():
    r=np.random.default_rng(2); g,u=grad([(0,'#2f5a49'),(1,'#1d3e33')]); w=lambda d,s=6,c='#f2f6ec':L(d,c,s,'opacity=".93"')
    return [(R(10,10,980,600,'#a8713c','#4b2c12',6,14),dict(bevel=14,tex=.07)),(g+R(44,44,912,532,u,'#2a180a',5,4)+P('M60,90 Q300,40 600,110 T940,90 L940,200 Q600,160 60,230Z','#ffffff',None,0,'opacity=".045"'),dict(bevel=0,tex=.06)),
      (w('M110,130 H190 M110,166 H176 M110,202 H190 M110,130 V202',8)+w('M226,150 H276 M226,176 H276',7)+w('M316,204 V150 L340,176 L364,150 V204',8)+w('M440,140 Q398,130 398,172 Q398,212 440,202',8)+w('M462,122 Q486,112 484,134 L462,156 H490',6)
       +w('M96,470 Q150,360 190,420 T300,330 T390,300',6,'#ffd95a')+w('M90,250 V500 H400',6)+''.join(w(f'M{x},{y} h{l}',5) for x,y,l in((110,262,120),(140,288,90),(560,520,140),(560,548,90),(300,470,80))) ,dict(bevel=0,sh=0,tex=0))]
def _chalk(): return finish(paint(_board(),1000,620),outline=10)
def _bombchalk():
    w=lambda d,s=8,c='#ffffff':L(d,c,s)
    b=w('M560,300 Q560,190 680,190 Q800,190 836,270 L836,330 Q800,410 680,410 Q560,410 560,300Z')+w('M836,270 L900,214 V386 L836,330 M868,242 V358')+E(676,300,52,52,'none','#ffd95a',7)+E(676,300,20,20,'#ff7a5a')+w('M676,234 V206 M676,366 V394 M610,300 H586 M742,300 H770',6,'#ffd95a')+w('M700,130 L684,196 M640,140 H760',6)
    im=paint([(b,dict(bevel=0,sh=0,tex=.0))],1000,620); return cv2.copyMakeBorder(im,44,44,44,44,cv2.BORDER_CONSTANT,value=(0,0,0,0))
def _blue():
    gr=''.join(L(f'M{x},20 V600','#8fc0ff',1.6,'opacity=".4"') for x in range(40,880,40))+''.join(L(f'M20,{y} H860','#8fc0ff',1.6,'opacity=".4"') for y in range(40,600,40)); w=lambda d,s=6,c='#ffffff':L(d,c,s)
    b=w('M180,310 Q190,200 330,196 L520,196 Q600,204 630,260 L630,360 Q600,416 520,424 L330,424 Q190,420 180,310Z',8)+w('M630,260 L730,180 V440 L630,360 M680,222 V398',8)+E(400,310,70,70,'none','#fff',6)+E(400,310,30,30,'#ffd95a','#fff',4)+w('M330,196 V424 M520,196 V424',4)+w('M180,500 H730 M180,486 V514 M730,486 V514',4)+w('M400,240 L470,120 H560',4)+w('M600,120 h180 M600,146 h120',5)
    return finish(paint([(R(12,12,856,596,'#1f62b8','#0c2f63',5,6)+gr,dict(bevel=8,tex=.05)),(b,dict(bevel=0,sh=0))],880,620),outline=9)
def _ball():
    r=np.random.default_rng(8); an=np.sort(r.uniform(0,2*np.pi,22)); rad=r.uniform(150,185,22); P0=np.stack([200+rad*np.cos(an),200+rad*np.sin(an)],1); I=np.stack([200+r.uniform(-110,110,18),200+r.uniform(-110,110,18)],1)
    from scipy.spatial import Delaunay
    Q=np.vstack([P0,I]); f=''
    for tr in Delaunay(Q).simplices:
        c=Q[tr]; k=r.uniform(-.3,.45)-.25*((c.mean(0)-200)@[.6,.8])/150; col=lt('#2f74cc',k) if k>0 else dk('#2f74cc',-k); f+=P('M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in c)+'Z',col,dk(col,.25),1.5)
    f+=L('M120,150 Q180,110 240,150 M150,260 Q220,300 280,240 M230,190 l40,30','#fff',6,'opacity=".9"'); return finish(paint([(f,dict(bevel=26,k=.4))],400,400),outline=9)
def _truck():
    w=lambda x:E(x,300,40,40,'#23262f','#0c0e14',4)+E(x,300,18,18,'#b9c0c9','#0c0e14',3); l=[]
    l.append((P('M20,250 H560 V274 H20Z','#4a5a3a','#1d2616',4),dict(bevel=6)))
    l.append((P('M560,274 V130 H650 Q672,132 684,164 L704,206 H744 Q762,210 762,230 V274Z','#6d8450','#1d2616',4)+P('M596,150 H646 Q658,152 668,176 L682,204 H596Z','#bfe6f4','#1d2616',3)+R(740,226,20,16,'#ffd95a','#1d2616',2,3),dict(bevel=14)))
    g,u=grad([(0,'#ffffff'),(.45,'#d5dbe4'),(1,'#7f8a9c')]); 
    l.append((R(90,214,40,38,'#7a5230','#2a180a',3)+R(400,214,40,38,'#7a5230','#2a180a',3),dict(bevel=5)))
    l.append((P('M56,96 L20,60 H92 L122,120Z M56,204 L20,240 H92 L122,180Z','#c8372a','#3a0a06',3.5),dict(bevel=6)))
    l.append((g+P('M60,150 Q60,96 110,92 H400 Q500,96 536,150 Q500,206 400,208 H110 Q60,204 60,150Z',u,'#2a3142',4)+P('M400,92 Q500,96 536,150 Q500,206 400,208Z','#d8402c','#3a0a06',3.5)+P('M330,92 H356 V208 H330Z','#ffc62e','#2a3142',2.5)+E(210,150,40,40,'#ffc62e','#2a3142',4)+E(210,150,8,8,'#22262f')+''.join(P(f'M210,150 L{210+34*np.cos(a-.5):.1f},{150+34*np.sin(a-.5):.1f} A34,34 0 0 1 {210+34*np.cos(a+.5):.1f},{150+34*np.sin(a+.5):.1f}Z','#22262f') for a in(-np.pi/2,np.pi/6,5*np.pi/6)),dict(bevel=20,k=.45)))
    l.append((w(110)+w(200)+w(480)+w(670),dict(bevel=8))); return finish(paint(l,780,350),outline=9)
# ---------------------------------------------------------------- the house: stage 3600 x 2400
HX0,HX1,ROOF,FL,GR=1230,2370,930,1500,2090
def _room(kind):
    """one floor, 1100 x 530"""
    r=np.random.default_rng(5); W_,H_=1100,530; l=[]
    if kind=='up':
        g,u=grad([(0,'#f7dcae'),(1,'#e9bd86')]); s=g+R(0,0,W_,H_,u,'none',0)+''.join(P(f'M{x},0 h34 v{H_} h-34Z','#e2a878',None,0,'opacity=".35"') for x in range(0,W_,92))
        l.append((s,dict(bevel=0,tex=.02))); g2,u2=grad([(0,'#bfe6fa'),(1,'#f4fbff')])
        l.append((g2+R(70,70,210,220,'#fff','#7a4a22',5,6)+R(86,86,178,188,u2,'#7a4a22',3)+P('M86,230 q50,-50 90,-16 q46,-34 88,6 V274 H86Z','#fff')+L('M175,86 V274 M86,180 H264','#fff',9),dict(bevel=8)))
        l.append((R(480,60,190,130,'#8a4f26','#3a1d0a',5,4)+R(498,78,154,94,'#8fcdf0','#3a1d0a',2)+P('M498,172 L540,110 L574,150 L604,96 L652,172Z','#3f7d4a')+P('M604,96 l-16,28 l16,-6 l14,10Z','#fff'),dict(bevel=8)))
        l.append((P('M880,60 h150 v18 h-150Z M880,150 h150 v18 h-150Z','#8a4f26','#3a1d0a',4)+''.join(R(890+i*22,14 if i%2 else 4,18,46 if i%2 else 56,c,'#2a1a10',2) for i,c in enumerate(('#d8402c','#2f7fd8','#ffc62e','#3f9d5a','#7a4aa0','#d8402c')))+E(955,126,24,24,'#fff','#b03020',4)+E(955,126,10,10,'#d8402c'),dict(bevel=6)))
        l.append((P(f'M0,{H_-34} H{W_} V{H_} H0Z','#a5683a','#5a3416',3)+''.join(L(f'M{x},{H_-34} v34','#7a4a22',3) for x in range(60,W_,110)),dict(bevel=5,tex=.06)))
        l.append((P(f'M250,{H_-10} Q560,{H_-44} 870,{H_-10} Q560,{H_+8} 250,{H_-10}Z','#c8372a','#7a120a',3)+L(f'M300,{H_-12} Q560,{H_-38} 820,{H_-12}','#ffe2b8',4,'stroke-dasharray="14 10"'),dict(bevel=2)))
    else:
        g,u=grad([(0,'#33518f'),(1,'#1d3264')]); from flagchar import star
        l.append((g+R(0,0,W_,H_,u,'none',0)+''.join(star(x,y,15,'#5d7fc6') for x,y in [(60+i*98+(49 if j%2 else 0),50+j*84) for j in range(5) for i in range(11)]),dict(bevel=0,tex=.02)))
        l.append((R(70,60,220,170,'#e8edf6','#0f1c40',5,6)+P('M92,206 V150 H124 V206Z M140,206 V120 H172 V206Z M188,206 V96 H220 V206Z M236,206 V74 H268 V206Z','#ffb81f','#7a4a00',3),dict(bevel=8)))
        l.append((P('M830,70 h240 v18 h-240Z','#8d9ab5','#0f1c40',4)+P('M850,70 v-32 q16,-26 32,0 v32Z M900,70 v-44 q16,-26 32,0 v44Z M950,70 v-32 q16,-26 32,0 v32Z M1000,70 v-44 q16,-26 32,0 v44Z','#e8edf6','#0f1c40',3.5)+P('M850,40 q16,-26 32,0Z M900,28 q16,-26 32,0Z M950,40 q16,-26 32,0Z M1000,28 q16,-26 32,0Z','#d8402c','#0f1c40',3),dict(bevel=7)))
        l.append((L('M60,420 V300 M250,420 V300 M60,330 H250 M60,390 H250','#0f1c40',16)+L('M60,420 V300 M250,420 V300 M60,330 H250 M60,390 H250','#aab6cc',9)+''.join(E(x,y,12,26,'#2b3040','#0b1022',3) for y in(330,390) for x in(86,112,196,222)),dict(bevel=5)))
        l.append((P(f'M0,{H_-30} H{W_} V{H_} H0Z','#3b4254','#141826',3)+''.join(L(f'M{x},{H_-30} l-18,30','#59627a',3) for x in range(40,W_,60)),dict(bevel=4)))
    im=paint(l,W_,H_)[...,:3].astype(np.float32); yy,xx=np.mgrid[0:H_,0:W_]; d=np.minimum(np.minimum(xx,W_-1-xx),yy); im*=(1-.42*np.exp(-d/42.))[...,None]
    if kind=='up': q=np.exp(-(((xx-960)/330.)**2+((yy-210)/260.)**2))[...,None]; im+=q*np.array([40,90,120])*.55
    else: q=np.exp(-(((xx-550)/420.)**2+((yy-60)/360.)**2))[...,None]; im+=q*np.array([90,70,50])*.7
    return np.clip(im,0,255).astype(np.uint8)
def _stage():
    W_,H_=3600,2400; r=np.random.default_rng(3); g,u=grad([(0,'#2f86cf'),(.55,'#9fd6f2'),(.8,'#e9f6f6')]); 
    s=[(g+R(0,0,W_,H_,u,'none',0),dict(bevel=0,tex=.01)),(P(f'M700,{GR} Q1200,{GR-150} 1800,{GR-60} T2900,{GR} V{H_} H700Z','#7fae52','none',0),dict(bevel=20)),(P(f'M0,{GR+52} H{W_} V{H_} H0Z','#4f8a3a','#24501c',5)+P(f'M0,{GR+130} H{W_} V{H_} H0Z','#6d4a2c','#3a2412',5),dict(bevel=16,tex=.08))]
    im=paint(s,W_,H_)[...,:3]
    # walls: brick cross-section
    w=[(P(f'M{HX0-90},{GR+70} V{ROOF-10} H{HX1+90} V{GR+70}Z','#b4553a','#4a1a10',8),dict(bevel=18,tex=.05))]; b=''
    for j,y in enumerate(range(ROOF+10,GR+60,36)):
        for x0 in(HX0-86,HX1+14):
            b+=L(f'M{x0},{y} h72','#e8b79a',4,'opacity=".75"')+L(f'M{x0+(22 if j%2 else 50)},{y} v36','#e8b79a',4,'opacity=".75"')
    w.append((b,dict(bevel=0,sh=0))); w.append((R(HX0-104,FL+4,HX1-HX0+208,48,'#d9c3a2','#4a2a14',6,8)+R(HX0-104,GR+34,HX1-HX0+208,40,'#a99a88','#3a2a1c',6,8),dict(bevel=12)))
    q=paint(w,W_,H_); a=q[...,3:]/255.; im=(im*(1-a)+q[...,:3]*a).astype(np.uint8)
    for k,y in(('up',ROOF+36),('down',FL+52)): im[y:y+530,HX0+20:HX0+20+1100]=_room(k)
    return np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
def _iceroof():
    W_,H_=1500,560; r=np.random.default_rng(6); g,u=grad([(0,'#ffffff'),(.5,'#cdeefd'),(1,'#7cc4ea')]); x=60.; ic=''
    while x<W_-90: w=r.uniform(22,46); l=r.uniform(50,170); ic+=P(f'M{x},{330} Q{x+w/2},{340} {x+w},{330} Q{x+w*.7},{330+l*.5} {x+w*.52},{330+l} Q{x+w*.3},{330+l*.5} {x},{330}Z','#a9defa','#3f86b8',4); x+=w*r.uniform(1.,1.6)
    top='M40,340 L60,250 L190,196 L250,120 L360,150 L450,60 L600,110 L700,30 L830,100 L960,50 L1080,130 L1200,100 L1300,190 L1430,240 L1462,340Z'
    f=''.join(P(p,c,'none',0,'opacity=".5"') for p,c in(('M250,120 L360,150 L300,340 L190,196Z','#8fd0f0'),('M450,60 L600,110 L520,340 L420,220Z','#9ad8f4'),('M700,30 L830,100 L760,340 L660,200Z','#8fd0f0'),('M960,50 L1080,130 L1010,340 L920,200Z','#9ad8f4'),('M1200,100 L1300,190 L1250,340 L1160,220Z','#8fd0f0')))
    sn=P('M30,352 Q80,300 180,318 Q300,290 420,316 Q560,286 720,314 Q880,288 1040,316 Q1200,292 1330,318 Q1440,304 1470,352 Q1300,372 1100,356 Q900,378 700,358 Q480,378 300,358 Q140,374 30,352Z','#ffffff','#8fc0dd',4)
    return finish(paint([(ic,dict(bevel=8,k=.5)),(g+P(top,u,'#3f86b8',5),dict(bevel=26,k=.5)),(f,dict(bevel=0,sh=0)),(sn,dict(bevel=12))],W_,H_),outline=9)
def _barbell():
    pl=lambda x,h,c:R(x,150-h/2,34,h,c,'#10141f',4,9); return finish(paint([(R(30,142,900,16,'#c9d2df','#10141f',4,8),dict(bevel=6)),(pl(76,250,'#d8402c')+pl(114,210,'#2f7fd8')+pl(152,150,'#ffc62e')+pl(850,250,'#d8402c')+pl(812,210,'#2f7fd8')+pl(774,150,'#ffc62e'),dict(bevel=10,k=.45))],960,300),outline=9)
# ---------------------------------------------------------------- the diner: stage 2900 x 1700
TY=1060
def _diner():
    W_,H_=2900,1700; g,u=grad([(0,'#5a2440'),(1,'#8d3b46')]); g2,u2=grad([(0,'#15224d'),(1,'#47508f')]); r=np.random.default_rng(9); l=[(g+R(0,0,W_,H_,u,'none',0)+''.join(P(f'M{x},0 h70 v{H_} h-70Z','#ffffff',None,0,'opacity=".035"') for x in range(0,W_,140)),dict(bevel=0,tex=.02))]
    win=''.join(R(x-22,150,664,520,'#e9c48a','#4a220f',8,14)+R(x,172,620,476,u2,'#4a220f',5) for x in(420,1860)); sk=''
    for x in(420,1860):
        for i in range(9): h=r.uniform(90,270); sk+=R(x+6+i*68,646-h,64,h,'#0f1838','none',0)+''.join(R(x+14+i*68+a*18,656-h+b*26,9,13,'#ffd36a','none',0) for a in range(3) for b in range(int(h//30)) if r.random()<.55)
        sk+=L(f'M{x+310},172 V648 M{x},400 H{x+620}','#e9c48a',12)
    l+=[(g2+win,dict(bevel=14)),(sk,dict(bevel=0,sh=0))]
    for x,c in((760,'#c8372a'),(2130,'#2f5fb8')): l.append((P(f'M{x-420},{TY+60} V640 Q{x-420},560 {x-340},556 H{x+340} Q{x+420},560 {x+420},640 V{TY+60}Z',c,dk(c,.6),7)+''.join(L(f'M{x+i*140},580 V{TY}',dk(c,.35),5) for i in(-2,-1,0,1,2))+L(f'M{x-404},640 Q{x-400},576 {x-336},574 H{x+336} Q{x+400},576 {x+404},640',lt(c,.5),6),dict(bevel=30,k=.4)))
    g3,u3=grad([(0,'#d99a5c'),(.3,'#b8713a'),(1,'#7a4320')]); wd=''.join(L(f'M0,{TY+40+j*46+r.uniform(-8,8):.0f} Q{r.uniform(600,1200):.0f},{TY+30+j*46+r.uniform(-20,20):.0f} {W_},{TY+44+j*46:.0f}','#5f3216',r.uniform(2,5),'opacity=".45"') for j in range(14))
    l.append((g3+P(f'M0,{TY} H{W_} V{H_} H0Z',u3,'#3a1c0a',7)+P(f'M0,{TY} H{W_} V{TY+20} H0Z','#f3c48c')+wd,dict(bevel=16,tex=.05,shr=22,sh=.6)))
    im=paint(l,W_,H_)[...,:3].astype(np.float32); yy,xx=np.mgrid[0:H_,0:W_].astype(np.float32)
    for x in(760,2130): im+=np.exp(-(((xx-x)/560)**2+((yy-520)/620)**2))[...,None]*np.array([30,80,125],np.float32)*.62
    return np.dstack([np.clip(im,0,255).astype(np.uint8),np.full((H_,W_),255,np.uint8)])
def _lamp(): 
    g,u=grad([(0,'#ffd45a'),(1,'#d8402c')]); return finish(paint([(L('M200,0 V130','#2a1a10',9),dict(bevel=2)),(E(200,268,60,34,'#fff6c8','#d9a030',3),dict(bevel=6)),(P('M150,140 Q200,104 250,140 L340,262 Q200,298 60,262Z','#d8402c','#4a120a',5)+L('M84,250 Q200,282 316,250','#ffd98a',6),dict(bevel=22,k=.5))],400,320),outline=7)
ROWS=[('SHIPS',3),('BOMBS',4),('BASES',4),('TROOPS',5),('WARS',6)]
def _receipt():
    import people as pp
    W_,H_=620,1360; z='M10,18 '+' '.join(f'L{10+i*25+12.5},{2} L{10+i*25+25},{18}' for i in range(24))+f' V{H_-18} '+' '.join(f'L{610-i*25-12.5},{H_-2} L{610-i*25-25},{H_-18}' for i in range(24))+'Z'
    im=paint([(P(z,'#fbf7ec','#a89a80',4)+L('M50,250 H570 M50,1010 H570','#8a8070',5,'stroke-dasharray="16 10"'),dict(bevel=7,tex=.015))],W_,H_).astype(np.float32)
    def put(s,x,y,h,col,right=False,fn='mont'):
        m=pp._mask(s,fn,h/.7,pad=2).astype(np.float32)/255; hh,ww=m.shape; x=int(x-ww if right else x); y=int(y); d=im[y:y+hh,x:x+ww,:3]; d[:]=d*(1-m[...,None])+np.array(hx(col)[::-1])*m[...,None]
    m=pp._mask('THE BILL','mont',74/.7,pad=2); put('THE BILL',(W_-m.shape[1])/2,84,74,'#1f2f5c')
    for i,(a,n) in enumerate(ROWS): put(a,50,300+i*138,44,'#2a2a38'); put('$'*n,570,300+i*138,44,'#1f8a4a',True)
    put('TOTAL',50,1050,80,'#c8281c'); m=pp._mask('$$$$$$','mont',88/.7,pad=2); put('$$$$$$',(W_-m.shape[1])/2,1190,88,'#c8281c')
    return finish(np.clip(im,0,255).astype(np.uint8),outline=0)
def _tray():
    g,u=grad([(0,'#3a2a34'),(1,'#1a1018')]); return finish(paint([(g+P('M60,40 H640 L700,250 H0Z',u,'#0a0508',5)+P('M84,58 H616 L664,232 H36Z','none','#c8963c',4),dict(bevel=10)),(P('M140,20 H560 L596,216 H104Z','#fbf7ec','#8a8070',4)+L('M170,64 H420 M164,98 H450 M158,132 H400','#8a8070',9)+L('M440,64 H540 M462,98 H548 M430,132 H556','#1f8a4a',11),dict(bevel=5)),(L('M150,178 H300','#c8281c',22)+L('M330,178 H564','#c8281c',22,'stroke-dasharray="22 9"'),dict(bevel=3))],700,270),outline=9)
# ---------------------------------------------------------------- flags, soldiers, Pearson, medal
def _flag(k):
    from flagchar import star
    S={'france':R(0,0,100,200,'#1f3f9a','none',0)+R(100,0,100,200,'#fff','none',0)+R(200,0,100,200,'#e02a2f','none',0),
       'germany':R(0,0,300,67,'#17161a','none',0)+R(0,67,300,66,'#d8201c','none',0)+R(0,133,300,67,'#ffc91f','none',0),
       'russia':R(0,0,300,67,'#fff','none',0)+R(0,67,300,66,'#2348a8','none',0)+R(0,133,300,67,'#d8281f','none',0),
       'india':R(0,0,300,67,'#ff9a30','none',0)+R(0,67,300,66,'#fff','none',0)+R(0,133,300,67,'#1a8a34','none',0)+E(150,100,25,25,'none','#1f2f8a',5)+''.join(L(f'M150,100 L{150+24*np.cos(a):.1f},{100+24*np.sin(a):.1f}','#1f2f8a',2) for a in np.arange(12)*np.pi/6),
       'china':R(0,0,300,200,'#de2a1c','none',0)+star(62,64,38,'#ffdd2e')+''.join(star(x,y,12,'#ffdd2e') for x,y in((118,26),(142,52),(142,86),(118,112))),
       'israel':R(0,0,300,200,'#fff','none',0)+R(0,24,300,30,'#1f55b8','none',0)+R(0,146,300,30,'#1f55b8','none',0)+L('M150,64 L181,118 H119Z M150,136 L119,82 H181Z','#1f55b8',8),
       'egypt':R(0,0,300,200,'#1a7a3c','none',0)+P('M176,52 A54,54 0 1 0 176,148 A44,44 0 1 1 176,52Z','#fff')+''.join(star(x,y,12,'#fff') for x,y in((158,76),(188,100),(158,124))),
       'uk':R(0,0,300,200,'#22408f','none',0)+L('M0,0 L300,200 M0,200 L300,0','#fff',38)+L('M0,0 L300,200 M0,200 L300,0','#d3202c',14)+L('M150,0 V200 M0,100 H300','#fff',62)+L('M150,0 V200 M0,100 H300','#d3202c',36)}[k]
    if k=='usa': pass
    i=uid(); s=f'<clipPath id="{i}"><rect x="20" y="20" width="300" height="200" rx="22"/></clipPath><g clip-path="url(#{i})"><g transform="translate(20 20)">{S}</g></g>'; return finish(paint([(s,dict(bevel=13,k=.42,tex=.02))],340,240),outline=11)
UB='#3f9fe0'
def _un(i,n=8):
    ph=2*np.pi*i/n; s,c=np.sin(ph),np.cos(ph); X=150; hip=318-5*abs(s); l=[]; kh='#8a8458'; bo='#3a2c1e'
    def leg(z,col):
        f=np.array([X+48*np.sin(z),462-26*max(0,np.cos(z))]); h=np.array([X,hip]); k=(f+h)/2+[14*max(0,np.cos(z))+3,-4]; return limb(h,k,f-[0,6],23,18,14,col)+P(f'M{f[0]-15:.1f},{f[1]-22:.1f} h28 q22,8 24,22 v8 h-52Z',bo,'#140c06',2.5)
    l.append((leg(ph+np.pi,dk(kh,.22)),dict(bevel=9)))
    l.append((limb((X-4,196),(X-26-14*s,250),(X-16-34*s,296),15,13,10,dk(kh,.18))+E(X-16-34*s,302,11,11,'#e0ab84','#5a3018',2),dict(bevel=8)))
    l.append((leg(ph,kh),dict(bevel=9)))
    l.append((R(X-62,186,40,84,'#6b6440','#2c2814',3,10),dict(bevel=9)))
    l.append((P(f'M{X-38},188 Q{X},168 {X+34},188 Q{X+44},250 {X+36},{hip+10} H{X-38} Q{X-46},250 {X-38},188Z',kh,dk(kh,.65),3)+P(f'M{X-41},{hip-20} H{X+39} V{hip-2} H{X-41}Z','#4a4328','#1c180c',2.5)+L(f'M{X-26},184 L{X+20},{hip-18}','#4a4328',8)+R(X+8,206,20,20,kh,dk(kh,.6),2,3),dict(bevel=14)))
    l.append((E(X+4,140,37,40,'#e6b48e','#5a3018',3)+E(X+22,140,4.4,6.6,'#22160e')+L(f'M{X+16},161 q9,6 17,0','#7a3a26',3.6)+E(X-8,146,8,11,'#dca27a','#5a3018',2),dict(bevel=12)))
    g,u=grad([(0,'#8fd0ff'),(.6,UB),(1,'#1f6fb0')]); l.append((g+P(f'M{X-46},128 Q{X-50},66 {X+2},64 Q{X+54},66 {X+50},120 L{X+60},130 Q{X+4},120 {X-46},132Z',u,'#10406e',3.5)+L(f'M{X-12},86 v14 q0,9 8,9 q8,0 8,-9 v-14 M{X+12},109 v-23 l14,23 v-23','#ffffff',5.5),dict(bevel=17,k=.45)))
    l.append((limb((X+4,198),(X+24+16*s,246),(X+22+36*s,292),16,13,10,kh)+E(X+23+37*s,300,11,11,'#e6b48e','#5a3018',2),dict(bevel=8)))
    return finish(paint(l,300,490,.9),outline=7)
def _helmet(c=('#a5dcff',UB,'#1a629e'),un=True):
    g,u=grad([(0,c[0]),(.55,c[1]),(1,c[2])]); return finish(paint([(g+P('M60,200 Q50,40 250,36 Q450,40 440,200 L486,224 Q490,240 470,240 Q250,196 30,240 Q12,240 14,224Z',u,dk(c[2],.55),7)+('' if not un else L('M178,82 v46 q0,32 30,32 q30,0 30,-32 v-46 M264,160 v-78 l52,78 v-78','#ffffff',18)),dict(bevel=40,k=.5))],500,260),outline=10)
def _bulbx(): return ms('Light bulb')
def _suit():
    g,u=grad([(0,'#46526e'),(1,'#1d2438')]); return finish(paint([(P('M60,520 Q66,330 190,280 L300,240 L410,280 Q534,330 540,520Z',u and '#36415c','#10141f',6),dict(bevel=30,k=.45)),(P('M232,262 L300,420 L368,262 L300,226Z','#fbfaf4','#8a8f9c',4)+E(300,372,6,6,'#8a8f9c')+E(300,404,5,5,'#8a8f9c'),dict(bevel=6)),(g+P('M190,280 L236,256 L300,430 L258,520 H150Z',u,'#10141f',5)+P('M410,280 L364,256 L300,430 L342,520 H450Z',u,'#10141f',5),dict(bevel=11)),(P('M222,258 L250,224 L300,262 L286,296Z M378,258 L350,224 L300,262 L314,296Z','#ffffff','#8a8f9c',4),dict(bevel=7)),(P('M430,372 l10,20 20,-6 -8,20 14,12 -20,6 -14,18 -16,-18 -20,-6 14,-12 -8,-20 20,6Z','#e23a2a','#6a120a',3),dict(bevel=5))],600,530),outline=10)
def _bow(): return finish(paint([(P('M200,110 L70,40 Q40,36 38,66 V160 Q40,190 70,184 L200,118Z M200,110 L330,40 Q360,36 362,66 V160 Q360,190 330,184 L200,118Z','#d8301f','#5a0c06',6)+''.join(E(x,y,8,8,'#fff') for x,y in((84,80),(84,142),(130,112),(316,80),(316,142),(270,112))),dict(bevel=22,k=.45)),(R(170,78,60,72,'#b8241a','#5a0c06',6,16),dict(bevel=14))],400,226),outline=9)
def _hat(): 
    g,u=grad([(0,'#6a6470'),(1,'#36323e')]); return finish(paint([(P('M30,250 Q20,206 90,214 Q300,262 510,214 Q580,206 570,250 Q540,300 300,304 Q60,300 30,250Z','#3f3a48','#15121a',6),dict(bevel=16,k=.5)),(g+P('M130,236 Q110,70 190,46 Q250,30 300,64 Q350,30 410,46 Q490,70 470,236 Q300,276 130,236Z',u,'#15121a',6)+P('M300,64 Q290,120 306,150 Q316,110 300,64Z','#2a2632')+P('M128,190 Q300,236 472,190 V240 Q300,284 130,240Z','#1a1720','#0c0a10',4),dict(bevel=30,k=.42))],600,320),outline=10)
def _medal():
    g,u=grad([(0,'#fff0a8'),(.5,'#f2b52a'),(1,'#a86a08')],0,0,.8,1); leaf=''
    for k in(-1,1):
        for i in range(9): a=np.radians(118+i*19)*1.; x,y=250+k*142*np.cos(a)*-1*-1,470+142*np.sin(a); x=250+k*142*abs(np.sin(np.radians(20+i*16))); y=470+142*np.cos(np.radians(20+i*16)); leaf+=E(round(x,1),round(y,1),20,8.5,'#ffe58a','#8a5606',2.5,rot=round(k*(70-i*16),1))
    dove=P('M180,474 q40,-20 62,-2 q10,-70 78,-92 q-6,44 -22,64 q40,-14 62,4 q-26,46 -92,52 l-30,30 -10,-28 q-34,-4 -48,-28Z','#fff6cf','#8a5606',4)
    return finish(paint([(P('M130,0 H232 L276,300 H214Z','#e23a2a','#6a120a',5)+P('M156,0 H190 L244,300 H226Z','#fff'),dict(bevel=8)),(P('M370,0 H268 L224,300 H286Z','#e23a2a','#6a120a',5)+P('M344,0 H310 L256,300 H274Z','#fff'),dict(bevel=8)),(E(250,300,26,26,'#d99a1a','#7a4a04',5),dict(bevel=8)),(g+E(250,470,186,186,u,'#7a4a04',7),dict(bevel=26,k=.6)),(E(250,470,158,158,'#e2a21e','#a86a08',4),dict(bevel=5)),(leaf+dove,dict(bevel=8,k=.55,sh=.5))],500,680),outline=11)
def _cliff():
    r=np.random.default_rng(3); f=P('M0,120 L300,96 L560,110 L700,96 L742,120 L716,190 L660,260 L640,400 L560,520 L540,760 H0Z','#5a4a44','#1c1412',8)
    f2=''.join(P(p,c) for p,c in(('M0,140 L240,130 L200,420 L0,520Z','#6f5c52'),('M300,130 L520,130 L470,360 L360,300Z','#7a665a'),('M560,140 L716,128 L650,250 L600,240Z','#6a564c'),('M240,440 L460,400 L500,620 L300,760 L160,700Z','#4a3c38'))); t=P('M0,132 Q180,92 340,108 Q520,84 744,112 Q748,140 700,142 Q560,150 460,140 Q240,160 0,166Z','#6d9a44','#29451a',6)
    return finish(paint([(f,dict(bevel=34,k=.55,tex=.1)),(f2,dict(bevel=18,k=.5,tex=.1)),(t,dict(bevel=12))],760,770),outline=10)
def _shieldus():
    from flagchar import star
    i=uid(); d='M250,20 Q350,66 470,60 Q486,330 250,520 Q14,330 30,60 Q150,66 250,20Z'; s=f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">'+R(0,0,500,190,'#28458f','none',0)+''.join(R(j*56-6,190,56,350,'#d8301f' if j%2==0 else '#fff','none',0) for j in range(10))+''.join(star(x,y,24,'#fff') for x,y in((120,110),(205,110),(295,110),(380,110)))+'</g>'
    return finish(paint([(P(d,'#c9d2df','#10141f',22),dict(bevel=20)),(s,dict(bevel=26,k=.4)),(L(d,'#dfe6f0',16),dict(bevel=7,sh=.3))],500,540),outline=10)
MK=dict(ship=_ship,plane=_plane,rock=_rock,chalk=_chalk,bombchalk=_bombchalk,blue=_blue,ball=_ball,truck=_truck,stage=_stage,iceroof=_iceroof,barbell=_barbell,diner=_diner,lamp=_lamp,receipt=_receipt,tray=_tray,helmet=_helmet,ghelm=lambda:_helmet(('#9ab56a','#5f7d3a','#34491f'),False),suit=_suit,bow=_bow,hat=_hat,medal=_medal,cliff=_cliff,shieldus=_shieldus)
for _k in('france','germany','russia','india','china','israel','egypt','uk'): MK['fl_'+_k]=(lambda k:lambda:_flag(k))(_k)
for _i in range(8): MK[f'un_{_i}']=(lambda i:lambda:_un(i))(_i)
# ---------------------------------------------------------------- crumpling blueprint (12 steps)
@lru_cache(None)
def crumple(k):
    """k 0..11: flat sheet -> squeezed ball"""
    fn=f'{A}/s6_cr_{k}.png'
    if not os.path.exists(fn):
        b=cv2.resize(img('blue'),None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA); q=k/11.; h,w=b.shape[:2]; n=[noise(h,w,((70,1),(34,.5)),s) for s in(1,2,3)]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); s=1-.62*q; sy=1-.42*q
        X=(xx-w/2)/s; Y=(yy-h/2)/sy; r=np.hypot(X/(w/2),Y/(h/2)); sq=1+q*.55*np.maximum(0,r-.55)**1.2; mx=(X*sq+w/2+n[0]*62*q).astype(np.float32); my=(Y*sq+h/2+n[1]*62*q).astype(np.float32); o=cv2.remap(b,mx,my,cv2.INTER_LINEAR,borderValue=(0,0,0,0)); g=cv2.Sobel(np.abs(n[2]),cv2.CV_32F,1,1,ksize=5); g=np.clip(g/(g.std()+1e-6),-2,2)*.24*q; f=o[...,:3].astype(np.float32)*(1+g[...,None]); o[...,:3]=np.clip(f+np.maximum(g,0)[...,None]*60,0,255); _save(fn,o)
    return cv2.imread(fn,-1)
# ---------------------------------------------------------------- plate of the eastern Mediterranean: local km around Suez
import core
LO,LA=32.5,30.5; KX=111.2*np.cos(np.radians(LA)); KY=111.2
core.PLATES.setdefault('suez',(-2700,-1800,2700,1800,1.25))
def S(lon,lat): return ((np.asarray(lon,float)-LO)*KX,(LA-np.asarray(lat,float))*KY)
def _rings(names):
    J=json.load(open(core.ROOT+'/data/ne_10m_admin_0_countries.json')); o=[]
    for f in J['features']:
        if f['properties']['ADMIN'] in names:
            g=f['geometry']
            for p in([g['coordinates']] if g['type']=='Polygon' else g['coordinates']): o+=[np.array(c)[:,:2] for c in p]
    return o
def _px(c): x,y=S(c[:,0],c[:,1]); u,v=core.w2plate('suez',x,y); return np.round((np.stack([u,v],1)-.5)*16).astype(np.int32)
@lru_cache(None)
def suez():
    """-> dict bgr plate, masks egypt / israel, land"""
    C=core.ROOT+'/work/cache/s6_suez.npz'
    if os.path.exists(C): z=np.load(C); return {k:z[k] for k in z.files}
    w,h=core.plate_size('suez'); land=np.zeros((h,w),np.uint8)
    for f in json.load(open(core.ROOT+'/data/ne_10m_land.json'))['features']:
        g=f['geometry']
        for p in([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
            c=np.array(p[0])[:,:2]
            if c[:,0].max()<0 or c[:,0].min()>66 or c[:,1].max()<10 or c[:,1].min()>52: continue
            q=[_px(np.array(r)[:,:2]) for r in p]; cv2.fillPoly(land,q,255,cv2.LINE_AA,4)
    X=-2700+(np.arange(w)+.5)*1.25; Y=-1800+(np.arange(h)+.5)*1.25; lon=X/KX+LO; lat=LA-Y/KY; mx,my=np.meshgrid(((lon+180)*30-.5).astype(np.float32),((90-lat)*30-.5).astype(np.float32))
    x0=int((lon[0]+180)*30)-4; x1=int((lon[-1]+180)*30)+6; y1=int((90-lat[-1])*30)+6; eq=np.load(core.ROOT+'/work/cache/clay_eq.npy',mmap_mode='r')[:y1,x0:x1].astype(np.float32); z=cv2.remap(eq,mx-x0,my,cv2.INTER_CUBIC)
    n=noise(h,w,((3,.25),(7,.5),(16,.9),(40,1.2)),5); gz=cv2.GaussianBlur(z,(0,0),1.2); rough=np.clip(cv2.GaussianBlur(np.abs(cv2.Laplacian(gz,cv2.CV_32F)),(0,0),14)*30,0,1); z2=gz+n*(.012+.075*rough); gx=cv2.Sobel(z2,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(z2,cv2.CV_32F,0,1,ksize=3)/8; sh=np.clip(1+(-gx-gy)*-6.5*-1,.45,1.5)
    LL=np.clip((lat[:,None]+n*.35-32.)/6,0,1)[...,None]; hh=np.clip(gz/2.2,0,1)[...,None]; des=np.array([112,176,214.])*(1-hh)+np.array([78,122,168.])*hh; grn=np.array([62,128,122.])*(1-hh)+np.array([92,140,160.])*hh; col=des*(1-LL)+grn*LL; col=col.astype(np.float32); m=noise(h,w,((120,1),(300,1)),8); col*=(1+.05*m)[...,None]
    nile=np.zeros((h,w),np.uint8); riv=np.zeros((h,w),np.uint8)
    for f in json.load(open(core.ROOT+'/data/ne_10m_rivers_lake_centerlines.json'))['features']:
        g=f['geometry']; nm=str(f['properties'].get('name_en'))+str(f['properties'].get('name'))
        if not g: continue
        for c in([g['coordinates']] if g['type']=='LineString' else g['coordinates']):
            c=np.array(c)[:,:2]
            if c[:,0].min()<6 or c[:,0].max()>60 or c[:,1].min()<13 or c[:,1].max()>47: continue
            q=_px(c); cv2.polylines(riv,[q],False,255,3,cv2.LINE_AA,4)
            if 28<c[:,0].mean()<34 and c[:,1].max()>22 and c[:,1].max()<32: cv2.polylines(nile,[q],False,255,16,cv2.LINE_AA,4)
    d=np.array([(29.9,31.2),(30.4,31.5),(31.1,31.6),(31.8,31.5),(32.2,31.2),(31.6,30.5),(31.25,30.05),(30.6,30.6)]); cv2.fillPoly(nile,[_px(d)],255); nv=cv2.GaussianBlur(nile,(0,0),5).astype(np.float32)[...,None]/255; col=col*(1-nv*.85)+np.array([52,128,78.])*nv*.85
    col*=sh[...,None]; rv=riv.astype(np.float32)[...,None]/255; col=col*(1-rv)+np.array([176,128,34.])*rv
    dist=cv2.distanceTransform(255-land,cv2.DIST_L2,5)*1.25; from colour import SEA
    sea=np.stack([np.interp(dist+n*3,[0,14,45,110,260,520],SEA[:,2-c]) for c in range(3)],-1); a=land.astype(np.float32)[...,None]/255; out=np.clip(col*a+sea*(1-a),0,255).astype(np.uint8); del col,sea
    ed=cv2.morphologyEx(land,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)).astype(np.float32)[...,None]/255*.75; out=(out*(1-ed)+np.array([236,248,250])*ed).astype(np.uint8); r=dict(bgr=out,land=land)
    for k,nm in(('egypt',['Egypt']),('israel',['Israel'])): q=np.zeros((h,w),np.uint8); cv2.fillPoly(q,[_px(c) for c in _rings(nm)],255,cv2.LINE_AA,4); r[k]=cv2.min(q,land)
    np.savez(C,**r); return r
if __name__=='__main__':
    import sys,time
    for k in(sys.argv[1:] or MK): t=time.time(); im=img(k); print(k,im.shape,round(time.time()-t,1))
    for k in range(12): crumple(k)
    suez()
