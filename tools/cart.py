import json,os,subprocess,sys
K=open(os.path.expanduser('~/.atlas/cartesia_key')).read().strip()
r=subprocess.run(['curl','-s','-G','https://api.cartesia.ai/voices','--data-urlencode','language=id','--data-urlencode','limit=100','-H','X-API-Key: '+K,'-H','Cartesia-Version: 2025-04-16'],capture_output=True,text=True).stdout
d=json.loads(r);L=d.get('data',d)
for v in L:
    if v.get('language')=='id': print(v['id'],'|',v['name'],'|',v.get('gender'),'|',v.get('description'))
