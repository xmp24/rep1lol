# render4.py --shot ID [--part i/n] --out DIR | --check ID --part i/n --out DIR | --rate ID | --test ID --n 2 --w 1920 --spp 5 --out DIR
import sys, os, time, argparse, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); SH = json.load(open(HERE + '/shots4.json'))
p = argparse.ArgumentParser(); [p.add_argument('--' + a) for a in ('shot', 'check', 'rate', 'test')]; p.add_argument('--out'); p.add_argument('--part', default='0/1'); p.add_argument('--w', type=int, default=1920); p.add_argument('--spp', type=int, default=int(os.environ.get('SPP', 5))); p.add_argument('--n', type=int, default=2); p.add_argument('--device', default='CPU'); a = p.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
k = a.shot or a.check or a.rate or a.test; m, sn, f0, f1, D, st = SH[k]
if a.rate: print(60 // st); sys.exit()
N = f1 - f0; L = list(range(0, N + (1 if st == 2 else 0), st)); i, n = map(int, a.part.split('/')); L = L[len(L) * i // n:len(L) * (i + 1) // n]; L = [round((N - 1) * (j + .1) / max(1, a.n - .8)) for j in range(a.n)] if a.test else L; name = lambda f: os.path.join(os.path.abspath(a.out), f'{k}_{f:05d}.png'); ok = lambda f: os.path.exists(name(f)) and os.path.getsize(name(f)) > 5000
if a.check: x = [f for f in L if not ok(f)]; print('CHECK', k, a.part, len(L), 'faltan', len(x)); sys.exit(1 if x else 0)
import bpy, importlib, render as R0, lib
L = [f for f in L if not ok(f)]; bpy.ops.wm.read_factory_settings(use_empty=True); t0 = time.time(); lib.Spl.CK = 1. if m == 'm' else 10. / (D + .1); M = importlib.import_module('s7map' if m == 'm' else 'sets7'); S = M.build(sn); a.engine, a.scale, a.optixdn = 'CYCLES', 100, False; R0.setup(a); r = bpy.context.scene.render; r.image_settings.compression = 0
if os.environ.get('RAPIDO'): c = bpy.context.scene.cycles; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'
print(f'BUILD {k} {time.time() - t0:.1f}s', flush=True); os.makedirs(a.out, exist_ok=True)
for f in L: t1 = time.time(); M.update(S, sn, f / 60, D); t2 = time.time(); r.filepath = name(f)[:-4] + '.part.png'; bpy.ops.render.render(write_still=True); os.replace(r.filepath, name(f)); print(f'FRAME {k} {f} upd {t2 - t1:.2f} tot {time.time() - t1:.2f}', flush=True)
