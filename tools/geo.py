# geo.py: mapas compartidos (relieve) -> public/shorts/<id>/{region,fondo}.jpg y src/shorts/geo_<id>.json con C, rect, E y siluetas útiles
import json,math,subprocess,os,sys
R='/home/claude/p120/sp/';M={c['n']:c['p'] for c in json.load(open(R+'datos/paises_mapa.json'))}
def laea(o,a,o0,a0):
    r=math.radians;l,f,f0=r(o-o0),r(a),r(a0);k=math.sqrt(2/max(.02,1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)))*6371
    return k*math.cos(f)*math.sin(l),-k*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))
MAPAS={'asia':((104,28),(-6200,6600,-7000,5200),.13,['Indonesia','Russia']),'am':((-88,-8),(-6800,6800,-7600,6600),.13,['Chile','United States of America']),'ind':((86,-14),(-6600,6600,-6200,5400),.13,['Indonesia','Madagascar','Mauritius','Kenya'])}
for k in sys.argv[1:]:
    C,rect,E,paises=MAPAS[k];X0,X1,Y0,Y1=rect;g=lambda o,a:(lambda p:[round((p[0]-X0)*E,1),round((p[1]-Y0)*E,1)])(laea(o,a,*C))
    s={n:[[g(o,a) for o,a in p[0]] for p in M[n]] for n in paises}
    json.dump({'C':C,'rect':rect,'E':E,'s':s},open(R+f'src/shorts/geo_{k}.json','w'),separators=(',',':'))
    os.makedirs(R+f'public/shorts/{k}',exist_ok=True);ppk=4800/max(X1-X0,Y1-Y0)
    subprocess.run(['/home/claude/bin_pesado.sh',R+'.venv/bin/python',R+'herramientas/mapa_laea.py',R+'datos/paises_mapa.json',R+f'public/shorts/{k}','/tmp/v120',str(ppk),*map(str,(*C,X0,X1,Y0,Y1))],check=True)
