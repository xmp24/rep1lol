"""Stickers and baked rasters of section s3. Everything cached in assets/s3_* and work/cache/s3_*."""
import os,glob,json,numpy as np,cv2
from functools import lru_cache
from core import *
from artkit import paint,finish,trim,P,L,E,grad,dk,lt,noise
AS=ROOT+'/assets/s3_'; CA=ROOT+'/work/cache/'; FL='/home/claude/microsoft/fluentui-emoji/assets/'
def _png(name,mk):
    fn=AS+name+'.png'
    if not os.path.exists(fn): t=fn+f'.{os.getpid()}.png'; cv2.imwrite(t,mk(),[cv2.IMWRITE_PNG_COMPRESSION,4]); os.replace(t,fn)
    return cv2.imread(fn,-1)
@lru_cache(None)
def icon(n,ol=5):
    def mk():
        g=glob.glob(FL+n+'/3D/*.png')+glob.glob(FL+n+'/Default/3D/*.png'); return finish(trim(cv2.imread(g[0],-1)),outline=ol)
    return _png('ic_'+n.replace(' ','_').lower(),mk)
# ------------------------------------------------------------------ mills
def _mill(k):
    o='#3a1d18'; br=('#a8503a','#96463a','#b5614a')[k]; w,h=560,560; G=530; out=[]
    def win(x,y,ww=20,hh=34): return P(f'M{x-ww/2},{y+hh} V{y+6} Q{x},{y-6} {x+ww/2},{y+6} V{y+hh}Z','#ffe08a','#5a2c1c',3)+L(f'M{x},{y+2} V{y+hh} M{x-ww/2},{y+hh*.55} H{x+ww/2}','#8a5a2c',1.8)
    def chim(x,top,wd=40):
        g,u=grad([(0,lt(br,.3)),(.45,br),(1,dk(br,.4))],0,0,1,0)
        return g+P(f'M{x-wd*.42},{top} H{x+wd*.42} L{x+wd*.6},{G-150} H{x-wd*.6}Z',u,o,3.5)+P(f'M{x-wd*.58},{top-12} h{wd*1.16} v16 h{-wd*1.16}Z',lt(br,.15),o,3)+P(f'M{x-wd*.5},{top+34} h{wd} v9 h{-wd}Z','#efe0c4',o,2)+''.join(L(f'M{x-wd*.4},{y} h{wd*.8}',dk(br,.35),1.6,'opacity=".5"') for y in range(int(top)+60,G-150,16))
    cs=[[(150,70),(235,120)],[(400,60)],[(110,130),(430,80)]][k]
    out.append((''.join(chim(*c) for c in cs),dict(bevel=7,k=.4)))
    def block(x0,x1,top,rows,nw):
        g,u=grad([(0,lt(br,.16)),(1,dk(br,.2))]); s=g+P(f'M{x0},{G} V{top} H{x1} V{G}Z',u,o,4)
        for y in range(int(top)+14,G,15): s+=L(f'M{x0+5},{y} H{x1-5}',dk(br,.3),1.3,'opacity=".35"')
        s+=P(f'M{x0-9},{top-14} H{x1+9} V{top+4} H{x0-9}Z','#ead8b6',o,3)
        rh=(G-top-26)/rows
        for r in range(rows):
            for i in range(nw): s+=win(x0+(x1-x0)*(i+.5)/nw,top+16+r*rh,22,min(40,rh*.62))
        return s
    if k==0: out+=[(block(300,535,300,3,5),dict(bevel=9)),(block(30,330,235,4,6),dict(bevel=9))]; tx,ty=180,235
    if k==1: out+=[(block(40,520,285,4,10),dict(bevel=9)),(block(210,320,190,5,2)+P('M200,180 L265,110 L330,180Z','#5f6f80','#26303a',4)+E(265,212,20,20,'#fbf5e2','#3a2a20',4)+L('M265,212 V199 M265,212 h9','#3a2a20',3),dict(bevel=9))]
    if k==2:
        s=''.join(P(f'M{30+i*125},{300} V{232} L{155+i*125},{300}Z','#7c8a98','#2b343d',3.5)+P(f'M{36+i*125},{292} V{246} L{58+i*125},{260} V{292}Z','#bfe6f4','#2b343d',2.5) for i in range(4))
        out+=[(s,dict(bevel=6)),(block(30,530,300,3,9),dict(bevel=9))]
    d=265 if k!=0 else 180
    out.append((P(f'M{d-34},{G} V{G-62} Q{d},{G-92} {d+34},{G-62} V{G}Z','#6b4124','#2c180c',4)+L(f'M{d},{G-78} V{G}','#2c180c',3)+P(f'M20,{G-4} H545 l8,16 H10Z','#8d8a5a','#4a4a2c',3),dict(bevel=5)))
    return finish(paint(out,w,h,1.1),outline=8)
CHIM=[[(150,58),(235,108)],[(400,48)],[(110,118),(430,68)]]
@lru_cache(None)
def mill(k): return _png(f'mill{k}',lambda:_mill(k))
def mill_pt(k,i): # fraction of the sprite (x,y) of the chimney mouth
    im=mill(k); p=(im.shape[1]-560*1.1)/2; x,y=CHIM[k][i]; return (x*1.1+p)/im.shape[1],(y*1.1+p)/im.shape[0]
MFOOT=.93
# ------------------------------------------------------------------ train
def _wheel(x,y,r,c='#c23b2c'): return E(x,y,r,r,'#24222a','#0d0c10',3)+E(x,y,r*.76,r*.76,c,'#4a120c',2)+''.join(L(f'M{x},{y} l{r*.7*np.cos(a):.1f},{r*.7*np.sin(a):.1f}','#ffd9a0',3) for a in np.arange(0,6.2,1.047))+E(x,y,r*.22,r*.22,'#f0c44c','#6b4a10',2)
def _loco():
    o='#0f1216'; g,u=grad([(0,'#6f7f8f'),(.35,'#2f3a48'),(1,'#131922')]); r,v=grad([(0,'#e85a40'),(1,'#9c2418')]); b,bu=grad([(0,'#ffe79a'),(.5,'#e2ab3a'),(1,'#8a5a14')])
    return finish(paint([
      (P('M430,238 L520,296 H430Z','#b8301f','#4a0f08',4)+''.join(L(f'M{440+i*16},{246+i*10} V294','#ffc9a0',4) for i in range(5)),{}),
      (r+P('M20,70 H150 V262 H20Z',v,o,4)+P('M8,56 H164 V74 H8Z','#3a2030',o,4)+P('M42,96 H88 V150 H42Z M100,96 H136 V150 H100Z','#ffe79a',o,4)+L('M30,170 H142','#ffd36a',4),dict(bevel=9)),
      (g+P('M148,118 H420 Q440,120 440,170 Q440,222 420,224 H148Z',u,o,4),dict(bevel=26,k=.5)),
      (b+''.join(P(f'M{x},116 h12 v110 h-12Z',bu,o,2) for x in(196,268,340))+P('M356,120 L346,42 Q344,22 332,16 H424 Q410,22 408,42 L398,120Z','#262c36',o,4)+P('M326,8 H430 V24 H326Z',bu,o,3)+P('M206,118 Q206,74 236,74 Q266,74 266,118Z',bu,o,3.5)+E(438,150,17,20,bu,o,3.5)+E(442,150,9,12,'#fff7cf'),dict(bevel=8)),
      (P('M10,224 H440 V262 H10Z','#7a1f16',o,4)+L('M20,243 H430','#ffd36a',4),dict(bevel=5)),
      (''.join(_wheel(x,y,q) for x,y,q in((60,268,40),(148,268,40),(236,268,40),(330,282,26),(392,282,26)))+L('M60,276 H236','#d9dfe6',10)+L('M60,276 H236','#6b7684',3),dict(bevel=6))],540,320,1),outline=8)
def _case(x,y,w,h,c,s=0): return P(f'M{x},{y} h{w} v{h} h{-w}Z',c,dk(c,.65),3)+L(f'M{x+w*.38},{y} v-9 h{w*.24} v9',dk(c,.65),4)+L(f'M{x+w*.22},{y+2} v{h-4} M{x+w*.78},{y+2} v{h-4}',lt(c,.5),4)+(E(x+w*.5,y+h*.55,8,8,'#fff4d2',dk(c,.4),2) if s else '')
def _wagon(k):
    c=('#2f6b58','#7a3a5c','#a8662c')[k]; o='#141216'; g,u=grad([(0,lt(c,.2)),(1,dk(c,.25))]); ppl=''
    for i,x in enumerate((74,146,218,290)):
        ppl+=P(f'M{x-24},118 h48 v58 h-48Z','#ffe9b0',o,3.5); sk=('#f0c3a0','#d99a6c','#e9b48d','#f2c9ab')[i]; hc=('#5a3218','#2a1a12','#8a5a2c','#3a2417')[(i+k)%4]
        ppl+=E(x,150,15,17,sk,dk(sk,.6),2)+P(f'M{x-19},{144} Q{x},{114} {x+19},{144}Z',('#7a4a2a','#33445c','#8a3a2a','#4a5a3a')[(i+2*k)%4],'#1a1210',2.5)+E(x-5,151,2,3,'#1b1420')+E(x+6,151,2,3,'#1b1420')+L(f'M{x-4},160 q4,4 8,0','#7a3420',2)
    cs=[_case(52,30,70,46,'#a8602c',1)+_case(134,40,56,36,'#3f6f9c')+_case(200,22,80,54,'#8a3a32',1)+_case(66,-2 if 0 else 4,44,26,'#c9a24c'),_case(60,34,60,42,'#c9a24c')+_case(130,20,72,56,'#5a7a4a',1)+_case(212,36,74,40,'#a8602c'),_case(48,38,84,38,'#3f6f9c',1)+_case(142,30,54,46,'#a8602c')+_case(206,40,84,36,'#7a4a86')+_case(222,8,50,32,'#c9a24c')][k]
    return finish(paint([(cs,dict(bevel=6)),(g+P('M24,92 H340 V236 H24Z',u,o,4),dict(bevel=8)),(P('M12,74 H352 Q352,96 340,98 H24 Q12,96 12,74Z','#3a3038',o,4),dict(bevel=7)),(ppl,dict(bevel=3)),(L('M34,196 H330','#ffd36a',5)+P('M4,232 H360 V250 H4Z','#2a2730',o,3),dict(bevel=4)),(_wheel(82,262,28,'#8a8f98')+_wheel(282,262,28,'#8a8f98'),dict(bevel=5))],364,300,1),outline=8)
@lru_cache(None)
def loco(): return _png('loco',_loco)
@lru_cache(None)
def wagon(k): return _png(f'wagon{k}',lambda:_wagon(k))
# ------------------------------------------------------------------ Canada as a house (cutaway). 1500x800, floor y=690, back door x 60..210, front door x 1290..1440
HS=(1500,800); FLOOR=690
def _house_back():
    o='#2a1712'; g,u=grad([(0,'#ffe9bd'),(1,'#e9bf80')]); r,v=grad([(0,'#f0573e'),(1,'#a81f16')]); f,fu=grad([(0,'#b87a44'),(1,'#7a4522')])
    roof=r+P('M20,330 L230,90 H1270 L1480,330Z',v,o,7)+''.join(L(f'M{230-210*q:.0f},{90+240*q:.0f} H{1270+210*q:.0f}','#7d130c',4,'opacity=".6"') for q in(.2,.4,.6,.8))+''.join(L(f'M{260-190*((j+.0)/5):.0f},{90+48*j} m{i*62+(31 if j%2 else 0)},0 v48','#7d130c',3,'opacity=".45"') for j in range(5) for i in range(16))
    ch=P('M1020,120 V10 h90 V120Z','#a8604a',o,6)+P('M1008,-2 h114 v22 h-114Z','#ead8b6',o,5)
    leaf='M0,-60 L12,-36 L30,-44 L24,-14 L46,-30 L50,-16 L68,-12 L50,8 L56,20 L16,18 L4,22 L4,50 H-4 L-4,22 L-16,18 L-56,20 L-50,8 L-68,-12 L-50,-16 L-46,-30 L-24,-14 L-30,-44 L-12,-36Z'
    wall=g+P('M60,330 H1440 V690 H60Z',u,o,7)+''.join(L(f'M{x},336 V600','#d9a55e',14,'opacity=".28"') for x in range(110,1440,70))+P('M60,600 H1440 V690 H60Z','#a86a3c','#5a3218',4)+''.join(P(f'M{x},612 h96 v64 h-96Z','#b87a48','#6b3d1c',3) for x in range(240,1260,116))
    def pic(x,y,w,h,inner): return P(f'M{x},{y} h{w} v{h} h{-w}Z','#e2b64a','#5a3a0c',4)+P(f'M{x+12},{y+12} h{w-24} v{h-24} h{-w+24}Z','#dff0f6','#5a3a0c',3)+inner
    pics=pic(330,390,150,120,P('M344,496 l36,-54 l26,30 l22,-40 l38,64Z','#6f8fa8','#33445c',3)+P('M371,456 l9,-14 l11,13Z','#fff'))+pic(1010,390,150,120,P(leaf,'#e8301f','#7d130c',3,'transform="translate(1085 452) scale(.72)"'))+pic(690,380,130,150,P('M704,516 V470 q50,-20 102,0 V516Z','#3d86b8','#1d4a6b',3)+P('M730,470 l25,-46 l24,46Z','#fff7e4','#5a4a3a',3)+P('M722,474 h66 l-10,18 h-46Z','#8a4a24','#3a1c0c',3))
    lamp=''.join(L(f'M{x},330 V372',o,6)+P(f'M{x-40},404 Q{x},352 {x+40},404Z','#ffd65a','#6b4a10',4)+E(x,410,14,12,'#fffbe0','#c98a1c',3) for x in(560,920))
    floor=f+P('M50,684 H1450 L1470,730 H30Z',fu,o,6)+P('M300,692 H1200 L1230,718 H270Z','#c2343a','#5e1015',4)+L('M320,705 H1180','#ffd98a',5,'stroke-dasharray="22 12"')
    def hole(x): return P(f'M{x},690 V470 Q{x+75},400 {x+150},470 V690Z','#8fd0ef','#2a1712',6)+P(f'M{x+4},690 V600 Q{x+75},580 {x+146},600 V690Z','#d9b44c' if x<700 else '#2f7fae','none')
    return finish(paint([(ch,{}),(roof,dict(bevel=14)),(wall,dict(bevel=8,k=.2)),(hole(60)+hole(1290),dict(bevel=2)),(pics,dict(bevel=5)),(lamp,dict(bevel=6)),(floor,dict(bevel=5))],*HS,1),outline=14)
def _house_front():
    """door frames and leaves that people pass behind"""
    o='#2a1712'
    def frame(x,c): return P(f'M{x-18},694 V466 Q{x+75},376 {x+168},466 V694 H{x+144} V476 Q{x+75},410 {x+6},476 V694Z',c,o,6)
    def leaf(x0,x1,c): d=-14 if x1<x0 else -14; return P(f'M{x0},694 V474 L{x1},444 V724Z',c,o,6)+L(f'M{(x0*3+x1)/4},{490} V690 M{(x0+x1*3)/4},{476} V704',dk(c,.35),4)+E((x0+3*x1)/4,590,8,9,'#ffd45a','#6b4a10',3)
    return paint([(leaf(54,-8+20,'#c8762c')+leaf(1446,1492,'#2f7fae'),dict(bevel=6)),(frame(60,'#f4e6c4')+frame(1290,'#f4e6c4'),dict(bevel=8))],*HS,1)
@lru_cache(None)
def house():
    b=_png('house_b',_house_back); f=_png('house_f',_house_front); return b,f,(b.shape[1]-HS[0])//2
# ------------------------------------------------------------------ ship, ruler, pencil
def _ship():
    o='#2a1a10'; g,u=grad([(0,'#b8743c'),(1,'#5e3416')]); s=''
    for x,h0 in((150,250),(270,300),(385,235)):
        s+=L(f'M{x},400 V{390-h0}',o,12)+L(f'M{x},400 V{390-h0}','#c98f52',6)
    sl=''
    for x,h0,w in((150,250,104),(270,300,128),(385,235,96)):
        n=3; 
        for i in range(n):
            y=390-h0+12+i*(h0-60)/n; ww=w*(.62+.19*i); hh=(h0-60)/n-7; sl+=P(f'M{x-ww/2},{y} H{x+ww/2} Q{x+ww/2+18},{y+hh/2} {x+ww/2+4},{y+hh} H{x-ww/2+4} Q{x-ww/2+18},{y+hh/2} {x-ww/2},{y}Z','#fdf5df','#6b5a40',3.5)
    fl=''.join(P(f'M{x},{390-h0} q24,-12 44,2 l0,16 q-22,-12 -44,2Z','#d3202c','#5e0d12',2.5) for x,h0 in((150,250),(270,300),(385,235)))
    hull=g+P('M44,372 L70,366 H440 L520,340 L470,420 Q452,452 410,456 H140 Q84,450 66,420Z',u,o,5)+P('M58,392 H492 L486,404 H62Z','#f0d9a0',o,2.5)+''.join(P(f'M{x},412 h16 v14 h-16Z','#22130a','#ffcf7a',2) for x in range(110,440,42))+L('M500,350 L560,316',o,9)+L('M556,318 L385,175 M60,370 L150,150',o,2.5)
    return finish(paint([(s,dict(bevel=3)),(sl,dict(bevel=10,k=.3)),(fl,dict(bevel=3)),(hull,dict(bevel=10))],580,470,1),outline=8)
@lru_cache(None)
def ship(): return _png('ship',_ship)
def _ruler():
    g,u=grad([(0,'#ffe2a0'),(.5,'#f0bd62'),(1,'#d9963c')]); w,h=2200,210; o='#5a3410'; s=g+P(f'M6,6 H{w-6} V{h-6} H6Z',u,o,8)
    s+=''.join(L(f'M20,{y} C600,{y+9} 1400,{y-8} {w-20},{y+3}','#c98634',2.5,'opacity=".5"') for y in range(70,h-10,17))
    for i in range(0,106):
        x=50+i*20; s+=L(f'M{x},8 V{70 if i%10==0 else 52 if i%5==0 else 36}','#3a200a',5 if i%10==0 else 3.4)
    s+=P(f'M14,{h-26} H{w-14} V{h-14} H14Z','#8d98a6','#4a5360',2)
    s+=E(w-60,120,20,20,'#7a5a34',o,5)
    return paint([(s,dict(bevel=9,k=.35))],w,h,1,tex=.05)
@lru_cache(None)
def ruler():
    def mk():
        im=_ruler(); from people import _mask
        for i in range(11):
            m=_mask(str(i),'mont',46,pad=0); y,x=78,50+i*200-m.shape[1]//2; 
            if x<4 or x+m.shape[1]>im.shape[1]-4: continue
            d=im[y:y+m.shape[0],x:x+m.shape[1],:3]; a=m[...,None]/255.; d[:]=(d*(1-a)+np.array([12,32,60])*a).astype(np.uint8)
        return im
    return _png('ruler',mk)
def _pencil():
    """points down-left, tip at (30,720)"""
    o='#3a200a'; y,u=grad([(0,'#ffe060'),(.34,'#ffc21c'),(.36,'#f2a20c'),(.68,'#f2a20c'),(.7,'#c97a08'),(1,'#a85f06')],0,0,1,0); m,v=grad([(0,'#f4f7fa'),(.5,'#98a4b2'),(1,'#56606e')],0,0,1,0)
    s=y+m+P('M-34,-650 V-120 L0,0 L34,-120 V-650Z','#f3cf9c',o,5)+P('M-34,-650 V-128 q11,20 23,0 q11,20 22,0 q12,20 23,0 V-650Z',u,o,5)+P('M-11,-40 L0,0 L11,-40Z','#22202a','#0c0b10',3)+P('M-37,-712 H37 V-646 H-37Z',v,o,5)+L('M-37,-694 H37 M-37,-664 H37','#4a5360',4)+P('M-35,-712 Q-37,-762 0,-764 Q37,-762 35,-712Z','#f07a86','#7a2030',5)
    return finish(paint([(f'<g transform="translate(40 720) rotate(32)">{s}</g>',dict(bevel=9,k=.3))],520,760,1),outline=9)
@lru_cache(None)
def pencil(): return _png('pencil',_pencil)
def pencil_tip(): im=pencil(); p=(im.shape[1]-520)/2; return (40+p)/im.shape[1],(720+p)/im.shape[0]
# ------------------------------------------------------------------ the defenders of 1812: same walk cycle, their own clothes
def _troop_ns(kind):
    src=open(ROOT+'/src/art_soldiers.py').read(); R={
     'brit':{'#2f55b0':'#c4242a','#223f86':'#8c1820','#c8402c':'#27418c','#b83324':'#27418c','#efe9dc':'#a3a8b2','#bfb6aa':'#7d828c','#3c4a72':'#3a3a42','#4b5c8c':'#4a4a54'},
     'mil':{'#2f55b0':'#8a6a44','#223f86':'#64492c','#c8402c':'#b83a2c','#b83324':'#64492c','#efe9dc':'#7c8794','#bfb6aa':'#596470','#f7f3e6':'#c49a5c','#3c4a72':'#5d6b3e','#4b5c8c':'#74844e'},
     'ind':{'#2f55b0':'#2e5f8a','#223f86':'#1f4566','#c8402c':'#d9a441','#b83324':'#d9a441','#efe9dc':'#c89c62','#bfb6aa':'#97713f','#f7f3e6':'#b5382c','#3c4a72':'#b5382c','#4b5c8c':'#cf5a44','#e8b48c':'#c98c62','#5a3218':'#1a1216','#f6cda6':'#e0ab80','#c98a62':'#a46a44'}}[kind]
    for a,b in R.items(): src=src.replace(a,b)
    ns={}; exec(compile(src.split('def redcoat')[0],'s3_'+kind,'exec'),ns)
    if kind=='mil':
        def hat(x,y,s=1,flip=1,**k): g,u=grad([(0,'#5f86b8'),(1,'#2c4a78')],0,0,1,.6); T=f'<g transform="translate({x} {y})">'; return [(T+g+P('M-32,-2 Q-36,-44 -6,-52 Q18,-54 30,-30 Q34,-14 31,-2Z',u,'#14233f',2.6)+P('M-22,-42 Q-48,-40 -50,-14 L-42,-12 Q-38,-26 -20,-28Z',u,'#14233f',2.4)+'</g>',dict(bevel=8,k=.4)),(T+P('M-34,-12 Q0,-20 34,-12 L33,4 Q0,-4 -33,4Z','#c0473a','#4a1210',2.2)+'</g>',dict(bevel=5))]
        ns['shako']=hat
    if kind=='ind':
        def wrap(x,y,s=1,flip=1,**k):
            T=f'<g transform="translate({x} {y})">'
            return [(T+P('M-24,-6 Q-40,30 -34,72 Q-22,78 -12,70 Q-18,30 -4,6Z','#1e161c','#0a070a',2.4)+'</g>',dict(bevel=7,k=.4)),(T+'<g transform="rotate(-24 -14 -26)">'+P('M-14,-24 Q-30,-66 -14,-104 Q2,-66 -10,-24Z','#f7f2e4','#5a4a3a',2.2)+P('M-19,-84 Q-15,-100 -14,-104 Q-8,-94 -7,-82Z','#2a1c16','#2a1c16',1)+L('M-13,-26 V-96','#8a7a62',2)+'</g></g>',dict(bevel=4)),(T+P('M-32,2 Q-38,-34 -4,-38 Q30,-38 32,-10 Q32,2 28,4 Q0,-8 -32,2Z','#c23a34','#5a0f0f',2.6)+L('M-31,-10 Q0,-26 31,-8 M-26,-24 Q2,-36 27,-22','#f2c65a',3.4)+'</g>',dict(bevel=8,k=.4))]
        ns['shako']=wrap
    return ns['us_soldier']
_bk={}
NP=16
def _bank(kind):
    if kind not in _bk:
        fn=AS+f'bank_{kind}.npz'
        if not os.path.exists(fn):
            f=_troop_ns(kind); A=np.stack([finish(paint(f(2*np.pi*i/NP),300,498,.9),outline=7) for i in range(NP)]); t=fn+f'.{os.getpid()}.npz'; np.savez_compressed(t,a=A); os.replace(t,fn)
        _bk[kind]=np.load(fn)['a']
    return _bk[kind]
def defender(f,kind,x,y,h,u,flip=True,a=1.,rot=0.,squash=1.):
    """feet at (x,y), h body height px; u = phase 0..1 (.25 = legs braced)"""
    B=_bank(kind); im=B[int(np.floor(u*NP))%NP]; sprite(f,im,x,y,h*im.shape[0]/410.,rot=rot,squash=squash,a=a,anchor=(.5,(478*.9+32)/(498*.9+64)),flip=flip)
# ------------------------------------------------------------------ rasters
OREG=[(-109,42),(-109.3,42.9),(-110.1,43.8),(-111.2,44.6),(-113,44.5),(-114,45.6),(-113.2,46.3),(-112.4,46.9),(-113.2,48.2),(-114,49.2),(-115.2,50.4),(-116.6,51.6),(-118.2,52.4),(-119.8,53.3),(-120.6,54),(-121.4,54.667)]
def rasters():
    """Oregon Country mask (42 to 54 40'), the 100 km band, light points of the population"""
    from shapes import mask,border_lines
    w,h=plate_size('full'); fo=CA+'mask_full_oregon.npy'
    if not os.path.exists(fo):
        ll=OREG+[(x,54.667) for x in np.arange(-122,-136,-1.)]+[(-136,48),(-128,42)]+[(x,42.) for x in np.arange(-127,-109,1.)]; q=np.array(ll); x,y=ll2w(q[:,0],q[:,1]); u,v=w2plate('full',x,y); m=np.zeros((h,w),np.uint8)
        cv2.fillPoly(m,[np.round(np.stack([u,v],1)*16).astype(np.int32)],255,cv2.LINE_AA,4); m=cv2.min(m,np.ascontiguousarray(mask('full','land'))); t=fo+f'.{os.getpid()}.npy'; np.save(t,m); os.replace(t,fo)
    fb=CA+'s3_band.npy'
    if not os.path.exists(fb):
        q=np.full((h,w),255,np.uint8)
        for l in border_lines('usa_canada'): u,v=w2plate('full',l[:,0],l[:,1]); cv2.polylines(q,[np.round(np.stack([u,v],1)*16).astype(np.int32)],False,0,2,cv2.LINE_AA,4)
        q[np.asarray(mask('full','usa'))>128]=0; d=cv2.distanceTransform((q>128).astype(np.uint8),cv2.DIST_L2,5)*1.5; b=np.clip((104-d)/8,0,1)*np.asarray(mask('full','canada')); np.save(fb,b.astype(np.uint8))
    fp=CA+'s3_pop.npy'
    if not os.path.exists(fp):
        F=json.load(open(ROOT+'/data/ne_10m_populated_places_simple.json'))['features']; r=np.random.default_rng(5); P_=[]
        cm=np.asarray(mask('full','canada'))
        for f in F:
            p=f['properties']
            if p.get('adm0name')!='Canada': continue
            n=max(p.get('pop_max') or 0,500); x,y=ll2w(p['longitude'],p['latitude']); k=int(max(1,n/9000)); s=6+22*min(1,(n/3e6))**.5
            q=np.stack([x+r.normal(0,s,k)*r.uniform(.5,2.2,k),y+r.normal(0,s,k)*r.uniform(.5,2.2,k),r.uniform(.5,1,k)],1); P_.append(q)
        a=np.vstack(P_); u,v=w2plate('full',a[:,0],a[:,1]); ok=cm[np.clip(v.astype(int),0,h-1),np.clip(u.astype(int),0,w-1)]>100; np.save(fp,a[ok])
@lru_cache(1)
def band(): rasters(); return np.load(CA+'s3_band.npy')
@lru_cache(1)
def pop_pts(): rasters(); return np.load(CA+'s3_pop.npy')
if __name__=='__main__':
    rasters(); L_=[mill(0),mill(1),mill(2),loco(),wagon(0),wagon(1),wagon(2),house()[0],house()[1],ship(),ruler(),pencil()]+[_bank(k)[i] for k in('brit','mil','ind') for i in(4,0)]+[icon(n) for n in('Luggage','Magnet','Moose','Top hat')]; o=[]
    for im in L_:
        s=min(380/im.shape[0],470/im.shape[1]); c=np.full((400,480,3),(120,150,130),np.uint8); sprite(c,im,240,200,im.shape[0]*s); o.append(c)
    o+=[o[0]*0]*(-len(o)%5); cv2.imwrite(ROOT+'/work/s3_art.jpg',cv2.resize(np.vstack([np.hstack(o[i:i+5]) for i in range(0,len(o),5)]),None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA)); print(len(pop_pts()),sum(1 for _ in pop_pts()))
