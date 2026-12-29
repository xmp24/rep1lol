"""corta las tomas nuevas por energía, guiado por el tiempo aproximado de cada frase"""
import json,subprocess,numpy as np,soundfile as sf,os
L={l['id']:l for l in json.load(open('lineas_v.json'))}; PIT=dict(TV=1.13,RU=.93,CA=1.03,FI=.96,JP=1.02); D=json.load(open('voz/dur.json')); ENV=json.load(open('env.json'))
# inicio de la primera palabra y fin de la última (Fish)
T=dict(US=[(.08,6.08),(6.48,9.44),(10.48,12.64),(13.84,15.76),(16.64,18.08),(19.12,20.96),(21.92,25.28),(26.48,29.21),(30.49,31.53),(33.77,34.89),(36.25,39.53),(40.89,42.49),(43.85,44.6),(45.0,47.13),(48.65,52.25),(53.05,58.09),(58.53,60.37),(61.73,62.77),(63.81,65.81),(66.77,69.09),(69.97,76.05),(77.01,78.21),(79.09,81.09),(81.89,86.63),(87.67,92.31),(93.51,96.07),(97.11,99.67),(100.71,104.07),(105.51,107.19),(108.15,111.11),(112.23,114.07),(114.79,121.05)],
CN=[(.08,1.2),(1.76,4.4),(5.12,7.84),(8.4,12.88),(13.52,14.16),(14.88,16.88),(17.44,19.36),(19.92,20.88),(21.44,24.32)],IN=[(.08,4.56),(5.68,9.44),(10.4,11.2),(12.0,13.6)],GB=[(.08,3.68),(5.12,5.68),(7.36,9.28),(10.16,12.8),(13.6,14.88),(15.6,16.24),(16.88,17.76),(18.56,20.08)],
TV=[(.08,6.8),(7.92,11.04),(11.84,15.84),(16.56,19.36),(20.32,25.44),(26.27,29.31),(30.11,33.39),(34.27,46.35)],RU=[(0,1.84)],AU=[(0,5.28),(6.32,7.76)],FR=[(.08,2.56),(3.36,5.52),(6.4,8.4),(9.04,10.8),(11.36,13.36),(14.0,15.36),(16.08,17.92),(18.72,21.92)])
rep=[]
for c,W in T.items():
    ids=json.load(open(f'voz/N{c}.ids')); assert len(ids)==len(W),(c,len(ids),len(W))
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/N{c}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float); h=480; e=np.sqrt((a[:len(a)//h*h].reshape(-1,h)**2).mean(1)); um=max(.0012,min(.005,np.percentile(e,8)*2.5+.0008)); on=e>um; cor=[0]
    for (p0,p1),(q0,q1) in zip(W,W[1:]):
        lo,hi=int(max(p0,p1-.5)*100),int(min(q1,q0+.5)*100); b=(0,lo,lo); i=lo
        while i<hi:
            if not on[i]:
                j=i
                while j<min(hi+40,len(on)) and not on[j]: j+=1
                b=max(b,(j-i,i,j)); i=j
            else: i+=1
        cor.append((b[1]+b[2])//2); 
        if b[0]<18: rep.append((c,ids[len(cor)-2],'hueco corto',b[0]))
    cor.append(len(e))
    for n,i in enumerate(ids):
        z=np.where(on[cor[n]:cor[n+1]])[0]
        # quita clics sueltos
        s0,s1=cor[n]+z[0],cor[n]+z[-1]; y=a[max(0,int((s0/100-.03)*48000)):int((s1/100+.07)*48000)].copy()
        # acorta silencios internos largos
        l=L[i]; mx=.45 if '...' in l['tx'] else .30; f=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1))>um; out=[]; run=0
        for k in range(len(f)):
            run=0 if f[k] else run+1
            if run<=mx*100: out.append(y[k*h:(k+1)*h])
        y=np.concatenate(out); y[:240]*=np.linspace(0,1,240); y[-960:]*=np.linspace(1,0,960)
        if i=='n66': y=y[:int(3.2*48000)]; y[-960:]*=np.linspace(1,0,960)
        ve=dict(US=1.12,CN=1.10,TV=1.05,GB=1.05,IN=1.05,AU=1.05).get(c,1.)
        if i in('n28','n24','x0','x1','n17'): ve=1.
        if ve!=1: y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={ve}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
        if c in PIT:
            zz=PIT[c]; y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'asetrate={int(48000*zz)},aresample=48000,atempo={1/zz*(1.03 if c=="TV" else 1):.4f}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
        ac=y[np.abs(y)>max(.004,.08*np.abs(y).max())]; y=y*((.10 if 'whisper' in l['t'] else .115)/np.sqrt((ac**2).mean())); y=np.where(np.abs(y)>.62,np.sign(y)*(.62+.25*np.tanh((np.abs(y)-.62)/.25)),y); sf.write(f'voz/f/{i}.wav',y.astype(np.float32),48000); d=len(y)/48000; D[i]=round(d,3); nw=len(l['tx'].split()); E=[]
        rep.append((i,c,round(d,2),round(d/nw,2),l['tx'][:34]))
        for j in range(int(d*30)+1):
            w=y[j*1600:(j+1)*1600+400]; g=np.sqrt((w**2).mean()) if len(w) else 0; F=np.abs(np.fft.rfft(w*np.hanning(len(w)))) if len(w)>400 else np.zeros(9); fr=np.fft.rfftfreq(len(w),1/48000) if len(w)>400 else np.arange(9); q=(F*fr).sum()/(F.sum()+1e-9); E.append([min(1,(g/.16)**.8),float(np.clip((900-q)/700,0,1))])
        E=np.array(E)
        for v in(0,1): E[:,v]=np.convolve(np.pad(E[:,v],1,'edge'),[.22,.56,.22],'valid')
        ENV[i]=[[round(float(p),2),round(float(q),2)] for p,q in E]

# trozos sueltos: frase 2 nueva de Tuvalu y recortes de frases viejas
def guarda(i,y):
    y=y.copy(); y[:240]*=np.linspace(0,1,240); y[-960:]*=np.linspace(1,0,960); sf.write(f'voz/f/{i}.wav',y.astype(np.float32),48000); D[i]=round(len(y)/48000,3); E=[]
    for j in range(int(D[i]*30)+1):
        w=y[j*1600:(j+1)*1600+400]; g=np.sqrt((w**2).mean()) if len(w) else 0; E.append([round(min(1,(g/.16)**.8),2),.2])
    ENV[i]=E
r=lambda i:sf.read(f'voz/f/{i}.wav')[0]
x4=r('x4'); h=480; e=np.sqrt((x4[:len(x4)//h*h].reshape(-1,h)**2).mean(1)); sil=[]; k=0
while k<len(e):
    if e[k]<.004:
        j=k
        while j<len(e) and e[j]<.004: j+=1
        if j-k>=18: sil.append((k,j))
        k=j
    else: k+=1
print('silencios x4',sil)
q=json.load(open('x4.json')) if os.path.exists('x4.json') else None
if q: guarda('x5',x4[int(q[0]*48000):int(q[1]*48000)])
o=r('120'); guarda('120a',o[:int(2.8*48000)]); guarda('120b',o[int(5.58*48000):]); guarda('027c',r('027')[:int(1.25*48000)])
json.dump(D,open('voz/dur.json','w')); json.dump(ENV,open('env.json','w'))
for r in rep: print(*r)
