from man import *
import os,soundfile as sf
L=json.load(open('lineas.json')); M={'042':('G2',10.4,12.26),'069':('US0',123.44,124.98),'122':('TV0',63.9,64.6),'182':('US2',21.77,22.9),'184':('US2',28.54,28.94),'185':('US2',29.87,31.39),'212':('TV0',95.82,97.8),'217':('TV0',98.51,101.77),'224':('US2',102.87,105.63),'225':('US2',106.65,107.43),'269':('TV1',27.18,32.67),'273':('US3',64.41,65.4),'313':('US3',104.12,110.66),'319':('US4',.03,4.36),'306':('TV1',46.63,50.04),'311':('TV1',50.72,52.89)}
PIT=dict(TV=1.17,RU=.93,CA=1.03,FI=.96,JP=1.02); D={}; ENV={}; os.makedirs('voz/f',exist_ok=True); raro=[]
TR=json.load(open('voz/tramos.json'))
for l in L:
    i=l['id']; k,s=TR[i]; x=aud(k); T=[]
    for n,(p,q) in enumerate(s):
        p,q=float(p),float(q); y=x[int(max(0,p-.035)*48000):int((q+.05)*48000)].astype(float).copy(); f=np.linspace(0,1,240); y[:240]*=f; y[-480:]*=np.linspace(1,0,480)
        if n:
            hu=p-float(s[n-1][1])-.085; mx=.42 if '...' in l['tx'] else .20; T.append(np.zeros(int(max(0,min(hu,mx))*48000)))
        T.append(y)
    y=np.concatenate(T)
    if l['c'] in PIT:
        z=PIT[l['c']]; y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'asetrate={int(48000*z)},aresample=48000,atempo={1/z*(1.03 if l["c"]=="TV" else 1):.4f}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
    ac=y[np.abs(y)>.015]; y=y*(.115/np.sqrt((ac**2).mean())); y=np.tanh(y/.8)*.8; sf.write(f'voz/f/{i}.wav',y.astype(np.float32),48000); d=len(y)/48000; D[i]=round(d,3); nw=len(l['tx'].split())
    if d/nw>.75 or d/nw<.16: raro.append((i,l['c'],round(d,2),nw,l['tx'][:40]))
    n=int(d*30)+1; E=[]
    for j in range(n):
        w=y[j*1600:(j+1)*1600+400]; e=np.sqrt((w**2).mean()) if len(w) else 0; F=np.abs(np.fft.rfft(w*np.hanning(len(w)))) if len(w)>400 else np.zeros(9); fr=np.fft.rfftfreq(len(w),1/48000) if len(w)>400 else np.arange(9); c=(F*fr).sum()/(F.sum()+1e-9); E.append([min(1,(e/.16)**.8),float(np.clip((900-c)/700,0,1))])
    E=np.array(E); 
    for h in(0,1): E[:,h]=np.convolve(np.pad(E[:,h],1,'edge'),[.22,.56,.22],'valid')
    ENV[i]=[[round(float(p),2),round(float(q),2)] for p,q in E]
json.dump(D,open('voz/dur.json','w')); json.dump(ENV,open('env.json','w'))
print('voz total',sum(D.values())/60); [print(*r) for r in raro[:0]]
