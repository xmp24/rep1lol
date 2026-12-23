# registro.py -> registro.ts con todos los N1/N2 que tengan guion, tiempos, geo y ficha
import glob,os
S='/home/claude/pN/sp/src/shorts/';im=[];li=[]
for f in sorted(glob.glob(S+'N[12]_*_cfg.json')+glob.glob(S+'M_*_cfg.json')+[S+'N1_in.json',S+'N2_us.json']):
    b=os.path.basename(f).replace('_cfg.json','').replace('.json','');m,k=b.split('_',1);cf=f'{b}_cfg.json' if os.path.exists(S+b+'_cfg.json') else f'{b.lower()}_cfg.json'
    if not all(os.path.exists(S+x) for x in (b+'_dur.json',b+'_pal.json',b+'_geo.json',cf)) or b in [x[0] for x in li]: continue
    v=b.replace('_','');im.append(f"import S{v} from './{b}.json'; import D{v} from './{b}_dur.json'; import P{v} from './{b}_pal.json'; import G{v} from './{b}_geo.json'; import C{v} from './{cf}';")
    li.append((b,f"  '{m}-{k}': {'desaparece' if b=='N1_in' else 'desapareceG' if m=='N1' else 'muda' if m=='M' else 'regresan'}('{b}', C{v}, S{v}, D{v}, P{v}, G{v}),"))
open(S+'registro.ts','w').write("// Generado por tools/registro.py\nimport {desaparece} from './N1';\nimport {desapareceG} from './N1g';\nimport {regresan} from './N2';\nimport {muda} from './Muda';\n"+'\n'.join(im)+"\nexport const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {\n"+'\n'.join(x[1] for x in li)+"\n};\n");print(' '.join(x[0] for x in li))
