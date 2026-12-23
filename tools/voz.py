# voz.py CLAVE [TOTAL_s] -> corta la toma única por silencios, quita pausas >0,2 s, acelera (máx 1,22) y deja wav + _dur + _pal
import json,sys,subprocess,os,re,numpy as np
W='/home/claude/pN';sys.path.insert(0,W+'/plan');from marcas import M
K=sys.argv[1];OBJ=float(sys.argv[2]) if len(sys.argv)>2 else 29.5;SR=44100;tid,tx=M[K];f=f'{W}/takes/{K}.mp3'
if not os.path.exists(f): subprocess.run(['curl','-sS','-f','-o',f,f'https://platform.r2.fish.audio/tasks/2026-12-23/{tid}.mp3'],check=True)
ms=json.load(open(f'{W}/sp/src/shorts/{K}.json'))['msgs'];P=[([float(v) for v in l.split('|')[0].split()],float(l.split('|')[1])) for l in tx.split('\n')];assert len(P)==len(ms)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','highpass=f=70','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
h=441;e=np.array([np.sqrt(np.mean(a[i:i+h]**2)+1e-12) for i in range(0,len(a)-h,h)]);db=20*np.log10(e/np.percentile(e,95))
C=[0]
for i in range(len(ms)-1):
    i0=int(max(P[i][0][-1]+.12,P[i][1]-.35)*100);i1=int((P[i+1][0][0]+.12)*100);k=i0+int(np.convolve(e[i0:i1],np.ones(5)/5,'same').argmin());C.append(k*h);print(ms[i]['id'],'corte',k/100,round(float(db[k]),1),'dB','⚠' if db[k]>-28 else '')
C.append(len(a));S=[]
for i,m in enumerate(ms):
    x=a[C[i]:C[i+1]];q=db[C[i]//h:C[i]//h+len(x)//h]<-36;on=np.nonzero(~q)[0];k0,k1=max(0,on[0]-2),min(len(q),on[-1]+5);keep=np.zeros(len(q),bool);keep[k0:k1]=True;k=k0
    while k<k1:
        if q[k]:
            j=k
            while j<k1 and q[j]: j+=1
            if j-k>16: keep[k+6:j-5]=False
            k=j
        else: k+=1
    cum=np.concatenate(([0],np.cumsum(keep)));y=np.concatenate([x[k*h:(k+1)*h] for k in range(len(q)) if keep[k]]).copy();n=int(.008*SR);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n)
    w=m['texto'].split(' ');assert len(w)==len(P[i][0]),(m['id'],len(w),len(P[i][0]));t=[cum[int(np.clip(round((v-C[i]/SR)*100),0,len(q)))]/100 for v in P[i][0]];t[0]=0. if t[0]<.2 else t[0];S.append((m,y,t))
ant=sum(m['antes'] for m in ms)+.06*(len(ms)-1)+.5;T=min(1.22,max(1.,sum(len(y) for _,y,_ in S)/SR/(OBJ-ant)));D={};PA={};O=f'{W}/sp/public/shorts/{K}';os.makedirs(O,exist_ok=True)
for m,y,t in S:
    o=f"{O}/{m['id']}.wav";r=np.sqrt(np.mean(y[np.abs(y)>.02]**2));y=y*(.115/r);y=np.tanh(y*1.1)/1.1 if np.abs(y).max()>.8 else y
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={T:.4f}','-ar',str(SR),'-ac','1',o],input=y.astype(np.float32).tobytes(),check=True)
    D[m['id']]=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o],capture_output=True,text=True).stdout),3);PA[m['id']]=[round(float(v/T),2) for v in t]
json.dump(D,open(f'{W}/sp/src/shorts/{K}_dur.json','w'));json.dump(PA,open(f'{W}/sp/src/shorts/{K}_pal.json','w'));t=0;print(K,'tempo',round(T,3),'total',round(sum(D.values())+ant,2))
for m in ms: t+=m['antes'];print(m['id'],round(t,2),D[m['id']],m['texto'],PA[m['id']]);t+=D[m['id']]+.06
