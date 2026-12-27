RK='rubik'
def caja(cx,x,y,w,h,r=28,col=None,a=1.):
    rr(cx,x,y+9*Z,w,h,r*Z); cx.set_source_rgba(.04,.04,.16,.35*a); cx.fill(); rr(cx,x,y,w,h,r*Z); cx.set_source_rgba(*CREMA,.97*a); cx.fill_preserve(); cx.set_source_rgba(*O,a); cx.set_line_width(7*Z); cx.stroke()
def banderita(cx,c,x,y,w,h,r=6,a=1.):
    cx.save(); rr(cx,x,y,w,h,r*Z); cx.clip(); f=flag(c,300); q=f.shape[1]/f.shape[0]; B=max(w,h*q); k=B/300; cx.translate(x+w/2-B/2,y+h/2-B/q/2); cx.scale(k,k); cx.set_source_surface(flagS(c,300)); cx.get_source().set_filter(ca.FILTER_GOOD); cx.paint_with_alpha(a); cx.restore(); rr(cx,x,y,w,h,r*Z); cx.set_source_rgba(*O,a); cx.set_line_width(3*Z); cx.stroke()
def golpe(cx,p,R0,u,sem=0):
    if not 0<=u<=1: return
    for z in range(2):
        v=cl(u*1.25-z*.18); cx.arc(*p,R0*(.6+1.5*eo(v)),0,7); cx.set_source_rgba(1,1,1,.85*(1-v)); cx.set_line_width((16*(1-v)+1)*Z); cx.stroke()
    for z in range(18):
        a=z*.349+sem; r=R0*(.7+1.9*eo(u)*(.6+.5*abs(math.sin(z*7)))); cx.arc(p[0]+math.cos(a)*r,p[1]+math.sin(a)*r*.8-math.sin(u*3.14)*50*Z,12*Z*(1-u)+.1,0,7); cx.set_source_rgb(*((.875,.965,1) if z%3 else AMA)); cx.fill()
def dorada(cx,p,a,t,w=1.):
    if len(p)<3 or a<=.01: return
    cx.save(); cx.set_line_join(ca.LINE_JOIN_ROUND); linea(cx,p,15*w*Z,(*O,a)); cx.set_dash([20*Z,12*Z],-t*40*Z); linea(cx,p,7*w*Z,(*AMA,a)); cx.set_dash([]); cx.restore()
def frontera_pts(cam,f,h,n=160): b=BO_[f]; return cam.pr(v3(b[:,0],b[:,1]))
def dib_fusion(cx,c2,cam,t,al):
    for k,l in enumerate(FU):
        u=t-l['t']; T=l['imp']-l['t']; f=l['fus']
        if not -.05<u<T+1.2: continue
        p,v=frontera_pts(cam,f,0); p=p[v] if v.sum()>8 else p; r0,r1=.12,T-.34; q=s5((u-r0)/(r1-r0)); n=len(p); L_=np.linalg.norm(np.diff(p,axis=0),axis=1).sum(); w=cl(L_/(420*Z),.7,1.25); fin=1-ss((u-(T-.30))/.18)
        if u<T:
            i=int(q*(n-1)); dorada(cx,p[i:],ss(u/.12)*fin,t,w)
            if i>2: cx.save(); cx.set_line_cap(ca.LINE_CAP_ROUND); linea(cx,p[:i+1],24*w*Z,(1,1,1,.45*fin)); linea(cx,p[:i+1],11*w*Z,(1,1,1,.75*fin)); cx.restore()
            virutas(c2,p,(u-r0)/(r1-r0),t,k+3,w); i=min(n-1,i); jit=math.sin(u*52)*24*w*Z*(0<q<1); d=p[min(n-1,i+4)]-p[max(0,i-4)]; d=d/(np.linalg.norm(d)+1e-6); g=.92*(k-1)/18 if f!='Z' else .97; tam=(1.95 if f=='S1' else 1.15)*(1-.32*g*(f!='S1')); e=entra(u+.02)*(1-ss((u-(T-.34))/.16))
            if u<T-.18: goma(c2,p[i][0]+d[0]*jit+10*Z,p[i][1]+d[1]*jit-6*Z,-.42+.10*math.sin(u*26),tam*e,min(.9,g*.95) if f!='S1' else 0,abs(math.sin(u*26)))
        x=u-T
        if 0<=x<1.: m=p[n//2]; golpe(c2,m,cl(L_*.32,90*Z,330*Z),x/.9,k)
        if 0<=x<.14: c2.rectangle(0,0,W,H); c2.set_source_rgba(1,1,1,.40*(1-x/.14)); c2.fill()
def rotulo(F,t):
    for l in FU:
        u=t-l['imp']-.06; d=2.3 if l['fus']!='Z' else 3.4
        if 0<u<d: s=l['nom']; tam=min(158,1060/ancho(s,1.)); e=back(u/.25)*(1-ss((u-d+.18)/.18)); pon(F,rot(s,round(tam),'oro'),W/2,268*Z,e,1,-.052)
TOT=len(FU)
def hud(cx,t):
    a=ss((t-ANC)/.4)*(1-ss((t-EV['pregunta'][0][0]+.15)/.25))
    if a<=0: return
    rt=t-ROT; H_=[l for l in FU if t>=l['imp']]; n=20 if rt>=0 else 20-len(H_); uk=min([t-l['imp'] for l in H_]+[9, rt if rt>=0 else 9]); dy=-220*Z*(1-a); cx.save(); cx.translate(0,dy)
    if H_ and rt<0: # arriba a la izquierda: el último país creado
        l=H_[-1]; nom=l['nom']; tm=min(56,430/ancho(nom,1.)); hb=esn(l['hab']*eo(uk/.7),1)+' millones'; bx=ancho(f'{len(H_)}/{TOT}',40*Z)+32*Z; w=bx+22*Z+max(ancho(nom,tm*Z),ancho(hb,32*Z,RK))+56*Z; k=1+.10*max(0,1-uk/.35); cx.save(); cx.translate(36*Z,32*Z); cx.scale(k,k); caja(cx,0,0,w,120*Z); rr(cx,24*Z,32*Z,bx,58*Z,16*Z); cx.set_source_rgb(.06,.48,.29); cx.fill(); traza(cx,f'{len(H_)}/{TOT}',40*Z,74*Z,40*Z); cx.set_source_rgb(1,1,1); cx.fill(); traza(cx,nom,24*Z+bx+20*Z,62*Z,tm*Z); cx.set_source_rgb(*O); cx.fill(); traza(cx,hb,24*Z+bx+20*Z,100*Z,32*Z,RK); cx.set_source_rgb(.54,.35,.10); cx.fill(); cx.restore()
    w=314*Z; x=W-36*Z-w; caja(cx,x,32*Z,w,120*Z); traza(cx,'PAÍSES',x+26*Z,92*Z,38*Z); cx.set_source_rgb(*O); cx.fill(); traza(cx,'QUEDAN' if n>1 else 'QUEDA',x+26*Z,126*Z,28*Z); cx.fill(); s=str(n); k=1+.30*max(0,1-uk/.25); cx.save(); cx.translate(x+232*Z,92*Z); cx.scale(k,k); traza(cx,s,-ancho(s,96*Z)/2,34*Z,96*Z); cx.set_source_rgb(*((.12,.60,.33) if n>12 else (.88,.54,0) if n>5 else (.83,.16,.16))); cx.fill(); cx.restore()
    if rt<0: # los que ya no existen por separado
        C_=[]
        for l in H_: C_+=[(b,l['imp']) for b in (l['a'],l['b'])]
        for i,(b,tk) in enumerate(C_[-4:][::-1] if not any(ev(k,t,1.5) for k in('hist','cartel','jefe','copas','rusia')) else []):
            u=back((t-tk-.12*(i%2))/.25); nm=NOM.get(b) or [l['nom'] for l in FU if l['fus']==b][0].title(); tw=ancho(nm,25*Z,RK); w=tw+90*Z; x=W-40*Z-w+(1-u)*360*Z; y=(178+i*54)*Z; rr(cx,x,y,w,46*Z,14*Z); cx.set_source_rgba(.114,.094,.2,.9); cx.fill_preserve(); cx.set_source_rgba(1,1,1,.55); cx.set_line_width(3*Z); cx.stroke(); traza(cx,nm,x+16*Z,y+32*Z,25*Z,RK); cx.set_source_rgb(1,1,1); cx.fill(); linea(cx,[(x+14*Z,y+24*Z),(x+18*Z+tw,y+24*Z)],4*Z,(1,.29,.23,1)); banderita(cx,b,x+w-58*Z,y+6*Z,48*Z,34*Z,5)
    cx.restore(); cx.rectangle(0,0,W,13*Z); cx.set_source_rgba(.04,.04,.16,.5*a); cx.fill(); pr_=(len(H_)-1+eo(uk/.5))/TOT if H_ and rt<0 else 0; cx.rectangle(0,0,W*pr_,13*Z); cx.set_source(lg(0,0,W*max(pr_,.01),0,(0,.06,.48,.29),(.5,1,.85,.29),(1,.83,.16,.16))); cx.fill()
def tarjeta(cx,u,d,a1,a2,y=262,tag=None,x=W/2/Z):
    a1,a2=a1.upper(),a2.upper()
    z=back(u/.25)*(1-ss((u-d+.18)/.18)) if u>0 else 0
    if z<=.03: return
    w=(max(ancho(a1,40),ancho(a2,66))+110)*Z; h=164*Z; cx.save(); cx.translate(x*Z,y*Z); cx.scale(z,z); caja(cx,-w/2,-h/2,w,h); traza(cx,a1,-ancho(a1,40*Z)/2,-22*Z,40*Z); cx.set_source_rgb(.54,.35,.10); cx.fill(); traza(cx,a2,-ancho(a2,66*Z)/2,48*Z,66*Z); cx.set_source_rgb(*O); cx.fill()
    if tag and u>.45: q=1+1.4*max(0,1-(u-.45)/.14); a=cl((u-.45)/.1); cx.save(); cx.translate(w/2-40*Z,-h/2+2*Z); cx.rotate(.16); cx.scale(q,q); wt=ancho(tag,34*Z)+36*Z; rr(cx,-wt/2,-28*Z,wt,56*Z,12*Z); cx.set_source_rgba(.83,.16,.16,a); cx.fill_preserve(); cx.set_source_rgba(*O,a); cx.set_line_width(5*Z); cx.stroke(); traza(cx,tag,-wt/2+18*Z,12*Z,34*Z); cx.set_source_rgba(1,1,1,a); cx.fill(); cx.restore()
    cx.restore()
def cartel(cx,px,py,x,y,u,tit,sub=None,c=None,d=None,col=None):
    tit=tit.upper()
    if u<0 or (d and u>d): return
    e=back(u/.25)*(1 if not d else cl((d-u)/.18)); w=(max(ancho(tit,46),ancho(sub,30,RK) if sub else 0)+(150 if c else 66))*Z; h=(116 if sub else 84)*Z; x,y=cl(x,w/2+40*Z,W-w/2-40*Z),cl(y,230*Z,800*Z); linea(cx,[(px,py),(x,y)],12*Z*min(1,e),(*O,1)); linea(cx,[(px,py),(x,y)],5*Z*min(1,e),(1,1,1,1)); cx.arc(px,py,11*Z*min(1,e),0,7); cx.set_source_rgb(*AMA); cx.fill_preserve(); cx.set_source_rgb(*O); cx.set_line_width(5*Z); cx.stroke()
    if e<=.03: return
    cx.save(); cx.translate(x,y); cx.scale(e,e); caja(cx,-w/2,-h/2,w,h,24); tx=-w/2+26*Z
    if c: banderita(cx,c,tx,-24*Z,66*Z,48*Z); tx+=84*Z
    traza(cx,tit,tx,(-2 if sub else 16)*Z,46*Z); cx.set_source_rgb(*O); cx.fill()
    if sub: traza(cx,sub,tx,36*Z,30*Z,RK); cx.set_source_rgb(.54,.35,.10); cx.fill()
    cx.restore()
def barras(cx,F,u,d,tit,R,fmt,t):
    e=back(u/.25)*(1-ss((u-d+.2)/.2)) if u>0 else 0
    if e<=.03: return
    w,h=820*Z,(100+len(R)*112)*Z; x,y=70*Z,600*Z-h/2; cx.save(); cx.translate(x,y+h); cx.scale(e,e); cx.translate(0,-h); caja(cx,0,0,w,h); traza(cx,tit,30*Z,64*Z,44*Z); cx.set_source_rgb(.54,.35,.10); cx.fill(); M=max(r[2] for r in R)
    for i,(c,n,v) in enumerate(R):
        q=eo((u-.2-i*.14)/.7); Y=(88+i*112)*Z; banderita(cx,c,30*Z,Y,60*Z,44*Z); traza(cx,n.upper(),106*Z,Y+37*Z,40*Z); cx.set_source_rgb(*O); cx.fill(); s=fmt(v*q); traza(cx,s,w-30*Z-ancho(s,34*Z,RK),Y+35*Z,34*Z,RK); cx.fill(); rr(cx,30*Z,Y+54*Z,w-60*Z,30*Z,15*Z); cx.set_source_rgb(.90,.86,.77); cx.fill(); B=(w-60*Z)*v/M*q
        if B>30*Z: rr(cx,30*Z,Y+54*Z,B,30*Z,15*Z); cx.set_source_rgb(*((.12,.60,.33) if c=='Z' else (.25,.50,.88))); cx.fill()
        rr(cx,30*Z,Y+54*Z,w-60*Z,30*Z,15*Z); cx.set_source_rgb(*O); cx.set_line_width(5*Z); cx.stroke()
    cx.restore()
def numero(F,u,val,x,y,tam=92,col='oro',pre='',suf='',dec=0,dur=.9,d=None,sub=None,cs='blanco'):
    if u<0 or (d and u>d): return
    e=back(u/.22)*(1 if d is None else cl((d-u)/.18)); pon(F,rot(pre+esn(val*eo(u/dur),dec)+suf,tam,col),x*Z,y*Z,e); (pon(F,rot(sub.upper(),round(tam*.5),cs),x*Z,(y+tam*.8)*Z,e) if sub else None)
def texto(F,u,s,x,y,tam=80,col='oro',d=None,ang=-.05,f='lucky'):
    s=s.upper()
    if u<0 or (d and u>d): return
    pon(F,rot(s,tam,col),x*Z,y*Z,back(u/.22)*(1 if d is None else cl((d-u)/.18)),1,ang)
def trozos(w):
    o=[]; cur=[]; a=0
    for i,q in enumerate(w):
        cur.append(q); n=len(' '.join(cur)); f=q[-1] in '.!?:…'
        if n>30 or (f and n>12) or (q[-1]==',' and n>20) or i==len(w)-1: o.append((a,i+1)); a=i+1; cur=[]
    return o
def subt(F,t,A):
    for i,l in enumerate(LI):
        if l['q']!='N' or i==len(LI)-1: continue
        fin=min(l['t']+l['d']+.15,LI[i+1]['t']-.02)
        if not l['t']-.03<=t<fin: continue
        w=l['s'].split(); o=VO.get(str(l['i'])); d=l['d']; tw=o['w'] if o and len(o['w'])==len(w) else [d*sum(len(x)+1 for x in w[:k])/sum(len(x)+1 for x in w) for k in range(len(w))]; u=t-l['t']; Tz=trozos(w); j=0
        for k,(a,b) in enumerate(Tz):
            if u>=tw[a]-.05: j=k
        a,b=Tz[j]; ws=w[a:b]; tam=60; sp=.27*tam*Z; L_=[ancho(x,tam*Z,RK) for x in ws]; x=W/2-(sum(L_)+sp*(len(ws)-1))/2; e=.92+.08*eo((u-tw[a])/.12)
        for k,(s,m) in enumerate(zip(ws,L_)): p=a+k; on=tw[p]<=u<(tw[p+1] if p+1<len(tw) else 9e9); pon(F,rot(s,tam,'oro' if on else 'blanco',RK),W/2+(x+m/2-W/2)*e,992*Z,e*(1.06 if on else 1)); x+=m+sp
        return
def lineas(s,mx,tam):
    o=[]; c=''
    for w in s.split():
        if c and ancho(c+' '+w,tam,RK)>mx: o.append(c); c=w
        else: c=(c+' '+w).strip()
    return o+[c]
def donde(c,t):
    q=cam_t(t); cam=Cam(q[0],q[1],math.exp(q[2]),0,0,q[5],46-46*ss((math.exp(q[2])-.9)/.5)); p=P_[c]; oz=EV['olas'][0]; kb=s5((t-oz[0]+.35)/.5)*(1-s5((t-oz[1]-3.2)/.7)) if c=='BO' else 0; p=(p[0]+(-73.0-p[0])*kb,p[1]+(-14.9-p[1])*kb,p[2]); o,v=cam.p1(v3(*p[:2])); return o,v,cl(rad(p[2])*cam.px*.98,21*Z,128*Z)
_DEC={}

def decide(l):
    """una sola vez por frase: ¿habla su cara del mapa o la bola?, ¿globo arriba o abajo?"""
    if l['i'] in _DEC: return _DEC[l['i']]
    ok=True
    for f in(.62,.95):
        o,v,R=donde(l['q'],l['t']+l['d']*f); ok&=bool(v) and 70*Z<o[0]<W-70*Z and 150*Z<o[1]<985*Z and not(o[1]<200*Z and (o[0]<560*Z or o[0]>W-360*Z)) and R>=21*Z
    tm=l['t']+l['d']*.6; o,_,R=donde(l['q'],tm); ot=[donde(c,tm) for c in LAT if c!=l['q'] and cuerpo(c,tm)]; s=l.get('t2',l['s']); tam=46*Z; Ls=lineas(s,min(700*Z,max(300*Z,ancho(s,tam,RK)*(.56 if ancho(s,tam,RK)>640*Z else 1.02))),tam); w=max(ancho(x,tam,RK) for x in Ls)+72*Z; h=(len(Ls)*56+50)*Z; m=None
    for ab in(False,True):
        for dx in(40,-40,130,-130,220,-220,300,-300,380,-380):
            y=o[1]+R+46*Z if ab else o[1]-R*1.05-46*Z-h; x=cl(o[0]+dx*Z,w/2+50*Z,W-w/2-50*Z); c=abs(dx)*.0006+(.15 if ab else 0)
            if y<170*Z or y+h>H-60*Z: c+=50
            if y<378*Z and x+w/2>W-430*Z: c+=6
            if y<190*Z and x-w/2<620*Z: c+=6
            if not x-w/2+40*Z<o[0]<x+w/2-40*Z: c+=3
            for q_,v,r_ in ot:
                if v and x-w/2-r_<q_[0]<x+w/2+r_ and y-r_<q_[1]<y+h+r_: c+=1
            if m is None or c<m[0]: m=(c,ab,dx)
    l['_c']=m[0]; bp=min(((1130,690) if l['t']>TZ else (400,690),(400,760),(1000,760),(1500,760),(1500,600),(700,760)),key=lambda b:sum(1 for q_,v,r_ in ot if v and math.hypot(q_[0]-b[0]*Z,q_[1]-b[1]*Z)<120*Z+r_)+sum(.8 for q_,v,r_ in ot if v and abs(q_[0]-(b[0]+40)*Z)<w/2+r_*.6 and b[1]*Z-160*Z-h-r_*.6<q_[1]<b[1]*Z-150*Z+r_*.6)+(9 if l['t']>TZ and b[0]<1000 else 0)); _DEC[l['i']]=(ok,m[1],m[2],bp); return _DEC[l['i']]
def bocadillo(cx,l,p,R,t,lado=None):
    """globo blanco del país que habla. p centro de la cara, R radio"""
    u=t-l['t']; e=back((u+.04)/.22)*(1-cl((u-l['d'])/.1)); s=l.get('t2',l['s'])
    if e<=.03: return
    tam=46*Z; Ls=lineas(s,min(700*Z,max(300*Z,ancho(s,tam,RK)*(.56 if ancho(s,tam,RK)>640*Z else 1.02))),tam); w=max(ancho(x,tam,RK) for x in Ls)+72*Z; h=(len(Ls)*56+50)*Z; ab=p[1]-R*1.05-46*Z-h<176*Z; x=cl(p[0]+40*Z,w/2+50*Z,W-w/2-50*Z)
    if p[0]>W-560*Z and p[1]<560*Z: x=min(x,W-w/2-360*Z)
    if lado: ab=lado[0]; x=cl(p[0]+lado[1]*Z,w/2+50*Z,W-w/2-50*Z)
    y=p[1]+R*1.0+46*Z if ab else p[1]-R*1.05-46*Z-h; y=cl(y,170*Z,H-60*Z-h); x=min(x,W-440*Z-w/2) if y<378*Z and t<TZ+60 and x+w/2>W-440*Z else x; tx=cl(p[0],x-w/2+60*Z,x+w/2-60*Z); ty=y if ab else y+h; cx.save(); cx.translate(tx,ty); cx.scale(e,e); cx.translate(-tx,-ty); cx.set_line_join(ca.LINE_JOIN_ROUND); g=-1 if ab else 1
    rr(cx,x-w/2,y+14*Z,w,h,34*Z); cx.set_source_rgba(.04,.04,.16,.25); cx.fill(); rr(cx,x-w/2,y,w,h,34*Z); cx.set_source_rgb(1,1,1); cx.fill_preserve(); cx.set_source_rgb(*O); cx.set_line_width(8*Z); cx.stroke(); cx.move_to(tx-26*Z,ty-g*3*Z); cx.line_to(tx+(p[0]-tx)*.3,ty+g*38*Z); cx.line_to(tx+26*Z,ty-g*3*Z); cx.set_source_rgb(1,1,1); cx.fill_preserve(); cx.set_source_rgb(*O); cx.stroke(); cx.rectangle(tx-22*Z,ty-g*3*Z-6*Z,44*Z,9*Z) if g>0 else cx.rectangle(tx-22*Z,ty-1*Z,44*Z,9*Z); cx.set_source_rgb(1,1,1); cx.fill()
    for i,s in enumerate(Ls): traza(cx,s,x-ancho(s,tam,RK)/2,y+(66+i*56)*Z,tam,RK); cx.set_source_rgb(*O); cx.fill()
    cx.restore()
def cuadro(t):
    q=cam_t(t); sx=sy=0
    for l in FU:
        u=(t-l['imp'])/.42
        if 0<=u<1: k=(1-u)**2*(1.6 if l['fus'] in('Z','H1','S1') else 1); sx+=math.sin(u*26)*11*k; sy+=math.sin(u*26+.8)*14*k
    xr=t-ROT
    if 0<=xr<.6: k=(1-xr/.6)**2; sx+=math.sin(xr*60)*26*k; sy+=math.cos(xr*53)*26*k
    if -.45<xr<0: sx+=math.sin(t*90)*7*(xr+.45)/.45
    al=math.exp(q[2]); cam=Cam(q[0],q[1],al,0,0,q[5]+sx,46-46*ss((al-.9)/.5)+sy); A=linea_en(t); act=cuerpos(t,al,A); j=ev('jefe',t,3.6); ru=ev('rusia',t,.3)
    S0,_,_=fondo(cam,t,.88,LAT); c0=ca.Context(S0)
    act.sort(key=lambda a:(0 if a[1].get('viejo') else 1,0 if a[1].get('Rm') is None else 1,-len(MB[a[0]]))); act=[(b,s) for b,s in act if float(v3(*G[b]['c'])@cam.P)>-.4 or EXT[b]>1]; D_=dict(act)
    for b,s in act: pais(c0,cam,b,s)
    if j: a=.45*ss(j[0]/.4)*ss((j[1]-j[0])/.6); c0.rectangle(0,0,W,H); c0.set_source_rgba(.03,.02,.10,a); c0.fill(); pais(c0,cam,'BR',D_['BR']) if 'BR' in D_ else None
    # caras
    CA={}; pp=cam.px; hb=[l for l in A if l['q'] in P_]; hb=hb[-1] if hb else None
    for c in LAT:
        b=cuerpo(c,t)
        if b not in D_: continue
        s=D_[b]; p=P_[c]; oz=EV['olas'][0]; kb=s5((t-oz[0]+.35)/.5)*(1-s5((t-oz[1]-3.2)/.7)) if c=='BO' else 0; p=(p[0]+(-73.0-p[0])*kb,p[1]+(-14.9-p[1])*kb,p[2]); X=v3(*p[:2]); X=s['Rm']@X if s.get('Rm') is not None else X; o,v=cam.p1(X); R=cl(rad(p[2])*pp*.98,21*Z,128*Z)
        if not v or not(-80*Z<o[0]<W+80*Z and -80*Z<o[1]<H+80*Z): continue
        m,_=boca(c,t,A); m=0 if hb and hb['q']==c and not hb.get('pal') and not decide(hb)[0] else m; x=t-NAC[b] if NAC[b]>-1 else 9; R*=1+.05*m+(.20*math.exp(-x*4.5)*math.sin(x*20) if x<1.4 else 0); o=(o[0],o[1]-s.get('_L',0)); CA[c]=(o,R); rostro(c0,o[0],o[1],R,expr(c,t),mira(c,t),m>0,m,parp(c,t),t,sum(map(ord,c)))
        g=ev('desmayo',t,3.2)
        if g and c=='BO':
            for i in range(4): a=t*3.4+i*1.57; X_,Y=o[0]+math.cos(a)*R*1.0,o[1]-R*.95+math.sin(a)*R*.25; c0.save(); c0.translate(X_,Y); c0.scale(R*.20,R*.20); [(c0.move_to if n==0 else c0.line_to)((1 if n%2==0 else .42)*math.cos(n*math.pi/5-1.57+t),(1 if n%2==0 else .42)*math.sin(n*math.pi/5-1.57+t)) for n in range(10)]; c0.close_path(); c0.set_source_rgba(*AMA,sale(g[0],g[1])); c0.fill_preserve(); c0.set_source_rgba(*O,sale(g[0],g[1])); c0.set_line_width(.18); c0.stroke(); c0.restore()
    if ru:
        u=ru[0]-1.0; d=ru[1]; o,_=cam.p1(v3(103,66)); rostro(c0,o[0],o[1],96*Z,'miedo',(-.3,-.4),False,0,parp('RU',t),t,3) if u<1.2 else None
        if u>0: e=s5(u/1.35); X=slerp(v3(*G['Z']['c']),v3(97,60),e); pais(c0,cam,'Z',dict(Rm=rota(G['Z']['c'],lonlat(X),98*e),h=al*.0085+al*(.012+.07*math.sin(math.pi*cl(u/1.35))),onda=9.,alfa=ss(u/.2)*sale(ru[0],d,.35),esc=1.,halo=(0,0,0,.9)))
    S0.flush(); F=np.frombuffer(S0.get_data(),np.uint8).reshape(H,-1,4)[:,:W,:3].copy()
    S,cx=lienzo(); S2,c2=lienzo(); dib_fusion(cx,c2,cam,t,al); eventos(F,cx,c2,cam,t,al,D_,j,ru); mezcla(F,S); mezcla(F,S2)
    if ru:
        u=ru[0]-1.0; d=ru[1]
        for tit,val,dec,xx,uu,cc in(('LATINOAMÉRICA',20.0,0,1330,u-1.5,'oro'),('RUSIA',17.1,1,590,u-2.2,'blanco')):
            dd=d-1.0-(1.5 if dec==0 else 2.2)
            if uu>0: texto(F,uu,tit,xx,250,72,'blanco',dd,0); numero(F,uu-.05,val,xx,352,140,cc,dec=dec,dur=.6,d=dd-.05); texto(F,uu-.1,'millones de km²',xx,446,54,'blanco',dd-.1,0)
    S6,c6=lienzo(); g=ev('pob',t,.05)
    if g: barras(c6,F,g[0]-.25,g[1]-.25,'HABITANTES (MILLONES)',[('IN','India',1464),('CN','China',1416),('Z','Latinoamérica',655.5),('US','Estados Unidos',347)],lambda v:esn(v),t)
    g=ev('pib',t,.05)
    if g: barras(c6,F,g[0]-.25,g[1]-.25,'ECONOMÍA (BILLONES DE DÓLARES)',[('US','Estados Unidos',32.6),('CN','China',21.5),('Z','Latinoamérica',8.3),('DE','Alemania',5.5),('JP','Japón',4.3)],lambda v:esn(v,1),t)
    tb=EV['bandera'][0][0]; te=[l for l in LI if l.get('c')=='PAfin'][0]['t']-.15
    if tb<t<te: tela(F,t-tb-.15,te-tb-.15,t)
    x=xr; X,_=cam.p1(v3(-62,-10))
    if -.45<x<.12:
        c6.set_line_join(ca.LINE_JOIN_ROUND)
        for i,l in enumerate(FU):
            p,v=frontera_pts(cam,l['fus'],0); p=p[v]; n=int(len(p)*cl((x+.45)/.35))
            if n>3: r=np.random.RandomState(i); p=p[:n]+r.normal(size=(n,2))*2.*Z; linea(c6,p,15*Z,(*O,1)); linea(c6,p,6*Z,(1,1,1,1))
    if 0<=x<.2: c6.rectangle(0,0,W,H); c6.set_source_rgba(1,1,1,.85*(1-x/.2)); c6.fill()
    confeti(c6,*X,t-TZ-.05,9)
    if 0<x<3: confeti(c6,*X,x,5); lluvia(c6,t,x,90,3,*X,1000)
    fin=[l for l in LI if l['q']=='N'][1]['t']; g=EV['pregunta'][0][0]
    if t<fin+.3: lluvia(c6,t,t+.15,70,1,330*Z,760*Z,820); cubo(c6,320*Z,820*Z,1.30*(1-ei((t-fin)/.28)),t+.3,t)
    if t>g-.1: cubo(c6,1560*Z,800*Z,1.35,t-g+.1,t); lluvia(c6,t,(t-g)%2.4,26,int((t-g)/2.4)+7,1560*Z,650*Z,620)
    if hb is None: # el globo se queda un instante al cerrar
        z=[l for l in LI if l['q'] in P_ and l['t']+l['d']<=t<l['t']+l['d']+.1]; hb=z[-1] if z else None
    F2=F; 
    if hb and not hb.get('pal'):
        dec=decide(hb)
        if dec[0] and hb['q'] not in CA: pass
        elif not dec[0]: # fuera de plano: bola con su bandera
            u=t-hb['t']; k=back((u+.04)/.22)*(1-cl((u-hb['d'])/.1)); R=112*Z; o=(dec[3][0]*Z,dec[3][1]*Z+10*Z*math.sin(t*3)); q_=hb['q']; m,_=boca(q_,t,A)
            if k>.05: c6.save(); c6.translate(*o); c6.scale(k,k); c6.rotate(math.sin(t*5)*.08); c6.arc(0,18*Z,R*1.06,0,7); c6.set_source_rgba(0,0,0,.35); c6.fill(); c6.arc(0,0,R+7*Z,0,7); c6.set_source_rgb(1,1,1); c6.fill(); S_=bola(q_,240); c6.save(); c6.translate(-R,-R); c6.scale(2*R/240,2*R/240); c6.set_source_surface(S_); c6.paint(); c6.restore(); c6.arc(0,0,R,0,7); c6.set_source_rgb(*O); c6.set_line_width(9*Z); c6.stroke(); rostro(c6,0,0,R*.86,expr(q_,t),(.3,0),m>0,m,parp(q_,t),t,3); c6.restore()
            bocadillo(c6,hb,o,R*1.05,t)
        else: bocadillo(c6,hb,*CA[hb['q']],t,dec[1:3])
    hud(c6,t); mezcla(F,S6); F=cv2.multiply(F,VIG,scale=1/255); palabras(F,cam,t); rotulo(F,t)
    if t>g: texto(F,t-g,'¿CÓMO SE DICE',W/2/Z,170,118,'blanco',None,0); texto(F,t-g-.12,'EN TU PAÍS?',W/2/Z,300,150,'oro',None,0)
    return F
_v=np.hypot(np.linspace(-1,1,W)[None],np.linspace(-1,1,H)[:,None])/math.sqrt(2); VIG=cv2.merge([((1-.36*np.clip((_v-.6)/.4,0,1))*255).astype(np.uint8)]*3)
