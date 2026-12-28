# fot.py script t1 t2... : fotos -> s.mp4 (1 cuadro por foto) + tiempos
import sys,os,time,subprocess,importlib,cv2
sys.path.insert(0,os.getcwd());M=importlib.import_module(sys.argv[1][:-3]);T=[float(x) for x in sys.argv[2:]];NP=4;K=[]
for i in range(NP):
    p=os.fork()
    if p==0:
        try:
            for j,t in enumerate(T):
                if j%NP==i: z=time.time();cv2.imwrite(f'_f{j:03d}.jpg',M.cuadro(t),[1,93]);print(t,round(time.time()-z,2),flush=True)
            os._exit(0)
        except BaseException:
            import traceback;traceback.print_exc();os._exit(3)
    K.append(p)
if any([os.waitpid(p,0)[1] for p in K]): sys.exit('fallo')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','1','-i','_f%03d.jpg','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','s.mp4'],check=True)
