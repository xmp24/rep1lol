"""Art of section 5 (keys, scissors, signatures, parliament, hotel, flags, coins, bases). get(name)->BGRA sprite, cached in assets/s5_*.png"""
import glob,os
from functools import lru_cache
from artkit import *
B='#f0b52c'; OL='#5e3404'; FE='/home/claude/microsoft/fluentui-emoji/assets/'
def gold(): return grad([(0,'#fff3ad'),(.42,'#f3b92b'),(1,'#a9640c')],0,0,.7,1)
LEAF='M0,-56 L10,-36 L24,-44 L19,-14 L34,-28 L38,-18 L54,-20 L48,-2 L56,4 L26,24 L30,34 L4,30 L4,56 H-4 L-4,30 L-30,34 L-26,24 L-56,4 L-48,-2 L-54,-20 L-38,-18 L-34,-28 L-19,-14 L-24,-44 L-10,-36Z'
def star(r,c,ol=None,x=0,y=0,k=.42):
    p=' L'.join(f'{x+(r if i%2==0 else r*k)*np.sin(i*np.pi/5):.1f},{y-(r if i%2==0 else r*k)*np.cos(i*np.pi/5):.1f}' for i in range(10)); return P('M'+p+'Z',c,ol,4)
def key(kind):
    """canvas 300x640, hole of the bow at (150,52), teeth down"""
    g,u=gold(); L1=[]
    L1.append((g+P('M136,250 H164 V560 Q164,590 150,596 Q136,590 136,560Z',u,OL,5)+P('M160,470 H236 V498 H214 V516 H236 V548 H160Z',u,OL,5)+P('M160,400 H214 V432 H160Z',u,OL,5),dict(bevel=10,k=.6)))
    L1.append((g+P('M122,262 h56 v22 h-56Z M126,300 h48 v18 h-48Z',u,OL,4.5),dict(bevel=8,k=.6)))
    L1.append((g+L('M150,20 a32,32 0 1 0 .1,0',OL,30)+L('M150,20 a32,32 0 1 0 .1,0','#f0b52c',20),dict(bevel=8,k=.6)))
    L1.append((g+E(150,176,106,100,u,OL,6),dict(bevel=20,k=.6)))
    c={'star':('#2b57b0','#132c66'),'globe':('#1f8fc4','#0b4a74'),'scroll':('#c8262c','#6d0d14'),'plain':('#6f7f96','#333f52')}[kind]; r,v=rgrad([(0,lt(c[0],.35)),(.6,c[0]),(1,c[1])],.5,.5,.6,.38,.32); L1.append((r+E(150,176,76,72,v,OL,5),dict(bevel=-0,k=0,sh=.1)))
    if kind=='star': e=star(56,'#ffffff','#2a3550',150,180)
    elif kind=='globe': e=E(150,176,46,46,'#e9f7ff','#0b3a5c',5)+L('M104,176 H196 M150,130 V222 M150,130 Q112,176 150,222 M150,130 Q188,176 150,222 M112,152 H188 M112,200 H188','#1f6d9c',5)
    elif kind=='scroll': e=P('M116,136 H184 V212 Q184,222 174,222 H126 Q116,222 116,212Z','#fbeecb','#5a3a12',5)+L('M128,154 H172 M128,170 H172 M128,186 H160','#7a5524',6)+E(168,206,11,11,'#e8453a','#7a0a0e',3)
    else: e=f'<g transform="translate(150 178) scale(.95)">{P(LEAF,"#ffffff","#333f52",3)}</g>'
    L1.append((e,dict(bevel=6,k=.35,sh=.4))); return finish(paint(L1,300,640,1.),outline=11)
def ring():
    d='M210,40 a170,170 0 1 0 .1,0'; return finish(paint([(L(d,OL,42),dict(bevel=0,sh=0)),(L(d,'#eab02a',32),dict(bevel=15,k=.75)),(L('M80,118 A170,170 0 0 1 170,48','#fff6c8',7,'opacity=".85"'),dict(bevel=0,sh=0))],420,420,1.),outline=9)
def blade():
    """one half of the scissors, canvas 580x1000 (.8), pivot at anchor (.5,.473), blade up, handle down-left"""
    s,v=grad([(0,'#ffffff'),(.45,'#cfd9e8'),(1,'#7787a3')],0,0,1,0); h,w=grad([(0,'#ff8a5c'),(.5,'#e8392c'),(1,'#8f120f')],0,0,.8,1)
    T=lambda q:f'<g transform="translate(78 0)">{q}</g>'
    return finish(paint([(s+T(P('M176,520 L172,360 Q176,120 214,20 Q246,180 250,520Z',v,'#27324a',6)),dict(bevel=16,k=.5)),(h+T(L('M212,500 Q190,600 150,660','#5c0a0a',62)+L('M212,500 Q190,600 150,660','#df3527',50)),dict(bevel=18,k=.5)),
      (T(L('M130,650 a104,130 18 1 0 .1,0','#5c0a0a',62)+L('M130,650 a104,130 18 1 0 .1,0','#ea4030',50)),dict(bevel=20,k=.6)),(T(E(212,470,26,26,'#f3c13a',OL,5)+L('M198,470 h28','#7a4a08',6)),dict(bevel=9,k=.6))],580,1000,.8),outline=10)
def paper(title,k):
    """legal page 460x600 with an empty signature line at y=500; signature() draws on it"""
    ink='#2b2440'; ic={'globe':E(230,150,38,38,'#dff2ff','#1b5f8c',6)+L('M192,150 H268 M230,112 V188 M230,112 Q200,150 230,188 M230,112 Q260,150 230,188','#1b5f8c',5),
     'law':P('M176,186 h108 v12 h-108Z M186,126 L230,100 L274,126Z','#c69a3c',OL,4)+''.join(P(f'M{x},132 h14 v50 h-14Z','#e8c87a',OL,3.5) for x in(190,223,256)),'army':P('M176,176 Q176,112 230,108 Q284,112 284,176 L298,186 H162Z','#6d7f4a','#2d3818',5)}[k]
    g,u=grad([(0,'#fffaf0'),(1,'#ecd9b0')],0,0,.6,1); t=f'<text x="230" y="78" font-family="DejaVu Serif" font-weight="bold" font-size="36" text-anchor="middle" fill="{ink}" textLength="350" lengthAdjust="spacingAndGlyphs">{title}</text>'
    ln=''.join(L(f'M60,{y} H{x}','#8d7c66',7,'opacity=".7"') for y,x in((230,400),(262,400),(294,380),(326,400),(358,300),(396,400),(428,250)))
    return finish(paint([(g+P('M22,20 H438 V580 H22Z',u,'#7a5a2a',5)+L('M36,34 H424 V566 H36Z','#c9a55a',4),dict(bevel=9,k=.3)),(t+ln+ic+L('M70,520 H390',ink,4)+L('M52,498 l20,20 M72,498 l-20,20','#c8262c',6),dict(bevel=0,sh=0))],460,600,1.),outline=9)
def lock(open_):
    g,u=gold(); y=-66 if open_ else 0; sh=f'M92,240 V{150+y} a68,68 0 0 1 136,0 V{240 if not open_ else 130}'
    r,v=rgrad([(0,'#ff6a55'),(.6,'#d8232a'),(1,'#7d0c14')],.5,.5,.6,.35,.3); T=lambda q:f'<g transform="translate(0 70)">{q}</g>'
    return finish(paint([(T(L(sh,'#27324a',50)+L(sh,'#b9c6da',38)),dict(bevel=15,k=.7)),(g+T(P('M40,214 H280 Q298,214 298,232 V400 Q298,430 268,430 H52 Q22,430 22,400 V232 Q22,214 40,214Z',u,OL,7)),dict(bevel=20,k=.55)),(r+T(E(160,322,74,74,v,OL,6)+f'<g transform="translate(160 318) scale(1.0)">{P(LEAF,"#ffffff")}</g>'),dict(bevel=7,k=.4))],320,510,1.),outline=10)
def parliament():
    """Ottawa: gothic centre block with clock tower, canvas 900x640"""
    st,su=grad([(0,'#f0dfb8'),(1,'#b1935f')]); gr,gu=grad([(0,'#6fc0a0'),(1,'#1f6a58')]); o='#3a2c1c'
    def win(x0,x1,y,n,h=44,c='#33507a'): return ''.join(P(f'M{x:.0f},{y+h} v-{h*.65:.0f} q9,-{h*.45:.0f} 18,0 v{h*.65:.0f}Z',c,o,3) for x in np.linspace(x0,x1,n))
    a=st+gr; L1=[]
    L1.append((P('M20,600 Q450,540 880,600 V628 H20Z','#5e8f3f','#29451c',5),dict(bevel=10,k=.4)))
    L1.append((a+P('M90,590 V400 H810 V590Z',su,o,5)+P('M74,404 L120,326 H780 L826,404Z',gu,o,5)+win(116,350,424,7)+win(116,350,510,7)+win(536,768,424,7)+win(536,768,510,7),dict(bevel=10,k=.4)))
    for x in(60,756): L1.append((a+P(f'M{x},596 V366 H{x+84} V596Z',su,o,5)+P(f'M{x-8},370 L{x+42},230 L{x+92},370Z',gu,o,5)+win(x+14,x+52,400,2)+win(x+14,x+52,490,2)+L(f'M{x+42},230 v-34',o,5),dict(bevel=12,k=.45)))
    L1.append((a+P('M372,598 V214 H528 V598Z',su,o,5)+P('M364,218 L450,40 L536,218Z',gu,o,5)+L('M450,42 V2',o,6)+win(392,490,320,3,60)+P('M416,598 v-84 q34,-52 68,0 v84Z','#5b3820',o,5)+L('M372,300 H528 M372,410 H528',o,4),dict(bevel=14,k=.45)))
    L1.append((E(450,258,40,40,'#fffdf2',o,6)+L('M450,258 V230 M450,258 L470,268',o,6),dict(bevel=5,k=.3)))
    L1.append((P('M452,4 h52 v30 h-52Z','#f7f2ea',o,3)+P('M452,4 h13 v30 h-13Z M491,4 h13 v30 h-13Z','#d8232a'),dict(bevel=4,k=.3)))
    return finish(paint(L1,900,640,1.),outline=10)
def hotel():
    """grand white mountain hotel with red roofs, canvas 1200x600"""
    w,wu=grad([(0,'#ffffff'),(1,'#c9cfdb')]); r,ru=grad([(0,'#ef6a4e'),(1,'#a02a1c')]); o='#3a2430'; a=w+r; L1=[]
    def win(x0,x1,ys,n,c='#ffd873'): return ''.join(P(f'M{x:.0f},{y} h18 v28 h-18Z',c,'#5a4634',2.6) for y in ys for x in np.linspace(x0,x1,n))
    L1.append((P('M10,560 Q300,500 600,530 Q900,500 1190,560 Q900,598 600,596 Q300,598 10,560Z','#4f8a3c','#22401a',5),dict(bevel=12,k=.4)))
    L1.append((a+P('M150,548 V300 H1050 V548Z',wu,o,5)+P('M136,304 L178,224 H1022 L1064,304Z',ru,o,5)+win(186,390,(326,380,434),8)+win(796,1000,(326,380,434),8)+''.join(P(f'M{x-17},270 L{x},236 L{x+17},270 V286 H{x-17}Z',wu,o,3) for x in(230,300,370,830,900,970)),dict(bevel=10,k=.35)))
    L1.append((P('M160,548 V484 H1040 V548Z','#7a5a48',o,4)+''.join(P(f'M{x},484 h11 v64 h-11Z','#ffffff',o,2.5) for x in range(168,1040,40))+P('M146,488 L160,470 H1040 L1054,488Z','#d6503a',o,4),dict(bevel=4,k=.3)))
    L1.append((a+P('M470,548 V262 H730 V548Z',wu,o,5)+P('M452,268 L600,164 L748,268Z',ru,o,5)+win(496,686,(292,346,400),6)+P('M556,548 v-74 q44,-46 88,0 v74Z','#6b3a20',o,5)+E(600,234,20,20,'#ffd873',o,4),dict(bevel=12,k=.4)))
    for x in(104,436,696,1012):
        big=x in(436,696); h=130 if big else 190; L1.append((a+P(f'M{x},548 V{h+70} H{x+84} V548Z',wu,o,5)+P(f'M{x-14},{h+76} L{x+42},{h-70} L{x+98},{h+76}Z',ru,o,5)+win(x+12,x+54,(h+96,h+150,h+204,h+258),2)+L(f'M{x+42},{h-70} v-38',o,5)+P(f'M{x+44},{h-108} l34,11 l-34,11Z','#2f6fd0',o,3),dict(bevel=12,k=.45)))
    return finish(paint(L1,1200,600,1.),outline=10)
def coin(sym,rim='#dfe6ef',mid='#aab6c8',dark='#5d6a80',ink='#3a465c'):
    g,u=grad([(0,lt(rim,.6)),(.45,rim),(1,dark)],0,0,.8,1); fs=150 if len(sym)<2 else 104 if len(sym)<3 else 80
    t=lambda c,dx: f'<text x="{150+dx}" y="{150+fs*.36+dx}" font-family="DejaVu Sans" font-weight="bold" font-size="{fs}" text-anchor="middle" fill="{c}">{sym}</text>'
    return finish(paint([(g+E(150,150,132,132,u,dk(dark,.5),5),dict(bevel=14,k=.5)),(E(150,150,102,102,mid,dark,4),dict(bevel=8,k=-.35,sh=.1)),(t(ink,4)+t('#ffffff',0),dict(bevel=4,k=.3,sh=.3))],300,300,1.),outline=8)
def base():
    """military base: hangar, radar dome, tower; canvas 520x420"""
    m,mu=grad([(0,'#b9c6a2'),(1,'#5f7048')]); w,wu=grad([(0,'#ffffff'),(1,'#a9b4c6')]); o='#1e2a1c'; a=m+w
    return finish(paint([(P('M16,370 Q260,320 504,370 Q500,404 260,404 Q20,404 16,370Z','#8a8f88','#33382f',5)+L('M70,382 H450','#ffffff',6,'stroke-dasharray="34 22"'),dict(bevel=9,k=.4)),(a+P('M50,366 V262 Q150,140 250,262 V366Z',mu,o,6)+P('M86,366 V282 Q150,206 214,282 V366Z','#2c3a2a',o,5),dict(bevel=14,k=.5)),
      (a+P('M300,366 V300 H440 V366Z',mu,o,5)+E(370,250,66,66,wu,o,5)+L('M308,232 Q370,262 432,232 M320,286 Q370,304 420,286 M370,184 Q340,250 370,316','#8795ab',4),dict(bevel=22,k=.4)),(L('M262,366 V60','#2b3344',12)+L('M262,366 V60','#d9e0ea',6),dict(bevel=3,k=.4)),
      (''.join(P(f'M266,{62+i*12} h120 v12 h-120Z','#d3283a' if i%2==0 else '#ffffff') for i in range(7))+P('M266,62 h52 v48 h-52Z','#24428c')+''.join(star(7,'#ffffff',None,x,y) for x in(278,292,306) for y in(74,87,100))+P('M266,62 h120 v84 h-120Z','none','#26304a',4),dict(bevel=5,k=.35))],520,420,1.),outline=10)
def bubble(s):
    n=max(330,len(s)*58+110); g,u=grad([(0,'#ffffff'),(1,'#e9eef8')]); d=f'M60,24 H{n-60} Q{n-20},24 {n-20},66 V130 Q{n-20},172 {n-60},172 H150 L84,232 L104,172 H60 Q20,172 20,130 V66 Q20,24 60,24Z'
    return finish(paint([(g+P(d,u,'#1c2748',7),dict(bevel=8,k=.25)),(f'<text x="{n/2}" y="126" font-family="Montserrat" font-weight="900" font-size="78" text-anchor="middle" fill="#1c2748">{s}</text>',dict(bevel=0,sh=0))],n,250,1.),outline=8)
def boat():
    """little paper-sail boat, canvas 520x520, deck centre (270,372)"""
    w,wu=grad([(0,'#ffffff'),(1,'#cfd8e6')]); b,bu=grad([(0,'#c9803e'),(1,'#6d3a14')]); o='#33200e'
    return finish(paint([(L('M250,400 V40',o,16)+L('M250,400 V40','#b98146',8),dict(bevel=4)),(w+P('M262,60 Q420,190 434,330 H262Z',wu,o,5)+P('M238,90 Q130,230 110,330 H238Z',wu,o,5)+f'<g transform="translate(328 250) scale(.8)">{P(LEAF,"#d8232a")}</g>',dict(bevel=16,k=.4)),(b+P('M50,372 H474 Q450,474 370,480 H160 Q80,470 50,372Z',bu,o,6)+L('M66,404 H458 M84,438 H440','#4d280c',4),dict(bevel=16,k=.5))],520,520,1.),outline=9)
# 44 delegations of July 1944: (layout, colours, emblem colour)
FL={'US':0,'GB':0,'CA':('h1',['#c8202c']),'AU':('h1',['#1d3a8a']),'NZ':('h1',['#1d3a8a']),'IN':('h1',['#c8202c']),'ZA':('h',['#f08a24','#ffffff','#1d3a8a']),'SU':('h1',['#d01c1c'],'#ffd83a'),'CN':('h1',['#d5242c'],'#ffffff'),'FR':('v',['#24469c','#ffffff','#e0303a']),'BE':('v',['#1a1a1a','#ffd83a','#e0303a']),'NL':('h',['#c8202c','#ffffff','#24469c']),'LU':('h',['#e0303a','#ffffff','#4fb2e6']),'NO':('x',['#c8202c','#ffffff','#1d3a8a']),'IS':('x',['#24469c','#ffffff','#e0303a']),'GR':('h',['#2f78c8','#ffffff','#2f78c8','#ffffff','#2f78c8']),'PL':('h',['#ffffff','#dc2040']),'CZ':('h',['#ffffff','#d5242c'],'#24469c'),'YU':('h',['#24469c','#ffffff','#d5242c'],'#ffd83a'),
 'MX':('v',['#1f7a48','#ffffff','#c8202c'],'#8a5a20'),'BR':('h1',['#1f8f48'],'#ffd83a'),'CL':('h',['#ffffff','#d5242c'],'#24469c'),'CO':('h',['#ffd83a','#ffd83a','#24469c','#c8202c']),'VE':('h',['#ffd83a','#24469c','#c8202c']),'EC':('h',['#ffd83a','#ffd83a','#24469c','#c8202c'],'#8a5a20'),'PE':('v',['#d5242c','#ffffff','#d5242c']),'BO':('h',['#d5242c','#ffd83a','#1f8f48']),'PY':('h',['#d5242c','#ffffff','#24469c']),'UY':('h',['#ffffff','#2f78c8','#ffffff','#2f78c8','#ffffff'],'#ffd83a'),'CR':('h',['#24469c','#ffffff','#d5242c','#ffffff','#24469c']),'CU':('h',['#24469c','#ffffff','#24469c','#ffffff','#24469c'],'#d5242c'),'DO':('v',['#ffffff'],'#ffffff'),'HT':('h',['#24469c','#d5242c']),'GT':('v',['#6fb8e8','#ffffff','#6fb8e8']),'HN':('h',['#2f78c8','#ffffff','#2f78c8'],'#2f78c8'),'NI':('h',['#2f78c8','#ffffff','#2f78c8']),'SV':('h',['#24469c','#ffffff','#24469c'],'#ffd83a'),'PA':('v',['#ffffff','#d5242c'],'#24469c'),'EG':('h1',['#1f7a48'],'#ffffff'),'ET':('h',['#1f8f48','#ffd83a','#d5242c']),'LR':('h',['#c8202c','#ffffff','#c8202c','#ffffff','#c8202c'],'#24469c'),'IR':('h',['#1f8f48','#ffffff','#d5242c'],'#ffd83a'),'IQ':('h',['#1a1a1a','#ffffff','#1f7a48'],'#d5242c'),'PH':('h',['#24469c','#d5242c'],'#ffffff')}
def jack(w,h): return P(f'M0,0 H{w} V{h} H0Z','#22408f')+L(f'M0,0 L{w},{h} M{w},0 L0,{h}','#ffffff',h*.2)+L(f'M0,0 L{w},{h} M{w},0 L0,{h}','#d5242c',h*.08)+L(f'M{w/2},0 V{h} M0,{h/2} H{w}','#ffffff',h*.32)+L(f'M{w/2},0 V{h} M0,{h/2} H{w}','#d5242c',h*.18)
def flag(c):
    """desk flag on a pole, canvas 200x240, foot (28,232)"""
    w,h=150,100
    if c=='US': b=''.join(P(f'M0,{i*h/7:.1f} H{w} V{(i+1)*h/7:.1f} H0Z','#d3283a' if i%2==0 else '#ffffff') for i in range(7))+P('M0,0 H66 V57 H0Z','#24428c')+''.join(star(8,'#ffffff',None,x,y) for x in(12,33,54) for y in(13,29,45))
    elif c=='GB': b=jack(w,h)
    else:
        f=FL[c]; k,co=f[0],f[1]; n=len(co)
        if k=='h': b=''.join(P(f'M0,{i*h/n:.1f} H{w} V{(i+1)*h/n:.1f} H0Z',q) for i,q in enumerate(co))
        elif k=='v': b=''.join(P(f'M{i*w/n:.1f},0 H{(i+1)*w/n:.1f} V{h} H{i*w/n:.1f}Z',q) for i,q in enumerate(co))
        elif k=='x': b=P(f'M0,0 H{w} V{h} H0Z',co[0])+L(f'M54,0 V{h} M0,50 H{w}',co[1],28)+L(f'M54,0 V{h} M0,50 H{w}',co[2],13)
        else: b=P(f'M0,0 H{w} V{h} H0Z',co[0])+(f'<svg width="75" height="50">{jack(75,50)}</svg>' if c in('CA','AU','NZ','IN') else '')
        if c in('AU','NZ'): b+=star(9,'#ffffff',None,115,25)+star(9,'#ffffff',None,115,75)+star(8,'#ffffff',None,95,50)+star(8,'#ffffff',None,135,48)+(star(13,'#ffffff',None,37,76) if c=='AU' else '')
        if c in('CA','IN'): b+=E(112,58,15,17,'#ffffff')+E(112,58,9,11,'#1f8f48' if c=='CA' else '#ffd83a')
        if len(f)>2:
            if c=='BR': b+=P('M75,10 L138,50 L75,90 L12,50Z','#ffd83a')+E(75,50,24,24,'#24469c')
            elif c=='CN': b+=P('M0,0 H75 V50 H0Z','#24469c')+E(37,25,13,13,'#ffffff')
            elif c in('SU',): b+=star(14,f[2],None,30,28)
            elif c in('CZ','CU','PH'): b+=P('M0,0 L66,50 L0,100Z',f[2])+(star(13,'#ffffff',None,22,52) if c=='CU' else '')
            elif c in('CL','LR'): b+=P('M0,0 H50 V50 H0Z',f[2])+star(15,'#ffffff',None,25,26)
            elif c=='PA': b=P('M0,0 H150 V100 H0Z','#ffffff')+P('M75,0 H150 V50 H75Z','#d5242c')+P('M0,50 H75 V100 H0Z','#24469c')+star(14,'#24469c',None,37,26)+star(14,'#d5242c',None,112,76)
            elif c=='DO': b=P('M0,0 H150 V100 H0Z','#d5242c')+P('M0,0 H75 V50 H0Z M75,50 H150 V100 H75Z','#24469c')+L('M75,0 V100 M0,50 H150','#ffffff',26)
            elif c=='EG': b+=E(72,50,28,28,'#ffffff')+E(82,50,23,23,'#1f7a48')+star(9,'#ffffff',None,88,50)
            elif c=='UY': b+=P('M0,0 H50 V60 H0Z','#ffffff')+E(25,30,15,15,f[2])
            elif c=='IQ': b+=P('M0,0 L48,20 V80 L0,100Z',f[2])
            else: b+=E(75,50,13,13,f[2],'#5a3a12',2)
    return finish(paint([(L('M28,232 V8','#5a3a10',11)+L('M28,232 V8','#f0c04a',6)+E(28,9,8,8,'#ffe07a','#7a4a08',2),dict(bevel=3,k=.4)),(f'<svg x="32" y="16" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'+L(f'M32,16 h{w} v{h} h-{w}Z','#26304a',4),dict(bevel=9,k=.3))],200,240,1.),outline=6)
def helmet():
    m,mu=grad([(0,'#a3b36a'),(.5,'#66793c'),(1,'#36441f')],0,0,.7,1); o='#1d2612'
    return finish(paint([(m+P('M60,250 Q50,60 260,44 Q470,60 460,250 Q490,262 500,288 Q260,322 20,288 Q30,262 60,250Z',mu,o,7),dict(bevel=34,k=.6)),(L('M62,252 Q260,290 458,252','#2b3718',6)+L('M130,120 Q180,76 250,74','#dfe8b4',8,'opacity=".6"'),dict(bevel=0,sh=0))],520,330,1.),outline=10)
def fluent(n,h=512,o=9):
    g=glob.glob(FE+n+'/3D/*.png') or glob.glob(FE+n+'/Default/3D/*.png'); im=cv2.imread(g[0],-1).astype(np.float32); im[...,:3]*=im[...,3:]/255; im=cv2.resize(im,(h,h),interpolation=cv2.INTER_CUBIC); a=np.clip(im[...,3:],0,255); im[...,:3]=np.clip(im[...,:3]/np.maximum(a,1)*255,0,255); im[...,3:]=a; g=im[...,:3]; b=blur(g,2.2); im[...,:3]=np.clip(g+(g-b)*.7,0,255)
    return finish(im.round().astype(np.uint8),outline=o)
MK={'k_star':lambda:key('star'),'k_globe':lambda:key('globe'),'k_scroll':lambda:key('scroll'),'k_plain':lambda:key('plain'),'ring':ring,'blade':blade,'p_army':lambda:paper('WAR &amp; PEACE','army'),'p_globe':lambda:paper('FOREIGN POLICY','globe'),'p_law':lambda:paper('CONSTITUTION','law'),'lock0':lambda:lock(0),'lock1':lambda:lock(1),'helmet':helmet,'parl':parliament,'hotel':hotel,'base':base,'boat':boat,
 'c_gbp':lambda:coin('£'),'c_frf':lambda:coin('Fr','#e8d2b8','#c09a72','#7a5432','#4a2c14'),'c_jpy':lambda:coin('¥','#f0dcc8','#c99c80','#80503a','#4a2418'),'c_cad':lambda:coin('C$','#f3c8bc','#cf6a58','#7e2218','#4e100a'),'c_inr':lambda:coin('₹','#d9ead8','#8fb794','#456a4c','#1f3a28'),'c_kr':lambda:coin('kr','#d5e3f3','#86a8d0','#3f608c','#1b3050')}
@lru_cache(None)
def get(n):
    """names: keys of MK, 'b:TEXT' speech bubble, 'f:US' desk flag, 'e:Snail' Fluent object"""
    f=f"{A}/s5_{n.replace(':','_').replace(' ','_').replace('!','').replace('?','').replace(',','')}.png"
    if not os.path.exists(f):
        im=MK[n]() if n in MK else bubble(n[2:]) if n[0]=='b' else flag(n[2:]) if n[0]=='f' else fluent(n[2:]); cv2.imwrite(f[:-4]+f'.{os.getpid()}.png',im); os.replace(f[:-4]+f'.{os.getpid()}.png',f)
    return cv2.imread(f,-1)
if __name__=='__main__':
    ns=list(MK)+['b:SORRY!','b:NO RUSH','e:Snail','e:Factory']; r=[]
    def fit(im,s): k=min((s-8)/im.shape[0],(s-8)/im.shape[1]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); q=np.full((s,s,3),(150,120,90),np.uint8); h,w=im.shape[:2]; a=im[...,3:]/255.; q[4:4+h,4:4+w]=q[4:4+h,4:4+w]*(1-a)+im[...,:3]*a; return q
    r=[fit(get(n),300) for n in ns]; r+=[np.zeros_like(r[0])]*(-len(r)%7); cv2.imwrite('/home/claude/uscan/work/s5_art.jpg',np.vstack([np.hstack(r[i:i+7]) for i in range(0,len(r),7)]))
    r=[fit(get('f:'+n),150) for n in FL]; print(len(r)); cv2.imwrite('/home/claude/uscan/work/s5_fl.jpg',np.vstack([np.hstack(r[i:i+11]) for i in range(0,44,11)]))
