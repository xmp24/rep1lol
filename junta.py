"""junta.py fin_segundos salida.mp4 : une g/ sin recodificar y pone el audio; comprueba continuidad"""
import sys,glob,os,subprocess,json,cv2
F=sorted(glob.glob('g/*.mp4')); fin=round(float(sys.argv[1])*30); n=0; L=[]
for f in F:
    a=int(os.path.basename(f)[:6]); 
    if a>=fin: break
    if a!=n: print('HUECO',n,a)
    c=cv2.VideoCapture(f); n=a+int(c.get(7)); L.append(f)
print('hasta',n,n/30); open('lista.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in L))
if n>=fin and 'solo' not in sys.argv: subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','lista.txt','-i','mix.flac','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-t',str(fin/30),'-movflags','+faststart',sys.argv[2]],check=True)
