"""convierte números de la transcripción a palabras para poder alinear"""
import json,re,sys
from num2words import num2words as nw
YE={'1879':'eighteen seventy nine','1872':'eighteen seventy two','2023':'twenty twenty three','160':'one hundred and sixty','215':'two fifteen','240':'two forty','300':'three hundred'}
def f(k):
    A=json.load(open(f'voz/asr/{k}.json')); O=[]
    for s,e,w in A:
        if O and re.fullmatch(r'[,.]\d+\W*',w) and re.search(r'\d$',O[-1][2]): O[-1][1]=e; O[-1][2]+=w; continue
        O.append([s,e,w])
    R=[]
    for s,e,w in O:
        x=re.sub(r'(?<=\d),(?=\d)','',w); m=re.search(r'\d+(\.\d+)?',x)
        if not m: 
            if w.strip()=='%': w='percent'
            R.append([s,e,w]); continue
        n=m[0]; t=YE.get(n) or nw(float(n) if '.' in n else int(n),to='ordinal' if re.search(r'\d(st|nd|rd|th)',x) else 'cardinal').replace(',','').replace('-',' ')
        if '%' in x: t+=' percent'
        q=t.split(); L=[len(a) for a in q]; c=s
        for a,l in zip(q,L): d=(e-s)*l/sum(L); R.append([round(c,3),round(c+d,3),a]); c+=d
    return R
for k in sys.argv[1:]:
    import os
    if not os.path.exists(f'voz/asr/{k}.crudo'): os.rename(f'voz/asr/{k}.json',f'voz/asr/{k}.crudo'); json.dump(json.load(open(f'voz/asr/{k}.crudo')),open(f'voz/asr/{k}.json','w'))
    json.dump(f(k),open(f'voz/asr/{k}.json','w'))
