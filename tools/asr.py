import sys;sys.path.insert(0,'/home/claude/p120/tools');from tts import stt
import json
for n in sys.argv[1:]:
    for m in json.load(open(f'/home/claude/p120/sp/src/shorts/s{n}.json'))['msgs']: print(n,m['id'],stt(f"/home/claude/p120/sp/public/shorts/s{n}/{m['id']}.wav").get('text'),'|',m['texto'])
