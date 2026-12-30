"""lz.py CAP [h|v] [repo]: reparte en trozos y lanza"""
import sys,json,subprocess,tempfile,shutil,os,glob
import caps
n=int(sys.argv[1]); m=sys.argv[2]; repo=(sys.argv[3] if len(sys.argv)>3 else 'jordi-videos-org/render'); E=caps.hace(n).fin(); J=[]; G='2>&1 | grep -E "CUADRO|PLACA|rror|File|line" | tail -500'; tag=f'{m}{n}'+(sys.argv[4] if len(sys.argv)>4 else '')
if m=='h':
    N=len(E.C); si=[(a,s) for a,s in E.sitio]
    for i in ([int(os.environ['DE'])] if 'DE' in os.environ else range(0,N,5)): J.append(f'. ./prep.sh; '+("SIT=isla " if [q for a,q in si if a<=E.C[i][0]+1e-6][-1]=='isla' or (n==10 and i>=11) else '')+f'ESC=.4 SF=8 U={os.environ.get("U",".5")} $PY mo11.py {n} fr h {i} {i+5} {G}; bash cifra.sh fr')
elif m=='x': J=[f'. ./prep.sh; timeout 3000 $PY mo11.py {n} fr r {a} {b} {G}; bash cifra.sh fr' for a,b in [map(int,q.split('-')) for q in os.environ['TR'].split(',')]]
else:
    lim=int(os.environ.get('LIM','330')); F=round(E.dur*60); cu=sorted({round(c[0]*60) for c in E.C}); du=[round(a*60) for a,_ in E.sitio if a>0]; p=0
    while p<F:
        c=[x for x in cu if p+lim*.45<=x<=p+lim*1.3]; x=min(c,key=lambda v:abs(v-p-lim)) if c else min(F,p+lim)
        for q in du:
            if p<q<x: x=q
        if F-x<lim*.35 and not any(p<q<F for q in du): x=F
        J.append(f'. ./prep.sh; timeout 3000 $PY mo11.py {n} fr r {p} {x} {G}; bash cifra.sh fr'); p=x
L=[dict(x=x,o=f'n11-{tag}-{i}') for i,x in enumerate(J)]
T=tempfile.mkdtemp(dir='/dev/shm'); shutil.copytree('fl',T+'/fl'); [shutil.copy(f,T) for f in glob.glob('*.py')+['col.json','lilita.ttf','prep.sh','cifra.sh']]; shutil.copy(os.path.expanduser('~/.atlas/render_pub.pem'),T); os.makedirs(T+'/.github/workflows'); y=open('/home/claude/rec/hide/.github/workflows/cur.yml').read().replace('max-parallel: 250','max-parallel: 20'); open(T+'/.github/workflows/cur.yml','w').write(y); json.dump(L,open(T+'/lote.json','w'))
r=subprocess.run(f'cd {T} && git init -q -b glob-n11-{tag} && git add -A -f && git -c user.name=atlas -c user.email=atlas@users.noreply.github.com commit -qm x && git push -q -f https://github.com/{repo} glob-n11-{tag} 2>&1 | grep -iE "rejected|denied|error"',shell=True,capture_output=True,text=True); shutil.rmtree(T); print(tag,len(L),'trozos',r.stdout[-300:])
