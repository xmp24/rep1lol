import sys,subprocess,numpy as np
for n in sys.argv[1:]:
    F=f'/home/claude/p120/out/mov{n}.mp4';w,h=96,170
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-vf',f'scale={w}:{h},format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w).astype(np.float32)
    d=np.abs(np.diff(x,axis=0)).mean((1,2));med=np.array([np.median(d[max(0,i-3):i+4]) for i in range(len(d))])
    z=d<.05;run=mx=0
    for q in z: run=run+1 if q else 0;mx=max(mx,run)
    print(n,'frames',len(x),'negros',int((x.mean((1,2))<12).sum()),'congelado',round(mx/60,2),'dup',int(((d<.25*med)&(med>.6)).sum()),'mov',round(float(d.mean()),2),'saltos',[(round((i+1)/60,2),round(float(d[i]),1),round(float(med[i]),1)) for i in np.argsort(-(d-med))[:8]])
    subprocess.run(['ffmpeg','-v','error','-y','-i',F,'-vf','fps=2,scale=150:-1,tile=15x4','-frames:v','1',f'/home/claude/p120/out/mov{n}.jpg'])
