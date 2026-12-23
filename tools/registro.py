import glob,os
S='/home/claude/ag/sp/src/shorts/';im=[];li=[]
for f in sorted(glob.glob(S+'[AC]_*_cfg.json')):
    b=os.path.basename(f)[:-9];v=b.replace('_','');ge=b[0]=='C'
    if not all(os.path.exists(S+b+x) for x in ['_dur.json','_pal.json']+(['_geo.json'] if ge else [])): continue
    im.append(f"import S{v} from './{b}.json'; import D{v} from './{b}_dur.json'; import P{v} from './{b}_pal.json'; import C{v} from './{b}_cfg.json';"+(f" import G{v} from './{b}_geo.json';" if ge else ''))
    li.append(f"  '{b.replace('_','-')}': "+(f"cabe('{b}', C{v}, S{v}, D{v}, P{v}, G{v})," if ge else f"agujero(C{v} as unknown as FichaA, S{v}, D{v}, P{v}),"))
open(S+'registro.ts','w').write("// Generado por tools/registro.py\nimport {agujero, FichaA} from './Agujero';\nimport {cabe} from './CabeMundo';\n"+'\n'.join(im)+"\nvoid cabe;\nexport const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {\n"+'\n'.join(li)+"\n};\n");print(len(li))
