# tl.py V -> corta la toma por lineas, coloca con huecos (V/gap.json) -> V/tl.json + V/voz.wav
import json,sys,subprocess,numpy as np,soundfile as sf,os
V=sys.argv[1];SR=48000;M=json.load(open(V+'/marcas.json'));ms=json.load(open(V+'/msgs.json'))['msgs'];G=json.load(open(V+'/gap.json')) if os.path.exists(V+'/gap.json') else {}
A=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+'/voz.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
hop=SR//200;e=np.sqrt(np.add.reduceat(np.convolve(A**2,np.ones(hop*2)/(hop*2),'same'),np.arange(0,len(A),hop))/hop+1e-12);th=max(np.percentile(e,95)*.035,1e-3)
n=len(ms);cu=[0.]
for i in range(n-1): # corte en el valle entre lineas
    x=int((M['fin'][i]-.12)*200);y=int((M['ini'][i+1][0]+.10)*200);y=max(y,x+4);s=np.convolve(e[x:y],np.ones(5)/5,'same');cu.append((x+int(s.argmin()))/200)

def rep(w,fin): # reparte palabras sin marca propia
    w=list(w);i=0
    while i<len(w):
        j=i
        while j+1<len(w) and w[j+1]-w[i]<.012: j+=1
        if j-i>=2:
            z=w[j+1] if j+1<len(w) else fin
            for k in range(i,j+1): w[k]=round(w[i]+(z-w[i])*(k-i)/(j+1-i),3)
        i=j+1
    return w
cu.append(len(A)/SR);out=[];t=G.get('_ini',.0);L=[];SP={}
for i,m in enumerate(ms):
    a,b=cu[i],cu[i+1];seg=e[int(a*200):int(b*200)];on=np.where(seg>th)[0]
    if len(on): b2=a+(on[-1]+1)/200+.07;a2=a+on[0]/200-.035
    else: a2,b2=a,b
    a2=max(a,a2);b2=min(b,b2);x=A[int(a2*SR):int(b2*SR)].copy();v=G.get('_vel',1);f=int(.008*SR);x[:f]*=np.linspace(0,1,f);x[-f*2:]*=np.linspace(1,0,f*2)
    SP.setdefault(m['quien'],[]).append(x);t+=G.get(m['id'],G.get('_def',.16)) if i else 0;L.append(dict(id=m['id'],q=m['quien'],s=m['texto'],a=round(t,3),b=round(t+len(x)/SR,3),w=rep([round(max(t,t+q-a2),3) for q in M['ini'][i]],t+len(x)/SR)));out.append((t,x));t+=len(x)/SR
tot=t+G.get('_fin',.9);tot=np.ceil(tot*60)/60;Y=np.zeros(int(tot*SR)+SR,np.float32)
g={k:10**((-20-20*np.log10(np.sqrt(np.mean(np.concatenate(v)[np.abs(np.concatenate(v))>.01]**2))+1e-9))/20) for k,v in SP.items()}
for (t,x),m in zip(out,ms): i=int(t*SR);Y[i:i+len(x)]+=x*g[m['quien']]
Y=Y[:int(tot*SR)];sf.write(V+'/voz.wav',Y,SR);en=np.sqrt(np.add.reduceat(Y**2,np.arange(0,len(Y),SR//50))/(SR//50));en=np.clip(en/.16,0,1)
json.dump(dict(total=round(float(tot),4),L=L,env=[round(float(v),2) for v in en]),open(V+'/tl.json','w'),ensure_ascii=False);print('total',tot,int(tot//60),round(tot%60,1),'| par bajos',[(m['id'],p) for m,p in zip(ms,M['par']) if p<.8]);print('ganancias',{k:round(20*np.log10(v),1) for k,v in g.items()})
