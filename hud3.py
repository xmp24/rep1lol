# rótulos 2D para los shorts 3D verticales (usa arte.py ya cargado)
import math,cairocffi as ca,json
def sub(cx,A,I,t):
    l=next((z for z in I[::-1] if z['t']-.02<=t<z['t']+z['d']+.10),None)
    if not l: return
    an_=A.ancho; w=l['tx'].split(); L_=[len(x)+1.5+(3 if x[-1] in '.!?…,' else 0) for x in w]; tot=sum(L_); u=min(.999,max(0,(t-l['t'])/l['d']))*tot; a=0
    for k,x in enumerate(L_):
        if a+x>u: break
        a+=x
    G_=[]; cur=[]
    for i,x in enumerate(w):
        if cur and sum(an_(w[j].upper(),88)+22 for j in cur+[i])>900: G_.append(cur); cur=[]
        cur.append(i)
    G_.append(cur); g_=next(q for q in G_ if k in q); tam=88; esp=22; wt=sum(an_(w[j].upper(),tam) for j in g_)+esp*(len(g_)-1); x=(1080-wt)/2; cx.set_line_join(ca.LINE_JOIN_ROUND)
    for j in g_:
        s=w[j].upper(); an=an_(s,tam); z=1+.14*(j==k)*math.exp(-7*max(0,(u-a)/tot*l['d'])); cx.save(); cx.translate(x+an/2,1480); cx.scale(z,z); A.traza(cx,s,-an/2,0,tam); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(24); cx.stroke(); A.traza(cx,s,-an/2,0,tam); cx.set_source_rgb(*((1,.86,.18) if j==k else (1,1,1))); cx.fill(); cx.restore(); x+=an+esp
def rotulo(cx,A,s,x,y,tam,col=(1,1,1),z=1.,borde=.26):
    if z<=.03: return
    an=A.ancho(s,tam); cx.save(); cx.translate(x,y); cx.scale(z,z); cx.set_line_join(ca.LINE_JOIN_ROUND); A.traza(cx,s,-an/2,0,tam); cx.set_source_rgb(.05,.04,.09); cx.set_line_width(tam*borde); cx.stroke(); A.traza(cx,s,-an/2,0,tam); cx.set_source_rgb(*col); cx.fill(); cx.restore()
def lineas(VOZF,VOZ): V=json.load(open(VOZF)); return [dict(c=c,t=t,d=V[k]['d'],tx=V[k]['tx']) for k,c,t in VOZ]
