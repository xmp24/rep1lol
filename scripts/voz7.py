# voz7.py uA uB uC : corta las tomas inglesas de USA larga
import re, sys, os
src = open('/home/claude/sim4/scripts/voz4.py').read().replace("'/home/claude/sim4/voz/'", "'/home/claude/usal/voz/'").replace('/home/claude/sim4/out/asr/f/', '/home/claude/onec/out/asru/f/').replace('R = GU.rows(v)', "R = GU.hook() + GU.new(); IX_ = {r[0]: i for i, r in enumerate(R)}; a_, b_ = dict(uA=('h01', 'q029'), uB=('q030', 'q062'), uC=('q063', 'q121'))[v]; R = R[IX_[a_]:IX_[b_] + 1]")
sys.argv = ['x'] + sys.argv[1:]; exec(compile(src, 'voz4', 'exec'))
