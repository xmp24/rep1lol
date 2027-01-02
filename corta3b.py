import json,re,unicodedata,difflib
from num2words import num2words
L=json.load(open('lin.json'))['L'];nm=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def ex(w,lg):
    w=w.replace('%',' percent' if lg=='en' else ' por ciento').replace('°C','').replace('°','');w=re.sub(r'(\d)[.,](\d{3})',r'\1\2',w)
    w=re.sub(r'\d+',lambda q:' '+num2words(int(q[0]),lang=lg)+' ',w);return [re.sub(r'(.)\1\1+',r'\1\1',nm(x)) for x in re.split(r'[\s\-]+',w) if nm(x)]
def alin(T,A):
    """T,A listas de palabras normalizadas -> {i:j}"""
    s=lambda a,b:0 if a==b else .4 if difflib.SequenceMatcher(None,a,b).ratio()>.6 else 1.1
    n,k=len(T),len(A);D=[[i*.7 if j==0 else j*.7 if i==0 else 0 for j in range(k+1)] for i in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,k+1):D[i][j]=min(D[i-1][j-1]+s(T[i-1],A[j-1]),D[i-1][j]+.7,D[i][j-1]+.7)
    i,j=n,k;R={}
    while i and j:
        c=s(T[i-1],A[j-1])
        if abs(D[i][j]-D[i-1][j-1]-c)<1e-9:
            if c<1:R[i-1]=j-1
            i-=1;j-=1
        elif abs(D[i][j]-D[i-1][j]-.7)<1e-9:i-=1
        else:j-=1
    return R
def tiempos(i,W,c):
    """{indice de palabra del texto: (ini,fin)} relativo al comienzo de la voz"""
    if not W or not c:return {}
    A=[(s+(e-s)*k/len(t),s+(e-s)*(k+1)/len(t),x) for s,e,w,_ in W for t in [ex(w,'en')] for k,x in enumerate(t)]
    T=[(k,x) for k,w in enumerate(L[i]['en'].split()) for z in re.split(r'-',w) for x in ex(z,'en')]
    R=alin([x for _,x in T],[a[2] for a in A]);o={}
    for a,b in R.items():
        k=T[a][0];z=o.setdefault(k,[9,-9]);z[0]=min(z[0],A[b][0]-c['v0']);z[1]=max(z[1],A[b][1]-c['v0'])
    return o
