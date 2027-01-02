# compara la transcripcion de la mezcla final con el guion, frase por frase
import json,os,difflib,corta2 as c
LL=json.load(open('linea.json'))['L'];W=[]
for g in range(7):
    if not os.path.exists(f'voz/m{g}.json'):print('sin m',g);continue
    lo=g*122+(2 if g else 0);hi=(g+1)*122+2
    W+=[[a+g*122,b+g*122,w] for a,b,w in c.une(json.load(open(f'voz/m{g}.json'))) if lo<=a+g*122<hi]
tot=ok=0
for x in LL:
    d=' '.join(w.strip() for a,b,w in W if x['t0']-.15<=(a+b)/2<x['t1']+.15)
    A=[t for w in c.L[x['id']]['cap'].split() for t in c.toks(w)];B=c.toks(d);r=difflib.SequenceMatcher(None,''.join(A),''.join(B)).ratio()
    tot+=len(A);ok+=sum(b.size for b in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks())
    if r<.93:print(x['id'],c.L[x['id']]['sp'],round(x['t0'],1),round(r,2),c.L[x['id']]['cap'],'<<',d)
print('palabras',ok,'/',tot)
