# ajusta cada voz a su hueco (atempo<=1.12) y saca los tiempos de las palabras del idioma original -> voz/f/*.wav + cortes.json
import json,re,subprocess as S,os,soundfile as sf
from cfg import S as C
A=json.load(open('voz/asr.json'));os.makedirs('voz/f',exist_ok=True);O={}
for k,c in C.items():
    L=c['L'];mx=L-(.14 if L==5 else .24)
    for l in [c['or_']]+c['ext']:
        f=f'voz/r/{k}_{l}.wav';d=sf.info(f).duration;t=max(1,d/mx)
        if l=='bn':t=max(t,1)
        S.run(['ffmpeg','-v','error','-y','-i',f,'-af',f'atempo={t:.4f}',f'voz/f/{k}_{l}.wav'],check=True)
        if t>1:print(k,l,'x%.3f'%t,end=' ')
        if l!=c['or_']:continue
        w=A['/home/claude/shv/'+f];T=lambda i:round(max(0,w[i][0])/t+.03,3);W=[re.sub(r'\W','',x[2].lower()) for x in w]
        if c['t']=='A':
            i=next(i for i,x in enumerate(w) if '?' in x[2])+1;cu=dict(t2=T(i),fin=round(w[-1][1]/t,2))
        else:
            q=next(i for i,x in enumerate(w) if '?' in x[2]);g=next(i for i,x in enumerate(W) if x=='like');h=next(i for i,x in enumerate(W) if x.startswith('com'))
            cu=dict(n1=T(q+1),like=T(g),n2=T(g+1),com=T(h),f=T(h+1),fin=round(w[-1][1]/t,2))
        O[k]={**{a:b for a,b in c.items() if a!='ext'},'cu':cu}
json.dump(O,open('cfg.json','w'),ensure_ascii=False);print()
for k,v in O.items():print(k,v['cu'])
