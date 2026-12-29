"""une2.py: intro (i/) + tramos del EDL (f/), copia lo entero y recodifica solo los trozos con corte → lista2.txt"""
import json,glob,os,subprocess,cv2
nf=lambda f:int(cv2.VideoCapture(f).get(7))
I=sorted(glob.glob('i/i*.mp4')); n=0; L=[]
for f in I:
    a=int(f[3:8]); assert a==n,('intro hueco',n,a); n+=nf(f); L.append(f)
assert n==721,n
E=json.load(open('edl.json')); F=sorted(glob.glob('f/*.mp4')); tot=721
for f in F:
    a=int(f[2:8]); b=a+nf(f)
    for p,q,_ in E['edl']:
        x,y=max(a,p),min(b,q)
        if x>=y: continue
        if (x,y)==(a,b): L.append(f)
        else:
            o=f'f2/{x:06d}.mp4'
            if not os.path.exists(o) or nf(o)!=y-x: subprocess.run(['nice','ffmpeg','-v','error','-y','-i',f,'-vf',f'trim=start_frame={x-a}:end_frame={y-a},setpts=PTS-STARTPTS','-an','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-g','60','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000',o],check=True)
            assert nf(o)==y-x,(o,nf(o),y-x); L.append(o)
        tot+=y-x
print('fotogramas',tot,E['tot'],len(L)); assert tot==E['tot']
open('lista2.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in L))
