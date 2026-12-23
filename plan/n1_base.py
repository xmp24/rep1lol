# Generador de N1: guion, ficha, mapa, iconos y texto Fish. Línea: (quien, cara, voz, texto[, (cifra, pie, gag, extra)])
import json,sys,os
R='/home/claude/pN/sp/src/shorts/';W='/home/claude/pN/'
def G(i,mov,**k): return dict(i=i,mov=mov,**k)
VEN={'us':'02e950ce577d4f008a2dfb4782789a3a','gb':'8d8aec63a56c460cb7def795bdf754fa','ie':'be9ce4282d8e414daad6fa1797f1cee8','sg':'458abe2c9c0b41f793c7235a230caa8c','au':'a92fb82d739d428a80d4645c5cf91e38','za':'7bb342e710854139b1d6e12411229f1f','in':'2e8a3bd7fb474d80b4e7966d678fb777','ca':'ce9db9be1ecb4c8a832802626864595d','ng':'6d7a45828f6a432c9233cd93bb93e5be'}
VES={'mx':'ec0718028a2445fb9be8e8bfb56a0150','co':'de3042eb048a4d37baf2e61d10183e23','us':'7bf888807be64764b67aacbfc92c4121','x1':'ea8b39db5e1c4be38f4f015eaf748b8e','x2':'8a5d11bf8e2c482d8bee3efc7e364d0f','x3':'955096f5cb2642dd98dbd5c0b2d3c9ab','x4':'4838cb6500d947f2a8dfdefcfcbe800b','es':'b8623413606443d5b15cdb4c35ad3c9a','x5':'ad2a0e367c664e1a88208e0311ef97ee'}
NAR={'en':'536d3a5e000945adb7038665781a4aca','es':'1bd666ea8ada44c789e0fec21cf78f33'}
def voces(p,lg):
    B=VEN if lg=='en' else VES;q=[]
    for l in p['L']:
        if l[0]!='na' and l[0] not in q: q.append(l[0])
    libres=[x for x in (['ie','za','sg','ca','gb','au','ng','us'] if lg=='en' else ['x1','x2','co','x3','mx','x4','us','x5','es']) if x not in q];return {x:B[x] if x in B else B[libres.pop(0)] for x in q}
def construye(k,p):
    K=f'N1_{k}';ms=[];esc=[]
    for i,l in enumerate(p['L'],1):
        id=f'l{i}';ms.append(dict(id=id,quien=l[0],cara=l[1] or 'neutral',antes=0 if i==1 else (.4 if i==2 else .1),texto=l[3]))
        if len(l)>4: n,pie,g,x=l[4];esc.append(dict(l=id,id=None if l[0]=='na' else l[0],n=n,pie=pie,g=g,cara=l[1],**x))
    u=len(ms);json.dump({'msgs':ms},open(f'{R}{K}.json','w'),indent=1,ensure_ascii=False)
    c={x:p[x] for x in ('nom','bola','modo','rumbo','trae','tit','pide','pum','gritos','vuelta','mar','flota','tam','zoom','fondoB') if x in p}
    c.update(k=k[:2],vecinos=p['vec'],dato2=dict(n=p['dato2'][0],pie=p['dato2'][1]),esc=esc,vuelve=f'l{u-1}',fin=f'l{u}');json.dump(c,open(f'{R}{K}_cfg.json','w'),ensure_ascii=False)
def fish(ks,P,lg):
    ids=[NAR[lg]];t=''
    for k in ks:
        vm=voces(P[k],lg)
        for v in vm.values():
            if v not in ids: ids.append(v)
        t+=''.join(f"<|speaker:{0 if l[0]=='na' else ids.index(vm[l[0]])}|>[{l[2]}] {l[3]}" for l in P[k]['L'])
    return ids,t
def todo(P,lg,argv):
    f=W+'plan/paises.json';PA=json.load(open(f));fi=W+'plan/usados.json';US=json.load(open(fi)) if os.path.exists(fi) else {'i':[],'f':[]};ic=set(US['i']);fl=set(US['f'])
    for k,p in P.items():
        construye(k,p);PA['N1'][k]={x:p[x] for x in ('n','C','caja','todo') if x in p}
        for l in p['L']:
            if len(l)>4: g=l[4][2];ic|={g[x] for x in ('i','i2','acc','gorro') if x in g}
        ic.add(p['trae']);fl|=set(p['vec'])|{k[:2]}
    ic|={'balloon','fire','sailboat'};json.dump(PA,open(f,'w'));F=json.load(open(W+'data/ico/fluent.json'));C=json.load(open(W+'data/ico/circle.json'));al=F.get('aliases',{})
    falta=[x for x in ic if x not in F['icons'] and x not in al];
    if falta: print('FALTAN ICONOS',falta)
    ic-=set(falta);json.dump({'i':sorted(ic),'f':sorted(fl)},open(fi,'w'));json.dump({'i':{x:F['icons'][x if x in F['icons'] else al[x]['parent']]['body'] for x in sorted(ic)},'f':{x:C['icons'][x]['body'] for x in sorted(fl)}},open(R+'iconos.json','w'))
    print(len(P),'países',len(ic),'iconos')
    if argv: a,b=fish(argv,P,lg);print(json.dumps(a));print(b)
