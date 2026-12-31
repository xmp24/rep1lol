import cv2,numpy as np,onnxruntime as ort,sys,glob,os
I='/home/claude/m3/img/'
def run(fs):
    s=ort.InferenceSession('/home/claude/m3/data/model-f6b98070.onnx',providers=['CPUExecutionProvider']); n=s.get_inputs()[0].name
    for f in fs:
        o=f[:-4]+'_d.png'
        if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f): continue
        im=cv2.imread(f); a=cv2.cvtColor(im,4).astype(np.float32)/255; a=cv2.resize(a,(384,384),interpolation=3); a=(a-[.485,.456,.406])/[.229,.224,.225]; d=s.run(None,{n:a.transpose(2,0,1)[None].astype(np.float32)})[0].squeeze()
        lo,hi=np.percentile(d,[1,99]); d=np.clip((d-lo)/(hi-lo),0,1).astype(np.float32); d=cv2.resize(d,(960,540),interpolation=cv2.INTER_CUBIC)
        g=cv2.cvtColor(cv2.resize(im,(960,540),interpolation=3),6).astype(np.float32)/255   # guided filter: depth follows the drawing
        b=lambda q,r=9:cv2.blur(q,(2*r+1,2*r+1)); m,p=b(g),b(d); A=(b(g*d)-m*p)/(b(g*g)-m*m+2e-3); q=np.clip(b(A)*g+b(p-A*m),0,1); cv2.imwrite(o,(cv2.GaussianBlur(cv2.dilate(q.astype(np.float32),cv2.getStructuringElement(2,(25,25))),(0,0),15)*255).astype(np.uint8))
if __name__=='__main__': run(sys.argv[1:] or [f for f in sorted(glob.glob(I+'*.jpg'))])
