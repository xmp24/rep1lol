import subprocess as S,numpy as np
SR=48000
def pieza(f,a,b,k):
    a=max(0,a-.03);b+=.05
    o=S.run(['ffmpeg','-v','error','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',f'tts/{f}.mp3','-af',f'highpass=75,atempo={k:.4f}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    y=np.frombuffer(o,np.float32).copy();n=int(.008*SR);y[:n]*=np.linspace(0,1,n);y[-n*3:]*=np.linspace(1,0,n*3);return y
def nivel(y):
    import pyloudnorm as pn
    z=np.concatenate([y,y,y,y]);l=pn.Meter(SR,block_size=.2).integrated_loudness(z);return y*10**((-18-l)/20)
