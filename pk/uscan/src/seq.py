"""fractional frames of the 3D sequences: optical-flow in-betweens, so slowed shots stay fluid"""
import cv2,numpy as np
from functools import lru_cache
@lru_cache(3)
def rd(p): return cv2.imread(p)
@lru_cache(2)
def flow(a,b):
    A,B=[cv2.cvtColor(cv2.resize(rd(x),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),6) for x in(a,b)]; d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); h,w=rd(a).shape[:2]
    return [cv2.resize(d.calc(p,q,None),(w,h),interpolation=cv2.INTER_LINEAR)*2 for p,q in((A,B),(B,A))]
def frame(pat,x,n):
    x=min(max(x,0),n-1); i=min(int(x),n-2); u=x-i; a,b=pat%i,pat%(i+1)
    if u<.04: return rd(a).copy()
    if u>.96: return rd(b).copy()
    fa,fb=flow(a,b); h,w=fa.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    P=cv2.remap(rd(a),X-u*fa[...,0],Y-u*fa[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); Q=cv2.remap(rd(b),X-(1-u)*fb[...,0],Y-(1-u)*fb[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(P,1-u,Q,u,0)
