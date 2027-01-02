import json,glob
for f in glob.glob('voz/asr_*.json'):
    for k,v in json.load(open(f)).items():json.dump([x[:3] for x in v],open('voz/'+k.split('/')[-1].replace('.mp3','.json'),'w'),ensure_ascii=False)
