import json,os
C=os.environ.get('C','po'); _g=json.load(open('guion.json'))[C]; I=[dict(l,r=0,a='') for l in _g['I']]; FIN=_g['FIN']; T={}; V={}
for l in I: T[l['id']]=l['t']; T[str(l['id'])+'f']=l['t']+l['d']; V[l['id']]=l
IT=[l['t'] for l in I]; VO={l['id']:dict(env=l['env']) for l in I}; CH=[dict(t0=0,t1=FIN,c='',h='')]
