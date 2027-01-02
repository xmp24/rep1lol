# amplia fondos 1280 -> 2560 con Real-ESRGAN anime en GitHub.  hd.py TAG carpeta_entrada carpeta_salida
import subprocess as S,tempfile,os,sys,time,shutil
tag,I,O=sys.argv[1:4];F=sorted(f for f in os.listdir(I) if f.endswith('.jpg'));n=min(19,len(F));R='https://github.com/jordi-videos-org/render'
A=f'''import sys,os,torch,numpy as np
from PIL import Image
from spandrel import ModelLoader
m=ModelLoader().load_from_file('m.pth').eval();F=sorted(os.listdir('im'));os.makedirs('o')
for f in F[int(sys.argv[1])::{n}]:
    a=Image.open('im/'+f).convert('RGB');x=torch.from_numpy(np.array(a).astype(np.float32)/255).permute(2,0,1)[None];B,C,H,W=x.shape;s=m.scale;y=torch.zeros(1,3,H*s,W*s);T=256;p=16
    with torch.no_grad():
        for j in range(0,H,T):
            for i in range(0,W,T):
                a0,b0=max(0,j-p),max(0,i-p);q=m(x[:,:,a0:min(H,j+T+p),b0:min(W,i+T+p)]);h=min(T,H-j)*s;w=min(T,W-i)*s;y[:,:,j*s:j*s+h,i*s:i*s+w]=q[:,:,(j-a0)*s:(j-a0)*s+h,(i-b0)*s:(i-b0)*s+w]
    Image.fromarray((y[0].permute(1,2,0).clamp(0,1).numpy()*255+.5).astype(np.uint8)).resize((2560,round(2560*H/W)),Image.LANCZOS).save('o/'+f,quality=93)
'''
Y=f'''name: hd
on: {{push: {{branches: ["hdin-*"]}}}}
permissions: {{contents: write}}
jobs:
  a:
    runs-on: ubuntu-latest
    strategy: {{fail-fast: false, matrix: {{x: {list(range(n))}}}}}
    steps:
      - uses: actions/checkout@v4
      - run: |
          pip install -q torch torchvision --index-url https://download.pytorch.org/whl/cpu; pip install -q spandrel pillow numpy
          curl -sSfL -o m.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth
          python3 hd.py ${{{{ matrix.x }}}}; cd o; git init -q -b o; git add -A; git -c user.name=atlas -c user.email=atlas@users.noreply.github.com commit -qm o
          git push -q -f "https://x-access-token:${{{{ github.token }}}}@github.com/${{{{ github.repository }}}}" o:refs/heads/hdout-{tag}-${{{{ matrix.x }}}}
'''
with tempfile.TemporaryDirectory(dir='/dev/shm') as W:
    os.makedirs(W+'/.github/workflows');shutil.copytree(I,W+'/im');open(W+'/hd.py','w').write(A);open(W+'/.github/workflows/a.yml','w').write(Y)
    for a in (['init','-q','-b',f'hdin-{tag}'],['add','-A'],['-c','user.name=atlas','-c','user.email=atlas@users.noreply.github.com','commit','-qm','x'],['push','-q','-f',R,f'hdin-{tag}']):S.run(['git',*a],cwd=W,check=True,timeout=120)
P=list(range(n));t=time.time();os.makedirs(O,exist_ok=True)
while P and time.time()-t<2400:
    time.sleep(12)
    for b in list(P):
        with tempfile.TemporaryDirectory(dir='/dev/shm') as W:
            S.run(['git','init','-q'],cwd=W)
            if S.run(['git','fetch','-q','--depth','1',R,f'hdout-{tag}-{b}'],cwd=W,capture_output=True).returncode==0:S.run(f'git archive FETCH_HEAD | tar x -C {O}',shell=True,cwd=W);P.remove(b)
print('FIN faltan',P,len(os.listdir(O)),round(time.time()-t))
