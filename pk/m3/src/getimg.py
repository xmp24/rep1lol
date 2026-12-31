import json,glob,subprocess,os
from concurrent.futures import ThreadPoolExecutor as T
I='/home/claude/m3/img/'
A='juf elalto2 alpsvillage sun_equator chuno potosi santacruz grenoble bogota thermo alps_winter treeline guayaquil quito glacier altiplano market_question wildpotato potatoes chuno2 storehouse llamas tiwanaku inca_road alps_pass cusco milan atacama amazon potosi_mine breath tourist football addis rockies santacruz_old aircon vaccine highway glacier_melt'.split()
B='rail_yard cars_train grain_train tank_train chicago_night blizzard swamp chicago_skyline portage explorers canal first_train terminal steamboats handover wheat_wagon elevators trading_floor futures stockyards mailorder fire modern_yard crossing_wait cars_wait control auto_plant truck_jam water_plant farm_feed power_coal empty_shelves command president flyover two_trains trading_modern'.split()
C='bavaria50s munich_now gelsen_now cow_factory trucks_night steel_ship shaft krupp miners_pay iron_curtain berlin45 siemens_office ingolstadt49 refugees workshop politicians money_pit university opel nokia strauss reactor aerospace bmw59 bmw_meeting olympics lederhosen ruhr_closed phoenix_mill china_workers phoenix_lake last_coal flood zollverein car_line_today'.split()
G={}
for f in glob.glob('/tmp/claude-tool-results/*/toolu_*.txt'):
    try: d=json.load(open(f))
    except Exception: continue
    for g in d.get('generations',[]): G[g['created_at']]=g
L=[G[k] for k in sorted(G)]; N=A+B+C; print(len(L),len(N),{g['status'] for g in L})
def dl(p):
    n,g=p
    if g['status']=='succeeded' and not os.path.exists(I+n+'.jpg'): subprocess.run(['curl','-sL','-o',I+n+'.jpg',g['results'][0]['media']['url']])
if len(L)==len(N):
    with T(8) as e: list(e.map(dl,zip(N,L)))
print(len(glob.glob(I+'*.jpg')))
