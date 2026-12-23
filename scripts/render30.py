# render30.py --shot n01 --out DIR [--w 1920 --spp 8 --step 2 --device GPU --frames a,b,c] - fotogramas pares (30 fps) de un plano de timeline30; se salta los ya hechos
import sys, os, time, argparse, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bpy, importlib, render as R0
def main(av):
    p = argparse.ArgumentParser(); p.add_argument('--shot', required=True); p.add_argument('--out', required=True); p.add_argument('--frames'); p.add_argument('--w', type=int, default=1920); p.add_argument('--spp', type=int, default=8); p.add_argument('--step', type=int, default=2); p.add_argument('--device', default='GPU'); p.add_argument('--part', default='0/1'); a = p.parse_args(av); a.engine, a.scale, a.optixdn = 'CYCLES', 100, False
    mod, sn, f0, f1, off, k, ck = json.load(open(os.path.join(HERE, 'shots30.json')))[a.shot]; os.makedirs(a.out, exist_ok=True); L = [int(x) for x in a.frames.split(',')] if a.frames else list(range(f0, f1 + (1 if a.step == 2 else 0), a.step)); name = lambda f: os.path.join(os.path.abspath(a.out), f'{a.shot}_{f:06d}.png'); ok = lambda f: os.path.exists(name(f)) and os.path.getsize(name(f)) > 5000
    i, n = map(int, a.part.split('/')); L = L[len(L) * i // n:len(L) * (i + 1) // n]; L = [f for f in L if not ok(f)]
    if not L: return
    bpy.ops.wm.read_factory_settings(use_empty=True); t0 = time.time(); import lib; lib.Spl.CK = ck; m = importlib.import_module(mod); S = m.build(sn); R0.setup(a); r = bpy.context.scene.render; r.image_settings.compression = 0; print(f'BUILD {a.shot} {time.time() - t0:.1f}s', flush=True)
    for f in L:
        t1 = time.time(); m.update(S, sn, (f / 60 - off) * k); t2 = time.time(); r.filepath = name(f)[:-4] + '.part.png'; bpy.ops.render.render(write_still=True); os.replace(r.filepath, name(f)); print(f'FRAME {a.shot} {f} upd {t2 - t1:.2f} tot {time.time() - t1:.2f}', flush=True)
if __name__ == '__main__': main(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
