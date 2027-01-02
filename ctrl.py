import json,corta2 as c,difflib,sys
C=json.load(open('voz/ctrl.json'));J=json.load(open('voz/cortes.json'))
W=[]
for g in range(5):
    ids=[int(i) for i in C if C[i][0]==f'c{g}'];w=c.une(json.load(open(f'voz/c{g}.json')))
    for i in ids:
        t=C[str(i)][1];j=J[str(i)];a=t-.17;b=t+j['len']+.17
        d=' '.join(x[2].strip() for x in w if a<=(x[0]+x[1])/2<b)
        r=difflib.SequenceMatcher(None,''.join(q for x in c.L[i]['cap'].split() for q in c.toks(x)),''.join(c.toks(d))).ratio()
        if r<.93:print(i,c.L[i]['sp'],round(r,2),c.L[i]['cap'],'<<',d,'| orig',j['dicho'])
