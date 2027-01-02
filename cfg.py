V='♪'
S={
'a1':dict(t='A',L=5,or_='es',ext=[],reg='latam',ti=[['¿EL MEJOR PAÍS','DE LATAM?'],['EL COMENTARIO CON','MÁS LIKES GANA']],canal='mapa_curioso',n='A1_mejor_pais_latinoamerica',mus='Be Jammin'),
'a2':dict(t='A',L=5,or_='en',ext='de fr it pl'.split(),reg='eu',ti=[["WHO'S THE BEST",'IN EUROPE?'],['MOST LIKED','COMMENT WINS']],canal='nation_games',n='A2_best_country_europe',mus='Village Tarantella'),
'a3':dict(t='A',L=5,or_='en',ext='hi id es pt de fr it pl nl tr ja ko ar ru th vi tl bn ur'.split(),reg='mundo',ti=[["WHO'S THE BEST",'IN THE WORLD?'],['MOST LIKED','COMMENT WINS']],canal='atlas_of_war',n='A3_best_country_world',mus='Funshine'),
'mxar':dict(e='ring',A='mx',B='ar',NA='MÉXICO',NB='ARGENTINA',f=['EL QUE PIERDA','PAGA LOS TACOS'],mus='In a Heartbeat',dir=1),
'cove':dict(e='arepa',A='co',B='ve',NA='COLOMBIA',NB='VENEZUELA',f=['EL GANADOR SE','QUEDA LA AREPA'],mus='Going Bananas',dir=-1),
'clpe':dict(e='comida',A='cl',B='pe',NA='CHILE',NB='PERÚ',f=['EL QUE PIERDA','LAVA LOS PLATOS'],mus='Busybody',dir=1),
'arbr':dict(e='futbol',A='ar',B='br',NA='ARGENTINA',NB='BRASIL',f=['ESTO NO LO','ARREGLA NI EL VAR'],mus='Be Jammin',dir=-1),
'boec':dict(e='llamas',A='bo',B='ec',NA='BOLIVIA',NB='ECUADOR',f=['EL ÚLTIMO ALIMENTA','A LA LLAMA'],mus='Happy Whistling',dir=1),
'gtsv':dict(e='baile',A='gt',B='sv',NA='GUATEMALA',NB='EL SALVADOR',f=['EL QUE PIERDA','BAILA SOLO'],mus='Cumbish',dir=-1),
'inus':dict(e='pulso',A='in',B='us',NA='INDIA',NB='USA',f=['LOSER BUYS SNACKS','FOR A BILLION'],mus='Breaking Bollywood',dir=1,ext=['hi']),
'idin':dict(e='chile',A='id',B='in',NA='INDONESIA',NB='INDIA',f=['LOSER EATS','THE WHOLE CHILI'],mus='Movement Proposition',dir=-1,ext=['id','hi']),
'defr':dict(e='pan',A='de',B='fr',NA='GERMANY',NB='FRANCE',f=['LOSER ADMITS THE','OTHER BREAD WINS'],mus='pixel_peeker_polka',dir=1,ext=['de','fr']),
'plit':dict(e='espagueti',A='pl',B='it',NA='POLAND',NB='ITALY',f=['LOSER EATS','PINEAPPLE PIZZA'],mus='Village Tarantella',dir=-1,ext=['it','pl']),
'itde':dict(e='coches',A='it',B='de',NA='ITALY',NB='GERMANY',f=['LOSER WASHES',"WINNER'S CAR"],mus='Prelude and Action',dir=1,ext=['it','de']),
}
NN=dict(mxar='B01_mexico_argentina',cove='B02_colombia_venezuela',clpe='B03_chile_peru',arbr='B04_argentina_brasil',boec='B05_bolivia_ecuador',gtsv='B06_guatemala_el_salvador',inus='B07_india_usa',idin='B08_indonesia_india',defr='B09_germany_france',plit='B10_poland_italy',itde='B11_italy_germany')
for k,c in S.items():
    c.setdefault('t','B');c.setdefault('L',7);en=k in('inus','idin','defr','plit','itde','a2','a3');c.setdefault('or_','en' if en else 'es');c.setdefault('ext',[]);c.setdefault('canal','mapa_curioso' if not en else 'atlas_of_war' if k in('inus','idin') else 'nation_games');c.setdefault('n',NN.get(k))
