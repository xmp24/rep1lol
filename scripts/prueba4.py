# prueba4.py OUT.jpg id... (3 fotogramas pequeños de cada plano)
import sys, os, json, time, traceback, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = ['/home/claude/sim/bl', HERE]; T = '/dev/shm/sim4/t/'; os.makedirs(T, exist_ok=True)
if sys.argv[1] != '-1':
    for s in sys.argv[2:]: subprocess.run(['nice', '-n', '5', sys.executable, __file__, '-1', s])
    subprocess.run(['python3', '-c', f"import cv2,numpy as np,os;I=[cv2.imread('{T}'+s+'.jpg') for s in {sys.argv[2:]!r} if os.path.exists('{T}'+s+'.jpg')];cv2.imwrite('{sys.argv[1]}',np.vstack(I),[1,86])"]); sys.exit()
s = sys.argv[2]; W = int(os.environ.get('W', 480))
import bpy, argparse, importlib, render as R0, lib
import guion as GU
RR = {k: q for v in GU.V for k, q, _ in GU.rows(v)}; mod, sn = RR[s].split(':'); DU = json.load(open(HERE + '/../voz/dur.json')) if os.path.exists(HERE + '/../voz/dur.json') else {}; D = DU.get(s, [8.])[0] + .2
try:
    bpy.ops.wm.read_factory_settings(use_empty=True); t0 = time.time(); m = importlib.import_module('s4map' if mod == 'm' else 'sets4'); sn = s if mod == 'm' else sn; lib.Spl.CK = 1. if mod == 'm' else 10. / (D + .1); S = m.build(sn); R0.setup(argparse.Namespace(w=W, spp=5, engine='CYCLES', scale=100, device='CPU', optixdn=False)); b = time.time() - t0; P = []
    for i, q in enumerate((.03, .5, .97)): m.update(S, sn, D * q, D); p = f'{T}_{s}_{i}.png'; bpy.context.scene.render.filepath = p; bpy.ops.render.render(write_still=True); P.append(p)
    subprocess.run(['python3', '-c', f"import cv2,numpy as np;I=[cv2.imread(p) for p in {P!r}];cv2.putText(I[0],'{s} {sn}',(6,22),0,.6,(0,255,255),2);cv2.imwrite('{T}{s}.jpg',np.hstack(I),[1,90])"]); [os.remove(p) for p in P]; print('OK', s, sn, f'build {b:.0f}s total {time.time() - t0:.0f}s', flush=True)
except Exception: print('ERR', s, sn, ''.join(traceback.format_exc().splitlines(True)[-4:]), flush=True)
