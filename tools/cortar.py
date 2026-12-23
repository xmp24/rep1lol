# cortar.py: baja la toma única de cada short (Fish/Bagas) y la corta en frases por el silencio más largo cerca de cada marca
import json,subprocess,re,sys,os,numpy as np
W='/home/claude/p120';T=json.load(open(W+'/plan/bagas.json'));SR=44100
nz=lambda s:re.sub(r'[^a-z ]',' ',s.lower()).split()
for N,v in T.items():
    if len(sys.argv)>1 and N not in sys.argv[1:]: continue
    f=f'{W}/takes/bagas_{N}.mp3'
    if not os.path.exists(f): subprocess.run(['curl','-sS','-f','-o',f,v['url']],check=True)
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    ms=json.load(open(f'{W}/sp/src/shorts/s{N}.json'))['msgs'];B=v['frases'];assert len(B)==len(ms)
    h=SR//100;e=np.array([np.sqrt(np.mean(a[i:i+h]**2)+1e-12) for i in range(0,len(a)-h,h)]);q=20*np.log10(e/np.percentile(e,95))<-34
    cuts=[0]
    for i in range(len(ms)-1):
        t0=max(B[i][2]+.12,cuts[-1]/SR+.3);t1=max(B[i+1][1]+.05,B[i][3]+.35)
        i0,i1=int(t0*100),int(t1*100);best=(0,None);k=i0
        while k<i1:
            if q[k]:
                j=k
                while j<min(len(q),i1) and q[j]: j+=1
                if j-k>best[0]: best=(j-k,(j+k)//2)
                k=j
            else: k+=1
        c=best[1] if best[1] else i0+int(e[i0:i1].argmin());c={('2','a1'):785}.get((N,ms[i]['id']),c);cuts.append(c*h);print(N,ms[i]['id'],'→',ms[i+1]['id'],'corte %.2f silencio %d ms'%(c/100,best[0]*10), '⚠' if best[0]<12 else '')
    cuts.append(len(a))
    CC=json.load(open(W+'/plan/cortes.json')) if os.path.exists(W+'/plan/cortes.json') else {}
    CC[N]=[int(c) for c in cuts];json.dump(CC,open(W+'/plan/cortes.json','w'))
    for i,m in enumerate(ms):
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,highpass=f=70,loudnorm=I=-16:TP=-1.5','-ar',str(SR),'-ac','1',f"{W}/lines/{N}_{m['id']}.wav"],input=a[cuts[i]:cuts[i+1]].tobytes(),check=True)
