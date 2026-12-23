import bpy,bmesh,math,random
import numpy as np
from mathutils import Vector,Matrix,Euler
from mathutils.bvhtree import BVHTree
STAGE=7   # 1 shapes 2 clay 3 sun 4 colour 5 people 6 air 7 camera
V=Vector
def rot(rx=0,ry=0,rz=0): return Euler((rx,ry,rz)).to_matrix().to_4x4()
class B:
    """Acumula piezas en una sola malla con varios materiales."""
    def __init__(s): s.v=[];s.f=[];s.m=[];s.sm=[];s.mats=[];s.M=Matrix.Identity(4)
    def mi(s,m):
        if m not in s.mats:s.mats.append(m)
        return s.mats.index(m)
    def add(s,vs,fs,mat,smooth=False,M=None):
        T=s.M@M if M is not None else s.M;o=len(s.v);k=s.mi(mat)
        s.v+=[tuple(T@V(p)) for p in vs];s.f+=[tuple(i+o for i in f) for f in fs];s.m+=[k]*len(fs);s.sm+=[smooth]*len(fs)
    def bm(s,bm,mat,smooth=False,M=None):
        bm.verts.index_update();s.add([v.co[:] for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces],mat,smooth,M);bm.free()
    def box(s,c,size,mat,r=(0,0,0),bev=.02,taper=1,seg=2,jit=0):
        bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
        for v in bm.verts:
            k=taper if v.co.z>0 else 1
            v.co=V((v.co.x*size[0]*k,v.co.y*size[1]*k,v.co.z*size[2]))
            if jit and STAGE>1: v.co+=V([random.uniform(-jit,jit) for _ in range(3)])
        b=min(bev,min(size)*.45)
        if STAGE>1 and b>0: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,profile=.5,affect='EDGES')
        s.bm(bm,mat,STAGE>1 and seg>1,Matrix.Translation(c)@rot(*r))
    def cyl(s,a,b,r0,mat,r1=None,seg=20,cap=True,bev=0):
        a=V(a);b=V(b);r1=r0 if r1 is None else r1;d=b-a;L=d.length;q=d.to_track_quat('Z','Y').to_matrix().to_4x4()
        if STAGE==1: seg=min(seg,10)
        pr=[(r0,0),(r1,L)]
        if bev and STAGE>1: pr=[(r0-bev,0),(r0,bev),(r1,L-bev),(r1-bev,L)]
        vs=[];fs=[]
        for r,z in pr: vs+=[(math.cos(2*math.pi*i/seg)*r,math.sin(2*math.pi*i/seg)*r,z) for i in range(seg)]
        n=len(pr)
        for k in range(n-1): fs+=[(k*seg+i,k*seg+(i+1)%seg,(k+1)*seg+(i+1)%seg,(k+1)*seg+i) for i in range(seg)]
        M=Matrix.Translation(a)@q;s.add(vs,fs,mat,True,M)
        if cap: s.add(vs[:seg],[tuple(range(seg))[::-1]],mat,False,M);s.add(vs[-seg:],[tuple(range(seg))],mat,False,M)
    def lathe(s,prof,mat,M=None,seg=32,smooth=True):
        if STAGE==1: seg=min(seg,12)
        vs=[];fs=[];n=len(prof)
        for r,z in prof: vs+=[(math.cos(2*math.pi*i/seg)*r,math.sin(2*math.pi*i/seg)*r,z) for i in range(seg)]
        for k in range(n-1): fs+=[(k*seg+i,k*seg+(i+1)%seg,(k+1)*seg+(i+1)%seg,(k+1)*seg+i) for i in range(seg)]
        s.add(vs,fs,mat,smooth,M)
    def tube(s,pts,r,mat,seg=8,closed=False,rf=None):
        P=[V(p) for p in pts];n=len(P);vs=[];fs=[];up=V((0,0,1))
        for i,p in enumerate(P):
            t=((P[(i+1)%n]-P[i-1]) if closed else (P[min(i+1,n-1)]-P[max(i-1,0)])).normalized()
            a=t.cross(up)
            if a.length<1e-3:a=t.cross(V((1,0,0)))
            a.normalize();b=t.cross(a);rr=r if rf is None else r*rf(i/(n-1))
            vs+=[tuple(p+a*math.cos(2*math.pi*k/seg)*rr+b*math.sin(2*math.pi*k/seg)*rr) for k in range(seg)]
        for i in range(n if closed else n-1):
            j=(i+1)%n;fs+=[(i*seg+k,j*seg+k,j*seg+(k+1)%seg,i*seg+(k+1)%seg) for k in range(seg)]
        if not closed: fs+=[tuple(range(seg)),tuple((n-1)*seg+k for k in range(seg))[::-1]]
        s.add(vs,fs,mat,True)
    def pillow(s,c,size,mat,e=5,n=10,fn=None,r=(0,0,0),noise=0):
        """Caja hinchada (superelipsoide)."""
        if STAGE==1:n=2 if e>4 else 4
        bm=bmesh.new();bmesh.ops.create_cube(bm,size=2)
        bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=n,use_grid_fill=True)
        ph=random.random()*9
        for v in bm.verts:
            x,y,z=v.co
            if STAGE>1:
                x,y,z=[math.sin(q*math.pi/4)/math.sin(math.pi/4) if e<9 else q for q in (x,y,z)]
                k=(abs(x)**e+abs(y)**e+abs(z)**e)**(1/e);x/=k;y/=k;z/=k
            p=V((x*size[0]/2,y*size[1]/2,z*size[2]/2))
            if noise and STAGE>1: p*=1+noise*math.sin(p.x*7+ph)*math.sin(p.y*6+ph*2)*math.sin(p.z*8+ph)
            v.co=fn(p) if fn else p
        s.bm(bm,mat,STAGE>1,Matrix.Translation(c)@rot(*r))
    def finish(s,name,loc=(0,0,0),coll=None,rz=0):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f)
        for m in s.mats: me.materials.append(m)
        me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',s.sm);me.update()
        o=bpy.data.objects.new(name,me);o.location=loc;o.rotation_euler[2]=rz;(coll or bpy.context.scene.collection).objects.link(o);return o
def inst(o,loc,rz=0,sc=1,name=None,coll=None):
    q=bpy.data.objects.new(name or o.name,o.data);q.location=loc;q.rotation_euler[2]=rz;q.scale=(sc,)*3 if not hasattr(sc,'__len__') else sc
    (coll or bpy.context.scene.collection).objects.link(q);return q
def scatter(name,child,pts,coll=None):
    """pts: (x,y,z,escala,giro). Instancia barata en caras."""
    n=len(pts);p=np.array(pts,float);a=p[:,4];s=p[:,3]*.5;c,q=np.cos(a)*s,np.sin(a)*s;Z=np.zeros(n)
    off=[(-c+q,-q-c),(c+q,q-c),(c-q,q+c),(-c-q,-q+c)]
    v=np.stack([np.stack([p[:,0]+dx,p[:,1]+dy,p[:,2]],1) for dx,dy in off],1).reshape(-1,3)
    me=bpy.data.meshes.new(name);me.from_pydata(v.tolist(),[],np.arange(n*4).reshape(-1,4).tolist());me.update()
    o=bpy.data.objects.new(name,me);(coll or bpy.context.scene.collection).objects.link(o)
    o.instance_type='FACES';o.use_instance_faces_scale=True;o.show_instancer_for_render=False;o.show_instancer_for_viewport=False
    child.parent=o;child.location=(0,0,0);return o
# ---------- ruido ----------
_r=np.random.RandomState(7);_G=_r.rand(256,256)
def vn(x,y,o=0):
    x=np.asarray(x,float)+o*17.3;y=np.asarray(y,float)+o*9.1;xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);fx=x-xi;fy=y-yi
    fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);g=lambda a,b:_G[a&255,b&255]
    return (g(xi,yi)*(1-fx)+g(xi+1,yi)*fx)*(1-fy)+(g(xi,yi+1)*(1-fx)+g(xi+1,yi+1)*fx)*fy
def fbm(x,y,oc=4,o=0): return sum(vn(np.asarray(x)*2**k,np.asarray(y)*2**k,o+k)*.5**k for k in range(oc))/sum(.5**k for k in range(oc))
def ss(a,b,x): t=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return t*t*(3-2*t)
