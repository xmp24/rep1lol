"""1775 Continental soldiers (tricorne) and the general, for film_b and s7. Banks cached in assets/."""
import inspect,numpy as np
import art_soldiers as S,people as pp
from artkit import *
from core import *
def tricorne(x,y,s=1,flip=1,trim='#efe6cf',**k):
    t=f'<g transform="translate({x} {y}) scale({s*flip} {s})">'; g,u=grad([(0,'#5a5662'),(.4,'#2a2730'),(1,'#100e14')],0,0,.8,1)
    a=[(t+g+P('M-30,2 Q-34,-40 -2,-44 Q32,-42 32,2Z',u,'#08070b',2.4)+'</g>',dict(bevel=10,k=.45))]
    a.append((t+g+P('M-58,-6 Q-34,-14 -22,-38 Q2,-22 28,-40 Q38,-16 66,-2 Q40,8 6,9 Q-30,9 -58,-6Z',u,'#08070b',2.6)+L('M-54,-8 Q-32,-16 -21,-34 Q2,-18 27,-36 Q37,-15 61,-3',trim,3.6)+'</g>',dict(bevel=7,k=.55)))
    a.append((t+E(-10,-17,8.5,8.5,'#17151b','#efe6cf',2.4)+E(-10,-17,2.8,2.8,'#e8bd4e','#6b4a10',1)+'</g>',dict(bevel=3,k=.5)))
    return a
def _variant(general):
    src=inspect.getsource(S.us_soldier).replace('def us_soldier','def fn').replace('bevel\')==9','bevel\')==-1')
    if general:
        src=src.replace("'#c8402c'","'#e3c58c'").replace("'#b83324'","'#cfae72'").replace("Ls+=[(pack,","0 and [(pack,").replace("BL='#2f55b0'; far='#223f86'","BL='#27478f'; far='#1d3570'")
        src=src.replace("i in range(6)","i in range(7)")
        i=src.index("    msw=1.5"); j=src.index("    Ls.append((f'<g transform=\"translate({hb[0]")
        src=src[:i]+'''    q=np.sin(2*phi); sh=up((140,190)); el=up((166,232)); hb=up((214,214+3*q))
    sg,su=grad([(0,'#ffffff'),(.5,'#c9d4df'),(1,'#7f8d9c')])
    Ls.append((f'<g transform="translate({hb[0]:.1f} {hb[1]:.1f}) rotate({-66+3*q:.1f})">'+sg+P('M8,-5 Q90,-14 150,-4 Q90,2 8,5Z',su,'#2b3440',1.8)+P('M6,-15 q9,14 0,30 l-6,-1 q5,-14 0,-28Z','#e8bd4e','#6b4a10',1.8)+P('M-16,-5 h20 v10 h-20Z','#4a2a16','#1c0e06',1.6)+L('M-12,4 Q2,24 8,12','#e8bd4e',3.4)+'</g>',dict(bevel=3,k=.4,shr=4)))
    hd=(hb-el)/np.hypot(*(hb-el)); Ls.append((limb(sh,el,hb-hd*8,18,16,12.5,BL)+cyl(hb-hd*21,hb-hd*5,15,15.5,'#e3c58c')+P(f'M{sh[0]-17:.1f},{sh[1]-14:.1f} q16,-8 32,2 l2,9 q-18,-7 -35,0Z','#f0c44c','#7a4d0c',1.8)+''.join(L(f'M{sh[0]-15+i*6:.1f},{sh[1]-5:.1f} l-1,14','#e8b93a',3.4) for i in range(6)),dict(bevel=8)))
'''+src[j:]
        src=src.replace("tl:.1f},330 {92+tl*1.6:.1f},362 L{120+tl:.1f},368","tl:.1f},340 {84+tl*1.6:.1f},384 L{124+tl:.1f},390")
        # sash
        src=src.replace("P('M112,268 Q142,278 173,266 L172,279 Q142,291 110,281Z','#f7f3e6','#6f6a5e',1.8)","P('M110,264 Q142,276 174,262 L172,282 Q142,295 109,284Z','#7fb0e0','#22456b',1.8)")
    ns=dict(S.__dict__); ns['shako']=lambda x,y,s=1.,**k:tricorne(x,y,s,trim='#f0c44c' if general else '#efe6cf'); exec(src,ns); return ns['fn']
_f={}
def _mk(general):
    def m(i):
        if general not in _f: _f[general]=_variant(general)
        return finish(paint(_f[general](2*np.pi*i/pp.NW),300,498,.9 if not general else 1.35),outline=7 if not general else 10)
    return m
CONT=pp._Bank('cont',pp.NW,_mk(False)); GEN=pp._Bank('general',pp.NW,_mk(True))
def draw_cont(frame,sx,foot,h,t,phase=0.,flip=False,hz=1.05,a=1.,rot=0.,squash=1.):
    """same as people.draw_soldier, 1775 Continental with a tricorne"""
    pp._bank(frame,CONT,t*hz+phase,sx,foot,h,flip,a,rot,squash,410.,(478*.9+32)/(498*.9+64))
def general_img(u): return GEN.get(int(u*pp.NW)%pp.NW,1)
GEN_FOOT=(478*1.35+44)/(498*1.35+88); GEN_K=410*1.5
if __name__=='__main__':
    import sys; q=np.full((620,1500,3),(140,175,205),np.uint8)
    for i,(b,u) in enumerate(((CONT,3),(CONT,12),(CONT,30),(GEN,3),(GEN,14),(GEN,36))): im=b.mk(u); sprite(q,im,130+i*245,310,560)
    cv2.imwrite('/tmp/so.jpg',q)
