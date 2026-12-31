"""sync.py "message": copies sources, converts 3D frames to JPEG, commits and pushes (job.json ready)"""
import os,sys,shutil,glob,subprocess,cv2
S='/home/claude/uscan';D='/home/claude/ghw/uscan'; os.makedirs(D+'/work',exist_ok=True); os.makedirs(D+'/audio',exist_ok=True)
ig=shutil.ignore_patterns('__pycache__','*.tmp*')
for d in ('src','scenes','assets'): shutil.rmtree(f'{D}/{d}',ignore_errors=True); shutil.copytree(f'{S}/{d}',f'{D}/{d}',ignore=ig)
for f in ('pack.py','par.py','audio/remap.json','audio/remap3.json'): shutil.copy(f'{S}/{f}',f'{D}/{f}')
shutil.rmtree(D+'/work/pk',ignore_errors=True); shutil.copytree(S+'/work/pk',D+'/work/pk')
for n in ('wh','train','fleet'):
    P=sorted(glob.glob(f'{S}/work/{n}/f_*.png'))
    if P: os.makedirs(f'{D}/work/{n}',exist_ok=True)
    for p in P:
        o=f'{D}/work/{n}/'+os.path.basename(p)[:-4]+'.jpg'
        if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(p): cv2.imwrite(o,cv2.imread(p),[1,96])
g=lambda *a:subprocess.check_call(['git',*a],cwd='/home/claude/ghw')
g('add','-A'); g('-c','user.name=atlas','-c','user.email=atlas@users.noreply.github.com','commit','-qm',sys.argv[1]); g('push','-qf','origin','uscan-src'); g('log','-1','--format=%h')
