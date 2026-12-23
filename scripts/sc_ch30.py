# sc_ch30.py - all 3D shots after 8:00. scene name 'x' = first camera, 'x+b' = second camera
import importlib, os, numpy as np
import sc_ch as C
from k30 import REG
for q in 'abcdefg':
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), f's30{q}.py')): importlib.import_module('s30' + q)
def build(sn): S = {}; n, _, v = sn.partition('+'); REG[n](np.random.default_rng(sum(map(ord, n))), S, v or 'a'); return S
update = lambda S, sn, t: C.update(S, sn, t)
