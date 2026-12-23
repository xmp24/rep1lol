# un Short entero en una máquina: render en trozos -> 2 pasadas -> mezcla (y pistas de idioma) -> QA -> listo/
import json,os,subprocess,sys,glob
it=json.loads(os.environ['IT']);ID,SN,F=it['id'],it['sn'],int(it['frames']);MODE=os.environ['MODE'];os.makedirs('listo',exist_ok=True);R=os.getcwd()
run=lambda *a,**k:subprocess.run(a,check=True,**k)
if SN[:3]=='s3_' and MODE!='audio': run(sys.executable,'-m','pip','install','-q','numpy','pillow');run(sys.executable,'ci/mapas_ci.py',SN[3:5],'build/public/shorts/m3/'+SN[3:5])
if MODE=='fotos':
    os.makedirs('fo',exist_ok=True)
    for x in it['t'].split(','): run('npx','remotion','still','build',f'Short{ID}',f'fo/{ID}_{round(float(x)*100):05d}.jpeg','--image-format=jpeg','--scale=0.4',f'--frame={min(F-1,round(float(x)*60))}','--log=error')
    from PIL import Image,ImageDraw
    fs=sorted(glob.glob('fo/*.jpeg'));c=min(8,len(fs));h=Image.new('RGB',(270*c,480*-(-len(fs)//c)));d=ImageDraw.Draw(h)
    for i,f in enumerate(fs): h.paste(Image.open(f).resize((270,480)),(i%c*270,i//c*480));d.text((i%c*270+6,i//c*480+4),str(int(f[-10:-5])/100),fill='#fff',stroke_width=2,stroke_fill='#000')
    h.save(f'listo/{ID}.jpg',quality=85);sys.exit()
env={**os.environ,'W130':R}
idiomas=sorted(os.path.basename(p) for p in glob.glob(f'public/shorts/{SN}/dob_*'))
def mezcla(lng=''): return json.loads(run(sys.executable,'ci/mezcla.py',SN,str(F),lng,env=env,capture_output=True,text=True).stdout.strip().splitlines()[-1])
r={'id':ID,'mix':mezcla()}
for d in idiomas: l=d[4:];r['mix_'+l]=mezcla(l);run('ffmpeg','-v','error','-y','-i',f'mix/{SN}_{l}.wav','-c:a','aac','-b:a','192k','-ar','48000',f'listo/{SN}_{l}.m4a')
if idiomas:
    try:
        run('pip','install','-q','faster-whisper');import numpy as np;from faster_whisper import WhisperModel
        au=lambda p:np.frombuffer(run('ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-',capture_output=True).stdout,np.float32)
        wm=WhisperModel('small',device='cpu',compute_type='int8');r['asr']={d[4:]:{os.path.basename(p)[:-4]:''.join(x.text for x in wm.transcribe(au(p),language=d[4:],beam_size=5)[0]) for p in sorted(glob.glob(f'public/shorts/{SN}/{d}/*.wav'))} for d in idiomas}
    except Exception as e: r['asr_error']=repr(e)
if MODE=='video':
    fs=[]
    for p in range(0,F,150):
        q=min(F-1,p+149);f=f'p{p:06d}.mp4'
        for t in range(3):
            if subprocess.run(['npx','remotion','render','build',f'Short{ID}',f,f'--frames={p}-{q}','--muted','--concurrency=4','--crf=16','--x264-preset=veryfast','--jpeg-quality=92','--log=error']).returncode==0:
                n=int(run('ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f,capture_output=True,text=True).stdout.strip().strip(','))
                if n==q-p+1: break
        else: sys.exit(f'falla {p}')
        fs.append(f);print('trozo',p,q,flush=True)
    open('l.txt','w').write(''.join(f"file '{f}'\n" for f in fs));run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','l.txt','-c','copy','seg.mp4')
    x=['-c:v','libx264','-preset','medium','-pix_fmt','yuv420p','-b:v','12000k','-passlogfile','p2']
    run('ffmpeg','-v','error','-y','-i','seg.mp4',*x,'-pass','1','-an','-f','mp4','/dev/null');o=f'listo/{SN}.mp4'
    run('ffmpeg','-v','error','-y','-i','seg.mp4','-i',f'mix/{SN}.wav','-map','0:v','-map','1:a',*x,'-maxrate','24000k','-bufsize','48000k','-pass','2','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',o)
    r['qa']=json.loads(run(sys.executable,'ci/qa.py',o,str(F),capture_output=True,text=True).stdout)
    fr=[a.split(',')[0] for a in run('ffprobe','-v','error','-select_streams','v','-show_entries','frame=pts_time','-of','csv=p=0',o,capture_output=True,text=True).stdout.split()];p=[round(float(a)*60) for a in fr if a not in('','N/A')];r['pts_fuera']=sum(b-a!=1 for a,b in zip(p,p[1:]));r['pts_n']=len(p)
    d=F/60;run('ffmpeg','-v','error','-y','-i',o,'-vf',f'fps={24/d:.4f},scale=260:-1,tile=8x3','-frames:v','1',f'listo/{SN}_hoja.jpg')
json.dump(r,open(f'listo/{SN}.json','w'),ensure_ascii=False);print(json.dumps(r))
