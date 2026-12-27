# una bandera propia para cada país fusionado, con la proporción de su silueta (2400 px)
import cairocffi as ca,math,pickle,numpy as np,cv2
D=pickle.load(open('geo_lat.pkl','rb'))['G']; h=lambda s:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
C=dict(az=h('1B49A8'),ce=h('5FB2E8'),bl=h('F7F7F4'),ro=h('D8202F'),am=h('FFD21F'),ve=h('0B8A46'),mar=h('0C2F73'),or_=h('F2A51A'),neg=h('161622'))
def lienzo(k):
    b=D[k]['b']; co=math.cos(math.radians((b[1]+b[3])/2)); co=math.cos(math.radians(D[k]['c'][1])); r=(b[2]-b[0])*co/(b[3]-b[1]); W=2400; H=int(W/r)
    if H>2600: H=2600; W=int(H*r)
    S=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); cx=ca.Context(S); return S,cx,W,H,lambda lo,la:((lo-b[0])/(b[2]-b[0])*W,(b[3]-la)/(b[3]-b[1])*H),H/(b[3]-b[1])
def bandas(cx,W,H,cs,ang=0):
    cx.save(); cx.translate(W/2,H/2); cx.rotate(math.radians(ang)); a=math.radians(ang); L=abs(W*math.cos(a))+abs(H*math.sin(a)); A=abs(H*math.cos(a))+abs(W*math.sin(a)); t=sum(c[1] for c in cs); y=-A/2
    for c,w in cs: z=A*w/t; cx.rectangle(-L,y-1,2*L,z+2); cx.set_source_rgb(*C[c]); cx.fill(); y+=z
    cx.restore()
def rayos(cx,x,y,R,cs,n):
    for i in range(n): a,b=i/n*2*math.pi,(i+1.03)/n*2*math.pi; cx.move_to(x,y); cx.line_to(x+R*math.cos(a),y+R*math.sin(a)); cx.line_to(x+R*math.cos(b),y+R*math.sin(b)); cx.close_path(); cx.set_source_rgb(*C[cs[i%len(cs)]]); cx.fill()
def sol(cx,x,y,r,cara=True):
    ink=(.55,.28,.03)
    for i in range(32):
        a=i/32*2*math.pi; cx.save(); cx.translate(x,y); cx.rotate(a); 
        if i%2: cx.move_to(r*.9,-r*.10); cx.line_to(r*1.95,0); cx.line_to(r*.9,r*.10)
        else: cx.move_to(r*.9,-r*.12); cx.curve_to(r*1.2,-r*.25,r*1.35,r*.12,r*1.85,-r*.02); cx.curve_to(r*1.4,r*.28,r*1.15,-r*.02,r*.9,r*.12)
        cx.close_path(); cx.set_source_rgb(*C['or_']); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(r*.03); cx.stroke(); cx.restore()
    g=ca.RadialGradient(x-r*.3,y-r*.3,0,x,y,r); g.add_color_stop_rgb(0,1,.92,.45); g.add_color_stop_rgb(1,.96,.66,.12); cx.arc(x,y,r,0,7); cx.set_source(g); cx.fill_preserve(); cx.set_source_rgb(*ink); cx.set_line_width(r*.05); cx.stroke()
def est(cx,x,y,r,c='bl',borde=None,a=0):
    for i in range(10): q=r if i%2==0 else r*.40; t=-math.pi/2+a+i*math.pi/5; (cx.move_to if i==0 else cx.line_to)(x+q*math.cos(t),y+q*math.sin(t))
    cx.close_path(); cx.set_source_rgb(*C[c]); cx.fill_preserve()
    if borde: cx.set_source_rgb(*C[borde]); cx.set_line_width(r*.12); cx.stroke()
    cx.new_path()
def anillo(cx,x,y,R,n,r,c='bl',a0=0,a1=360,borde=None):
    for i in range(n): a=math.radians(a0+(a1-a0)*(i/n if a1-a0==360 else i/max(1,n-1))); est(cx,x+R*math.cos(a),y+R*math.sin(a),r,c,borde,a+math.pi/2)
def disco(cx,x,y,r,c,b='or_'): cx.arc(x,y,r,0,7); cx.set_source_rgb(*C[c]); cx.fill_preserve(); cx.set_source_rgb(*C[b]); cx.set_line_width(r*.07); cx.stroke()
def volcan(cx,x,y,s,n):
    cx.save(); cx.translate(x,y); cx.scale(s,s); disco(cx,0,0,1.25,'ce'); cx.arc(0,0,1.2,0,7); cx.clip(); est(cx,0,-.75,.17,'am')
    for i in range(n):
        u=(i-(n-1)/2)*1.9/n; w=.55 if n>3 else .7; cx.move_to(u-w,.72); cx.line_to(u-.08,-.18); cx.line_to(u+.08,-.18); cx.line_to(u+w,.72); cx.close_path(); cx.set_source_rgb(*(C['ve'] if i%2 else (.05,.42,.25))); cx.fill_preserve(); cx.set_source_rgb(.02,.2,.12); cx.set_line_width(.03); cx.stroke(); cx.move_to(u-.17,-.02); cx.line_to(u-.08,-.2); cx.line_to(u+.08,-.2); cx.line_to(u+.17,-.02); cx.line_to(u+.05,.03); cx.line_to(u-.04,-.04); cx.close_path(); cx.set_source_rgb(*C['ro']); cx.fill()
    cx.rectangle(-2,.66,4,2); cx.set_source_rgb(*C['az']); cx.fill(); cx.restore()
def tri(cx,W,H,c,k=.5): cx.move_to(0,0); cx.line_to(W*k,H/2); cx.line_to(0,H); cx.close_path(); cx.set_source_rgb(*C[c]); cx.fill()
def dib(k,cx,W,H,P,d):
    b,s=bandas,lambda *a:sol(cx,*a)
    if k=='F1': b(cx,W,H,[('az',1),('bl',1),('az',1)]); x,y=P(-87.6,14.25); volcan(cx,x,y,d*.36,2); [est(cx,*P(*q),d*.16,'ce') for q in((-85.6,14.6),(-84.6,14.6))]
    if k=='F2': b(cx,W,H,[('ce',1.1),('bl',1),('az',1.1)]); x,y=P(-90,16.7); volcan(cx,x,y,d*.5,3); anillo(cx,x,y,d*.85,8,d*.08,'am')
    if k=='F3': b(cx,W,H,[('ce',1),('bl',1),('az',1),('bl',.35),('az',.35)]); x,y=P(-90,16.7); volcan(cx,x,y,d*.6,4)
    if k=='F4': b(cx,W,H,[('az',1),('bl',.8),('ro',1),('bl',.8),('az',1)]); x,y=P(-90,16.7); volcan(cx,x,y,d*.5,5); anillo(cx,x,y,d*.85,15,d*.07,'am')
    if k=='P1': b(cx,W,H,[('ce',1),('bl',1)]*5+[('ce',1)]); s(*P(-65.6,-38.6),d*1.9)
    if k=='P2': b(cx,W,H,[('ro',1.6),('bl',1)]+[('ce',1),('bl',1)]*4+[('ce',1)]); s(*P(-65.6,-38.6),d*1.9); est(cx,*P(-60.6,-21.0),d*.6,'am')
    if k=='C1': b(cx,W,H,[('am',2),('az',1),('ro',1)],); anillo(cx,*P(-70.6,-0.6),d*2.2,8,d*.40,'bl',200,340)
    if k=='C2': b(cx,W,H,[('am',2),('az',1),('ro',1)],-8); s(*P(-70.6,-.2),d*.85); anillo(cx,*P(-70.6,-.2),d*2.3,9,d*.3,'bl')
    if k=='C3': b(cx,W,H,[('am',1.5),('az',1),('ro',1)],-8); s(*P(-70.6,-.2),d*.9); anillo(cx,*P(-70.6,-.2),d*2.5,14,d*.3,'bl'); est(cx,*P(-80.4,8.6),d*.55,'az','bl')
    if k=='A1': b(cx,W,H,[('ro',1),('bl',.7),('ro',.6),('am',.7),('ve',.8)],-32); disco(cx,*P(-70.6,-12.6),d*1.5,'bl'); est(cx,*P(-70.6,-12.6),d*1.1,'ro')
    if k=='A2': b(cx,W,H,[('ro',1.1),('bl',.8),('ro',.6),('am',.6),('ve',.7),('az',1.1),('bl',.9),('ro',1.3)],-20); disco(cx,*P(-70.6,-12.6),d*1.9,'az','bl'); est(cx,*P(-70.6,-12.6),d*1.45,'bl')
    if k=='I1':
        for i,(x,y,c) in enumerate(((0,0,'az'),(1,0,'ro'),(0,1,'ro'),(1,1,'az'))): cx.rectangle(x*W/2,y*H/2,W/2,H/2); cx.set_source_rgb(*C[c]); cx.fill()
        cx.rectangle(0,H*.40,W,H*.2); cx.rectangle(W*.44,0,W*.12,H); cx.set_source_rgb(*C['bl']); cx.fill(); est(cx,*P(-71.55,18.75),d*.34,'am','or_')
    if k=='I2': b(cx,W,H,[('az',1),('bl',1),('az',1),('bl',1),('ro',1)]); tri(cx,W,H,'ro',.34); est(cx,*P(-83.2,22.4),d*.45,'bl')
    if k=='N1':
        for i,c in enumerate(('ve','bl','ro','az')): x=[0,.30,.55,.80,1]; cx.rectangle(W*x[i],0,W*(x[i+1]-x[i])+1,H); cx.set_source_rgb(*C[c]); cx.fill()
        volcan(cx,*P(-100.6,20.2),d*1.5,5); anillo(cx,*P(-100.6,20.2),d*2.5,18,d*.24,'am',borde='or_')
    if k=='N2':
        b(cx,W,H,[('ve',1),('bl',.6),('ro',1),('bl',.6),('az',1.2)],24); volcan(cx,*P(-100.6,20.2),d*1.5,5); anillo(cx,*P(-100.6,20.2),d*2.5,18,d*.24,'am',borde='or_')
    if k=='S1': b(cx,W,H,[('ro',1.4),('bl',.5),('am',.7),('ve',.7),('bl',.4),('ce',1),('bl',1),('ce',1),('bl',1),('ce',1.4)],-14); s(*P(-65.6,-38.6),d*1.9)
    if k=='S2': b(cx,W,H,[('am',1.6),('az',.9),('ro',1),('bl',.5),('ve',.8),('bl',.5),('ce',1),('bl',1),('ce',1),('bl',1),('ce',1.4)],-14); s(*P(-65.6,-38.6),d*1.9)
    if k=='H1': rayos(cx,*P(-72,0),W*2.6,['ro','am','az','bl','ve','ce'],36); sol(cx,*P(-70.6,-.6),d*1.5)
    if k=='Z':
        rayos(cx,*P(-62,-5.5),W*2.8,['ve','am','az','bl','ro','ce'],36); disco(cx,*P(-62,-5.5),d*5.6,'mar'); sol(cx,*P(-62,-5.5),d*1.75); anillo(cx,*P(-62,-5.5),d*4.5,20,d*.58,'bl')
if __name__=='__main__':
    from guion import G; I=[]
    for l in G:
        if 'fus' in l:
            k=l['fus']; S,cx,W,H,P,d=lienzo(k); dib(k,cx,W,H,P,d); S.flush(); a=np.frombuffer(S.get_data(),np.uint8).reshape(H,-1,4)[:,:W,:3].copy(); cv2.imwrite(f'assets/fl/{k.lower()}.png',a,[cv2.IMWRITE_PNG_COMPRESSION,9]); z=np.zeros((360,360,3),np.uint8); q=min(350/W,350/H); r=cv2.resize(a,(int(W*q),int(H*q)),interpolation=cv2.INTER_AREA); z[:r.shape[0],:r.shape[1]]=r; cv2.putText(z,k,(5,350),0,1,(255,255,255),2); I.append(z)
    I+=[I[0]*0]*(-len(I)%7); cv2.imwrite('/dev/shm/b.jpg',np.vstack([np.hstack(I[i:i+7]) for i in range(0,len(I),7)]))
