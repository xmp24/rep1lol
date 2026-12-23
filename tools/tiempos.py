# tiempos.py N TEMPO -> subtítulos exactos: usa las marcas por palabra de Fish, llevadas al wav ya recortado y acelerado
import json,sys,re,subprocess,numpy as np
W='/home/claude/p120';N=sys.argv[1];OBJ=float(sys.argv[2]) if len(sys.argv)>2 else 31.;SR=44100
P=json.load(open(W+'/plan/bagas_palabras.json'))[N];ms=json.load(open(f'{W}/sp/src/shorts/s{N}.json'))['msgs']
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{W}/takes/bagas_{N}.mp3','-af','highpass=f=70','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
C=json.load(open(W+'/plan/cortes.json'))[N];sil=lambda s:max(1,len(re.findall(r'(?:ai|au|oi|[aeiou])',s.lower())))
h=441;ref=np.percentile([np.sqrt(np.mean(a[i:i+h]**2)+1e-12) for i in range(0,len(a)-h,h)],95);S=[]
for i,m in enumerate(ms):
    x=a[C[i]:C[i+1]];e=np.array([np.sqrt(np.mean(x[k:k+h]**2)+1e-12) for k in range(0,len(x)-h,h)])/ref;q=20*np.log10(e+1e-9)<-38;on=np.nonzero(~q)[0];k0,k1=max(0,on[0]-2),min(len(q),on[-1]+4)
    keep=np.zeros(len(q),bool);keep[k0:k1]=True;k=k0
    while k<k1: # pausas internas de más de 0,22 s -> 0,13 s
        if q[k]:
            j=k
            while j<k1 and q[j]: j+=1
            if j-k>22: keep[k+7:j-6]=False
            k=j
        else: k+=1
    cum=np.concatenate(([0],np.cumsum(keep)));y=np.concatenate([x[k*h:(k+1)*h] for k in range(len(q)) if keep[k]])
    w=m['texto'].split(' ');t=[float(v) for v in P[i]];assert len(t)==len(w),(m['id'],len(t),len(w));t=[cum[int(min(len(q),max(0,round((v-C[i]/SR)*100))))]/100 for v in t];fin=len(y)/SR
    k=1
    while k<len(w): # marcas repetidas (Fish a veces junta dos palabras): reparto por sílabas
        if P[i][k]-P[i][k-1]<.05 or t[k]-t[k-1]<.05:
            j=k
            while j<len(w) and (P[i][j]-P[i][k-1]<.05): j+=1
            t2=t[j] if j<len(w) else fin;ss=[sil(z) for z in w[k-1:j]];b=t[k-1]
            if t2-b<.12*len(ss) and k>1: b=max(t[k-2]+.1,t2-.16*sum(ss))
            t[k-1]=b
            for g in range(k,j): t[g]=b+(t2-b)*sum(ss[:g-k+1])/sum(ss)
            k=j+1
        else: k+=1
    t[0]=0. if t[0]<.12 else t[0];S.append((m,y,t))
ant=sum(m['antes'] for m in ms)+.06*(len(ms)-1)+.5;T=min(1.3,max(1.,sum(len(y) for _,y,_ in S)/SR/(OBJ-ant)));D={};PA={}
for m,y,t in S:
    o=f"{W}/sp/public/shorts/s{N}/{m['id']}.wav";subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={T:.4f},loudnorm=I=-16:TP=-1.5,aresample={SR}','-ar',str(SR),'-ac','1',o],input=y.astype(np.float32).tobytes(),check=True)
    D[m['id']]=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o],capture_output=True,text=True).stdout),3);PA[m['id']]=[round(float(v/T),2) for v in t];assert all(b>=c for b,c in zip(PA[m['id']][1:],PA[m['id']])),(m['id'],PA[m['id']])
json.dump(D,open(f'{W}/sp/src/shorts/s{N}_dur.json','w'),indent=1);json.dump(PA,open(f'{W}/sp/src/shorts/s{N}_pal.json','w'),indent=1);print(N,'tempo',round(T,3),'total',round(sum(D.values())+ant,2));[print('  ',k,D[k],v) for k,v in PA.items()]
