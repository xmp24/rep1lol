import json,bisect
from mo import *
HANS=pr([-66.46,80.83]); T=json.load(open('tl_f.json')); CAM=camara(T['S'],T['total']); B,X,NN=T['B'],T['X'],T['NB']
TON=[(170,150,140),(90,200,250),(96,220,150),(230,180,70),(240,130,90),(220,110,180),(120,110,240),(80,90,255),(70,170,255),(140,210,60),(200,90,240),(255,140,150),(60,60,230)]
def numeros(F,t,q,cx,cy,z):
    u=t-q['t0']
    for i,c in enumerate(sorted(NN,key=lambda c:C[c]['c'][0])):
        x,y,r=cab(c,cx,cy,z)
        if r<6: continue
        k=bk((u-.15-(C[c]['c'][0]+960)/1920*1.5)/.25)
        if k>0: tam=int(max(20,min(74,r*1.25))); n=NN[c]; pega(F,txt(str(n),tam,AM if n<14 else (255,120,110)),x,y,k)
def cuadro(t):
    f=min(int(round(t*FPS)),len(CAM)-1); cx,cy,lz=CAM[f]; z=math.exp(lz); F=oceano(cx,cy,z,t); q=next((b for b in B if b['t0']<=t<b['t1'] and b['k']=='pais'),None); g=next((b for b in B if b['t0']<=t<b['t1'] and b['k']!='pais'),None); hab={x['c']:x for x in X if x['t0']<=t<=x['t1']}
    rz=[]; on={}
    if q:
        on={q['c']:1.}
        for n in q['nb']:
            if t>=n['t']: on[n['c']]=cl((t-n['t'])/.22); rz.append((n['c'],(255,255,255),max(3,int(4+5*max(0,1-(t-n['t'])/.4)))))
        for c in hab: on[c]=1.
        rz.append((q['c'],(51,214,255),int(7+2*math.sin(t*6))))
        en=cl((t-q['t0'])/.4); ap=lambda d:.74*en*(1-on.get(d,0))
    elif g and g['k']=='grupo': cs=set(g['cs']); u=cl((t-g['t0']-.3)/.3); ap=lambda d:.8*u*(d not in cs); rz=[(c,(51,214,255),3) for c in cs] if u>.5 else []
    elif g and g['k']=='gan': ap=lambda d:.0; rz=[(g['c'],(51,214,255),7)]
    else: ap=None
    mapa_(F,cx,cy,z,lambda k,d:[(d,None,0)],rz,ap)
    P=lambda x,y:((x-cx)*z+CX,(y-cy)*z+CY)
    if q and q['c']=='CA' and z>12:
        a,b=P(*HANS); Rr=int(46*min(1,z/70)); m=np.zeros((Rr*2+14,Rr*3+14,4),np.uint8); pts=np.array([[-1.35,-.1],[-.9,-.7],[-.1,-.95],[.7,-.8],[1.3,-.2],[1.1,.5],[.4,.9],[-.6,.8],[-1.2,.45]]); po=np.round((pts*Rr+[Rr*1.5+7,Rr+7])*16).astype(np.int32); im=np.zeros_like(m); cv2.fillPoly(im,[po],(255,)*4,cv2.LINE_AA,4); h_,w_=im.shape[:2]; fl=np.zeros((h_,w_,3),np.uint8); fl[:]=(38,30,216); fl[:,w_//2:]=(48,16,198); fl[h_//2-5:h_//2+5,w_//2:]=255; fl[:,int(w_*.66)-5:int(w_*.66)+5]=255; al=im[...,3:4]; m[...,:3]=(fl.astype(int)*al//255); m[...,3]=al[...,0]; cv2.polylines(m,[po],True,(16,30,52,255),4,cv2.LINE_AA,4); pega(F,m,a,b); pega(F,txt('Hans Island',36,BL),a,b+Rr+26)
    if q:
        c=q['c']; ps=[p for p in q['pos'] if p[0]<=t+.35][-1]; x,y=P(ps[1],ps[2]); r=max(17,min(ps[3]*z*.4,78)); s=hab.get(c); vivos=[n for n in q['nb'] if t>=n['t']]; ul=vivos[-1] if vivos else None
        def ojo(c_,x,y,r,s,ca,mira=None):
            h=sum(map(ord,c_))*.37; ab=0 if (t+h)%3.4<.11 else 1; mx,my=math.sin(t*.9+h)*.5,math.sin(t*.7+h*2)*.25
            if mira: dd=math.hypot(mira[0]-x,mira[1]-y)+1; mx,my=(mira[0]-x)/dd*.9,(mira[1]-y)/dd*.8
            bo=abs(math.sin((t-s['t0'])*9))*r*.3*max(0,1-(t-s['t0'])/1.4) if s else 0; ojos(F,x,y-bo+math.sin(t*2.2+h)*r*.05,r,mx,my,ab,ca)
        hs=next(iter(hab.values()),None); mh=P(*hs['xy']) if hs else None
        # vecinos
        cajas=[(x-r*2.2,y-r*1.3,x+r*2.2,y+r*1.4)]
        for i,n in enumerate(q['nb']):
            u=t-n['t']; 
            if u<0: continue
            a,b=P(n['x'],n['y']); 
            if not(-40<a<1960 and 60<b<1040): continue
            rr=max(11,min(n['r']*z*.36,58)); sh=hab.get(n['c'])
            if sh: rr=max(rr,20)
            k=bk(u/.25)
            if u<.6: cv2.circle(F,(int(a),int(b)),int(30+150*eo(u/.6)),(255,255,255),max(1,int(9*(1-u/.6))),cv2.LINE_AA)
            ojo(n['c'],a,b,rr*max(.1,k),sh,'n',(x,y) if not mh or sh else mh)
            nm=txt(NM(n['c']),34 if len(q['nb'])>9 else 40,BL); yy=b+rr*1.3+20
            for yy in(b+rr*1.3+20,b-rr*1.3-22,b+rr*1.3+48):
                bb=(a-nm.shape[1]/2+6,yy-15,a+nm.shape[1]/2-6,yy+15); ch=any(bb[0]<o[2] and bb[2]>o[0] and bb[1]<o[3] and bb[3]>o[1] for o in cajas)
                if not ch: break
            else: yy=b+rr*1.3+20
            if not ch: cajas.append(bb)
            cajas.append((a-rr*2,b-rr*1.2,a+rr*2,b+rr*1.2))
            if not sh and (not ch or u<1.1): pega(F,nm,min(max(a,nm.shape[1]/2+8),1912-nm.shape[1]/2),yy,k*(1 if not ch or u<.9 else cl((1.1-u)/.2)))
            if u<.95: pega(F,txt(str(i+1),104,AM),a,b-rr*1.3-52-18*eo(u/.3),bk(u/.18)*(1 if u<.75 else cl((.95-u)/.2)))
        for w,s_ in hab.items():
            if w!=c and w not in [n['c'] for n in q['nb']]: a,b=P(*s_['xy']); ojo(w,a,b,max(20,min(s_['r']*z*.4,60)),s_,'n',(x,y))
        nt=len(vivos); ca='m' if s is None and hs and hs['s'].isupper() else 'n'
        ojo(c,x,y,r,s,ca,mh if mh and not s else (P(ul['x'],ul['y']) if ul and t-ul['t']<.7 else None))
        # HUD
        u=t-q['t0']; o=(1-eo((u-.1)/.3))*-900; nm=txt(NM(c).upper(),78,BL); w=nm.shape[1]+220; pega(F,caja(w,134,30,(24,32,66)),40+o,92,ax=0); pega(F,bandera(c,128,86,12,5),128+o,90); pega(F,nm,214+o,90,ax=0)
        nn=nt; pu=1+(.35*max(0,1-(t-ul['t'])/.25) if ul else 0); sc=bk((u-.35)/.25); pega(F,caja(300,170,34,(255,214,51)),1740,110,sc); 
        if q['n']==0 and t<q['cero']: pega(F,txt('?',120,TI,b=0,som=False),1740,92,sc*(1+.06*math.sin(t*14)))
        else: pega(F,txt(str(nn),124,TI,b=0,som=False),1740,88,sc*pu*(1.3-.3*eo((t-q['cero'])/.2) if q['n']==0 else 1))
        pega(F,txt('NEIGHBOR' if nn==1 else 'NEIGHBORS',36,TI,b=0,som=False),1740,166,sc)
        if q['n']==0 and t<q['cero']:
            for k in range(3): v=(u*.8+k/3)%1; cv2.circle(F,(int(x),int(y)),int(60+v*620),(255,255,255),max(1,int(7*(1-v))),cv2.LINE_AA)
        if q['nota'] and t>=q['tn']: rotulo(F,q['nota'],960,1010,bk((t-q['tn'])/.2)*(1 if q['t1']-t>.12 else cl((q['t1']-t)/.12)),46,(255,255,255),TI)
    if g:
        u=t-g['t0']; r=g['t1']-t; e=1 if r>.12 else cl(r/.12); K=g['k']
        if K=='numeros':
            numeros(F,t,g,cx,cy,z)
            if g.get('fin'): pega(F,txt('How many touch YOURS?',140,BL),960,130,bk(u/.22)); 
            else: pega(F,txt('How many countries',120,BL),960,96,1.2-.2*eo(u/.2)); pega(F,txt('touch YOUR border?',150,AM),960,222,bk((u-.1)/.22) if u>.1 else 0,1,-1.5)
        elif K=='gan': rotulo(F,g['s'],960,140,bk(u/.2)*e,84); x,y,rr=cab(g['c'],cx,cy,z); cara(F,t,g['c'],cx,cy,z,g['t0'],mn=24) if g['c']!='FR' else None
        elif K=='tit': pega(F,txt('From 0... to 14',190,AM),960,440,bk(u/.22)*e,1,-2); pega(F,txt('Find yours before it shows up!',84,BL),960,640,bk((u-.6)/.2)*e)
        elif K=='grupo': 
            pega(F,txt(str(g['n']),330,AM),300,760,(1.7-.7*eo(u/.18))*e,cl(u/.08)*1.,-4); pega(F,txt(g['s'].upper(),92,BL),960,118,bk((u-.12)/.2)*e)
            pega(F,txt('neighbors' if g['n']!=1 else 'neighbor',64,BL),300,940,bk((u-.2)/.2)*e)
    for x in X:
        if x['t0']<=t<=x['t1']: bocadillo(F,t,x,cx,cy,z)
    return F
if __name__=='__main__': main(cuadro,0)
