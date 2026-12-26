import json
S=json.load(open('/home/claude/p130/geo/sil.json'));L=lambda c:S[c]['L']
for l in open('/home/claude/p130/plan/s4_combos.txt'):
    h,a,b,c=[x.strip() for x in l.split('|')];r=json.load(open(f'/home/claude/p130/sp/src/shorts/rod_{h}.json'))['L'];q=lambda s:sum(L(x) for x in s.split());p=lambda v:f'{100*v/r:.1f}%/falta {r-v:.1f}'
    x,m,z=[y.strip() for y in c.split(';')];print(h,round(r),'| 1',a,p(q(a)),'| 2',b,p(q(b)),'| 3',x,p(q(x)),'|',m,round(L(m),1) if m else '',p(q(x)+(L(m) if m else 0)),'|',z,round(L(z)),'cierra' if q(x)+L(z)>=r else 'NO CIERRA',round(q(x)+L(z)-r,1))
