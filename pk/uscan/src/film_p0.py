import json,numpy as np
from scipy.interpolate import PchipInterpolator
from core import *
import film_a,film_b,post
_q=np.array(json.load(open(ROOT+'/audio/remap.json'))); told=PchipInterpolator(_q[:,0],_q[:,1])
def old(T): return float(np.clip(told(T),0,64.18))
def render(T):
    t=old(T); return post.post(t,(film_a if t<25.2 else film_b).render(t))
def cam(T):
    t=old(T); return (film_a if t<25.2 else film_b).cam(t)
