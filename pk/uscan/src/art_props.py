"""Props painted at high resolution."""
from artkit import *
import math
def parchment_tex(w,h,seed=3,base='#efdcae',burn=1.,rough=6,curl=False):
    """BGRA parchment with fibres, stains, darkened deckled edges"""
    n1=noise(h,w,((2,.5),(6,.4),(40,.9)),seed); n2=noise(h,w,((90,1),(200,1)),seed+1); yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    ed=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)); jag=noise(h,w,((7,.5),(24,1),(70,.8)),seed+2)*rough*.45+rough*1.3
    a=np.clip(ed-jag,0,1.0); d=np.clip(ed-jag,0,None); c=np.array(hx(base)[::-1],np.float32)[None,None]*(1+.028*n1+.035*n2)[...,None]
    b=np.exp(-d/(h*.045))*.55*burn+np.exp(-d/(h*.16))*.22*burn; c=c*(1-b[...,None]*np.array([.95,.72,.48],np.float32))
    li=np.clip(1-(xx/w*.6+yy/h)*.12,0,1.1); c*=li[...,None]
    return np.dstack([np.clip(c,0,255),blur(a.astype(np.float32),.6)*255]).round().astype(np.uint8)
def coin(tilt=1.):
    g,u=grad([(0,'#fff3a8'),(.45,'#f7bf2a'),(1,'#b26a0c')],0,0,.8,1)
    r=[(g+E(150,150,132,132,u,'#7a4405',5),dict(bevel=14,k=.5)),(E(150,150,104,104,'#eaa91c','#a8660b',4)+''.join(L(f'M{150+118*np.cos(a):.1f},{150+118*np.sin(a):.1f} L{150+127*np.cos(a):.1f},{150+127*np.sin(a):.1f}','#b87a12',3) for a in np.linspace(0,2*np.pi,49)),dict(bevel=8,k=-.35,sh=.1)),
       (L('M182,112 Q168,94 146,97 Q118,102 121,126 Q124,146 150,150 Q180,154 181,176 Q180,202 150,204 Q124,204 114,184 M150,78 V222','#8a5208',24)+L('M182,112 Q168,94 146,97 Q118,102 121,126 Q124,146 150,150 Q180,154 181,176 Q180,202 150,204 Q124,204 114,184 M150,78 V222','#ffd95a',17),dict(bevel=6,k=.5,sh=.4,shr=4))]
    return r
def coin_flat():
    """one coin of a stack seen at ~25 deg: canvas 300x150"""
    g,u=grad([(0,'#a8620a'),(.18,'#ffe27a'),(.42,'#f0b021'),(.7,'#c57d10'),(1,'#7a4405')],0,0,1,0)
    e=P('M16,62 V92 A134,50 0 0 0 284,92 V62Z',u,'#6b3b04',4)+''.join(L(f'M{150+134*np.cos(a):.1f},{66+50*np.sin(a):.1f} v24','#9a5c0a',2.6,'opacity=".75"') for a in np.linspace(.06,np.pi-.06,34))
    t,v=grad([(0,'#fff2a6'),(.5,'#f9c93c'),(1,'#d99316')],0,0,.9,1)
    return [(g+e,dict(bevel=0,sh=0)),(t+E(150,62,134,50,v,'#8a5208',3),dict(bevel=0,sh=0)),(E(150,62,106,38,'#eeb027','#b5730f',3)+f'<g transform="translate(150 62) scale(1 .37) translate(-150 -150)">'+L('M182,112 Q168,94 146,97 Q118,102 121,126 Q124,146 150,150 Q180,154 181,176 Q180,202 150,204 Q124,204 114,184 M150,78 V222','#ffe37a',17)+'</g>',dict(bevel=3,k=.3,sh=.2))]
def crown():
    g,u=grad([(0,'#fff0a0'),(.45,'#f3b723'),(1,'#a8600c')],0,0,.7,1); v,vu=rgrad([(0,'#e2303f'),(.6,'#a81228'),(1,'#5a0716')],.5,.6,.7,.35,.35); o='#5e3404'
    L1=[(v+P('M84,310 Q22,160 116,98 Q190,66 250,120 Q310,66 384,98 Q478,160 416,310 Q250,340 84,310Z',vu,'#3a0410',4)+L('M150,300 Q110,190 170,120 M350,300 Q390,190 330,120 M210,310 Q190,200 220,120 M290,310 Q310,200 280,120','#6b0a1c',5,'opacity=".6"'),dict(bevel=30,k=.4))]
    arch='M84,306 Q18,160 110,96 Q190,54 250,112 M416,306 Q482,160 390,96 Q310,54 250,112 M250,320 V112'
    L1.append((L(arch,o,36)+L(arch,'#f0b423',28),dict(bevel=11,k=.6)))
    pr=''
    for x,y in((47,228),(42,186),(56,146),(84,112),(122,90),(164,80),(206,88)): pr+=E(x,y,10.5,10.5,'#fbf7ee','#8d7f66',2)+E(500-x,y,10.5,10.5,'#fbf7ee','#8d7f66',2)
    for y in(150,184,218,252): pr+=E(250,y,10.5,10.5,'#fbf7ee','#8d7f66',2)
    L1.append((pr,dict(bevel=8,k=.6,sh=.5,shr=4)))
    L1.append((g+E(250,86,34,32,u,o,4)+L('M217,86 h66 M250,54 v24',o,3)+P('M238,60 L243,38 L222,43 V21 L243,26 L238,4 H262 L257,26 L278,21 V43 L257,38 L262,60Z',u,o,4),dict(bevel=10,k=.6)))
    cr=''
    for x in(112,250,388): cr+=P(f'M{x-13},318 L{x-9},286 L{x-34},292 V262 L{x-9},268 L{x-14},240 H{x+14} L{x+9},268 L{x+34},262 V292 L{x+9},286 L{x+13},318Z',u,o,3.6)
    for x in(181,319): cr+=P(f'M{x-22},322 Q{x-30},296 {x-10},290 Q{x-16},262 {x},246 Q{x+16},262 {x+10},290 Q{x+30},296 {x+22},322Z',u,o,3.6)
    L1.append((g+cr,dict(bevel=8,k=.6)))
    L1.append((g+P('M70,306 Q250,352 430,306 L424,372 Q250,420 76,372Z',u,o,4.4)+L('M72,316 Q250,362 428,316 M77,362 Q250,408 423,362','#fff0a0',5,'opacity=".8"'),dict(bevel=13,k=.6)))
    je=''
    for x,y,c in((112,344,'#1f6fd6'),(181,357,'#17a566'),(250,362,'#e0243c'),(319,357,'#17a566'),(388,344,'#1f6fd6')):
        q,qu=rgrad([(0,lt(c,.7)),(.45,c),(1,dk(c,.6))],.5,.5,.6,.35,.3); je+=q+(P(f'M{x-20},{y-15} h40 v30 h-40Z',qu,o,3.4) if c!='#e0243c' else E(x,y,24,18,qu,o,3.4))+P(f'M{x-12},{y-9} h12 l-7,7 h-5Z','#ffffff',extra='opacity=".75"')
    L1.append((je,dict(bevel=6,k=.45,sh=.4,shr=4)))
    er=P('M70,366 Q250,420 430,366 Q446,384 434,408 Q250,462 66,408 Q54,384 70,366Z','#fbf8f1','#8d8472',4)+''.join(P(f'M{x-5},{y-9} q5,-6 10,0 l-2,19 q-3,5 -6,0Z','#1c171c') for x,y in((100,398),(150,412),(200,421),(250,424),(300,421),(350,412),(400,398)))
    L1.append((er,dict(bevel=14,k=.45,tex=.05))); return L1
def snowflake():
    g,u=grad([(0,'#ffffff'),(.5,'#c5ecff'),(1,'#5fb4ea')],0,0,.6,1); arms=''; a2=''
    d='M0,0 V-150 M0,-58 L-32,-92 M0,-58 L32,-92 M0,-98 L-28,-126 M0,-98 L28,-126 M0,-28 L-18,-46 M0,-28 L18,-46'
    for i in range(6): arms+=f'<g transform="translate(180 180) rotate({i*60})">'+L(d,'#2a76b8',27)+'</g>'; a2+=f'<g transform="translate(180 180) rotate({i*60})">'+L(d,'#d5f2ff',18)+E(0,-150,12,12,'#fff')+'</g>'
    h='M180,138 L216,159 V201 L180,222 L144,201 V159Z'
    return [(arms,dict(bevel=0,sh=0)),(g+a2,dict(bevel=9,k=.55,sh=.2)),(g+P(h,u,'#2a76b8',5)+P('M180,156 L200,168 V192 L180,204 L160,192 V168Z','#f4fcff','#7cc4ee',3),dict(bevel=8,k=.5))]
def quill():
    """canvas 360x420; nib tip at (40,400)"""
    g,u=grad([(0,'#ffffff'),(.5,'#eef0f5'),(1,'#b9c2d2')],0,0,1,.6)
    v='M92,318 Q60,230 128,130 Q200,34 330,14 Q336,60 300,90 L312,96 Q296,140 246,160 L258,170 Q230,220 176,240 L182,252 Q150,292 100,322Z'
    ba=''.join(L(f'M{x0},{y0} Q{(x0+x1)/2-8},{(y0+y1)/2+6} {x1},{y1}','#8f9bb0',2,'opacity=".55"') for x0,y0,x1,y1 in((130,270,166,236),(152,238,206,210),(176,206,238,166),(204,172,276,130),(232,140,304,88),(262,108,322,46),(128,262,84,262),(146,232,88,216),(166,204,106,172),(190,172,138,124),(220,140,180,84),(250,108,226,54),(276,84,272,32)))
    c='M44,394 Q92,322 150,240 Q220,146 322,24'
    return [(g+P(v,u,'#4d566b',4)+ba,dict(bevel=16,k=.4)),(L(c,'#6d5a36',9)+L(c,'#f1dfae',5.4),dict(bevel=3,k=.4,sh=.35,shr=4)),(P('M36,404 L48,370 L66,380 L42,403Z','#2a2a33','#0c0c12',2.4)+L('M41,398 L55,378','#9aa2b2',2),dict(bevel=4,k=.5))]
def seal():
    g,u=rgrad([(0,'#f0483a'),(.6,'#c01a18'),(1,'#7a0a0e')],.5,.5,.6,.35,.3)
    pts=[(70+(58+5*np.sin(5*a+1)+4*np.sin(3*a))*np.cos(a),70+(58+5*np.sin(5*a+1)+4*np.sin(3*a))*np.sin(a)) for a in np.linspace(0,2*np.pi,60)]
    d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'Z'
    return [(g+P(d,u,'#4d060a',3),dict(bevel=11,k=.6)),(E(70,70,40,40,'#ac1518','#6b080c',3),dict(bevel=7,k=-.5,sh=.05)),(P('M70,42 l8,18 20,2 -15,13 5,20 -18,-11 -18,11 5,-20 -15,-13 20,-2Z','#dd2f28','#6b080c',2),dict(bevel=5,k=.6,sh=.3,shr=3))]
JEFF=["Monticello, Aug. 4. 1812","Dear Sir,","  The acquisition of Canada","this year, as far as the","neighborhood of Quebec, will","be a mere matter of marching,","& will give us experience for","the attack of Halifax the next.","            Th: Jefferson"]
def letter_layers(lines=JEFF,w=640,h=760,seed=7,size=46):
    """finished parchment + one ink layer per line: (img, pad, [(y0, ink alpha, x0, x1, baseline)])"""
    from PIL import ImageFont,ImageDraw
    fp=A+'/fonts/petit-formal-script.ttf'; m=w*.115; ind=lambda l:(len(l)-len(l.lstrip(' ')))*w*.022; f=ImageFont.truetype(fp,size); k=min((w-2*m-ind(l))/f.getlength(l.strip()) for l in lines); f=ImageFont.truetype(fp,int(size*min(1,k))); dy=(h*.80)/len(lines); rows=[]
    im=finish(parchment_tex(w,h,seed),outline=9); pad=(im.shape[1]-w)//2
    for i,l in enumerate(lines):
        b=h*.09+(i+.62)*dy; y0=int(b-dy); L_=Image.new('L',(w,int(2*dy)),0); d=ImageDraw.Draw(L_); d.text((m+ind(l),b-y0),l.strip(),font=f,fill=255,stroke_width=1,anchor='ls'); rows.append((y0,np.array(L_),m+ind(l),m+ind(l)+d.textlength(l.strip(),font=f),b))
    return im,pad,rows
def letter_at(L_,prog):
    """prog 0..1 -> finished BGRA letter with that much text + pen position px"""
    im,pad,rows=L_; o=im.copy(); left=prog*sum(r[3]-r[2] for r in rows); pen=(rows[0][2],rows[0][4])
    for (y0,ink,a,b,bl) in rows:
        if left<=0: break
        x=a+min(left,b-a); al=(np.clip((x-np.arange(ink.shape[1]))/5,0,1)*ink/255*.92)[...,None]; d=o[pad+y0:pad+y0+ink.shape[0],pad:pad+ink.shape[1],:3]; d[:]=(d*(1-al)+np.array([18,28,58])*al).astype(np.uint8); pen=(x,bl); left-=b-a
    return o,(pen[0]+pad,pen[1]+pad)
def splash_x():
    """brush-stroke X 600x600 BGRA red"""
    S=600; yy,xx=np.mgrid[0:S,0:S].astype(np.float32); A0=np.zeros((S,S),np.float32); sh=np.zeros((S,S),np.float32); r=np.random.default_rng(8)
    for (x0,y0,x1,y1,b,sd) in((95,80,505,520,26,1),(510,70,90,530,-22,2)):
        d=np.array([x1-x0,y1-y0],float); n=np.hypot(*d); d/=n; u=((xx-x0)*d[0]+(yy-y0)*d[1])/n; v=-(xx-x0)*d[1]+(yy-y0)*d[0]+b*np.sin(u*np.pi)
        pr=np.interp(np.linspace(-80,80,400),np.linspace(-80,80,60),r.uniform(.0,1,60)); br=np.interp(v,np.linspace(-80,80,400),pr).astype(np.float32)
        half=46*(1-.38*np.clip(u,0,1)**1.4)*(1+.06*np.sin(u*17+sd)); end=1.0+.10*br-.02; st=-.05*br
        body=np.clip(half-np.abs(v)+3*np.interp(u,np.linspace(0,1,40),r.normal(size=40)),0,1); L_=np.clip((u-st)*n/3,0,1)*np.clip((end-u)*n/3,0,1)
        dry=np.clip((br-.25-1.6*np.clip(u-.55,0,1))*6+3.2*(u<.55),0,1); m=body*L_*np.clip(dry+.0,0,1); A0=A0*(1-m)+m; sh=np.where(m>.3,.72+.42*br+.18*np.clip(-v/50,-1,1),sh)
    c=np.array([30,28,222],np.float32)[None,None]*np.clip(sh,.45,1.25)[...,None]+np.clip(sh-1,0,1)[...,None]*np.array([90,110,60],np.float32)
    return np.dstack([np.clip(c,0,255),blur(A0,.7)*255]).astype(np.uint8)
def wood_leaf(w=520,h=900):
    """arched plank door leaf, BGRA (hinges left, ring right)"""
    N=5; pw=w/N; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.random.default_rng(12); c=np.zeros((h,w,3),np.float32); base=np.array([44,88,150],np.float32)
    ng=cv2.resize(r.normal(size=(h//40+2,w)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); ng=blur(ng,.8)
    for i in range(N):
        a,b=int(round(i*pw)),int(round((i+1)*pw)); X=xx[:,a:b]-a; kx,ky=r.uniform(.25,.75)*pw,r.uniform(.15,.85)*h; q=np.hypot((X-kx),(yy[:,a:b]-ky)*.22); 
        ph=X*.34+4*np.sin(yy[:,a:b]*.006+i*2)+16*np.exp(-(q/24)**2); g=.5+.5*np.sin(ph+ng[:,a:b]*.8); g=g*.30+.16*ng[:,a:b]; ton=r.uniform(.84,1.12)
        col=base*ton*(1-.24*g)[...,None]*(1+.0*X)[...,None]; col*= (1-.55*np.exp(-(q/7)**2))[...,None]; e=np.minimum(X,b-a-1-X); col*=(1-.62*np.exp(-e/3.2))[...,None]; col+= (30*np.exp(-((X-6)/3)**2))[...,None]; c[:,a:b]=col
    c*=(1.12-.32*yy/h)[...,None]; ar=w*.5; cy=ar*.92; a=np.where(yy<cy,np.clip(1-(np.hypot((xx-ar)/ar,(yy-cy)/cy)-1)*w*.5,0,1),1.).astype(np.float32)
    im=np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8)
    g,u=grad([(0,'#6d7685'),(.45,'#343a45'),(1,'#15181e')]); iron='#0b0d11'; ir=''
    for y in(h*.36,h*.80): ir+=P(f'M0,{y-20} H{w*.62} Q{w*.70},{y-20} {w*.72},{y-44} Q{w*.80},{y-34} {w*.76},{y-10} L{w*.88},{y} L{w*.76},{y+10} Q{w*.80},{y+34} {w*.72},{y+44} Q{w*.70},{y+20} {w*.62},{y+20} H0Z',u,iron,3)
    st=''.join(E(x,y,8,8,'#8d97a6',iron,2) for y in(h*.36,h*.80) for x in np.linspace(26,w*.6,5))+''.join(E((i+.5)*pw,y,7,7,'#6d7685',iron,2) for i in range(N) for y in(h*.56,h*.95))
    ring=P(f'M{w*.80},{h*.535} l24,-24 24,24 0,40 -24,24 -24,-24Z',u,iron,3)+E(w*.80+24,h*.60,30,34,'none','#0b0d11',15)+E(w*.80+24,h*.60,30,34,'none','#d9a53a',9)
    ov=paint([(g+ir,dict(bevel=7,k=.6,sh=.6)),(st,dict(bevel=6,k=.7,sh=.4,shr=3)),(ring,dict(bevel=5,k=.6,sh=.6))],w,h)
    q=ov[...,3:].astype(np.float32)/255; s=cv2.warpAffine(blur(q[...,0],6),np.float32([[1,0,4],[0,1,8]]),(w,h))[...,None]*.55; cc=im[...,:3].astype(np.float32)*(1-s*(1-q)); cc=cc*(1-q)+ov[...,:3]*q; im[...,:3]=np.clip(cc,0,255); return im
def stone_frame(w=520,h=900,b=110):
    """arched stone surround with a hole w x h; canvas (w+2b+40) x (h+b+84). hole top-left = (b+20,b+34)"""
    W,H=w+2*b+40,h+b+84; x0,y0=b+20,b+34; r=np.random.default_rng(3); ar=w/2; cy=y0+ar*.92; cx=x0+ar; blocks=[]; cols=['#b7ab98','#a89c8b','#c4b8a3','#9d9385','#b3a48f']
    def bl(pts,i): return P('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'Z',mix(cols[i%5],'#d8c7a8',r.uniform(0,.35)),'#4a4038',3.4)
    s1=s2=''; n=11; ry=ar*.92
    for i in range(n):
        a0,a1=np.pi+np.pi*i/n+.012,np.pi+np.pi*(i+1)/n-.012; k=1.0 if i!=n//2 else 1.22; aa=np.linspace(a0,a1,6)
        o=[(cx+(ar+b*k)*np.cos(a),cy+(ry+b*k)*np.sin(a)) for a in aa]; q=[(cx+ar*np.cos(a),cy+ry*np.sin(a)) for a in aa[::-1]]; s1+=bl(o+q,i*3+1)
    y=cy; i=0; yb=y0+h
    while y<yb-10:
        hh=min(r.uniform(74,104),yb-y); hh=yb-y if yb-y-hh<50 else hh
        for sd in(-1,1):
            e=14 if (i+(sd>0))%2 else 0; xa=x0-b-e if sd<0 else x0+w; s2+=bl([(xa+2,y+2),(xa+b+e-2,y+2),(xa+b+e-2,y+hh-2),(xa+2,y+hh-2)],i*2+sd+2)
        y+=hh; i+=1
    step=P(f'M4,{yb+2} H{W-4} V{yb+44} H4Z','#aea28f','#4a4038',3.4)+L(f'M12,{yb+10} H{W-12}','#dccfb6',4,'opacity=".7"')
    mo=P(f'M{x0-b+4},{yb} V{cy} A{ar+b-4},{ry+b-4} 0 0 1 {x0+w+b-4},{cy} V{yb} H{x0+w-1} V{cy} A{ar-1},{ry-1} 0 0 0 {x0+1},{cy} V{yb}Z','#5a4f44')
    return paint([(mo,dict(bevel=0,sh=0)),(s1,dict(bevel=11,k=.55,tex=.075)),(s2,dict(bevel=11,k=.55,tex=.075)),(step,dict(bevel=9,k=.5,tex=.075))],W,H),(x0,y0)
def wing():
    """feathered wing 340x300, root at (30,235), pointing up-right"""
    g,u=grad([(0,'#ffffff'),(.6,'#eef2fa'),(1,'#c3cee4')],0,0,.3,1); out=[]
    def f(x,y,l,a,w): return f'<g transform="translate({x} {y}) rotate({a})">'+P(f'M0,{-w*.5} C{l*.4},{-w*1.1} {l*.85},{-w} {l},{-w*.15} C{l*.98},{w*.8} {l*.5},{w*1.05} 0,{w*.6}Z',u,'#5d6a88',2.8)+L(f'M6,0 Q{l*.5},{-w*.25} {l*.9},0 M{l*.45},2 l12,9 M{l*.62},0 l12,9 M{l*.5},-4 l12,-8','#a9b4cc',1.8)+'</g>'
    for i in range(7): out.append((g+f(70+i*4,222-i*9,226-i*9,-4-i*9.5,24),dict(bevel=8,k=.35,sh=.32,shr=4)))
    for i in range(5): out.append((g+f(48+i*6,218-i*12,140-i*8,-2-i*13,22),dict(bevel=8,k=.35,sh=.38,shr=4)))
    for i in range(3): out.append((g+f(38+i*8,212-i*18,76-i*4,-2-i*18,20),dict(bevel=8,k=.35,sh=.35,shr=4)))
    out.append((g+P('M22,240 Q10,196 44,160 Q70,134 92,146 Q78,186 72,226 Q46,260 22,240Z',u,'#5d6a88',2.8),dict(bevel=14,k=.35))); return out
def envelope():
    g,u=grad([(0,'#f7e8c2'),(1,'#d9bc82')],0,0,.6,1); o='#6b4a22'
    return [(g+P('M14,14 H406 Q414,14 414,22 V270 Q414,280 406,280 H14 Q6,280 6,270 V22 Q6,14 14,14Z',u,o,4),dict(bevel=9,k=.4)),(P('M8,276 L160,140 H260 L412,276 Q412,280 404,280 H16 Q8,280 8,276Z','#ecd6a4',o,3.4),dict(bevel=7,k=.4)),(P('M8,18 Q10,14 18,14 H402 Q410,14 412,18 L226,168 Q210,180 194,168Z','#f6e6bd',o,3.6),dict(bevel=8,k=.45,sh=.5))]
