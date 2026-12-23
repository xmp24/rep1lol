import sys,json,subprocess,os,numpy as np;sys.path.insert(0,'/home/claude/p120/tools');from tts import *
import urllib.parse
tts('04b567df-2923-4b0c-896b-4b7df0a07e1a','excited',1.0,'/dev/null','')if 0 else None
K=open(os.path.expanduser('~/.atlas/cartesia_key')).read().strip()
r=json.loads(subprocess.run(['curl','-s','-G','https://api.cartesia.ai/voices','--data-urlencode','gender=masculine','--data-urlencode','limit=100','-H','X-API-Key: '+K,'-H','Cartesia-Version: 2025-04-16'],capture_output=True,text=True).stdout)
L=r['data'];print(len(L),r.get('has_more'));[print(v['id'],v['language'],v['name'],'|',(v.get('description')or'')[:90]) for v in L if v['language'] in('id','ms','tl','th','vi') or any(k in (v['name']+(v.get('description')or'')).lower() for k in('energetic','excit','hype','dynamic','emotive'))]
