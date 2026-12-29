"""tarea.py f0 f1 salida.mp4 : hace en esta máquina los fondos que necesita el tramo y lo compone (nada intermedio sale de aquí)"""
import json,sys,os,subprocess,re
AQ=os.path.dirname(os.path.abspath(__file__)); P=json.load(open(AQ+'/plan.json')); ESC=P['esc']; N=P['N']; TOT=dict(elef=105,flota=120,lanza=120,llega=137,aluniza=352,pasa=90)
FLU=('moon-aluniza','sea-flota','camp-elef','rocket-lanza')
def esc(f): return max([k for k,e in enumerate(ESC) if e['ini']<=f] or [0])
def plano(e,f,PL,VU):
    L=e['planos']; i=max([k for k,p in enumerate(L) if p[0]<=f] or [0]); sh=L[i]; j=i
    def un(i,sh):
        j=i
        if sh[1]=='A':
            while j>0 and L[j][4] and L[j-1][1]=='A': j-=1
        g=int(f-L[j][0]) if sh[1]=='A' else int(f-sh[0])
        if sh[1]=='V' and g>=78: PL.add((sh[2],'W')); return
        if sh[1] in'VA': [VU.add((sh[1],sh[2],g+q)) for q in(0,1)]
        else: PL.add((sh[2],sh[1]))
    un(i,sh)
    if sh[3] and f-sh[0]<16 and i>0: un(i-1,L[i-1])
def nec(fr,PL=None,VU=None):
    PL=set() if PL is None else PL; VU=set() if VU is None else VU
    for f in fr:
        k=esc(f); e=ESC[k]
        def de(e,f):
            if e['k']=='set': plano(e,f,PL,VU)
            elif e['k']=='rew':
                L=e['cl']; d=(e['fin']-e['ini'])/len(L); u=(f-e['ini'])/d; i=max(0,min(len(L)-1,int(u))); b=L[i][0]; 
                for g in(b+(1-u+i)*34,int(b+(1-u+i)*34),int(b+(1-u+i)*34)+1): k=esc(g); de(ESC[k],g)
        de(e,f); d=f-e['ini']
        if k>0 and d<(10 if e['k']!='rew' else 3): de(ESC[k-1],min(f,ESC[k-1]['fin']-.5) if ESC[k-1]['k']=='rew' else f)
    V=set()
    for t,n,g in VU:
        m=77 if t=='V' else TOT[n.rsplit('-',1)[1]]-1; g=min(g,m)
        if t=='V': [V.add((t,n,x)) for x in(((g//3)*3,min(77,(g//3)*3+3)) if g%3 and g<77 else (g,))]
        elif n in FLU: [V.add((t,n,x)) for x in((g//2*2,min(m,g//2*2+2)) if g%2 and g<m else (g,))]
        else: V.add((t,n,g))
    return PL,V
if __name__=='__main__':
    MU=[tuple(map(int,x.split('-'))) for x in sys.argv[2].split(',')] if sys.argv[1]=='multi' else []
    if MU: sys.argv[1:]=['0','1',sys.argv[3]]
    f0,f1,out=int(sys.argv[1]),min(N,int(sys.argv[2])),sys.argv[3]; EX=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else []; fr=EX or ([k/2 for a_,b_ in MU for k in range(a_*2,b_*2)] if MU else [k/2 for k in range(f0*2,f1*2)]); PL,V=nec(fr); os.makedirs(AQ+'/../as/s',exist_ok=True); A='../as/s'; PY=os.environ['PY']; E=dict(os.environ); fil=lambda c:subprocess.run(c+" 2>&1 | grep -vE 'Fra:|Saved:|^Time'",shell=True,cwd=AQ+'/../b3',env=E)
    RV=os.environ.get('RV','2560x1440x10'); RP=os.environ.get('RP','3008x1692x20'); por={}
    for n,c in PL: por.setdefault(n,[]).append(c)
    for n,c in por.items(): f=n.replace(':','_'); fil(f"$PY placa.py {RP} {A} {n} solo={','.join(c)}"); os.rename(f'{AQ}/{A}/{f}.json',f'{AQ}/{A}/{f}.j0')
    G={}
    for t,n,g in V: G.setdefault((t,n),[]).append(g)
    for (t,n),g in G.items():
        g=sorted(set(g)); R=[[g[0],g[0]]]
        for x in g[1:]:
            if x<=R[-1][1]+(3 if t=='V' else 2 if n in FLU else 1) and not(n in FLU and (x-R[-1][0])%2): R[-1][1]=x
            else: R.append([x,x])
        for a,b in R:
            if t=='V': fil(f"$PY vuelo.py {RV} {A} {n} {a} {b+1} 78")
            else: s_,a_=n.rsplit('-',1); fil(f"PASO={2 if n in FLU else 1} NN={TOT[a_]} $PY anima.py {RV} {A} {s_} {a_} {a} {b+1}")
    os.chdir(AQ); E['AS']=A
    if MU: sys.exit(max([subprocess.run([sys.executable,'comp.py',str(a_),str(b_),f'{out}/{a_:05d}.mp4'],env=E).returncode for a_,b_ in MU]))
    sys.exit(subprocess.run([sys.executable,'comp.py']+(['hoja',out]+[str(x) for x in EX] if EX else [str(f0),str(f1),out]),env=E).returncode)
