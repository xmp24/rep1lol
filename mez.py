# mez.py C musica salida
import sys,json,subprocess,numpy as np,soundfile as sf,re,glob,os
C,MUS,OUT=sys.argv[1:4]; SR=48000; SX='/home/claude/claude-render/elmapahincha/buildliga/public/sfx2/'; SF='/mnt/user-data/outputs/61_nobody_picked/v4/audio/sfx/'; os.makedirs('/tmp/shp',exist_ok=True)
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
if C=='po': G=json.load(open('../dbser2/guion.json'))['po']; FIN=G['FIN']; I=[((f'/home/claude/cor/s_po{l["id"]}.wav' if l['id']<10 else f'w/po{l["id"]-10}.wav'),l['t']) for l in G['I']]; F=json.load(open('../dbser2/fx_po.json'))['fx']
else: q=json.load(open(f'fx_{C}.json')); FIN=q['FIN']; F=q['SFX']; I=[(f'w/{C}{i}.wav',t) for i,t in enumerate(q['T'])]
n=int(round(FIN*60)); N=int(n/60*SR); vo=np.zeros(N); fx=np.zeros(N)
def pon(b,x,t): i=max(0,int(t*SR)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x
for f,t in I: x=sf.read(f)[0]; x=x*.11/np.sqrt((x[np.abs(x)>.01]**2).mean()); pon(vo,x,t)
falta=set()
for f,t,g in F:
    p=SX+f if os.path.exists(SX+f) else SF+f+'.flac' if os.path.exists(SF+f+'.flac') else None
    if not p: falta.add(f); continue
    x=rd(p); x=x[:int(2.6*SR)]; x[-2400:]*=np.linspace(1,0,min(2400,len(x))) if len(x)>2400 else 1; pon(fx,x/np.abs(x).max()*g,t)
m=rd(MUS); m=np.tile(m,int(np.ceil((N+5*SR)/len(m))))[:N]; m*=.11*10**(-18.5/20)/np.sqrt((m**2).mean()); m[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR)); pk=np.abs(fx).max(); fx=fx*min(1,.5/pk) if pk>.5 and 0 else np.tanh(fx/.6)*.6; x=vo+m+fx; w=f'/tmp/shp/{C}.wav'; sf.write(w,np.stack([x,x],1),SR)
l=float(re.findall(r'I:\s+(-?[\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',w,'-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr)[-1])
k=len(glob.glob(f'tz_{C}/*.mp4')); open(f'/tmp/shp/{C}.txt','w').write(''.join(f'file {os.getcwd()}/tz_{C}/{i}.mp4\n' for i in range(k)))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'/tmp/shp/{C}.txt','-i',w,'-map','0:v','-map','1:a','-af',f'volume={-14-l}dB,aresample=192000,alimiter=limit=0.84:level=0,aresample=48000','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',OUT],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',OUT,'-vf','blackdetect=d=0.1,freezedetect=n=-60dB:d=0.6','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print(C,n,subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets,width,height,duration','-of','csv=p=0',OUT],capture_output=True,text=True).stdout.strip(),[a for a in re.findall(r'(black_start:\S+|freeze_start: \S+|I:\s+-\S+|Peak:\s+\S+)',r)][-6:],'faltan',falta)
