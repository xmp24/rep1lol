# voz8.py iA iB iC iD : corta las tomas indonesias de Indonesia larga
import re, sys, os, json, shutil
os.makedirs('/home/claude/onec/out/asri/f', exist_ok=True); [shutil.copyfile(f'/home/claude/onec/out/iasr/f/id{q}.json', f'/home/claude/onec/out/asri/f/i{q}.json') for q in 'ABCD']
src = open('/home/claude/sim4/scripts/voz4.py').read().replace("'/home/claude/sim4/voz/'", "'/home/claude/indol/voz/'").replace('/home/claude/sim4/out/asr/f/', '/home/claude/onec/out/asri/f/').replace('R = GU.rows(v)', "R = GU.hook() + GU.new(); IX_ = {r[0]: i for i, r in enumerate(R)}; a_, b_ = dict(iA=('h01', 'n026'), iB=('n027', 'n050'), iC=('n051', 'n068'), iD=('n069', 'n088'))[v]; R = R[IX_[a_]:IX_[b_] + 1]")
sys.argv = ['x'] + sys.argv[1:]; exec(compile(src, 'voz4', 'exec'))
