# saca2.py mixNb idioma destino.m4a [kbps] : mezcla + AAC corrigiendo picos reales (<= -1,5 dBTP). Version de muslib2/saca.py para GitHub
import sys,os,subprocess,numpy as np,soundfile as sf
m,l,dst=sys.argv[1:4]; K=sys.argv[4] if len(sys.argv)>4 else '256'; H0=os.path.dirname(os.path.abspath(__file__)); w=f'sac_{l}.wav'; o=f'sac_{l}.m4a'
print(subprocess.run([sys.executable,f'{H0}/{m}.py',l,os.path.abspath(w)],capture_output=True,text=True,check=True).stdout.strip(),flush=True)
enc=lambda: subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',w,'-c:a','aac','-b:a',K+'k','-ar','48000','-movflags','+faststart',o],check=True)
enc()
for it in range(6):
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',o,'-ar','192000','-f','f32le','-'],stdout=subprocess.PIPE); pos=0; H=[]
    while (b:=p.stdout.read(192000*8*20)):
        y=np.abs(np.frombuffer(b,np.float32).reshape(-1,2)).max(1); H+=[((pos+int(k))//4,float(y[k])) for k in np.where(y>10**(-1.6/20))[0]]; pos+=len(y)
    print(l,'pasada',it,'picos',len(H),flush=True)
    if not H: break
    x,sr=sf.read(w,dtype='float32'); G=np.ones(len(x),np.float32)
    for s,v in H: a,b=max(0,s-480),min(len(x),s+481); G[a:b]=np.minimum(G[a:b],1-(1-10**(-2/20)/v)*np.hanning(b-a)**.5)
    sf.write(w,x*G[:,None],sr,subtype='PCM_16'); enc()
else: print(l,'QUEDAN PICOS')
os.replace(o,dst); os.remove(w); print(l,'ok',flush=True)
