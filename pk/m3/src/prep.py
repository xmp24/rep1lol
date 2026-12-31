"""bakes textures: global colour 10800x5400, regional HD patches (colour+height), all equirect lon/lat"""
import numpy as np,cv2,os,sys
os.environ['OPENCV_IO_MAX_IMAGE_PIXELS']=str(2**40)
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
R='/home/claude/nvkelso/natural-earth-raster/10m_rasters/'
D='/home/claude/m3/data/'
def rd(n): return np.asarray(Image.open(f'{R}{n}/{n}.tif'))
if __name__=='__main__':
    g=rd('GRAY_HR_SR'); print(g.shape,g.dtype,np.percentile(g[::50,::50],[1,50,99])); np.save(D+'gray.npy',g if g.ndim==2 else g[...,0]); del g
    h=rd('HYP_HR_SR_OB_DR'); print(h.shape); np.save(D+'hyp.npy',h[...,2::-1]); 
    s=h[::8,::8,2::-1]; cv2.imwrite('/home/claude/m3/work/hyp.jpg',s[:, :]); del h
    n=rd('NE2_HR_LC_SR'); np.save(D+'ne2.npy',n[...,2::-1]); cv2.imwrite('/home/claude/m3/work/ne2.jpg',n[::8,::8,2::-1])
