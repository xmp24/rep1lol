import sys,json,re
V=dict(na='1bd666ea8ada44c789e0fec21cf78f33',mx='ec0718028a2445fb9be8e8bfb56a0150',co='de3042eb048a4d37baf2e61d10183e23',us='7bf888807be64764b67aacbfc92c4121',es='b8623413606443d5b15cdb4c35ad3c9a',py='ea8b39db5e1c4be38f4f015eaf748b8e',ar='8a5d11bf8e2c482d8bee3efc7e364d0f',uy='955096f5cb2642dd98dbd5c0b2d3c9ab',bo='4838cb6500d947f2a8dfdefcfcbe800b',cl='ad2a0e367c664e1a88208e0311ef97ee',br='cdc1a2dc59e24a58a8b9997a5f72081f')
ALT={'pe':'4838cb6500d947f2a8dfdefcfcbe800b','ve':'ea8b39db5e1c4be38f4f015eaf748b8e','ec':'ad2a0e367c664e1a88208e0311ef97ee','gt':'955096f5cb2642dd98dbd5c0b2d3c9ab','sv':'4838cb6500d947f2a8dfdefcfcbe800b','hn':'ad2a0e367c664e1a88208e0311ef97ee','ni':'8a5d11bf8e2c482d8bee3efc7e364d0f','cr':'ea8b39db5e1c4be38f4f015eaf748b8e','pa':'de3042eb048a4d37baf2e61d10183e23','he':'955096f5cb2642dd98dbd5c0b2d3c9ab','jp':'cbe9a9a0dde34b279a9e1b5da6e766b5'}
AC=dict(mx='acento mexicano',co='acento colombiano',us='acento estadounidense',es='acento de España',ar='acento argentino',cl='acento chileno',pe='acento peruano',ec='acento ecuatoriano',ve='acento venezolano',bo='acento boliviano',gt='acento guatemalteco',hn='acento hondureño',py='acento paraguayo',uy='acento uruguayo',sv='acento salvadoreño',ni='acento nicaragüense',cr='acento costarricense',pa='acento panameño',br='acento brasileño',do='acento dominicano',jp='acento japonés')
d=sys.argv[1];V.update(ALT);V.update(json.load(open(f'{d}/voces.json')) if len(sys.argv)>2 else {})
L=[l.rstrip('\n').split('|') for l in open(f'{d}/guion.txt') if l.strip() and l[0]!='#'];ids=[];t=''
for i,w,to,s in L:
    if V[w] not in ids: ids.append(V[w])
    a=AC.get(w);t+=f'<|speaker:{ids.index(V[w])}|>[{to}{", "+a if a else ""}] {s}'
json.dump(dict(voice_id=ids,text=t),open(f'{d}/fish.json','w'),ensure_ascii=False);json.dump({'msgs':[dict(id=i,quien=w,texto=s) for i,w,to,s in L]},open(f'{d}/msgs.json','w'),ensure_ascii=False,indent=0)
print(len(L),'líneas',sum(len(l[3]) for l in L),'letras',len(t.encode()),'bytes');print(ids);print(t)
