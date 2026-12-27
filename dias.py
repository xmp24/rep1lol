import json,bisect
from mo import *
T=json.load(open('tl_d.json')); J=json.load(open('dias.json')); D=J['D']; CAM=camara(T['S'],T['total']); B,X=T['B'],T['X']; PA=[b for b in B if b['k']=='pais']
def area(a): return f'{a/1e6:.1f}M km²' if a>=1e7 else f'{a/1e6:.2f}M km²' if a>=1e6 else f'{a:,.0f} km²' if a>=10 else f'{a:.1f} km²'
@functools.lru_cache(700)
def rmax(k,x,y): fb=C[k]['fb0']; return max(math.hypot(x-a,y-b) for a in(fb[0],fb[2]) for b in(fb[1],fb[3]))
def estado(b,t):
    """-> función relleno, evento actual"""
    o=b['c']; i=bisect.bisect_right([e['t'] for e in b['d']],t)-1; dias=D[o]['dias']; ev=b['d'][i] if i>=0 else None; E1=dias[ev['d']]['est'] if ev else {}; E0=dias[ev['d']-1]['est'] if ev else {}; nu=[c for c in E1 if c not in E0 or E0[c]!=E1[c]]; m=len(nu); R={}
    for c,v in E1.items():
        if c in nu:
            j=nu.index(c); a=.0 if m==1 else .55*j/(m-1); u=(t-ev['t']-a*ev['dur'])/(ev['dur']*(1-(0 if m==1 else .55))); u=ss_(u) 
            r1=v[2] if v[2] is not None else rmax(c,v[0],v[1])*1.05; r0=0 if c not in E0 else (E0[c][2] if E0[c][2] is not None else r1)
            if u>=1: R[c]=(None if v[2] is None else (v[0],v[1],v[2]),0 if v[2] is None else .6)
            elif u>0: R[c]=((v[0],v[1],r0+(r1-r0)*u),2.)
            elif r0>0: R[c]=((v[0],v[1],r0),.6)
        else: R[c]=(None if v[2] is None else (v[0],v[1],v[2]),0 if v[2] is None else .6)
    def rel(k,d):
        if d==o: return [(o,None,0)]
        if d in R: c,f=R[d]; return [(o,None,0)] if c is None else [(d,None,0),(o,c,f)]
        return [(d,None,0)]
    return rel,ev,R
def barra(F,x,y,w,h,v,col,s): pega(F,caja(w,h,h//2,(52,62,104),bw=4),x+w/2,y); ww=int((w-8)*cl(v)); ww>h and pega(F,caja(ww,h-8,(h-8)//2,col,bw=0),x+4+ww/2,y); pega(F,txt(s,30,BL),x+w/2,y-1)
def cuadro(t):
    f=min(int(round(t*FPS)),len(CAM)-1); cx,cy,lz=CAM[f]; z=math.exp(lz); q=next((b for b in PA if b['t0']<=t<b['t1']),None); g=next((b for b in B if b['t0']<=t<b['t1'] and b['k']!='pais'),None); hab={x['c']:x for x in X if x['t0']<=t<=x['t1']}
    F=oceano(cx,cy,z,t); rel=lambda k,d:[(d,None,0)]; ev=None; R={}; rz=[]; mu=None
    if q:
        rel,ev,R=estado(q,t); o=q['c']
        if ev and ev['fin']:
            u=ss_((t-ev['t'])/1.75); wb=((-960-cx)*z+CX,(-620-cy)*z+CY,(960-cx)*z+CX,(430-cy)*z+CY); x,y,_=cab(o,cx,cy,z); G=F.copy(); pinta(G,o,[[np.array([[-9,-9],[W+9,-9],[W+9,H+9],[-9,H+9]],float)]],wb,(x,y,max(3,2300*u)),2.); m=np.any(G!=F,axis=2); F=G; F[m]=(F[m]*.80+[34,20,8]).clip(0,255).astype(np.uint8)
            for k in range(3): r=2300*u-k*70; 0<r<2200 and cv2.circle(F,(int(x),int(y)),int(r),(255,255,255),max(1,6-2*k),cv2.LINE_AA)
            mu=o if u>.6 else None
        rz=[(o,(51,214,255),max(4,int(5+2*math.sin(t*6))))] if z>1.5 or not ev else []
    mapa_(F,cx,cy,z,rel,rz,None,mu)
    mira=None
    if q:
        hs=next(iter(hab.values()),None); P=lambda x,y:((x-cx)*z+CX,(y-cy)*z+CY); x0,y0,r0=cab(o,cx,cy,z)
        for c in P_:
            if c==o or c in hab: continue
            r=R.get(c); x,y,rr=cab(c,cx,cy,z)
            if r is None: cara(F,t,c,cx,cy,z,None,(x0,y0),'m' if ev and any(k in R for k in VEC.get(c,())) else 'n',minr=6.5)
            elif r[0] is not None:
                a,b_,rad=r[0]; 
                if math.hypot(C[c]['c'][0]-a,C[c]['c'][1]-b_)>rad: cara(F,t,c,cx,cy,z,None,P(a,b_),'m',minr=6.5)
        if o not in hab and r0*.4>4: cara(F,t,o,cx,cy,z,None,None,'c',mn=13)
        for c,s in hab.items():
            a,b_=P(*s['xy']); r=max(17,min(s['r']*z*.42,76)); h=sum(map(ord,c))*.37; u=t-s['t0']; mv=(x0,y0) if c!=o else None; mx,my=(0,0)
            if mv: dd=math.hypot(mv[0]-a,mv[1]-b_)+1; mx,my=(mv[0]-a)/dd*.8,(mv[1]-b_)/dd*.7
            ojos(F,a+(math.sin(t*46)*r*.05 if s['cara']=='m' else 0),b_-abs(math.sin(u*9))*r*.3*max(0,1-u/1.4),r,mx,my,0 if (t+h)%3.4<.11 else 1,s['cara'] if c!=o else 'c')
        # HUD
        u=t-q['t0']; of=(1-eo((u-.1)/.3))*-900; nm=txt(NM(o).upper(),64,BL); w=max(430,nm.shape[1]+200); pega(F,caja(w,118,28,(24,32,66)),34+of,80,ax=0); pega(F,bandera(o,114,76,11,4),112+of,79); pega(F,nm,190+of,79,ax=0)
        d=ev['d'] if ev else 0; pu=1+(.32*max(0,1-(t-ev['t'])/.25) if ev else 0); sc=bk((u-.3)/.25); pega(F,caja(300,170,34,(255,214,51)),1740,106,sc); pega(F,txt('DAY',40,TI,b=0,som=False),1740,50,sc); pega(F,txt(str(d),124,TI,b=0,som=False),1740,120,sc*pu)
        a1=ev['a'] if ev else q['of']; a0=a1/2 if ev else a1; v=a0+(a1-a0)*ss_((t-ev['t'])/ev['dur']) if ev else a1
        if u>.4:
            pega(F,caja(620,112,28,(24,32,66),al=235),960,1006); pega(F,txt(area(min(v,510.1e6)),52,AM),960,982)
            tt=J['T']; T1=min(1,v*tt/ (D[o]['A']/q['of']*tt) /tt) ; tl=min(1,(v*D[o]['A']/q['of'])/tt); oc=0
            if ev and ev['fin']: tl=1; oc=ss_((t-ev['t'])/1.75)
            pc=lambda x:f'{100*x:.0f}%' if x>=.01 else '<1%'
            barra(F,670,1036,280,36,tl,(92,226,128),f'LAND {pc(tl)}'); barra(F,970,1036,280,36,oc,(96,170,255),f'OCEANS {pc(oc) if oc else "0%"}')
        if ev and t-ev['t']<.75 and not ev['espera']: k=t-ev['t']; pega(F,txt('x2',170,(92,226,128)),1740,290-20*eo(k/.3),bk(k/.16)*(1 if k<.6 else cl((.75-k)/.15)),1,-8)
        if ev and ev.get('comp') and t-ev['t']<1.5: rotulo(F,ev['comp'],960,900,bk((t-ev['t']-.2)/.2),52,(255,255,255),TI)
        if ev and ev['lleno'] and not ev['fin']:
            if ev['espera']: rotulo(F,'No land left. One more x2...',960,190,bk((t-ev['t'])/.2),74)
            else: k=t-ev['t']-ev['dur']; pega(F,sello('ALL LAND FULL!',BL,(46,158,79),96),960,235,(2.-1.*eo(k/.16)) if k>0 else 0,cl(k/.08),-4)
        if 'fin' in q and t>=q['fin']: k=t-q['fin']; s=sello(f"{q['n']} DAYS",BL,(230,57,70),230); pega(F,s,960,470,2.2-1.2*eo(k/.18),cl(k/.08),-5); pega(F,bandera(o,210,140,16,7),960,720,bk((k-.15)/.2))
    if g:
        u=t-g['t0']; r=g['t1']-t; e=1 if r>.12 else cl(r/.12); K=g['k']
        if K=='h1': cara(F,t,'RU',cx,cy,z,0); pega(F,txt('Double your country every day.',92,BL),960,130,1.2-.2*eo(u/.2)); pega(F,txt('Russia fills the Earth in 5.',104,AM),960,900,bk((u-1.1)/.22)*e,1,-2)
        elif K=='h2': cara(F,t,'VA',cx,cy,z,g['t0']); pega(F,txt('Now do it with the Vatican.',92,BL),960,130,bk(u/.2)*e); pega(F,txt('35 MILLION times smaller',104,AM),960,900,bk((u-1.4)/.22)*e,1,-2)
        elif K=='h3': pega(F,txt('How many days until',116,BL),960,360,bk(u/.2)*e); pega(F,txt('YOUR country',190,AM),960,520,bk((u-.35)/.22)*e,1,-2); pega(F,txt('covers the whole world?',116,BL),960,680,bk((u-.7)/.2)*e); pega(F,txt('Guess the Vatican before the end!',66,VE),960,880,bk((u-1.9)/.2)*e)
        elif K=='tabla':
            L=PA[:g['hasta']+1]; nf=(len(L)+1)//2 if len(L)>8 else len(L); w=1500 if len(L)>8 else 900; pega(F,caja(w,150+nf*88,40,(24,32,66),al=236),960,560,bk(u/.22)*e); y0=560-(150+nf*88)/2; pega(F,txt('DAYS TO COVER THE EARTH',70,AM),960,y0+66,bk(u/.22)*e)
            for i,b in enumerate(L):
                kk=bk((u-.2-i*.07)/.2)*e; col=i//nf; x=960+(-370 if len(L)>8 and col==0 else 370 if len(L)>8 else 0); y=y0+160+(i%nf)*88; pega(F,bandera(b['c'],92,61,9,3),x-270,y,kk); pega(F,txt(NM(b['c']),48,BL),x-205,y,kk,ax=0) if kk>.98 else None; pega(F,txt(str(b['n']),64,AM),x+290,y,kk)
        elif K=='cierre': pega(F,txt('Which country',130,BL),960,430,bk(u/.2)); pega(F,txt('should we try next?',150,AM),960,600,bk((u-.25)/.22),1,-2)
    for x in X:
        if x['t0']<=t<=x['t1']: bocadillo(F,t,x,cx,cy,z,bot=930)
    return F
P_=list(P); VEC=json.load(open('nb_datos.json'))
if __name__=='__main__': main(cuadro,0)
