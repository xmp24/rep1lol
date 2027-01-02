import json,re,corta3b as c,sys
F=json.load(open('voz/frases.json'));C=json.load(open('voz/cortes.json'));n=0
for lg in('en','es'):
    for l in c.L:
        if l['t']=='x':continue
        W=F.get(f"voz/{lg}/{l['i']}.wav")
        if W is None:print('sin',lg,l['i']);continue
        A=[x for s,e,w,_ in W for x in c.ex(w,lg)];T=[x for w in re.split(r'[\s\-]+',l[lg].replace('...',' ')) for x in c.ex(w,lg)];R=c.alin(T,A)
        if 0 not in R or len(T)-1 not in R or len(R)<.8*len(T) or len(A)>len(T)*1.3+1:n+=1;print(lg,l['i'],l['c'],'|',l[lg],'|',''.join(w[2] for w in W))
print(n,'dudosas')
