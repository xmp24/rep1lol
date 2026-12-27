import json,itertools
S=json.load(open('/home/claude/p130/geo/sil.json'));L={k:v['L'] for k,v in S.items()}
R={}
import glob
for f in glob.glob('/home/claude/p130/sp/src/shorts/rod_*.json'): d=json.load(open(f));R[d['cod']]=d['L']
V=dict(ID='MY PG TL SG PH AU',US='CA MX CU RU',BR='UY AR PY BO PE CO VE GY SR',RU='NO FI EE LV BY UA GE AZ KZ CN MN KP',IT='FR CH AT SI SM MT',DE='DK PL CZ AT CH FR LU BE NL',FR='BE LU DE CH IT ES AD MC',TR='GR BG GE AM AZ IR IQ SY',PK='IN CN AF IR',GB='IE FR NL BE NO IS',CA='US',AU='NZ PG ID TL FJ SB VU',MX='US GT BZ',GT='MX BZ HN SV',HN='GT SV NI',SV='GT HN',NI='HN CR',CR='NI PA',PA='CR CO',CU='HT DO JM BS US MX',DO='HT',CO='PA VE BR PE EC',VE='CO BR GY',EC='CO PE',PE='EC CO BR BO CL',BO='PE BR PY AR CL',CL='PE BO AR',AR='CL BO PY BR UY',UY='AR BR',PY='BO BR AR')
FAM='US CN IN BR RU CA AU MX AR ID JP DE FR IT ES GB TR EG ZA NG KR PT GR NL SE NO PL UA CL CO PE CU TH VN PH NZ IE IS CH SA IR PK KZ MN CR PA JM BE DK HR MA DO SV HN GT NI EC BO PY UY VE MY SG'.split()
for h in 'ID US BR RU IT DE FR TR PK GB CA AU MX GT HN SV NI CR PA CU DO CO VE EC PE BO CL AR UY PY'.split():
    r=R[h];F=[c for c in FAM if c!=h];n=V[h].split();s=sum(L[c] for c in n);ac=[];q=0
    for c in n: q+=L[c];ac.append(f'{c}{100*q/r:.0f}')
    si=[f'{c}{100*L[c]/r:.0f}' for c in F if .62<L[c]/r<.985]
    pa=sorted((( L[a]+L[b])/r,a+b) for a,b in itertools.combinations(F,2) if .90<(L[a]+L[b])/r<.992)
    fam=[p for p in pa if all(x in 'US CN IN BR RU MX AR JP DE FR IT ES GB CA AU CO PE CL CU KR TR EG'.split() for x in (p[1][:2],p[1][2:]))]
    print(f'{h} {r:.0f}km | vec {" ".join(ac)} | uno {" ".join(si[:12])} | par {" ".join(f"{b}{100*a:.0f}" for a,b in fam[-9:])}')
