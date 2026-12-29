"""revisión sin renderizar: ¿se ve la cara de quien habla?, ¿hay algo pegado a la cámara?, ¿letreros cortados? Propone cámara nueva → fix/K.json"""
import json,os,math,bpy
from mathutils import Vector
import motor as M
from bpy_extras.object_utils import world_to_camera_view as wcv
S=bpy.context.scene
def raiz(o):
    while o.parent: o=o.parent
    return o
def dueno(o):
    q=raiz(o)
    return next((c for c,A in M.ACT.items() if A.p.g==q),None)
def cara(c):
    A=M.ACT[c]; h=A.p.h.matrix_world; r=1
    return [h@Vector(v) for v in((-.30*r,-1.06*r,.18*r),(.30*r,-1.06*r,.18*r),(0,-1.04*r,-.36*r),(0,-.5*r,.9*r))]
def rayo(dg,p,q):
    d=q-p; L=d.length; d.normalize(); o=p.copy(); ok,loc,n,i,ob,m=S.ray_cast(dg,o+d*.05,d,distance=L-.08); return (ob,(loc-p).length) if ok else (None,L)
def mide(cam,c,dg):
    """0=perfecto"""
    M.ponc(cam); bpy.context.view_layer.update(); p=Vector(cam[0]); mal=0; quien=set(); C=M.CAM
    pts=cara(c)
    for k,q in enumerate(pts):
        u=wcv(S,C,q); m=.055 if k<3 else -.12
        if not(m<u.x<1-m and m<u.y<1-m and u.z>0): mal+=1.; quien.add('fuera')
        if k<3:
            ob,_=rayo(dg,p,q)
            if ob is not None:
                d=dueno(ob)
                if d!=c: mal+=1.2; quien.add(d or raiz(ob).name)
    for o in LAB:
        for b in o.bound_box:
            u=wcv(S,C,o.matrix_world@Vector(b))
            if not(.045<u.x<.955 and .045<u.y<.955 and u.z>0): mal+=.35; quien.add('letrero')
    D=(sum(pts,Vector())/4-p).length; fr=[v for v in C.data.view_frame(scene=S)]; mw=C.matrix_world; cer=0; n=0
    x0,x1=min(v.x for v in fr),max(v.x for v in fr); y0,y1=min(v.y for v in fr),max(v.y for v in fr); z=fr[0].z
    for i in range(10):
        for j in range(6):
            q=mw@Vector((x0+(x1-x0)*(i+.5)/10,y0+(y1-y0)*(j+.5)/6,z)); d=(q-p).normalized(); ok,loc,_n,_i,ob,_m=S.ray_cast(dg,p,d,distance=60); n+=1
            if ok and (loc-p).length<D*.62 and dueno(ob)!=c: cer+=1
    a,b=wcv(S,C,pts[0]),wcv(S,C,pts[1]); tam=abs(a.x-b.x)
    return mal,cer/n,tam,quien
LAB=[]
def letreros(c):
    A=M.ACT[c]; x,y=A.xt; LAB[:]=[o for o in bpy.data.objects if o.type=='FONT' and o.parent is None and len(o.data.body)>1 and o.name not in M.ANT and not o.hide_render and o.location.z>0 and o.scale.x>.4 and abs(o.location.x-x)<1.3 and abs(o.location.y-y)<2.2]
def main(K,PL,pinta):
    S.render.resolution_x,S.render.resolution_y=1920,1080; fx={}; os.makedirs('fix',exist_ok=True)
    for l in M.SC[K]['L']:
        if l['c']=='na' or l['c'] not in M.ACT: continue
        ts=[l['t']+l['d']*f for f in(.12,.55,.92)]; peor=(0,0,1,set()); pl=None
        for t in ts:
            pl=next((p for p in PL if p[0]-1e-6<=t<p[1]),PL[-1]); pinta(t); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); letreros(l['c']); r=mide(pl[2],l['c'],dg)
            if r[0]+r[1]>peor[0]+peor[1]: peor=r
        if peor[0]<1 and peor[1]<.30: continue
        # buscar
        A=M.ACT[l['c']]; t=ts[1]; mejor=None; can=[]; x,y=None,None
        pinta(t); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); letreros(l['c']); P=cara(l['c']); ce=sum(P[:3],Vector())/3+Vector((0,0,.32 if LAB else 0)); s=A.r/.82
        for ang in(0,14,-14,28,-28,42,-42,56,-56):
            for alt in(.12,.45,.9,1.5,2.1):
                for dis in(4.6,3.7,5.8,3.0)+((7.0,8.2) if LAB else ()):
                    a=math.radians(ang); d=dis*s; can.append((((ce.x+d*math.sin(a),ce.y-d*math.cos(a),ce.z+alt*s),(ce.x+.04*d*math.sin(a),ce.y+.6*s,ce.z+.06),40),abs(ang)/90+alt*.22+abs(dis-4.6)*.12))
        for cam,co in sorted(can,key=lambda q:q[1]):
            m=mide(cam,l['c'],dg)
            v=m[0]*3+max(0,m[1]-.08)*4+co
            if mejor is None or v<mejor[0]: mejor=(v,cam,m)
            if m[0]==0 and m[1]<.1: break
        ok=mejor[2][0]<1 and mejor[2][1]<.30
        for tt in ts:   # comprobar en toda la frase
            pinta(tt); bpy.context.view_layer.update(); letreros(l['c']); m=mide(mejor[1],l['c'],bpy.context.evaluated_depsgraph_get()); ok=ok and m[0]<1.3
        print('MAL',K,l['id'],l['c'],round(peor[0],1),'cerca',round(peor[1],2),[str(q) for q in peor[3]],'->','ARREGLA' if ok else 'SIN SALIDA',[round(q,2) for q in mejor[1][0]],round(mejor[2][0],1),round(mejor[2][1],2),flush=True)
        if l['id'] in('v14','i12','c1','m12'): continue
        if mejor[0]<peor[0]*3+max(0,peor[1]-.08)*4: fx[l['id']]=[[round(q,3) for q in mejor[1][0]],[round(q,3) for q in mejor[1][1]],mejor[1][2]]
    # narrador: cosas pegadas a la cámara, letreros cortados
    for p in PL:
        t=p[0]+(p[1]-p[0])*.6; pinta(t); M.ponc(p[2]); bpy.context.view_layer.update(); C=M.CAM
        for c,A in M.ACT.items():
            if (A.p.h.matrix_world.translation-C.location).length<A.p.r+.55: print('PEGADO',K,round(t,2),c)
        for o in bpy.data.objects:
            if o.type=='FONT' or (o.type=='MESH' and o.name.lower().startswith('text')):
                bb=[o.matrix_world@Vector(v) for v in o.bound_box]; 
                if max(b.z for b in bb)<-10 or max(o.scale)<.05 or o.hide_render: continue
                u=[wcv(S,C,b) for b in bb]; a0,a1,b0,b1=min(v.x for v in u),max(v.x for v in u),min(v.y for v in u),max(v.y for v in u)
                if min(v.z for v in u)<=0 or a1<0 or a0>1 or b1<0 or b0>1: continue
                if a0<.04 or a1>.96 or b0<.03 or b1>.965: print('LETRA',K,round(t,2),(o.data.body if o.type=='FONT' else o.name)[:24],[round(v,2) for v in(a0,a1,b0,b1)])
    json.dump(fx,open(f'fix/{K}.json','w')); print('REVISADO',K,len(fx),'arreglos')
