import json,sys
sys.path.insert(0,'/home/claude/ag/plan');import gen
O='/mnt/user-data/outputs/136_agujero_y_caben_latam/';N=json.load(open('/home/claude/ag/plan/nombres.json'))
import os;os.makedirs(O,exist_ok=True)
F=lambda c:''.join(chr(0x1F1E6+ord(x)-97) for x in c)
NB=dict(mx='México',co='Colombia',br='Brasil',ve='Venezuela',ec='Ecuador',bo='Bolivia',gt='Guatemala',do='República Dominicana',cu='Cuba',hn='Honduras',py='Paraguay',uy='Uruguay',sv='El Salvador',ni='Nicaragua',cr='Costa Rica',pa='Panamá')
D={
'mx':('México cava buscando China… ¡y cae al Índico dos veces! 😂 EE. UU. sale desde Hawái y se topa con elefantes 🐘',['Ciudad de México → océano Índico','Cancún → océano Índico','Hawái (Honolulu) → Botsuana, África','De México, 0 % sale en tierra firme']),
'co':('Colombia sale entre tigres en Sumatra 🐅, luego en Java… ¡y Bogotá falla por solo 5 km! 😱',['Cali → Sumatra, Indonesia','Bucaramanga → Java, Indonesia','Bogotá → mar, a unos 5 km de la costa de Sumatra','Cerca del 29 % de Colombia sale en tierra']),
'br':('Brasil quiere cavar hasta Japón… ¿lo logra? 🇯🇵 Un castillo, orangutanes y mucho mar 🌊',['Brasilia → océano Pacífico, a unos 800 km de Filipinas','Sur de Brasil (límite de Paraná y Santa Catarina) → Okinawa, Japón','Amazonía (São Gabriel da Cachoeira) → Borneo, Indonesia','Cerca del 11 % de Brasil sale en tierra']),
've':('Venezuela cae al agua… ¡y Anzoátegui se lleva el premio: sale en Bali! 🌴',['Caracas → océano Índico, a unos 220 km de Java','Norte de Anzoátegui → isla de Bali','Salto Ángel → mar de Flores','Cerca del 24 % de Venezuela sale en Indonesia']),
'ec':('Ecuador cava desde la mitad del mundo… ¡y sale donde también pasa la línea ecuatorial! El Yasuní guarda la sorpresa 🏙️',['Quito → Sumatra, Indonesia','Un punto del Yasuní → Singapur','Galápagos → océano Índico','Cerca del 68 % de Ecuador sale en tierra (Indonesia, Malasia y Singapur)']),
'bo':('¡Bolivia cava desde La Paz… y encuentra el mar! 🌊 Y luego sale en China y en Filipinas 😱',['La Paz → mar de la China Meridional','Laguna Colorada → sur de China','San Matías → Luzón, Filipinas','Cerca del 95 % de Bolivia sale en el mar']),
'gt':('Guatemala cava, México se ríe porque ya lo probó… y Chile sale en más nieve ❄️😂',['Ciudad de Guatemala → océano Índico','Tikal → océano Índico','Punta Arenas (Chile) → Siberia, junto al lago Baikal','Lo más cerca que queda Guatemala de tierra: unos 670 km (islas Cocos)']),
'do':('Dominicana cava… ¡y cae frente a Australia! Mientras, Cusco sale entre arrozales 🌾',['Santo Domingo → océano Índico, a unos 560 km de Australia','Punta Cana → océano Índico, a unos 440 km de Australia','Cusco (Perú) → Vietnam','Toda la República Dominicana sale en el mar']),
'cu':('Cuba cava buscando China… y sigue siendo una isla 😂 España acaba entre ovejas 🐑',['La Habana → océano Índico, a más de 1.500 km de Australia','Santiago de Cuba → océano Índico','Madrid → Nueva Zelanda','Toda Cuba sale en el mar']),
'hn':('Honduras cae al Índico… ¡e Indonesia cava al revés y sale en Colombia! 🐄',['Tegucigalpa → océano Índico, a unos 480 km de las islas Cocos','Roatán → océano Índico','Yakarta (Indonesia) → Santander, Colombia','Toda Honduras sale en el mar']),
'py':('Paraguay prepara el tereré, cava hasta Asia… y descubre la coincidencia más loca del mapa 🤯',['Asunción → mar, a unos 50 km de Taiwán','Pozo Colorado (Chaco) → montañas de Taiwán','Taipéi → provincia de Formosa, Argentina','Taiwán fue conocida durante siglos como «Formosa»']),
'uy':('Uruguay busca China: primero el mar Amarillo, luego un volcán coreano… ¿y al final? 🧉',['Montevideo → mar Amarillo, a unos 145 km de Corea del Sur','Cebollatí (Rocha) → isla de Jeju, Corea del Sur','Bella Unión → islas de Zhoushan, China','Solo el 0,5 % de Uruguay sale en tierra']),
'sv':('El Salvador es chiquito, pero cava como un grande… 🌋 y Chile cambia los moáis por camellos 🐪',['San Salvador → océano Índico','Santa Ana → océano Índico','Isla de Pascua (Chile) → desierto de Thar, India','Todo El Salvador sale en el mar']),
'ni':('Nicaragua cava y cava… ¡y Corn Island falla por solo 3 km! 🏝️😱',['Managua → océano Índico','Corn Island → mar, a unos 3 km de las islas Cocos (Australia)','Sur de Pará (Brasil) → Mindanao, Filipinas','Es el punto de Centroamérica que queda más cerca de tierra']),
'cr':('Costa Rica cava con pura vida… ¿y las islas Cocos? 🥥 Ecuador sale en una ciudad gigante 🏙️',['San José → océano Índico, a unos 260 km de las islas Cocos','Isla del Coco → océano Índico','Morona Santiago (Ecuador) → Malasia, cerca de Kuala Lumpur','Toda Costa Rica sale en el mar']),
'pa':('Panamá ya tiene canal… ¡ahora quiere un túnel! Y encuentra su tercer océano 🌊',['Ciudad de Panamá → océano Índico','Darién → océano Índico, a unos 250 km de la isla Enggano (Indonesia)','Auckland (Nueva Zelanda) → Andalucía, España','Todo Panamá sale en el mar'])}
for k,(d,L) in D.items():
    n=NB[k];gu=[NB.get(x,'') for x in {v['p'] for v in gen.X[k]['v']}]
    tags=['countryballs','countryballs en español','agujero al otro lado de la tierra','antípodas','si cavas un agujero dónde sales',n.lower(),'al otro lado de '+n.lower(),'antípoda de '+n.lower(),'geografía','mapa','curiosidades','latinoamérica','shorts']
    t=f"""TÍTULO
Si cavas un AGUJERO desde {n.upper() if k!='do' else 'DOMINICANA'}… ¿dónde SALES? {F(k)}🕳️ #shorts

DESCRIPCIÓN
{d} ¿Dónde sales tú? Escribe tu ciudad 👇

Datos (antípodas, el punto justo al otro lado de la Tierra):
"""+''.join('📍 '+x+'\n' for x in L)+f"""En la vida real no se puede cruzar: el centro de la Tierra pasa de 5.000 °C y el viaje sería de 12.742 km. Distancias y porcentajes, aproximados.

#shorts #countryballs #{n.lower().replace(' ','').replace('ú','u').replace('é','e').replace('á','a')} #geografia #curiosidades

ETIQUETAS
{', '.join(tags)}

AJUSTES
No es para niños · Español (Latinoamérica) · Comedia
"""
    open(O+N['A_'+k]+'.txt','w').write(t)
P=json.load(open('/home/claude/ag/sp/datos/paises.json'));mi=lambda x:f'{x:,}'.replace(',','.')
C={'C_cl':('CHILE','Honduras cae gritando… ¡y cabe entera! Portugal se moja los pies, Japón pisa a todos y Chile queda llenito 😅','1.500.000'),'C_pa':('PANAMÁ','El Salvador cae gritando… ¡y cabe entero! Haití se moja medio cuerpo, Luxemburgo pone orden y Panamá queda llenito 😅','150.000'),'C_sv':('EL SALVADOR','¡El Pulgarcito de América también se llena! 💪 Jamaica cabe entera, Tobago se cae al mar y Malta remata 😅','43.000')}
E={'hn':'Honduras','pt':'Portugal','jp':'Japón','ch':'Suiza','cu':'Cuba','sv':'El Salvador','ht':'Haití','jm':'Jamaica','lu':'Luxemburgo','vu':'Vanuatu','sg':'Singapur','tt':'Trinidad y Tobago','ws':'Samoa','ad':'Andorra','mt':'Malta'}
for k,(n,d,va) in C.items():
    c=json.load(open(f'/home/claude/ag/sp/src/shorts/{k}_cfg.json'));h=c['anfitrion'];s=sum(P[x]['km2'] for x in c['seis']);T=P[h]['km2'];pc=int(1000*s/T)/10;assert .95<s/T<1;print(k,s,T,pc)
    t=f"""TÍTULO
¿Cuántos PAÍSES caben en {n}? {F(h)}😱 #shorts

DESCRIPCIÓN
{d} ¿Qué país llenamos ahora? 👇

Superficies (km²):
{F(h)} {n.title()} {mi(T)}
"""+' · '.join(f"{F(x)} {E[x]} {mi(P[x]['km2'])}" for x in sorted(c['seis'],key=lambda x:-P[x]['km2']))+f"""
Los seis suman {mi(s)} km²: el {str(pc).replace('.',',')} % de {n.title()}. De Vaticanos (0,49 km²) caben unos {va}. Las cifras pueden cambiar un poco según la fuente.

#shorts #countryballs #{n.lower().replace(' ','').replace('á','a')} #geografia #curiosidades

ETIQUETAS
countryballs, countryballs en español, {n.lower()}, cuántos países caben en {n.lower()}, tamaño real de los países, {', '.join(E[x].lower() for x in c['seis'])}, vaticano, geografía, mapa, curiosidades, latinoamérica, shorts

AJUSTES
No es para niños · Español (Latinoamérica) · Comedia
"""
    open(O+N[k]+'.txt','w').write(t)
