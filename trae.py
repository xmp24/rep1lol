import subprocess as S,sys,time,os
R='https://github.com/jordi-videos-org/render';tag=sys.argv[1];f=sys.argv[2:];t=time.time();W='/dev/shm/ee'
while f and time.time()-t<240:
    for b in list(f):
        if S.run(['git','fetch','-q','--depth','1',R,f'l2r-{tag}-{b}'],cwd=W,capture_output=True).returncode==0:S.run('git archive FETCH_HEAD | tar x -C /home/claude/usa2/voz',shell=True,cwd=W);f.remove(b)
    if f:time.sleep(6)
print('faltan',f)
