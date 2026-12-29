import json,numpy as np,subprocess
Q=json.load(open('voz/cortes.json'))
_a={}
def UM(e,d): return max(.0012,min(.004,np.percentile(e,10)*2.5+.0006))
def aud(k):
    if k not in _a: _a[k]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{k}.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    return _a[k]
def segs(k,a,b,g=.16):
    x=aud(k)[int(a*48000):int(b*48000)]; h=480; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h).astype(float)**2).mean(1)); on=e>UM(e,b-a); R=[]
    for i in np.where(on)[0]:
        if R and i-R[-1][1]<=g*100: R[-1][1]=i
        else: R.append([i,i])
    return [(round(a+p/100,2),round(a+(q+1)/100,2)) for p,q in R if q-p>3]
