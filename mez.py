import json,subprocess,numpy as np,soundfile as sf,re,sys
SR=48000; SX='/home/claude/claude-render/elmapahincha/buildliga/public/sfx2/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
G=json.load(open('guion.json'))['es']; F=json.load(open('fx_es.json'))['fx']; N=int(round(G['FIN']*60))*800; vo=np.zeros(N); fx=np.zeros(N)
def pon(b,x,t): i=max(0,int(t*SR)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
for l in G['I']: pon(vo,sf.read(f"vz/s{l['id']}.wav")[0],l['t'])
def golpe():
    t=np.arange(int(.55*SR))/SR; f=52+95*np.exp(-t*22); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8); r=np.random.RandomState(1).normal(size=len(t)); r=np.convolve(r,np.ones(14)/14,'same')*np.exp(-t*45)*1.1; x=x+r; x[:60]*=np.linspace(0,1,60); return x*np.minimum(1,(t[-1]-t)/.06)
for f,t,g in F: x=golpe() if f=='impact_big' else rd(SX+f); pon(fx,x/np.abs(x).max()*g,t)
# música: por ventanas de 1 s, siempre 19 dB por debajo de la voz (sin subidas)
m=rd('/mnt/user-data/outputs/music_lib/freepd/'+sys.argv[1]+'.mp3'); e=np.abs(m)>.01; m=m[np.argmax(e):]; m=m[:N].copy(); en=np.sqrt(np.convolve(m*m,np.ones(SR)/SR,'same'))+1e-4; m*=(np.median(en)/en)**.7
rv=np.sqrt((vo[np.abs(vo)>.01]**2).mean()); m*=rv*10**(-19/20)/np.sqrt((m**2).mean()); m[:240]*=np.linspace(0,1,240); m[-int(.10*SR):]*=np.linspace(1,0,int(.10*SR))
x=vo+m+fx; sf.write('/tmp/she_m.wav',np.stack([x,x],1),SR); sf.write('/tmp/she_v.wav',vo,SR)
L=lambda w:float(re.findall(r'I:\s+(-?[\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',w,'-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr)[-1])
k=-14-L('/tmp/she_m.wav')
for _ in range(3): subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/she_m.wav','-af',f'volume={k}dB,alimiter=limit=0.84:level=0','-ar','48000','mezcla.wav'],check=True); q=L('mezcla.wav'); k+=-14-q
print('LUFS',L('mezcla.wav'),'música bajo voz',round(20*np.log10(np.sqrt((m**2).mean())/rv),1),'música 1er s',round(20*np.log10(np.sqrt((m[:SR]**2).mean())/rv),1),'máx por s',round(max(20*np.log10(np.sqrt((m[i*SR:(i+1)*SR]**2).mean())/rv) for i in range(N//SR)),1),'pico fx',np.abs(fx).max().round(2),'pico voz',np.abs(vo).max().round(2))
