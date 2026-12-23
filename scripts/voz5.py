# voz5.py - adapts voz4 (cut by words) to the four English takes of the long video
import re, sys, os
src = open('/home/claude/sim4/scripts/voz4.py').read().replace("'/home/claude/sim4/voz/'", "'/home/claude/onec/voz/'").replace('/home/claude/sim4/out/asr/f/', '/home/claude/onec/out/asr1/f/').replace('R = GU.rows(v)', "R = GU.hook() if v[0] == 'h' else [r for n, r in enumerate(GU.new()) if GU.PART(n) == int(v[1])]")
sys.argv = ['x'] + sys.argv[1:]; exec(compile(src, 'voz4', 'exec'))
