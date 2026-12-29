# cada personaje sale de su propio archivo (una voz por archivo): no puede cruzarse
import json,subprocess,numpy as np,soundfile as sf
SR=48000
# (archivo,personaje,texto,t0,t1,atempo,hueco después,expresión,ganancia dB)
L=[('N','N','¡Coahuila es más grande que Grecia!',0,1.96,1.12,.08,'feliz',0),
('GR','GR','¡Quítate, que me tapas las islas!',0,2.45,1.12,.16,'enfado',-1),
('N','N','Estados contra países. ¿Sinaloa o Costa Rica?',2.76,6.16,1.2,1.12,'feliz',0),
('SIN','M_SIN','¡Fierro, pariente!',0,1.28,1.05,.30,'listo',0),
('CR','CR','Uy, mae… ¡me aplastó!',0,2.20,1.1,.18,'triste',0),
('N','N','¿Yucatán o Suiza?',6.92,8.56,1.15,1.62,'feliz',0),
('CH','CH','Por muy poquito. Precisión suiza.',0,2.96,1.18,.18,'listo',0),
('N','N','¿Durango o Cuba?',9.08,10.60,1.15,1.62,'feliz',0),
('CU','CU','¡Oye, pero si yo soy larguísima!',0,2.26,1.1,.14,'sorpresa',-1),
('DUR','M_DUR','Larga, sí. Ancha, no.',0,2.88,1.2,.14,'listo',0),
('N','N','Y ahora, Chihuahua contra cuatro países a la vez.',11.12,14.38,1.18,.30,'feliz',0),
('N','N','Suiza.',14.80,15.42,1.0,.16,'feliz',0),('N','N','Bélgica.',15.60,16.36,1.0,.14,'feliz',0),('N','N','Costa Rica.',16.49,17.40,1.05,.14,'feliz',0),('N','N','¡El Salvador!',17.45,18.36,1.05,.34,'feliz',0),
('CHH','M_CHH','¿Nomás cuatro? ¡Todavía me sobra espacio!',0,3.52,1.18,.20,'listo',0),
('N','N','¿Y tu país? ¿A qué estado le gana?',18.64,20.70,1.05,.42,'feliz',0)]
FIJO={1:1.93,4:1.94}
A={}; I=[]; t=.05
for n,(f,c,tx,a,b,v,gap,ex,dg) in enumerate(L):
    if f not in A: A[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vz/{f}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    x=A[f][max(0,int((a-.05)*SR)):int(b*SR)].copy(); e=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same')); q=(e<e.max()*10**(-32/20)).astype(int); g=np.where(np.diff(q,prepend=0,append=0))[0].reshape(-1,2)
    for i,j in g[::-1]:
        if i>2000 and j<len(x)-3000 and j-i>int(.17*SR): m=(i+j)//2; r=j-i-int(.14*SR); x=np.concatenate([x[:m-r//2],x[m-r//2+r:]])
    ix=np.where(e[:len(x)]>-1)[0]; e=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same')); ix=np.where(e>e.max()*.02)[0]; x=x[max(0,ix[0]-300):ix[-1]+900]
    sf.write('/tmp/shv3.wav',x,SR); v=len(x)/SR/FIJO[n] if n in FIJO else v; subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/shv3.wav','-af',f'highpass=f=70,atempo={v}','-ar','48000','/tmp/shv4.wav'],check=True); x=sf.read('/tmp/shv4.wav')[0]; x[:200]*=np.linspace(0,1,200); x[-900:]*=np.linspace(1,0,900); x*=.11*10**(dg/20)/np.sqrt((x[np.abs(x)>.01]**2).mean())
    sf.write(f'vz/s{n}.wav',x,SR); D=len(x)/SR; m=int(np.ceil(D*60)); q=np.array([np.sqrt(np.mean(x[i*800:(i+1)*800]**2)) if i*800<len(x) else 0 for i in range(m)]); q=np.clip(q/np.percentile(q,88),0,1.15)
    w=x[::3]; fr=[]; 
    for i in range(0,len(w)-800,400):
        s=w[i:i+800]; 
        if np.sqrt((s**2).mean())<.05: continue
        r=np.correlate(s,s,'full')[799:]; k=r[40:230].argmax()+40; 
        if r[k]>.5*r[0]: fr.append(16000/k)
    I.append(dict(id=n,c=c,tx=tx,t=round(t,3),d=round(D,3),e=ex,env=[round(float(z),2) for z in q])); print(n,c,round(t,2),round(D,2),'F0',round(np.median(fr)) if fr else None,tx); t+=D+gap
json.dump(dict(es=dict(I=I,FIN=round(t*60)/60)),open('guion.json','w')); print('FIN',t)
