"""render.py v f0 f1 out : frames with all cores -> one near-lossless-order mp4 chunk"""
import sys,os,subprocess
sys.path.insert(0,'/home/claude/m3/src')
v,f0,f1,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
if len(sys.argv)>5:
    import film; F=film.Film(v); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv',o],stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(F.frame(f/60).tobytes())
    p.stdin.close(); sys.exit(p.wait())
n=os.cpu_count(); e=[f0+(f1-f0)*i//n for i in range(n+1)]; P=[subprocess.Popen([sys.executable,__file__,v,str(e[i]),str(e[i+1]),f'/tmp/p{i}.mp4','x'],env={**os.environ,'NUMBA_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}) for i in range(n)]
assert all([p.wait()==0 for p in P])
open('/tmp/l.txt','w').write(''.join(f"file '/tmp/p{i}.mp4'\n" for i in range(n)))
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/l.txt','-c:v','libx264','-preset','slow','-crf',os.environ.get('CRF','21'),'-maxrate','14M','-bufsize','20M','-g','120','-bf','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-x264-params','aq-mode=3',o])
