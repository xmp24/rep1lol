# mapas.py <dir geo> <src/shorts> <public/shorts> [cod...] : mapas de relieve de cada rod_s4*.json que falten (en paralelo)
import json,glob,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
G,S,P=sys.argv[1:4];solo=sys.argv[4:]
def uno(f):
    c=os.path.basename(f)[6:-5]
    if c=='bres' or (solo and c not in solo): return
    d=json.load(open(f));D=f'{P}/rod_{c}';os.makedirs(D,exist_ok=True)
    if os.path.exists(D+'/fondo.jpg'): return
    X0,X1,Y0,Y1=d['rect'];lo,la=d['C'];T=f'/tmp/mapa_{c}';os.makedirs(T,exist_ok=True)
    def m(sal,K,*r): subprocess.run(['python3',G+'/mapa_laea.py',G+'/paises_mapa.json',sal,T,str(K),str(lo),str(la),*map(str,r)],check=True,stdout=subprocess.DEVNULL)
    m(D,d['E'],X0,X1,Y0,Y1);k=min(6000,max(1500,(X1-X0)*1.5));m(T,3600/(X1-X0+12000),X0-6000,X1+6000,Y0-6000,Y1+6000);os.replace(T+'/region.jpg',D+'/fondo.jpg');print(c,flush=True)
with ThreadPoolExecutor(int(os.environ.get('N','3'))) as e: list(e.map(uno,sorted(glob.glob(S+'/rod_s4*.json'))))
