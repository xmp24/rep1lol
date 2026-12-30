"""vid.py r F0 F1 salida.mp4"""
import subprocess
from prueba import *
f0,f1,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{PW}x{PH}','-r','60','-i','-','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','19'),'-maxrate','28M','-bufsize','40M','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60',o],stdin=subprocess.PIPE)
for i in range(f0,f1):
    z=time.time();p.stdin.write(np.ascontiguousarray(marco_(i/60)).tobytes())
    if i%60==0:print(i,round(time.time()-z,2),flush=True)
p.stdin.close();sys.exit(p.wait())
