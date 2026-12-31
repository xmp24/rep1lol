"""US 1812 infantry walk cycle (side view) + two detailed redcoats seen from behind."""
from artkit import *
SK='#e8b48c'
def rot(p,o,a): a=np.radians(a); c,s=np.cos(a),np.sin(a); p=np.array(p,float)-o; return np.array([p[0]*c-p[1]*s,p[0]*s+p[1]*c])+o
def pt(*v): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in v)
def musket(butt,ang,ln,sc=1.,bay=True):
    """along +x from the butt, rotated ang deg, ln length"""
    W1,W2='#8a4b22','#5a2c12'; g,u=grad([(0,'#b87340'),(.4,W1),(1,W2)]); g2,u2=grad([(0,'#f2f6fa'),(.45,'#9aa7b5'),(1,'#4a5563')])
    t=f'<g transform="translate({butt[0]:.1f} {butt[1]:.1f}) rotate({ang:.1f}) scale({sc} {sc})">{g}{g2}'
    e=ln
    if bay: t+=P(f'M{e-4},-3 L{e+10},-7 L{e+62},-5 L{e+12},-1Z',u2,'#2b3440',1.4)
    t+=P(f'M70,-3.6 H{e} V2.4 H70Z',u2,'#2b3440',1.6)
    t+=P(f'M0,-9 Q2,12 6,14 L52,7 Q66,8 78,6 L{e-26},5.5 Q{e-22},2 {e-26},0 L74,-1 Q58,-6 46,-4Z',u,'#34180a',2)
    t+=P('M6,-6 L42,-2',"none",'#e0a56a',1.6,'opacity=".7"')
    for x in (e-40,e-92): t+=P(f'M{x},-4.5 h8 v11 h-8Z','#e2b64a','#6b4a10',1.2)
    t+=P('M60,-5 l10,-8 l6,2 l-5,8Z',u2,'#2b3440',1.3)+P('M64,8 q8,11 18,0','none','#d9ab3c',2.6)
    return t+'</g>'
def shako(x,y,s=1,flip=1,plate='#f0c44c',plume=('#ffffff','#e23b2a')):
    """side/front view tombstone shako, brim point at x,y (centre bottom)"""
    B='#23232b'; g,u=grad([(0,'#5b5d6c'),(.3,'#33343f'),(1,'#121218')],0,0,1,.25)
    a=[]
    pg,pu=grad([(0,plume[0]),(.5,plume[0]),(.75,plume[1]),(1,plume[1])])
    a.append((f'<g transform="translate({x} {y}) scale({s*flip} {s})">'+pg+P('M-6,-56 C-20,-84 -12,-112 2,-116 C15,-108 16,-78 6,-54Z',pu,'#5a5560',2)+L('M0,-62 Q-4,-88 2,-108','#9a8f98',1.6,'opacity=".6"')+'</g>',dict(bevel=6,k=.4)))
    a.append((f'<g transform="translate({x} {y}) scale({s*flip} {s})">'+g+P('M-31,0 L-27,-50 Q-4,-64 27,-63 L31,-2 Q0,9 -31,0Z',u,'#0c0c12',2.4)+P('M-28,-44 Q0,-56 28,-55','none','#7c7f90',1.6,'opacity=".7"')+'</g>',dict(bevel=9,k=.5)))
    a.append((f'<g transform="translate({x} {y}) scale({s*flip} {s})">'+P('M4,3 Q30,-3 47,9 Q36,14 18,12 Q8,9 4,3Z','#15151b','#08080c',2)+P('M10,4 Q30,1 42,8','none','#8d92a5',2)+'</g>',dict(bevel=4,k=.6)))
    gg,gu=grad([(0,'#fff2b0'),(.5,plate),(1,'#a56f12')])
    a.append((f'<g transform="translate({x} {y}) scale({s*flip} {s})">'+gg+P('M8,-44 Q17,-50 26,-45 L25,-20 Q17,-12 9,-19Z',gu,'#7a4d0c',1.5)+L('M12,-32 l5,-6 l5,6 M17,-38 v18','#8a5a10',1.8)+L('M-29,-34 Q-10,-14 6,-32 Q18,-24 29,-38','#f4f1e6',3.6)+L('M-29,-34 Q-10,-14 6,-32 Q18,-24 29,-38','#b9b19c',1,'stroke-dasharray="3 3"')+P('M-29,-34 q-5,10 -2,20 l6,-1 q1,-9 -2,-18Z','#f7f4ea','#8d8672',1.2)+E(1,-53,6,6,'#d63a28','#5e1109',1.4)+E(1,-53,2.4,2.4,gu)+'</g>',dict(bevel=3,k=.45,sh=.3,shr=3)))
    return a
def us_soldier(phi):
    """phi radians. 300x498 canvas, feet on y=478, facing right."""
    G=478; hip=np.array([138.,298.]); T,S=78,74
    def leg(ph):
        th=27*np.sin(ph); kn=6+52*max(0,np.cos(ph))**1.4*(1-.35*max(0,np.sin(ph))); a=np.radians(th); k=hip+T*np.array([np.sin(a),np.cos(a)]); b=np.radians(th-kn); an=k+S*np.array([np.sin(b),np.cos(b)])
        ft=np.clip((th-kn)*.75,-55,8) if np.cos(ph)>0 else min(0,(th-kn)*.55+4) if np.sin(ph)<-.3 else -max(0,th)*.35
        return k,an,-ft if False else ft
    l1,l2=leg(phi),leg(phi+np.pi); low=max(l1[1][1],l2[1][1]); dy=G-14-low; off=np.array([0,dy]); H=hip+off
    lean=3+1.2*np.sin(2*phi); O=tuple(H)
    def boot(an,ft,far):
        c='#1d1a22' if not far else '#15131a'; g,u=grad([(0,'#5c566a'),(.5,c),(1,'#0b0a10')])
        return f'<g transform="translate({an[0]:.1f} {an[1]:.1f}) rotate({-ft:.1f})">'+g+P('M-13,-30 L12,-30 L13,-6 Q34,-2 38,8 Q38,14 32,14 L-13,14 Q-17,0 -13,-30Z',u,'#08070c',2.4)+L('M12,-12 Q20,-2 31,2','#8f8aa0',2)+'</g>'
    def legsvg(l,far):
        k,an,ft=l; k,an=k+off,an+off; c='#efe9dc' if not far else '#bfb6aa'
        s=limb(H+[0,2],k,an,21,17,12.5,c,sw=2.4); d=dk(c,.35)
        s+=L(f'M{k[0]-10:.1f},{k[1]-4:.1f} q9,7 19,2',d,1.8,'opacity=".6"')
        return [(s,dict(bevel=9,k=.25)),(boot(an,ft,far),dict(bevel=6,k=.45))]
    def up(p): return rot(np.array(p,float)+off,H,lean)
    sway=np.sin(phi+np.pi)
    BL='#2f55b0'; far='#223f86'
    sh=up((140,186)); a=np.radians(30*sway+4); el=sh+48*np.array([np.sin(a),np.cos(a)]); b=np.radians(30*sway+26); ha=el+44*np.array([np.sin(b),np.cos(b)])
    arm=limb(sh,el,ha,17,15,12,far); gx=ha+7*np.array([np.sin(b),np.cos(b)])
    Ls=[(E(gx[0],gx[1],11,12,dk(SK,.18),'#5a2f1c',2)+arm+cyl(ha-13*np.array([np.sin(b),np.cos(b)]),ha,13.5,14,'#b83324'),dict(bevel=8))]
    Ls+=legsvg(l2 if True else l1,True)
    tg=f'<g transform="translate({off[0]:.1f} {off[1]:.1f}) rotate({lean:.2f} {hip[0]} {hip[1]})">'; tl=-4*np.sin(phi*2+.6)
    # musket behind the head, over the near shoulder
    # coat tails
    tail=tg+P(f'M112,282 Q{98+tl:.1f},330 {92+tl*1.6:.1f},362 L{120+tl:.1f},368 Q128,330 146,296Z',dk(BL,.18),dk(BL,.7),2.4)+P(f'M118,300 Q{110+tl:.1f},334 {106+tl*1.6:.1f},360 L{119+tl:.1f},364 Q124,332 132,304Z','#c8402c',dk('#c8402c',.6),1.6)+'</g>'
    Ls+=legsvg(l1,False); Ls.append((tail,dict(bevel=6)))
    pack=tg+cyl((82,186),(116,180),13,13,'#a9acb4')+L('M88,174 v26 M106,170 v26','#5d5148',3)+'</g>'
    pk2=tg+P('M74,200 Q72,196 80,195 L114,194 L116,266 L82,268 Q74,266 74,258Z','#3c4a72','#131a30',2.6)+P('M74,204 Q92,226 115,216 L114,194 L80,195Z','#4b5c8c','#131a30',2)+L('M94,196 V266','#e9e3d2',4)+P('M89,218 h10 v9 h-10Z','#e2b64a','#6b4a10',1.4)+'</g>'
    Ls+=[(pack,dict(bevel=9)),(pk2,dict(bevel=8,k=.4))]
    gt,ut=grad([(0,lt(BL,.18)),(.5,BL),(1,dk(BL,.3))],0,0,1,.4)
    torso=tg+gt+P('M108,184 Q112,166 140,164 Q166,166 172,190 Q182,214 176,246 Q172,270 170,292 Q140,304 110,292 Q104,262 108,240 Q102,206 108,184Z',ut,dk(BL,.7),2.6)+P('M120,300 Q114,280 112,268 L170,268 Q172,286 168,296 Q144,306 120,300Z','#efe9dc','#7b7264',1.8,'opacity="0"')
    torso+=P('M122,166 Q140,156 160,166 L158,182 Q140,176 124,182Z','#c8402c',dk('#c8402c',.65),2)+L('M124,176 Q140,170 157,176','#f3ead2',2)
    for i in range(6): 
        y=192+i*15; x=174.5+2.4*np.sin(i/5*3); torso+=L(f'M{x-17:.1f},{y-1} L{x-2:.1f},{y}','#f1ead6',2.6)+E(x-3,y,2.8,2.8,'#ffe08a','#7a4d0c',1)
    Ls.append((torso+'</g>',dict(bevel=13,k=.34)))
    Ls.append((tg+L('M126,178 Q150,222 164,282','#6f6a5e',12.5)+L('M126,178 Q150,222 164,282','#f7f3e6',9.5)+P('M112,268 Q142,278 173,266 L172,279 Q142,291 110,281Z','#f7f3e6','#6f6a5e',1.8)+P('M147,222 l12,-4 l5,11 l-12,5Z','#f0c44c','#7a4d0c',1.5)+'</g>',dict(bevel=3,k=.4,shr=3)))
    Ls.append((tg+P('M104,268 L136,274 L132,306 Q116,310 102,300Z','#2a2126','#0c090c',2.4)+P('M103,268 L137,274 L134,290 Q118,296 102,288Z','#3f3238','#0c090c',1.6)+E(119,284,5,5,'#e8bd4e','#6b4a10',1.2)+'</g>',dict(bevel=5,k=.5)))
    nod=1.6*np.sin(2*phi+.8); hg=f'<g transform="translate({off[0]:.1f} {off[1]+nod*.6:.1f}) rotate({lean*.4:.2f} {hip[0]} {hip[1]})">'
    gs,us=grad([(0,'#c98a62'),(.45,SK),(1,'#f6cda6')],0,0,1,0)
    face=hg+gs+P('M126,150 L128,172 Q142,180 156,170 L156,150Z',dk(SK,.2),'#6b3a22',2)+P('M116,118 Q114,98 142,96 Q170,96 172,118 L173,126 L183,138 Q184,143 175,144 Q178,150 174,152 Q176,164 162,168 Q142,170 128,158 Q114,146 116,118Z',us,'#6b3a22',2.4)
    face+=P('M114,104 Q110,136 120,152 Q128,146 130,134 Q136,136 138,126 Q142,118 146,108Z','#5a3218','#2a140a',2)+E(131,133,7,9.5,SK,'#8a5234',1.8)+L('M129,130 q5,2 3,8','#a86a48',1.6)
    face+=E(163,125,4.2,6.4,'#1b1420')+E(164.6,122.4,1.6,2,'#fff')+L('M154,114 Q163,109 171,114','#4a2712',4)+L('M165,154 Q171,155 175,152','#7a3420',2.8)+E(152,143,8,5.5,'#e5795c',extra='opacity=".45"')+'</g>'
    Ls.append((face,dict(bevel=9,k=.26)))
    for s,o in shako(144,106,1.0): Ls.append((hg+s+L('M118,108 Q124,150 150,168','#1a1218',3.4)*(o.get('bevel')==9)+'</g>',o))
    # near arm holding the musket on the shoulder
    msw=1.5*np.sin(2*phi); sh=up((140,190)); el=up((150,238)); hb=up((186+msw*.4,250)); 
    m=tg+musket((192,266),-137+msw,214,1.0)+'</g>'
    Ls.append((m,dict(bevel=3,k=.3,shr=4)))
    hd=(hb-el)/np.hypot(*(hb-el)); Ls.append((limb(sh,el,hb-hd*8,18,16,12.5,BL)+cyl(hb-hd*17,hb-hd*5,14,14.5,'#c8402c')+L(f'M{(hb-hd*17)[0]-hd[1]*13:.1f},{(hb-hd*17)[1]+hd[0]*13:.1f} L{(hb-hd*17)[0]+hd[1]*13:.1f},{(hb-hd*17)[1]-hd[0]*13:.1f}','#f3ead2',2.4)+E(sh[0]-1,sh[1]-10,15,7,'#f3ead2','#7b7264',1.8,8),dict(bevel=9)))
    Ls.append((f'<g transform="translate({hb[0]:.1f} {hb[1]:.1f}) rotate(-30)">'+P('M-9,-9 Q2,-15 13,-8 Q17,0 12,9 Q0,14 -9,8Z',SK,'#6b3a22',2.2)+L('M3,-11 q7,4 9,1 M2,-3 q8,3 12,1 M2,4 q7,3 10,1','#a86a48',1.8)+'</g>',dict(bevel=5,k=.3,shr=3)))
    return Ls
# ---------- redcoat from behind, canvas 560x1120, feet y=1085 (body ~880 tall, headroom for torch / bayonet)
RD='#c9281d'
def redcoat(kind,mir=False):
    Ls=[]; add=lambda s,**o:Ls.append((s,o)); W='#ece5d8'; X=250
    if kind=='musket': add(musket((408,800),-93,430,1.45),bevel=5,k=.4)
    # legs, seen from behind, weight on the left one
    for (h,k,a),c in ((((212,748),(200,880),(196,1010)),'#d9d2c6'),(((290,748),(312,880),(330,1012)),'#cfc7bb')):
        h,k,a=map(np.array,(h,k,a)); add(limb(h,k,a,47,34,25,c,sw=3)+L(f'M{k[0]-24},{k[1]-6} q22,14 46,2 M{k[0]-20},{k[1]+10} q20,8 38,0 M{h[0]-10},{h[1]+30} q4,40 -4,76',dk(c,.35),3,'opacity=".55"'),bevel=20,k=.3)
        g,u=grad([(0,'#4d4857'),(.4,'#25222c'),(1,'#0c0a10')],0,0,1,0); s=-1 if a[0]<250 else 1
        add(g+P(f'M{a[0]-33},{a[1]-86} Q{a[0]},{a[1]-74} {a[0]+33},{a[1]-86} L{a[0]+27},{a[1]+30} L{a[0]-27},{a[1]+30}Z',u,'#08070b',3)+''.join(E(a[0]+s*20,a[1]-68+i*17,3.6,3.6,'#a79a86','#1a1418',1) for i in range(6)),bevel=14,k=.5)
        add(g+P(f'M{a[0]-28},{a[1]+22} Q{a[0]},{a[1]+30} {a[0]+28},{a[1]+22} Q{a[0]+34+max(0,s)*18},{a[1]+44} {a[0]+30+max(0,s)*26},{a[1]+66} Q{a[0]},{a[1]+76} {a[0]-30+min(0,s)*26},{a[1]+66} Q{a[0]-34+min(0,s)*18},{a[1]+44} {a[0]-28},{a[1]+22}Z',u,'#08070b',3)+L(f'M{a[0]-24},{a[1]+56} h48','#6b6478',3),bevel=10,k=.6)
    # left arm (far from action): hanging, fist
    def hand(x,y,r=0,s=1.):
        return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">'+P('M-20,-22 Q0,-30 20,-20 Q28,2 20,26 Q4,36 -16,28 Q-28,4 -20,-22Z',SK,'#5e2f1a',3)+L('M-16,2 q14,6 34,0 M-15,14 q14,6 32,0 M-12,25 q12,4 24,0','#a5633f',2.6)+'</g>'
    def cuff(p,d,w=27):
        d=np.array(d,float)/np.hypot(*d); p=np.array(p,float); q=np.array([-d[1],d[0]]); a,b=p-d*34,p; s=cyl(a,b,w,w+2,'#23407f',sw=3)
        for i in range(3):
            c=p-d*(6+i*11)+q*0; s+=L(f'M{(c-q*(w-9))[0]:.1f},{(c-q*(w-9))[1]:.1f} L{(c+q*(w-14))[0]:.1f},{(c+q*(w-14))[1]:.1f}','#f2ead6',3)
        return s
    add(hand(116,742,8),bevel=10,k=.3); add(limb((160,452),(122,590),(116,712),45,37,28,RD,sw=3)+L('M96,560 q26,16 56,6 M98,580 q22,14 48,8 M136,500 q-14,30 -14,52',dk(RD,.5),3.4,'opacity=".55"'),bevel=20,k=.42); add(cuff((116,722),(-.05,1)),bevel=9)
    # tails
    for d,c in (('M176,690 L246,700 L240,852 Q214,862 182,846 Q172,770 176,690Z',RD),('M326,690 L254,700 L262,852 Q288,862 318,846 Q330,770 326,690Z',RD)): 
        g,u=grad([(0,lt(c,.08)),(.6,c),(1,dk(c,.35))]); add(g+P(d,u,dk(c,.7),3),bevel=12)
    add(P('M240,718 L214,850 L239,852Z','#f0e8d8','#7a6f60',2.4)+P('M261,718 L290,850 L263,852Z','#f0e8d8','#7a6f60',2.4)+P('M196,724 l16,6 l0,40 l-9,9 l-9,-9Z M308,724 l-16,6 l0,40 l9,9 l9,-9Z',RD,'#f2ead6',3.4)+''.join(E(x,y,4,4,'#ffe08a','#7a4d0c',1.2) for x in(203,301) for y in (742,762)),bevel=4)
    # torso
    g,u=grad([(0,dk(RD,.18)),(.25,lt(RD,.1)),(.6,RD),(1,dk(RD,.42))],0,0,1,.1)
    add(g+P('M142,440 Q150,398 204,388 L298,388 Q354,398 360,442 Q352,520 342,590 Q336,650 334,712 Q250,734 168,712 Q168,650 160,590 Q148,520 142,440Z',u,dk(RD,.72),3.4)+L('M250,392 V722 M184,430 Q196,560 190,712 M318,430 Q306,560 312,712',dk(RD,.55),3,'opacity=".6"')+L('M172,640 q24,18 52,12 M282,656 q26,2 46,-14 M166,612 q16,12 34,12',dk(RD,.5),3.4,'opacity=".5"'),bevel=26,k=.42)
    # right arm
    if kind=='torch':
        g,u=grad([(0,'#c98a4e'),(.4,'#7c4a22'),(1,'#3d210d')],0,0,1,0)
        add(g+P('M421,322 L441,318 L458,150 L432,150Z',u,'#241006',3)+P('M424,176 Q446,186 462,174 L470,118 Q446,104 420,120Z','#5b4030','#1a0d06',3)+L('M426,164 Q446,176 463,160 M424,146 Q446,158 466,142 M423,130 Q446,142 468,126','#a5825c',5),bevel=7,k=.5)
        add(limb((338,452),(420,408),(430,316),45,38,28,RD,sw=3)+L('M372,408 q18,12 30,34 M388,398 q16,12 26,32 M440,392 q-14,-6 -34,-4',dk(RD,.5),3.4,'opacity=".55"'),bevel=20,k=.42); add(cuff((431,300),(.05,-1)),bevel=9); add(hand(432,274,184,.98),bevel=10,k=.3)
    else:
        add(limb((342,456),(404,560),(398,650),45,38,28,RD,sw=3)+L('M372,548 q24,12 56,2 M376,566 q22,12 48,6 M352,500 q14,20 18,38',dk(RD,.5),3.4,'opacity=".55"'),bevel=20,k=.42); add(cuff((399,676),(-.05,1)),bevel=9); add(hand(402,700,-6,1.04),bevel=10,k=.3)
    # wings / epaulettes
    for x,s in ((160,-1),(342,1)):
        add(P(f'M{x-s*34},{402} Q{x+s*18},{404} {x+s*32},{446} Q{x+s*4},{446} {x-s*22},{428}Z',RD,'#f2ead6',4)+''.join(L(f'M{x+s*(30-i*8)},{443-i*3} l{s*(6-i)},{17}','#f5efe0',5.4) for i in range(7))+''.join(L(f'M{x+s*(30-i*8)+2},{443-i*3} l{s*(6-i)},{17}','#b6ab95',1.2) for i in range(7)),bevel=5,k=.4)
    # belts X
    b='M188,396 Q240,520 330,690 M314,396 Q262,520 172,690'
    add(L(b,'#6e6555',25)+L(b,'#f3eee0',20)+L('M194,410 Q246,528 334,696 M308,410 Q256,528 168,696','#cfc6b2',1.6,'stroke-dasharray="6 5"'),bevel=5,k=.35,shr=5)
    # canteen + cartridge box + haversack
    add(P('M128,640 L206,652 L200,736 Q160,744 124,724Z','#cdbb95','#4e4028',3)+P('M128,640 L206,652 L202,690 Q160,700 126,678Z','#ddccA8'.lower(),'#4e4028',2.4)+E(164,690,5,5,'#8a7448','#3a2d14',2),bevel=9)
    add(E(150,706,40,40,'#3f6f9c','#12263a',3.4)+E(150,706,33,33,'none','#9fc3dd',2,extra='opacity=".7"')+P('M136,692 L164,720 M164,692 L136,720','none','#e8eef2',5)+L('M118,684 Q104,700 112,726 M182,684 Q196,700 188,726','#c9a24a',4.5),bevel=10,k=.5)
    add(P('M286,668 L374,656 L380,738 Q334,756 290,744Z','#1f1a1e','#070508',3)+P('M284,666 L376,654 L380,708 Q334,728 288,716Z','#38303a','#070508',2.6)+E(334,690,14,14,'#e8bd4e','#6b4a10',2)+L('M328,690 h12 M334,684 v12','#8a5a10',2.6),bevel=9,k=.55)
    # knapsack
    g,u=grad([(0,'#4a4550'),(.4,'#2a262e'),(1,'#141116')],0,0,.6,1)
    add(g+P('M178,452 Q178,440 192,440 L310,440 Q324,440 324,452 L328,592 Q328,606 314,606 L188,606 Q174,606 174,592Z',u,'#060507',3.4),bevel=15,k=.55)
    add(g+P('M174,450 L328,450 L324,560 Q250,584 178,560Z',u,'#060507',3)+E(251,512,36,36,'#d8c48a','#4a3a16',3)+f'<text x="0" y="0" transform="translate(251 526) scale({-1 if mir else 1} 1)" font-family="DejaVu Serif" font-weight="bold" font-size="38" text-anchor="middle" fill="#3a1c10">44</text>',bevel=9,k=.5)
    add(L('M204,440 V606 M298,440 V606','#6e6555',14)+L('M204,440 V606 M298,440 V606','#f3eee0',10.5)+''.join(P(f'M{x-10},{y} h20 v16 h-20Z','none','#e2b64a',4) for x in(204,298) for y in(574,)),bevel=3,k=.4,shr=4)
    add(cyl((184,424),(318,424),27,27,'#9ea2ab',sw=3)+L('M190,414 H312 M194,434 H308','#6f737d',2.2,'opacity=".6"')+E(180,424,11,24,'#7f838e','#33353d',2.4)+E(180,424,5,12,'none','#4b4e58',2.4)+L('M204,396 V452 M298,396 V452','#5e5647',12)+L('M204,398 V450 M298,398 V450','#f3eee0',8.5),bevel=15,k=.45,sh=.5)
    # neck, head (turned slightly to the right so a cheek shows)
    add(P('M222,340 L222,392 Q250,404 280,392 L282,340Z',dk(SK,.18),'#5e2f1a',3),bevel=8)
    add(P('M212,372 Q250,390 290,372 L296,400 Q250,416 206,400Z','#23407f','#0b1530',3)+L('M212,378 Q250,396 291,378 M208,396 Q250,411 294,396','#f2ead6',3.4),bevel=6)
    g,u=grad([(0,'#7d4a26'),(.5,SK),(1,'#ffd9b0')],0,0,1,0)
    add(g+P('M200,268 Q198,240 250,236 Q304,238 308,268 L312,300 Q324,312 312,318 Q312,344 292,356 Q250,372 222,356 Q202,340 200,268Z',u,'#5e2f1a',3.2),bevel=16,k=.3)
    g,u=grad([(0,'#4a2712'),(.5,'#6d3d1c'),(1,'#3a1d0c')])
    add(g+P('M196,256 Q192,320 214,356 Q244,376 270,360 Q276,336 276,318 Q290,318 290,296 Q300,284 300,256Z',u,'#241006',3.2)+L('M210,280 Q208,326 226,358 M226,284 Q226,330 242,364 M246,286 Q246,330 256,362 M264,286 Q264,320 264,350','#9a6234',2.6,'opacity=".65"')+P('M236,352 Q250,362 262,354 L258,392 Q248,400 240,392Z','#4a2712','#241006',2.6)+P('M232,354 h34 l-4,12 h-26Z','#1a1418','#000',1.5),bevel=8,k=.4)
    add(E(284,302,11,17,SK,'#5e2f1a',2.8,8)+L('M281,292 q10,4 5,18 M283,304 q5,2 2,8','#a5633f',2.4),bevel=6,k=.35)
    # shako from behind
    pg,pu=grad([(0,'#fff'),(.5,'#f4efe6'),(.62,'#e0402c'),(1,'#a31c10')]); add(pg+P('M196,122 C172,80 180,38 206,22 C230,40 232,84 216,124Z',pu,'#5a4a4a',3)+L('M204,112 Q196,70 206,36 M212,106 Q216,74 210,44 M196,100 Q190,76 196,56','#a99c98',2.4,'opacity=".6"'),bevel=10,k=.45)
    g,u=grad([(0,'#1a1a20'),(.28,'#5a5c69'),(.5,'#2d2e37'),(1,'#0c0c11')],0,0,1,.05)
    add(g+P('M190,276 L200,124 Q250,104 304,122 L314,272 Q250,300 190,276Z',u,'#050508',3.4),bevel=18,k=.5)
    add(P('M200,124 Q250,104 304,122 L305,140 Q250,122 199,142Z','#3c3d48','#050508',2.6)+P('M190,262 Q250,288 313,259 L314,274 Q250,302 189,278Z','#3c3d48','#050508',2.6)+P('M242,276 h20 v14 h-20Z','none','#d9ab3c',4),bevel=5,k=.6)
    add(L('M198,160 Q250,226 308,158','#6e6555',10)+L('M198,160 Q250,226 308,158','#f7f3e6',7)+L('M198,160 Q250,226 308,158','#a89f8a',2,'stroke-dasharray="5 6"')+P('M302,158 q12,4 9,20 l5,34 q-9,7 -16,0 l0,-36Z','#f7f3e6','#6e6555',2.4)+L('M303,186 v22 M308,186 v24','#a89f8a',1.8),bevel=3,k=.45,shr=5)
    return Ls
def fire_rim(im,col=(70,165,255),k=.95):
    """orange fire light wrapping both edges (fire is behind the figure), upper body stronger; slightly darker, cooler back"""
    a=im[...,3].astype(np.float32)/255; h,w=a.shape; c=im[...,:3].astype(np.float32); r=h/1120
    e=np.zeros_like(a)
    for dx,dy,m in((9,3,1.),(-9,3,.8),(0,9,.7)): 
        s=cv2.warpAffine(a,np.float32([[1,0,-dx*r],[0,1,dy*r]]),(w,h)); e=np.maximum(e,np.clip(a-blur(s,2.6*r),0,1)*m)
    c=c*np.array([.86,.78,.8],np.float32); y=np.linspace(1.15,.7,h,dtype=np.float32)[:,None]; e=np.clip(e*k*y,0,1)[...,None]
    c=c*(1-e)+np.array(col,np.float32)*e+c*e*.35; return np.dstack([np.clip(c,0,255),im[...,3]]).astype(np.uint8)
