# borr.py script.py a b salida.mp4 : borrador 720p30 con N procesos que comparten texturas (fork)
import sys,os,subprocess,time
os.environ.setdefault('RES','720');os.environ.setdefault('SS','2');NP=int(os.environ.get('NP','4'));os.environ['OMP_NUM_THREADS']=os.environ.get('OMP','1')
s,a,b,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];PASO=int(os.environ.get('PASO','2'));sys.path.insert(0,os.getcwd());t0=time.time()
import importlib;import cv2;cv2.setNumThreads(int(os.environ.get('OMP','1')));M=importlib.import_module(s[:-3]);W,H=M.W,M.H;print('carga',round(time.time()-t0,1),W,H,flush=True)
F=[f for f in range(a,b) if f%PASO==0];n=len(F);R=[F[n*i//NP:n*(i+1)//NP] for i in range(NP)];K=[]
for i,r in enumerate(R):
    p=os.fork()
    if p==0:
        try:
            x=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(60//PASO),'-i','-','-c:v','libx264','-preset',os.environ.get('PRE','veryfast'),'-crf',os.environ.get('CRF','20'),'-threads','1','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',f'_p{i}.mp4'],stdin=subprocess.PIPE)
            for f in r: x.stdin.write(M.cuadro(f/60).tobytes())
            x.stdin.close();os._exit(x.wait())
        except BaseException as e:
            import traceback;traceback.print_exc();os._exit(3)
    K.append(p)
e=[os.waitpid(p,0)[1] for p in K]
if any(e): sys.exit('fallo '+str(e))
open('_l.txt','w').write(''.join(f'file _p{i}.mp4\n' for i in range(NP) if R[i]));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','_l.txt','-c','copy',o],check=True);print('listo',n,'cuadros en',round(time.time()-t0,1),'s ·',round((time.time()-t0)/n,2),flush=True)
