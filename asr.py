# asr.py TAG toma... : transcribe en GitHub (rama propia, nunca desde el home)
import subprocess as S,tempfile,os,sys
tag=sys.argv[1];K=sys.argv[2:]
ASR='''import json,sys,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('LMOD',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    s,_=m.transcribe(np.fromfile(f+'.raw',np.int16).astype(np.float32)/32768,word_timestamps=True,beam_size=5,condition_on_previous_text=False,language='LLAN')
    json.dump([[round(w.start,3),round(w.end,3),w.word] for x in s for w in x.words],open(f+'.json','w'))
'''.replace('LLAN',os.environ.get('LAN','en')).replace('LMOD','medium.en' if os.environ.get('LAN','en')=='en' else 'medium')
n=len(K);M=[' '.join(K[i::n]) for i in range(n)]
Y=f'''name: l2asr
on: {{push: {{branches: ["l2asr-*"]}}}}
permissions: {{contents: write}}
jobs:
  a:
    runs-on: ubuntu-latest
    strategy: {{fail-fast: false, matrix: {{x: [{",".join('"'+m+'"' for m in M)}]}}}}
    steps:
      - uses: actions/checkout@v4
      - run: |
          pip install -q faster-whisper; python3 asr.py ${{{{ matrix.x }}}}; mkdir o; mv *.json o/; cd o; git init -q -b o; git add -A; git -c user.name=atlas -c user.email=atlas@users.noreply.github.com commit -qm o
          B=$(echo "${{{{ matrix.x }}}}" | cut -d' ' -f1); git push -q -f "https://x-access-token:${{{{ github.token }}}}@github.com/${{{{ github.repository }}}}" o:refs/heads/l2r-{tag}-$B
'''
R='https://github.com/jordi-videos-org/render'
with tempfile.TemporaryDirectory(dir='/dev/shm') as W:
    os.makedirs(W+'/.github/workflows');open(W+'/asr.py','w').write(ASR);open(W+'/.github/workflows/a.yml','w').write(Y)
    for k in K:S.run(['ffmpeg','-v','error','-y','-i',f'/home/claude/usa2/voz/{k}.mp3','-ac','1','-ar','16000','-f','s16le',f'{W}/{k}.raw'],check=True)
    for a in (['init','-q','-b',f'l2asr-{tag}'],['add','-A'],['-c','user.name=atlas','-c','user.email=atlas@users.noreply.github.com','commit','-qm','x'],['push','-q','-f',R,f'l2asr-{tag}']):S.run(['git',*a],cwd=W,check=True,timeout=120)
import time;fal=[m.split()[0] for m in M];t0=time.time()
while fal and time.time()-t0<540:
    time.sleep(6)
    for b in list(fal):
        with tempfile.TemporaryDirectory(dir='/dev/shm') as W:
            S.run(['git','init','-q'],cwd=W)
            if S.run(['git','fetch','-q','--depth','1',R,f'l2r-{tag}-{b}'],cwd=W,capture_output=True).returncode==0:
                S.run('git archive FETCH_HEAD | tar x -C /home/claude/usa2/voz',shell=True,cwd=W);fal.remove(b)
print('faltan',fal,round(time.time()-t0),'s')
