# textos.py -> <carpeta>/<nombre>.txt para subir (título, descripción, hashtags, tags, ajustes y traducción del doblaje)
import json,os,sys
sys.path.insert(0,'/home/claude/pN/plan');import n1_en,n1_es,n1_es2
W='/home/claude/pN/';NO=json.load(open(W+'plan/nombres.json'));EN='/mnt/user-data/outputs/131_shorts_nation';ES='/mnt/user-data/outputs/133_n1_mapa_curioso'
FL=lambda k:''.join(chr(127397+ord(c)) for c in k[:2].upper())
NE=dict(id='Indonesia',us='the USA',br='Brazil',ru='Russia',it='Italy',de='Germany',fr='France',tr='Turkey',pk='Pakistan',gb='the UK',ca='Canada',au='Australia')
NS=dict(mx='México',gt='Guatemala',hn='Honduras',sv='El Salvador',ni='Nicaragua',cr='Costa Rica',pa='Panamá',cu='Cuba',do='República Dominicana',co='Colombia',ve='Venezuela',ec='Ecuador',pe='Perú',bo='Bolivia',cl='Chile',ar='Argentina',uy='Uruguay',py='Paraguay',bres='Brasil')
TR={'in':('Hindi','अगर कल भारत गायब हो जाए तो? 🇮🇳😱 #shorts','अगर कल भारत गायब हो जाए तो पड़ोसी देशों का क्या होगा? असली आँकड़ों के साथ! अगला देश कौन सा हो? 👇'),
'id':('Indonesian','Bagaimana Kalau INDONESIA Hilang Besok? 🇮🇩😱 #shorts','Kalau besok Indonesia hilang, apa kata para tetangga? Dengan data nyata! Negara mana berikutnya? 👇'),
'br':('Portuguese','E Se o BRASIL Sumisse Amanhã? 🇧🇷😱 #shorts','Se o Brasil sumisse amanhã, o que diriam os vizinhos? Com dados reais! Qual país é o próximo? 👇'),
'ru':('Russian','Что, если РОССИЯ исчезнет завтра? 🇷🇺😱 #shorts','Что скажут соседи, если Россия исчезнет завтра? С реальными данными! Какая страна следующая? 👇'),
'it':('Italian','E Se l\'ITALIA Sparisse Domani? 🇮🇹😱 #shorts','Se l\'Italia sparisse domani, cosa direbbero i vicini? Con dati reali! Quale paese dopo? 👇'),
'de':('German','Was, wenn DEUTSCHLAND morgen verschwindet? 🇩🇪😱 #shorts','Was sagen die Nachbarn, wenn Deutschland morgen verschwindet? Mit echten Zahlen! Welches Land kommt als Nächstes? 👇'),
'fr':('French','Et si la FRANCE disparaissait demain ? 🇫🇷😱 #shorts','Si la France disparaissait demain, que diraient ses voisins ? Avec de vraies données ! Quel pays ensuite ? 👇'),
'tr':('Turkish','Ya TÜRKİYE Yarın Kaybolsaydı? 🇹🇷😱 #shorts','Türkiye yarın kaybolsaydı komşuları ne derdi? Gerçek verilerle! Sıradaki ülke hangisi? 👇'),
'pk':('Urdu','اگر کل پاکستان غائب ہو جائے تو؟ 🇵🇰😱 #shorts','اگر کل پاکستان غائب ہو جائے تو پڑوسی کیا کہیں گے؟ اصل اعداد و شمار کے ساتھ! اگلا ملک کون سا؟ 👇')}
MU=['The Drama','Lurking Sloth','Managing Mischief','Busybody'];mus=lambda K:'The Drama' if K=='N1_in' else MU[sum(map(ord,K))%4]
def esc(d,K,t):
    os.makedirs(d,exist_ok=True);open(f'{d}/{NO.get(K,K)}.txt','w').write(t)
def datos(p): return '\n'.join(f"• {l[4][0]} {l[4][1]}" for l in p['L'] if len(l)>4 and l[4][0])
NI=[('≈100%',"of Nepal's fuel comes via India"),('15%+',"of Bangladesh's electricity comes from India"),('2/3',"of Bhutan's trade is with India"),('531,511','Indian visitors to Sri Lanka in 2025'),('206 million','TV viewers in India for India v Pakistan (2025)'),('≈40%','of world rice exports (2025-26 forecast)'),('40-50 million years ago','India crashed into Asia and raised the Himalayas')]
def en(k,nom,dat,src,pob):
    K='N1_'+k;tr=TR.get(k);t=nom.replace('the ','the ');T=f"What If {nom.replace('the ','').upper() if not nom.startswith('the ') else 'the '+nom[4:].upper()} Disappeared Tomorrow? {FL(k)}😱 #shorts"
    x=f"TITLE\n{T}\n\nDESCRIPTION\n{nom[0].upper()+nom[1:]} vanishes from the map overnight... and the neighbours have questions. Which country should disappear next? 👇\n\nThe numbers:\n{pob}\n{dat}\n\nSources: {src}\nJust a fun what-if with real data. No country was harmed.\n\nMusic: \"{mus(K)}\" – FreePD.com (CC0 / public domain)\n\n#shorts #countryballs #geography #maps #whatif\n\nHASHTAGS\n#shorts #countryballs #geography #maps #whatif\n\nTAGS\ncountryballs, what if {nom.replace('the ','').lower()} disappeared, what if countries disappeared, {nom.replace('the ','').lower()}, geography, map facts, geography facts, neighbours, maps, shorts, nation games\n\nSETTINGS\nNot made for kids · English · Monetization ON · Ad suitability: None of the above\n"
    if tr: x+=f"\nDUB TRACK\n{tr[0]}: {NO[K]}_dub_{tr[0].lower()}.m4a\nTranslated title: {tr[1]}\nTranslated description: {tr[2]}\n"
    else: x+="\nDUB TRACK\nNone (English-speaking country)\n"
    return K,x
if __name__=='__main__':
    NO['N1_in']='N1_india_disappeared'
    K,x=en('in','India','\n'.join(f'• {a} {b}' for a,b in NI),'UN World Population Prospects 2024, Embassy of India in Kathmandu, Indian MEA, SLTDA, ICC, USDA, USGS','• 1.48 billion people, 17.8% of the world (2026)');esc(EN,K,x)
    for k,p in n1_en.P.items(): K,x=en(k,NE[k],datos(p),'national statistics offices, Wikipedia and the CIA World Factbook. Figures vary slightly by source and year.',f"• {p['dato2'][0]} {p['dato2'][1]}");esc(EN,K,x)
    for P in (n1_es.P,n1_es2.P):
        for k,p in P.items():
            K='N1_'+k;n=NS[k];esc(ES,K,f"TÍTULO\n¿Y Si {n.upper()} Desapareciera Mañana? {FL(k)}😱 #shorts\n\nDESCRIPCIÓN\n{n} desaparece del mapa de un día para otro... y los vecinos tienen preguntas. ¿Qué país debería desaparecer después? 👇\n\nLos datos:\n• {p['dato2'][0]} {p['dato2'][1]}\n{datos(p)}\n\nFuentes: CIA World Factbook (datos de 2023-2024), institutos nacionales de estadística y Wikipedia. Las cifras varían un poco según la fuente.\nEs solo un «¿y si...?» con datos reales y mucho cariño.\n\nMúsica: \"{mus(K)}\" – FreePD.com (CC0 / dominio público)\n\n#shorts #countryballs #geografia #mapas #{n.lower().replace(' ','').translate(str.maketrans('áéíóúñ','aeioun'))}\n\nETIQUETAS\ncountryballs, y si {n.lower()} desapareciera, {n.lower()}, geografía, mapas, curiosidades, datos curiosos, latinoamérica, shorts, el mapa curioso\n\nAJUSTES\nNo es para niños · Español · Monetización ACTIVADA · Idoneidad: Nada de lo anterior\n")
