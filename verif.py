import json,re,difflib
L={l['id']:l for l in json.load(open('lineas.json'))}; R=json.load(open('voz/tramos.json')); N=lambda s:re.sub('[^a-z0-9]','',s.lower()); A={}
for i,(k,v) in sorted(R.items()):
    if not v: print('VACIO',i,L[i]['tx']); continue
    A.setdefault(k,json.load(open(f'voz/asr/{k}.json'))); a,b=v[0][0],v[-1][1]; w=' '.join(x[2] for x in A[k] if a-.25<x[1]-.12 and x[1]-.12<b+.12); r=difflib.SequenceMatcher(None,N(w),N(L[i]['tx'])).ratio()
    if r<.86: print(round(r,2),i,L[i]['c'],round(b-a,2),'|',L[i]['tx'][:60],'|',w[:70])
