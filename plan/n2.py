# n2.py: ESTRUCTURA de N2 para los otros 11 países. Rellenar DATOS con cifras oficiales confirmadas; sin ellas NO se genera nada.
# Guion fijo: enganche -> narrador "What if all the immigrants left X?" -> cuántos -> 1 de cada N -> destinos -> 4-5 oficios -> silencio -> giro (ciudadanos) -> pregunta
import json,sys
R='/home/claude/pN/sp/src/shorts/'
PAIS=dict( # nombre, total ONU 2024 (M), parche lon/lat, caja, casa
 de=('Germany','GERMANY',16.8,[-4,26,43,59],[5.9,15,47.3,55],[10.4,51]),sa=('Saudi Arabia','SAUDI ARABIA',13.7,[18,72,8,40],[34.6,55.6,16.4,32.1],[45,24]),gb=('the UK','THE UK',11.8,[-20,14,46,63],[-8,1.8,50,58.7],[-2,53]),fr=('France','FRANCE',9.2,[-14,20,37,56],[-4.8,8.2,42.4,51.1],[2.5,46.8]),
 es=('Spain','SPAIN',8.9,[-19,13,31,49],[-9.3,3.3,36,43.8],[-3.7,40.2]),ca=('Canada','CANADA',8.8,[-172,-20,35,78],[-141,-52.6,42,70],[-100,56]),ae=('the UAE','THE UAE',8.2,[46,62,19,30],[51.5,56.4,22.6,26.1],[54.2,23.9]),au=('Australia','AUSTRALIA',8.1,[90,178,-52,2],[113.3,153.6,-39,-10.7],[134,-25]),
 it=('Italy','ITALY',6.6,[-4,29,33,51],[6.6,18.5,36.7,47.1],[12.2,43]),nl=('the Netherlands','NETHERLANDS',None,[-1,12,49,55.5],[3.4,7.2,50.8,53.5],[5.5,52.2]),ch=('Switzerland','SWITZERLAND',None,[1,15.5,43,50.5],[6,10.5,45.8,47.8],[8.2,46.8]))
OFICIOS=dict(hospital='medico',diner='chef',campo='paja',obra='casco',lab='lab') # edificio -> gorro
DATOS={} # DATOS['de']=dict(total=('17 million',17.0,'2025'),uno=5,destinos=[('tr','TURKEY',1.3),...4],flujo=[...10],sect=[('hospital',(1,4),'26%','of German doctors were born abroad','One in four doctors just left.'),...5],ciud=('7 million','of them are already citizens','half'),fuentes='Destatis…')
FALTA={k:'total oficial, destinos (4), oficios (4-5 con % y año), naturalizados' for k in PAIS}
def kU(c): return round(1624/((c[1]-c[0])*28),3)
if __name__=='__main__':
    f='/home/claude/pN/plan/paises.json';A=json.load(open(f))
    NE=dict(de='Germany',sa='Saudi Arabia',gb='United Kingdom',fr='France',es='Spain',ca='Canada',ae='United Arab Emirates',au='Australia',it='Italy',nl='Netherlands',ch='Switzerland')
    for k,(a,b,t,pa,ca,cs) in PAIS.items(): A['N2'][k]={'n':NE[k],'parche':pa,'kU':kU(ca)}
    json.dump(A,open(f,'w'));print({k:kU(v[4]) for k,v in PAIS.items()});print('sin datos:',[k for k in PAIS if k not in DATOS])
