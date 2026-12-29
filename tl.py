"""guion.txt + duraciones -> tl.json : escenas, frases, planos y movimientos"""
import json,os
L=json.load(open('lineas.json')); D=json.load(open('voz/dur.json')) if os.path.exists('voz/dur.json') else {}
EXN=dict(F='feliz',E='euforia',L='listo',M='meh',P='plano',D='duda',N='enfado',S='sorpresa',I='miedo',X='susto',V='verguenza',T='ternura',R='mareo',O='orgullo',W='pena',Q='decidido',A='agridulce',J='ilusion')
RAD=dict(US=.9,RU=1.55,TV=.42,GB=.8,CN=.85,FI=.82,ES=.85,NP=.8,CA=.85,PG=.85,CH=.75,JP=.78,NO=.8,AU=.85,IN=.88,FR=.8)
def hace():
    E=[];S=None;t=0;k=0;prev=None
    for l in open('guion.txt'):
        l=l.rstrip('\n')
        if not l: continue
        if l[0]=='=':
            if S: t+=.40; S['t1']=round(t,3)
            n=l[1:].split('|')[0]; prev=None
            S=dict(k=f'{len(E):02d}',n=n,t0=round(t,3),L=[],M=[],C=[],V=[],X=[]); E.append(S)
            t+=.12 if n=='arena' and len(E)==3 else .02 if len(E)==1 else .38
            forz=False; alt=0; continue
        if l[0]=='>':
            a=l[1:].split(); q=a[0]; z=a[1:]
            if q=='pausa': t+=float(z[0]); continue
            if q=='cam': S['C'].append([round(t,3) if S['C'] else S['t0'],z,1]); forz=True; continue
            if q=='tit': S['tit']=[' '.join(z).split('|')[0],' '.join(z).split('|')[1],t]; t+=.35; continue
            if q=='ev': S['V'].append([round(t,3),z[0]]); continue
            if q=='sfx': S['X'].append([round(t,3),z[0]]); continue
            if q=='fija': S['M'].append([round(t,3),'fija',z[0],z[1]]); continue
            if q=='mira': S['M'].append([round(t,3),'mira',z[0]]+[float(x) for x in z[1:]]); continue
            c=z[0]; r=[]
            for x in z[1:]:
                try: r.append(float(x))
                except ValueError: r.append(x)
            # los que no hablan en la frase siguiente se mueven mientras; pero caer/llegar espera un poco
            S['M'].append([round(t,3) if S['L'] or q in('ve','vuela','cae','cae2','baja') else S['t0'],q,c]+r)
            if q in('cae','cae2'): t+=r[-1]+.12 if len(r)>2 else .5
            elif q=='baja': t+=.7
            elif q=='ve': t+=min(.55,r[2]*.5) if c!='XX' else 0
            continue
        q=L[k]; k+=1; d=D.get(q['id'],max(.55,len(q['tx'].split())/2.75+.12)); 
        if S['L'] : t+=.16 if (q['e'] in 'NXE' and prev!=q['c']) else .27 if prev!=q['c'] else .32
        if not forz:                                   # plano automático
            v=[c for c in PRES(S,t)]
            if prev and prev!=q['c'] and prev in v and q['c'] in v and alt%3==1: S['C'].append([round(t-.06,3),['t',prev,q['c']],0])
            elif prev!=q['c'] or t-S['C'][-1][0]>3.4: S['C'].append([round(t-.06,3),[('m','c','m')[alt%3] if not(S['C'] and S['C'][-1][1]==['m',q['c']]) else 'c',q['c']],0])
            alt+=1
        S['L'].append([round(t,3),round(d,3),q['c'],EXN[q['e']],q['id'],q['tx']]); t+=d; prev=q['c']; forz=False
    t+=.35; S['t1']=round(t,3)
    # planos demasiado cortos o largos
    for S in E:
        C=S['C']; i=1
        while i<len(C):
            if C[i][0]-C[i-1][0]<.75 and not C[i][2]: C.pop(i); continue
            i+=1
        N=[]
        for i,(a,z,f) in enumerate(C):
            b=C[i+1][0] if i+1<len(C) else S['t1']; N.append([a,z]); 
            if b-a>5.4 and z[0] in 'mctw':
                n=int((b-a)//4.2); 
                # corta entre frases si se puede
                for j in range(1,n+1):
                    x=a+(b-a)*j/(n+1); c=[l for l in S['L'] if a+1.3<l[0]<b-1.3]; 
                    if c: x=min(c,key=lambda l:abs(l[0]-x))[0]-.05
                    if x-N[-1][0]<1.3: continue
                    h=[l for l in S['L'] if l[0]<=x+.1<l[0]+l[1]+.1]; w=h[-1][2] if h else (z[1] if len(z)>1 else None)
                    y=['w'] if z[0]!='w' and j%2==0 else ([('c' if N[-1][1][0]=='m' else 'm'),w] if w else ['w'])
                    if y!=N[-1][1]: N.append([round(x,3),y])
        S['C']=N
        S['Q']=sorted({m[2] for m in S['M'] if m[1] not in('mira',)}|{l[2] for l in S['L']})
    return E
def PRES(S,t):
    P={}
    for m in S['M']:
        if m[1] in('pos','ve','cae','cae2','baja','vuela'): P[m[2]]=len(m)>4 and isinstance(m[3],float) and abs(m[3])<8
    return [c for c in P if P[c]]
if __name__=='__main__':
    E=hace(); json.dump(E,open('tl.json','w')); n=sum(len(S['C']) for S in E); print('total',E[-1]['t1'],E[-1]['t1']/60,'planos',n); [print(S['k'],S['n'],S['t0'],round(S['t1']-S['t0'],1),len(S['C'])) for S in E]
    K=[('World, one!','W'),('World, two.','W'),('World, three.','W'),('World... four.','W'),('World four, USA... ONE!','U'),('World four, USA two!','U'),('World four, USA THREE!','U'),('World four, USA FOUR!','U'),('World four, USA FIVE!','U'),('World four, USA SIX!','U'),('World FIVE,','W'),('World... six.','W'),('Twelve... to eleven.','W')]
    MA=[]
    for p,g in K: MA.append([next(l[0] for S in E for l in S['L'] if l[5].startswith(p))+.25,g])
    json.dump(MA,open('marcador.json','w'))
