import sys,hashlib,importlib; sys.path.insert(0,'/home/claude/m3/scr')
def parts(v,n=4):
    S=importlib.import_module(v).S; L=[s['text'] for s in S]; tot=sum(map(len,L)); out=[[]];c=0
    for i,x in enumerate(L):
        if c>tot/n*len(out) and len(out)<n and L[i-1].endswith(('.','?')): out.append([])
        out[-1].append(x); c+=len(x)
    return [' '.join(o) for o in out]
if __name__=='__main__':
    for v in sys.argv[1:]:
        for i,p in enumerate(parts(v)):
            t='[engaging, curious storyteller, natural and energetic] '+p.replace('...','…'); f=f'/home/claude/m3/audio/{v}_{i}.txt'; open(f,'w').write(t); print(f'sha256:{hashlib.sha256(t.encode()).hexdigest()}:{f}',len(t.encode()),len(p.split()))
