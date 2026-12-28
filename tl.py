import sys,json;sys.path.insert(0,'..');from comun_tl import *
D=json.load(open('lineas.json'));R=D['R'];L=D['L'];I=[];CH=[];MV=[];VO={};t=.15;FAL=[];DV=2.3
for k,r in enumerate(R):
    t0=t;ch=dict(c=r[0],c2=r[1],h=r[2],t0=round(t0,3))
    for l in [l for l in L if l['r']==k]:
        w=l['a'].split()
        if w and w[0]=='cam' and k not in(22,) and l['r'] is not None: t+=.55
        if l['tx']=='...': d,e=.9,[0]*54;mu=1
        else: d,e=prep(l['id'],.42);mu=0
        VO[l['id']]=dict(c=l['c'],env=e);I.append(dict(id=l['id'],c=l['c'],t=round(t,3),d=round(d,3),r=k,a=l['a'],to=l['to'],mudo=mu,tx=l['tx']));g=.26
        if w and w[0]=='sw':
            T=round(t+(d-.35 if k else 1.75),3);MV.append(dict(a=w[1],b=w[2],t=T,d=DV if k else 3.4));g=max(.4,T+MV[-1]['d']+.55-t-d)
        elif w and w[0]=='casa': ch['todos']=round(t+d-.2,3);g=3.3
        elif w and w[0]=='dato': g=.45
        elif w and w[0]=='mundo': g=.5
        elif w and w[0]=='titulo': g=.6
        t+=d+g
    t+=.12;ch['t1']=round(t,3);CH.append(ch)
FIN=round(t+.5,3);CH[-1]['t1']=FIN+1;TO=next(c['todos'] for c in CH if 'todos' in c)
VU=[dict(a=m['b'],b=m['a'],X=m['a'],Y=m['b'],t=round(TO+.11*(i%9),3),d=round(2.0+.06*(i%4),2)) for i,m in enumerate(MV) if m['a']!='VA']
json.dump(dict(I=I,CH=CH,MV=MV,VU=VU,FIN=FIN),open('tl.json','w'),ensure_ascii=False);json.dump(VO,open('vo_es.json','w'));print('FIN',FIN,'total',FIN+21.35,[(c['h'],round(c['t0'],1)) for c in CH])
