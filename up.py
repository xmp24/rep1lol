import sys,torch,numpy as np,cv2,os
from spandrel import ModelLoader
m=ModelLoader().load_from_file('x4.pth').model.eval(); torch.set_num_threads(os.cpu_count())
im=cv2.imread(sys.argv[1])[...,::-1]; im=cv2.resize(im,(1376,774),interpolation=cv2.INTER_AREA).astype(np.float32)/255; x=torch.from_numpy(im.copy()).permute(2,0,1)[None]; H,W=x.shape[2:]; T,P=256,16; o=np.zeros((H*4,W*4,3),np.float32)
with torch.no_grad():
    for y in range(0,H,T):
        for z in range(0,W,T):
            y0,x0,y1,x1=max(0,y-P),max(0,z-P),min(H,y+T+P),min(W,z+T+P); r=m(x[:,:,y0:y1,x0:x1]).clamp(0,1)[0].permute(1,2,0).numpy(); th,tw=min(T,H-y)*4,min(T,W-z)*4; o[y*4:y*4+th,z*4:z*4+tw]=r[(y-y0)*4:(y-y0)*4+th,(z-x0)*4:(z-x0)*4+tw]
cv2.imwrite(sys.argv[2],cv2.resize((o[...,::-1]*255).round().astype(np.uint8),(2880,1620),interpolation=cv2.INTER_AREA),[1,93])
