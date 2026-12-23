# render30.py of the PC packages of sim4 (same arguments as the India workshop): --shot ID --out DIR --w --spp --step --part i/n [--device GPU] [--frames a,b]
import sys, os, time, argparse, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, importlib, render as R0, lib
def main(av):
    p = argparse.ArgumentParser(); p.add_argument('--shot', required=True); p.add_argument('--out', required=True); p.add_argument('--frames'); p.add_argument('--w', type=int, default=1920); p.add_argument('--spp', type=int, default=8); p.add_argument('--step', type=int, default=2); p.add_argument('--device', default='GPU'); p.add_argument('--part', default='0/1'); a = p.parse_args(av); a.engine, a.scale, a.optixdn = 'CYCLES', 100, False; k = a.shot
    m, sn, f0, f1, D, st = json.load(open(os.path.join(HERE, 'shots30.json')))[k]; N = f1 - f0; os.makedirs(a.out, exist_ok=True); L = [int(x) for x in a.frames.split(',')] if a.frames else list(range(0, N + (1 if a.step == 2 else 0), a.step)); name = lambda f: os.path.join(os.path.abspath(a.out), f'{k}_{f:06d}.png'); ok = lambda f: os.path.exists(name(f)) and os.path.getsize(name(f)) > 5000; i, n = map(int, a.part.split('/')); L = [f for f in L[len(L) * i // n:len(L) * (i + 1) // n] if not ok(f)]
    if not L: return
    bpy.ops.wm.read_factory_settings(use_empty=True); lib.Spl.CK = 1. if m == 'm' else 10. / (D + .1); M = importlib.import_module('s4map' if m == 'm' else 'sets4'); S = M.build(sn); R0.setup(a); r = bpy.context.scene.render; r.image_settings.compression = 0; print('BUILD', k, flush=True)
    for f in L: t = time.time(); M.update(S, sn, f / 60, D); r.filepath = name(f)[:-4] + '.part.png'; bpy.ops.render.render(write_still=True); os.replace(r.filepath, name(f)); print(f'FRAME {k} {f} {time.time() - t:.2f}', flush=True)
if __name__ == '__main__': main(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
