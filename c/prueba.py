import sys; F=list(map(int,open('/tmp/fr.txt').read().split()))[int(sys.argv[1])::2]; sys.argv=['x','x']; import comp,traceback
B=[]
for f in F:
    try: comp.cuadro(f)
    except Exception as x: B.append(f); print(f,repr(x),traceback.extract_tb(x.__traceback__)[-1][:3])
print('fin',len(F),B)
