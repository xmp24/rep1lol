"""est.py : rehace el barrido de estrellas en los trozos f/ hechos antes del arreglo → g/ (el resto, enlace)"""
import json,glob,os,subprocess,cv2,numpy as np,re
T=json.load(open('tl.json')); W,H=1920,1080; ss=lambda u:(lambda x:x*x*(3-2*x))(min(1,max(0,u)))
NUE=set()
for l in ('q3','q1','p5','p6','q2','q3','q4'):
    try: NUE|={int(re.search(r'fr r (\d+) ',j['x'])[1]) for j in json.load(open(f'/tmp/us/l_{l}.json'))}
    except FileNotFoundError: pass
os.makedirs('g',exist_ok=True); YY,XX=np.mgrid[0:H,0:W].astype(np.float32); D=XX+(YY-H/2)*.38
sx,sy=(XX%170)-85,((YY+85*((XX//170)%2))%170)-85; an=np.arctan2(sy,sx); rr=np.hypot(sx,sy); w_=(an+1.570796)%1.256637; w_=np.minimum(w_,1.256637-w_); ES=rr*(np.cos(w_)*9.1108+np.sin(w_)*25.4603)<346.21
CO=[(s['t0'],1) for s in T[1:]]+[(s['t1'],0) for s in T]
def barrido(t):
    for c,e in CO:
        u=(t-c)/.36 if e else (t-c+.36)/.36
        if 0<=u<1: return -500+(W+1000)*ss(u),e
for f in sorted(glob.glob('f/*.mp4')):
    n=int(os.path.basename(f)[:6]); o='g/'+os.path.basename(f)
    c=cv2.VideoCapture(f); N=int(c.get(7))
    if os.path.exists(o) and os.path.getmtime(o)>=os.path.getmtime(f) and int(cv2.VideoCapture(o).get(7))==N: continue
    if os.path.lexists(o): os.remove(o)
    if n in NUE or not any(barrido((n+q)/30) for q in range(N)): os.link(f,o); continue
    P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-g','60','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000',o],stdin=subprocess.PIPE)
    d=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf','scale=in_color_matrix=bt709','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE); q=0
    while True:
        b=d.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        I=np.frombuffer(b,np.uint8).reshape(H,W,3); r=barrido((n+q)/30)
        if r:
            x,e=r; I=I.copy(); M=((D<x) if not e else (D>x))&(np.abs(D-x)>=232); I[M]=(120,56,33); I[M&ES&(np.abs(D-x)>=260)]=255
        P.stdin.write(I.tobytes()); q+=1
    P.stdin.close(); assert P.wait()==0; print(o,q,N,flush=True); assert q==N
