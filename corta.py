# voces: cada personaje de su propio archivo; tiempos de palabra con el mismo recorte
import json,subprocess,numpy as np,soundfile as sf
SR=48000; O='public/shorts/evs/'
N1='0 .48 .64 .8 1.2 1.28|2.8 3.28 3.6|4.48 5.28 5.44 5.68|6.96 7.76 7.92|9.12 9.92 10|11.16 11.24 11.8 12.6 12.92 13.4 13.8 13.88 13.96|14.84|15.64|16.52 16.84|17.48 17.64|18.68 18.84 18.92 19.56 19.72 19.8 20.12 20.2'.split('|'); w=lambda s:[float(x) for x in s.split()]
# id, archivo, quién, cara, texto, t0, t1, palabras, atempo, hueco antes, dB
L=[('a1','N2','nar','neutral','¿Caben cuatro países en un solo estado de México?',0,2.72,w('0 .24 .64 1.12 1.2 1.36 1.6 2 2.08'),1.18,0,0),
('a2','N2','nar','neutral','Primero, ¡Coahuila le cae encima a Grecia! ¡Y es más grande!',3.72,8.15,w('3.76 4.56 5.04 5.2 5.44 5.92 5.95 7.04 7.28 7.36 7.52'),1.2,.10,0),
('a3','GR','gr','enfado','¡Quítate, que me tapas las islas!',0,2.45,w('0 .96 1.04 1.2 1.6 1.76'),1.18,.04,-1),
('a4','N','nar','neutral','¿Sinaloa o Costa Rica?',4.42,6.16,w(N1[2]),1.12,.10,0),
('a5','SIN','sin','chulo','¡Fierro, pariente!',0,1.28,w('0 .48'),1.05,1.0,0),
('a6','CR','cr','nervioso','Uy, mae… ¡me aplastó!',0,2.2,w('0 .32 .96 1.12'),1.12,.06,0),
('a7','N','nar','neutral','¿Yucatán o Suiza?',6.92,8.56,w(N1[3]),1.12,.10,0),
('a8','CH','ch','chulo','Por muy poquito. Precisión suiza.',0,2.96,w('0 .24 .56 1.52 2.32'),1.18,1.42,0),
('a9','N','nar','neutral','¿Durango o Cuba?',9.08,10.6,w(N1[4]),1.12,.10,0),
('a10','CU','cu','grito','¡Oye, pero si yo soy larguísima!',0,2.26,w('0 .64 .8 .96 1.12 1.28'),1.12,1.42,-1),
('a11','DUR','dur','chulo','Larga, sí. Ancha, no.',0,2.88,w('0 .8 1.68 2.48'),1.2,.04,0),
('a12','N','nar','neutral','Y ahora, Chihuahua contra cuatro países a la vez.',11.12,14.38,w(N1[5]),1.2,.12,0),
('a13','N','nar','neutral','Suiza.',14.8,15.42,w(N1[6]),1.0,.20,0),('a14','N','nar','neutral','Bélgica.',15.6,16.36,w(N1[7]),1.0,.06,0),('a15','N','nar','neutral','Costa Rica.',16.49,17.4,w(N1[8]),1.05,.06,0),('a16','N','nar','neutral','¡El Salvador!',17.45,18.36,w(N1[9]),1.0,.06,0),
('a17','CHH','chh','risa','¿Nomás cuatro? ¡Todavía me sobra espacio!',0,3.52,w('0 .48 1.6 2.08 2.24 2.56'),1.2,.24,0),
('a18','N','nar','neutral','¿Y tu país? ¿A qué estado le gana?',18.64,20.7,w(N1[10]),1.05,.10,0)]
A={};D={};P={};M=[];t=0
for id,f,q,ca,tx,a,b,ws,v,an,db in L:
    if f not in A: A[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'vo/{f}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    i0=max(0,int((a-.05)*SR)); x=A[f][i0:int(b*SR)]; keep=np.ones(len(x),bool); e=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same')); g=np.where(np.diff((e<e.max()*10**(-32/20)).astype(int),prepend=0,append=0))[0].reshape(-1,2)
    for i,j in g:
        if i>2000 and j<len(x)-3000 and j-i>int(.13*SR): m=(i+j)//2; r=j-i-int(.10*SR); keep[m-r//2:m-r//2+r]=False
    e=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same')); ix=np.where(e>e.max()*.02)[0]; keep[:max(0,ix[0]-300)]=False; keep[ix[-1]+900:]=False; cu=np.cumsum(keep)
    y=x[keep]; sf.write('/tmp/evs3.wav',y,SR); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/evs3.wav','-af',f'highpass=f=70,atempo={v}','-ar','48000','/tmp/evs4.wav'],check=True); y=sf.read('/tmp/evs4.wav')[0]; y[:200]*=np.linspace(0,1,200); y[-900:]*=np.linspace(1,0,900); y*=.11*10**(db/20)/np.sqrt((y[np.abs(y)>.01]**2).mean()); sf.write(O+id+'.wav',y,SR)
    D[id]=round(len(y)/SR,3); k=len(tx.split()); assert k==len(ws),(id,k,len(ws)); P[id]=[round(min(D[id]-.05,max(0,cu[min(len(x)-1,max(0,int(z*SR)-i0))]/SR/v)),2) for z in ws]
    t+=an; M.append(dict(id=id,quien=q,cara=ca,antes=an,texto=tx)); print(id,q,round(t,2),D[id],P[id]); t+=D[id]+.06
json.dump(dict(msgs=M),open('src/shorts/evs_g.json','w'),ensure_ascii=False); json.dump(D,open('src/shorts/evs_dur.json','w')); json.dump(P,open('src/shorts/evs_pal.json','w')); print('FIN',round(t+.4,2))
