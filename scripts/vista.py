# vista.py FINALN.py V NAME n mixNb idioma : copia ligera (~380 MB) del video entero para verlo; f/NAME_vista.mp4
import sys, os, json, re, subprocess as sp
fn, V, NAME, n, mx, lg = sys.argv[1:7]; H = os.path.dirname(os.path.abspath(__file__)); U = os.environ['URL']; run = lambda *a: sp.run(a, check=True); seg = re.search(r"refs/heads/(\w+seg)-\{V\}", open(f'{H}/{fn}').read())[1]
SH = json.load(open(H + '/shots4.json')); ids = [k for _, k in json.load(open(H + '/voz4.json'))['v'][V]]; os.makedirs('sg', exist_ok=True); os.makedirs('f', exist_ok=True)
for i in range(int(n)): d = f'g{i}'; run('git', 'init', '-q', d); run('git', '-C', d, 'fetch', '-q', '--depth', '1', U, f'refs/heads/{seg}-{V}-{i}'); run('git', '-C', d, 'checkout', '-q', 'FETCH_HEAD'); [os.replace(f'{d}/{f}', f'sg/{f}') for f in os.listdir(d) if f.endswith('.mp4')]
T = [(k, i) for k in ids for i in range(max(1, round((SH[k][3] - SH[k][2]) / 150)))]; open('l.txt', 'w').writelines(f"file 'sg/{k}.{i:02d}.mp4'\n" for k, i in T); run(sys.executable, H + '/saca2.py', mx, lg, 'v.m4a', '160'); D = SH[ids[-1]][3] / 60; br = int(3.0e9 / D - 170e3)
run('ffmpeg', '-v', 'error', '-y', '-fflags', '+genpts', '-f', 'concat', '-safe', '0', '-i', 'l.txt', '-i', 'v.m4a', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'faster', '-b:v', str(br), '-maxrate', str(2 * br), '-bufsize', str(4 * br), '-c:a', 'copy', '-movflags', '+faststart', f'f/{NAME}_vista.mp4')
print('vista MB', os.path.getsize(f'f/{NAME}_vista.mp4') >> 20)
