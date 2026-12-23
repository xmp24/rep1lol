import json,sys,os,shutil
sys.path.insert(0,'/home/claude/ag/plan');import gen
S='/home/claude/ag/sp/src/shorts/';P='/home/claude/ag/sp/public/shorts/'
AN=dict(h1=0,h2=.45,m1=.08,a2=.03,a3=.35,a4=0,a5=.12,b1=.03,b2=0,c1=1.3,c2=.03,c3=.1,c4=.45,d1=.03,d2=.03,e1=.2)
O=dict(h1=('uy','grito','shouting, panicking'),h2=('uy','nervioso','surprised, relieved'),m1=('es','risa','laughing, excited'),a2=('pt','feliz','excited'),a3=('pt','miedo','alarmed'),a4=('cu','decidido','excited'),a5=('uy','enfado','annoyed, funny'),b1=('ch','enfado','firm, bossy'),b2=('cu','miedo','shocked'),
 c1=('es','feliz','amused, excited'),c2=('be','pasota','calm, polite'),c3=('cr','feliz','cheerful'),c4=('es','risa','laughing, proud'),d1=('pt','duda','curious'),d2=('es','chulo','smug, amused'),e1=('preg','feliz','curious, cheerful'))
T={'C_cl':(1,'¡Que no quepo, maje! ¡Que no quepo!|Ah… pues sí quepo.|¡Honduras, entera! ¿Quién más, po?|¡Yo, yo, amigo!|¡Ay! ¡Mis pies, en el Pacífico!|¡Con permiso, voy yo también!|¡Ey! ¡Me pisas con Hokkaido!|¡Orden! ¡Todos en trocitos!|¿¡En qué!?|¡Ya van cuatro! ¿Y ese hueco?|Permiso, permiso, asere…|¡Voy yo! ¡Chiquito pero cabal!|¡Seis países! ¡Quedé llenito, po!|¿Y el Vaticano?|De esos, ¡un millón y medio!|¿Y en mí, che? ¿Cuántos caben?'),
'C_pa':(2,'¡Púchica, que no quepo! ¡Que no quepo!|Ah… pues sí quepo, vos.|¡El Salvador, entero! ¿Quién sigue?|¡Yo, yo, vecino!|¡Ay! ¡Medio cuerpo en el agua!|¡Tranquilos, que llego yo, man!|¡Ey! ¡Cuidado con mis volcanes!|¡Orden! ¡Todos en trocitos!|¿¡En qué!?|¡Ya van cuatro! ¿Y ese hueco?|Permiso, permiso… vengo de lejos.|¡Voy yo! ¡Chiquito, con rascacielos!|¡Seis países! ¡Y mi canal, tapado!|¿Y el Vaticano?|De esos, ¡ciento cincuenta mil!|¿Y en mí, mae? ¿Cuántos caben?'),
'C_sv':(3,'¡No, man! ¡Que no quepo!|Ah… tranquilo, sí quepo.|¡Jamaica cabe entera! ¿Quién más, vos?|¡Yo, yo! ¡Somos dos islas!|¡Ay! ¡Tobago se cayó al mar!|¡Ahí voy yo, desde Samoa!|¡Ey! ¡Me pisas la playa!|¡Orden! ¡Todos en trocitos!|¿¡En qué!?|¡Ya van cuatro! ¿Y ese hueco?|Permiso, permiso… bajo de la montaña.|¡Y yo, el más chiquito!|¡Seis países! ¡Y me dicen Pulgarcito!|¿Y el Vaticano?|De esos, ¡cuarenta y tres mil!|¿Y en mí, maje? ¿Cuántos caben?')}
AC={**gen.AC,'pt':'acento portugués','ch':'acento suizo','ht':'acento haitiano','jm':'acento jamaicano','lu':'acento luxemburgués','sg':'acento de Singapur','tt':'acento trinitense','ad':'acento catalán','mt':'acento maltés','vu':'acento de Vanuatu','ws':'acento samoano'}
ids=[gen.V['na']];t=''
for k,(n,tx) in T.items():
    c=json.load(open(S+f's{n}_cfg.json'));R=dict(zip(('uy','pt','cu','ch','be','cr'),c['seis']),es=c['anfitrion'],preg=c['pregunta']);L=tx.split('|');assert len(L)==16
    ms=[dict(id=i,quien=(O[i][0] if O[i][0]!='preg' else c['pregunta']),cara=O[i][1],antes=AN[i],texto=x) for i,x in zip(O,L)];json.dump({'msgs':ms},open(S+k+'.json','w'),ensure_ascii=False,indent=1)
    c['VAT']={'C_cl':'1.500.000','C_pa':'150.000','C_sv':'43.000'}[k];c['MG']={'C_cl':3500,'C_pa':1500,'C_sv':1500}[k]
    if k=='C_sv': c['TIT']=['¿CUÁNTOS PAÍSES','CABEN EN',''];c['escena']['titulo']=118
    json.dump(c,open(S+k+'_cfg.json','w'),ensure_ascii=False);shutil.copy(S+f's{n}_geo.json',S+k+'_geo.json');os.makedirs(P+k,exist_ok=True);shutil.copy(P+f's{n}/region.jpg',P+k+'/region.jpg')
    vm=gen.voces([(R[O[i][0]],) for i in O])
    for v in vm.values():
        if v not in ids: ids.append(v)
    for i,x in zip(O,L): q=R[O[i][0]];t+=f"<|speaker:{ids.index(vm[q])}|>[{O[i][2]}, {AC[q]}] {x}"
print(json.dumps(ids));print(t)
