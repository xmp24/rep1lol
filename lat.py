from fx import *
TL=json.load(open('tl.json')); I=TL['I']; FIN=TL['FIN']; VO=json.load(open('vo.json')) if os.path.exists('vo.json') else {}
_D=pickle.load(open('geo_lat.pkl','rb')); BO_=_D['B']; LAT='MX GT SV HN NI CR DO HT CU PA EC CO VE PE BO CL AR UY PY BR'.split()
P_=dict(MX=(-104.2,25.6,3.5),GT=(-90.5,15.35,1.05),SV=(-88.75,13.78,.62),HN=(-86.7,14.85,1.0),NI=(-85.1,12.75,1.15),CR=(-83.95,10.05,.82),PA=(-80.2,8.55,.85),CU=(-78.7,21.65,1.1),DO=(-70.35,18.9,.95),HT=(-72.75,18.95,.78),CO=(-73.2,4.6,3.0),VE=(-65.2,7.4,2.6),EC=(-78.3,-1.35,1.65),PE=(-75.4,-8.4,2.9),BO=(-64.8,-16.9,3.0),CL=(-70.0,-26.5,1.75),AR=(-64.6,-30.2,3.5),UY=(-56.0,-32.9,1.85),PY=(-58.6,-23.4,2.1),BR=(-51.5,-10.5,5.6))
NOM=dict(MX='México',GT='Guatemala',SV='El Salvador',HN='Honduras',NI='Nicaragua',CR='Costa Rica',PA='Panamá',CU='Cuba',DO='R. Dominicana',HT='Haití',CO='Colombia',VE='Venezuela',EC='Ecuador',PE='Perú',BO='Bolivia',CL='Chile',AR='Argentina',UY='Uruguay',PY='Paraguay',BR='Brasil')
FU=[l for l in I if 'fus' in l]; LI=[l for l in I if 'q' in l]; EV={}
for l in I:
    if 'e' in l: k,*a=l['e'].split(':'); EV.setdefault(k,[]).append((l['t'],l['t']+l['d'],a))
    if 'ev' in l: EV.setdefault(l['ev'],[]).append((l['t'],l['t']+l['d'],[]))
ROT=EV['rotura'][0][0]+.45; TZ=[l for l in FU if l['fus']=='Z'][0]['imp']
MB={c:[c] for c in LAT}; NAC={c:-9 for c in LAT}; MUE={}; PAD={}
for l in FU: MB[l['fus']]=MB[l['a']]+MB[l['b']]; NAC[l['fus']]=l['imp']; MUE[l['a']]=MUE[l['b']]=l['imp']; PAD[l['a']]=PAD[l['b']]=l
MUE['Z']=ROT; EXT={k:rad(max((G[k]['b'][2]-G[k]['b'][0]),(G[k]['b'][3]-G[k]['b'][1]))) for k in NAC}
def cuerpo(c,t):
    if t>=ROT: return c
    b=c
    while b in PAD and t>=PAD[b]['imp']: b=PAD[b]['fus']
    return b
# ---------- cámara
ESP=dict(goma=(-79,1,.95,16,-4,0),rio=(-57.4,-35.0,.12,46,8,0),costa=(-72.6,-12.2,.40,34,6,0),PRs=(-70.6,19.6,.31,38,6,0),titicaca=(-69.4,-15.9,.13,46,-10,0),yucatan=(-85.9,21.5,.085,50,8,0),cordillera=(-68.5,-33,.62,36,-12,0),darien=(-77.5,8.2,.085,50,12,0),BRjefe=(-52,-7.5,1.0,0,0,0),rusia=(97,60,1.35,0,0,0),pob=(-74,-11,2.1,0,0,430),pib=(-74,-11,2.04,0,0,430),cerca=(-74,-11,1.98,0,0,430),PAfin=(-80.2,9.3,.42,30,0,0),final=(-74,-11.0,2.06,0,0,0),todo=(-74,-11.0,2.12,0,0,0),HT=(-72.6,19.2,.16,38,-6,0),PA=(-80.3,9.4,.17,38,6,0))
def marco_de(ids,extra=(),seg=1.):
    """encuadra las caras de los países/bloques dados"""
    P=[]; 
    for k in ids:
        for c in MB[k]: P.append(P_[c])
    P+=list(extra); co=math.cos(rad(np.mean([p[1] for p in P]))); x0=min((p[0]-p[2]*1.35) for p in P); x1=max((p[0]+p[2]*1.35) for p in P); y0=min(p[1]-p[2]*1.35 for p in P); y1=max(p[1]+p[2]*1.35 for p in P); w,h=rad((x1-x0)*co),rad(y1-y0); al=max(w*FOCO/(W*.60),h*FOCO/(H*.60))*seg
    al=cl(al,.075,1.6); return ((x0+x1)/2,(y0+y1)/2,al)
CK=[]; giro=[1]
def corte(t,s):
    if CK and t-CK[-1]['t']<.35: CK.pop()
    if CK:
        a,b=CK[-1]['s'],s; d=math.acos(cl(float(v3(a[0],a[1])@v3(b[0],b[1])),-1,1)); z=abs(math.log(a[2]/b[2])); q=d/max(a[2],b[2]); du=cl(.62+.42*q+.22*z,.62,1.7); hu=cl(math.log(max(1,(d*1.05+.02)/max(a[2],b[2],.02))),0,2.2)
    else: du,hu=.01,0
    giro[0]*=-1; CK.append(dict(t=t,s=s,du=du,hu=hu,g=giro[0]))
def plano(c,seg=1.):
    if c in ESP: return ESP[c]
    lo,la,al=marco_de(c.split('+'),(),seg); pi=9+39*(1-ss((al-.10)/.75)); return (lo,la,al,pi,(-9 if len(CK)%2 else 9)*(1-ss((al-.3)/.9)),0)
def dentro(s,c,m=.40):
    p=P_[c]; k=FOCO/s[2]; dx=(p[0]-s[0]+180)%360-180; x=rad(dx)*math.cos(rad(p[1]))*k+s[5]*Z; y=rad(p[1]-s[1])*k; r=rad(p[2])*k; return abs(x)<W*m and abs(y)<H*(m-.06) and r>24*Z
def construye():
    esc=None; ult=None; ultq=None; prev=[]
    for n,l in enumerate(I):
        if 'fus' in l:
            f=BO_[l['fus']]; m=f[80]; ex=[(float(m[0]),float(m[1]),.3)]; s=marco_de([l['a'],l['b']],ex,1.0)
            if l['fus']=='Z': s=ESP['todo']
            else: al=s[2]; s=(*s[:2],al,9+36*(1-ss((al-.10)/.75)),6*(1-ss((al-.3)/.9)),0)
            corte(l['t']-.15,s); esc=l['fus']; ult=l['t']; continue
        if 'ev' in l and l.get('c'): corte(l['t'],ESP[l['c']]); ult=l['t']; continue
        if 'q' not in l: continue
        if l.get('c'):
            corte(l['t']-(.22 if n else 0),plano(l['c'])); esc=l['c']; ult=l['t']; ultq=l['q'] if l['q']!='N' else None; continue
        s=CK[-1]['s'] if CK else None; q=l['q']
        if l.get('pal') or (s and s[5]!=0): ultq=q; continue
        if q in P_:
            if not dentro(s,q):
                ids=q if not ultq or ultq==q or ultq not in P_ else q+'+'+ultq; r=plano(ids)
                if not dentro(r,q,.44): r=plano(q)
                corte(l['t']-.22,r); ult=l['t']
            elif l['t']-ult>5.2 and l['d']>1.0 and s[2]>.11 and s[5]==0: corte(l['t']-.2,plano(q,2.3)); ult=l['t']
            ultq=q
        elif l['t']-ult>6. and esc and s[5]==0 and esc not in('goma','darien','BRjefe'):
            r=plano(esc if esc in ESP or all(k in MB for k in esc.split('+')) else 'todo'); 
            if abs(math.log(r[2]/s[2]))<.12 and abs(r[0]-s[0])<3: r=(r[0]+giro[0]*1.2*r[2]*5,r[1],r[2]*(.80 if giro[0]>0 else 1.22),r[3]*.85+4,-r[4],r[5])
            corte(l['t']-.15,r); ult=l['t']
construye()
_n=[]
for i,k in enumerate(CK):
    _n.append(k); d=(CK[i+1]['t'] if i+1<len(CK) else FIN)-k['t']; s=k['s']
    if d>6.2 and s[5]==0 and s not in(ESP['rusia'],ESP['yucatan'],ESP['darien'],ESP['PRs']) and k['t']<ROT-1:
        m=2 if d<11 else 3
        for j in range(1,m): _n.append(dict(t=k['t']+d*j/m,s=(s[0]+k['g']*1.0*s[2],s[1]+.6*s[2],s[2]*(.86 if j%2 else 1.),*s[3:]),du=1.3,hu=0,g=-k['g']))
CK[:]=_n; CT=[k['t'] for k in CK]
def cam_t(t):
    def base(i): k=CK[i]; s=k['s']; d=max(0,t-k['t']); g=k['g']; a=s[2]; return np.array([s[0]+g*.55*a*d*(1 if a<1.2 else .6),s[1]+.10*a*d,math.log(a)-.0085*min(d,14),s[3]+.25*d*(a<.9),s[4]+g*.75*d*(a<1.2),s[5]],float)
    def val(i):
        a=base(i); k=CK[i]
        if i==0 or t>=k['t']+k['du']: return a
        b=val(i-1); u=s5((t-k['t'])/k['du']); dl=(a[0]-b[0]+180)%360-180; dh=(a[4]-b[4]+180)%360-180; b=b.copy(); b[0]=a[0]-dl; b[4]=a[4]-dh; r=b+(a-b)*u; r[2]+=k['hu']*math.sin(math.pi*u); r[3]*=1-.6*min(1,k['hu'])*math.sin(math.pi*u); return r
    return val(max(0,bisect.bisect_right(CT,t)-1))
# ---------- actores
LT=[l['t'] for l in LI]
def linea_en(t):
    """líneas que suenan ahora"""
    i=bisect.bisect_right(LT,t); return [l for l in LI[max(0,i-8):i] if l['t']<=t<l['t']+l['d']]
def boca(c,t,A):
    for l in A:
        if l['q']==c or l['q']=='TODOS':
            u=t-l['t']; v=VO.get(str(l['i']))
            if not v: return cl(.35+.5*math.sin(u*19)*math.sin(u*7.3)),.5
            e=v['env']; a=int(u*60); f=lambda j:e[min(max(j,0),len(e)-1)]; b=(f(a)+f(a+1)+f(a-1))/3; k=max(0,bisect.bisect_right(v['w'],u)-1); w=l.get('t2',l['s']).split(); x=w[min(k,len(w)-1)].lower(); an=.95 if any(z in x for z in 'aeiáéí') else .35; return cl(b*1.08-.06),an
    return 0,.5
NEU=['feliz','listo','meh','feliz','duda','listo']; EXK={c:[(-9,NEU[i%6])] for i,c in enumerate(LAT)}
for l in I:
    if 'q' in l:
        for c in ([l['q']] if l['q'] in P_ else LAT if l['q']=='TODOS' else []): EXK[c]+=[(l['t']-.06,l.get('x','feliz')),(l['t']+l['d']+1.5,NEU[(l['i']+ord(c[0]))%6])]
    if 'fus' in l:
        for c in MB[l['fus']]: EXK[c]+=[(l['t']+.2,'miedo'),(l['imp'],'alucina'),(l['imp']+.85,NEU[(l['i']+ord(c[1]))%6])]
for t0,t1,_ in EV.get('desmayo',[]): EXK['BO']+=[(t0-.3,'alucina'),(t0-.05,'sueno'),(t1+3.4,'meh')]
for t0,t1,_ in EV.get('traidor',[]): pass
for c in LAT: EXK[c]+=[(EV['rotura'][0][0],'miedo'),(ROT+1.2,'feliz')]; EXK[c].sort(key=lambda z:z[0])
for t0,t1,_ in EV['ultima']:
    for c in LAT: EXK[c].append((t0,'miedo')); EXK[c].sort(key=lambda z:z[0])
def expr(c,t):
    K_=EXK[c]; return EX[K_[max(0,bisect.bisect_right([k[0] for k in K_],t)-1)][1]]
def mira(c,t):
    h=sum(map(ord,c)); q=t*.8+h*.37; s=math.floor(q); r=lambda n,k:math.sin(n*12.9898+k*78.233+h)*43758.5453%1*2-1; f=eo((q-s)/.12); a=np.array([.6*(r(s-1,1)*(1-f)+r(s,1)*f),.32*(r(s-1,2)*(1-f)+r(s,2)*f)]); i=bisect.bisect_right(LT,t); R=[l for l in LI[max(0,i-4):i] if l['q'] in P_ and t-l['t']-l['d']<.7]; o=None; t0=0
    if R:
        if R[-1]['q']!=c: o,t0=R[-1]['q'],R[-1]['t']
        elif len(R)>1 and R[-2]['q']!=c: o,t0=R[-2]['q'],R[-1]['t']
    if o:
        g,p=P_[c],P_[o]; v=np.array([(p[0]-g[0])*math.cos(rad(g[1])),-(p[1]-g[1])]); d=np.linalg.norm(v)
        if d<34: v=v/d*.92; u=eo((t-t0)/.22); return tuple(a*(1-u)+v*u)
    return tuple(a)
def parp(c,t): p=(t+sum(map(ord,c))*.37)%3.3; return math.sin(cl(p/.16)*math.pi) if p<.16 else 0
def mitad(k): return BO_[k][80]
def separa(b,l,al,t):
    """desplazamiento de una pieza durante la fusión -> (Rm, h, esc)"""
    f=l['fus']; m=mitad(f); g=G[b]['c']; v=np.array([(g[0]-m[0])*math.cos(rad(m[1])),g[1]-m[1]]); v/=np.linalg.norm(v)+1e-9; u=t-l['t']; T=l['imp']-l['t']; w=.34; a=s5((u-(T-w-.10))/.22); z=ei((u-(T-.12))/.12); k=a*(1-z)
    if f=='Z' : k*=1.
    d=min(.050*al,.04)*k; n=np.array([m[0]+0*v[0],m[1]]); dg=deg(d); 
    if k<=.001: return None,0,1.
    c1=(g[0]+v[0]*dg/max(.3,math.cos(rad(g[1]))),g[1]+v[1]*dg); return rota(g,c1,0),min(.055*al,.05)*k,1.
def cuerpos(t,al,A):
    """[(id,estado)] de todos los países vivos"""
    O=[]; hb=al*.0085
    for b in NAC:
        n,m=NAC[b],MUE.get(b,1e9)
        if b in LAT and t>=ROT:
            u=t-ROT; g=G[b]['c']; d=np.array([(g[0]+68)*math.cos(rad(g[1])),g[1]+12]); r=np.linalg.norm(d)+1e-6; k=math.exp(-u*3.1)*abs(math.cos(u*5.2))*ss(u/.05) if u<1.5 else 0; q=6.5*k; s=dict(onda=9.,alfa=1.,h=hb+.09*k,u=9,esc=1.+.05*k)
            if k>.004: s['Rm']=rota(g,(g[0]+d[0]/r*q/max(.35,math.cos(rad(g[1]))),g[1]+d[1]/r*q),14*k*(1 if ord(b[0])%2 else -1))
            O.append((b,s)); continue
        if t<n: continue
        if t>=m+(1.0 if b!='Z' else 0): continue
        s=dict(onda=9.,alfa=1.,h=hb,esc=1.,u=t-n)
        if t>=m: s.update(h=hb*.86,viejo=1); O.append((b,s)); continue
        hab=[l for l in A if l['q'] in MB[b] or l['q']=='TODOS']
        if hab: q=boca(hab[0]['q'] if hab[0]['q']!='TODOS' else 'MX',t,A)[0]; k=1/len(MB[b])**.6; s['h']+=al*.011*q*k
        u=t-n
        if n>-1 and u<1.15:
            e=EXT[b]*.62; s['onda']=9. if u>.95 else ss(u/.95)*e*1.25+.002; m_=mitad(b); s['ori']=(float(m_[0]),float(m_[1]));  s['h']+=min(.030*al,.03)*math.exp(-u*4.2)*math.cos(u*15)*(u>.02); s['esc']=1+.035*math.exp(-u*5)*math.cos(u*17)
        if n>-1 and u<1.6: s['op']=1-.12*ss((u-1.05)/.5); s['halo']=(110,225,255,.95*(1-ss((u-1.0)/.6))*ss(u/.10))
        l=PAD.get(b)
        if l and t>l['t']:
            R,h,e=separa(b,l,al,t); s['h']+=h
            if R is not None: s['Rm']=R; s['grosor']=.012*max(.35,min(1,al))
            x=t-l['t']; s['halo']=(80,205,255,.7*ss(x/.3))
        for t0,t1,_ in EV['jefe']:
            if b=='BR' and t0<t<t1+4: s['halo']=(60,70,255,(.65+.3*math.sin((t-t0)*7))*ss((t-t0)/.3)*ss((t1+4-t)/.6)); s['h']+=al*.02*mue(t-t0,1.6,3.6)*ss((t1+4-t)/.6)
        for t0,t1,_ in EV['cuba_va']:
            if b=='CU' and t0<t<m: # coge carrerilla y se acerca
                x=t-t0; dx=-2.2*s5(x/.8)+2.55*s5((x-.9)/2.0)+.05*math.sin(t*9)*(x<3); g=G['CU']['c']; s['Rm']=rota(g,(g[0]+dx,g[1]-.12*dx),2.2*math.sin(x*3)*ss(x)*(1-ss((x-2.8)/.4))) if l is None or t<l['t']+.55 else s.get('Rm'); s['h']+=.0015; s['navega']=dx
                if s['Rm'] is None: del s['Rm']
        if b=='Z':
            for t0,t1,_ in EV['bandera']: pass
            q=(t*1.9)%1; 
            for t0,t1,_ in EV['coro']: 
                if t0-.1<t<ROT: s['h']+=.02*abs(math.sin((t-t0)*9))
        O.append((b,s))
    return O
exec(open('objetos.py').read()); exec(open('estilo.py').read())
if __name__=='__main__':
    if sys.argv[1]=='f':
        import time; os.makedirs('/dev/shm/st',exist_ok=True)
        for a in sys.argv[2:]: z=time.time(); cv2.imwrite(f'/dev/shm/st/{float(a):07.2f}.jpg',cuadro(float(a)),[1,92]); print(a,round(time.time()-z,1),flush=True)
    else:
        import subprocess; a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','120',o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(cuadro(i/60).tobytes()); (i%60==0) and print(i,flush=True)
        p.stdin.close(); p.wait()
