"""personajes y objetos vivos en OpenGL (llvmpipe) sobre la placa de Cycles: PBR sencillo, sombra blanda, oclusión de contacto"""
import moderngl,numpy as np,math,bpy
from mathutils import Vector,Matrix
VS='''#version 330
in vec3 p; in vec3 n; uniform mat4 M,VP,LS; uniform mat3 N; out vec3 P,Q,W; out vec4 S;
void main(){ vec4 w=M*vec4(p,1.); P=w.xyz; Q=p; W=N*n; S=LS*w; gl_Position=VP*w; }'''
FS='''#version 330
in vec3 P,Q,W; in vec4 S; out vec4 o;
uniform vec3 col,cam,emi; uniform float ro,me,co,bump,esc,var,tr; uniform int flag,recep; uniform vec4 fuv; uniform sampler2D tex; uniform sampler2DShadow smA,smB; uniform float tx;
uniform vec3 kd,kc; uniform int nl; uniform vec4 lp[6]; uniform vec4 ld[6]; uniform vec3 lc[6]; uniform vec3 cA,cB,cG; uniform int ns; uniform vec4 es[14]; uniform float amb; uniform float blando; uniform float zc; uniform float met; uniform vec4 nz; uniform vec3 nc; uniform float alf,um; uniform sampler2D tex2,tex3;
float h3(vec3 p){ p=fract(p*.3183099+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float ru(vec3 x){ vec3 i=floor(x),f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fb(vec3 x){ return ru(x)*.55+ru(x*2.1)*.28+ru(x*4.3)*.17; }
const vec2 D[12]=vec2[12](vec2(-.326,-.406),vec2(-.840,-.074),vec2(-.696,.457),vec2(-.203,.621),vec2(.962,-.195),vec2(.473,-.480),vec2(.519,.767),vec2(.185,-.893),vec2(.507,.064),vec2(.896,.412),vec2(-.322,-.933),vec2(-.792,-.598));
float luz(sampler2DShadow s,vec3 n){ vec3 q=S.xyz/S.w*.5+.5; if(q.x<0.||q.x>1.||q.y<0.||q.y>1.||q.z>1.) return 1.; float r=blando*tx,z=0.; float b=.0012+.0035*(1.-max(0.,dot(n,kd))); for(int i=0;i<28;i++){ float a=float(i)*2.39996,k=sqrt((float(i)+.5)/28.); z+=texture(s,vec3(q.xy+vec2(cos(a),sin(a))*k*r,q.z-b)); } return z/28.; }
vec3 ent(vec3 d,float r){ float t=clamp(d.z/.45,0.,1.); vec3 c=mix(cB,cA,t); float w=mix(.03,.45,r); return mix(cG,c,smoothstep(-w,w,d.z)); }
float D_(float h,float a){ float a2=a*a,d=h*h*(a2-1.)+1.; return a2/(3.1416*d*d); }
float V_(float v,float l,float a){ float k=a*.5+.0001; return .25/((v*(1.-k)+k)*(l*(1.-k)+k)); }
vec3 tono(vec3 c){ float x=min(c.r,min(c.g,c.b)); float f=x<.08?x-6.25*x*x:.04; c-=f; float p=max(c.r,max(c.g,c.b)); if(p<.76) return c; float d=.24; float q=1.-d*d/(p+d-.76); c*=q/p; float g=1.-1./(.15*(p-q)+1.); return mix(c,vec3(q),g); }
vec3 srgb(vec3 c){ c=clamp(c,0.,1.); return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); }
void main(){
 if(P.z<zc) discard; if(recep==2){ o=vec4(col,1.); return; }
 vec3 n=normalize(W),v=normalize(cam-P); if(dot(n,v)<0.) n=-n;
 float oc=0.; for(int i=0;i<ns;i++){ vec3 d=es[i].xyz-P; float L=length(d); if(L>es[i].w*1.03) oc+=max(0.,dot(n,d)/L+.12)*es[i].w*es[i].w/(L*L); } oc=clamp(oc,0.,.9);
 if(recep==1){ float k=max(0.,dot(n,kd)); float lk=dot(kc,vec3(.3,.6,.1))*k; float la=amb+1e-4; float s=luz(smA,n); float d=(lk*(1.-s)+la*oc*1.2)/(lk+la); o=vec4(0,0,0,1.-pow(1.-clamp(d,0.,.97),.4545)); return; }
 vec3 c=col; if(flag==1){ float rq=length(Q.xy)+1e-5; float xx=Q.x; vec2 u=clamp(vec2(xx*fuv.x+fuv.y,Q.z*.5+.5),.002,.998); c=pow(texture(tex,vec2(u.x,u.y)).rgb,vec3(2.2)); }
 vec3 em2=vec3(0.); if(flag>=2){ vec3 q=normalize(Q); vec2 u=vec2(fract(atan(q.y,q.x)/6.283185+.5),asin(clamp(q.z,-1.,1.))/3.141593+.5); vec2 dx=dFdx(u),dy=dFdy(u); if(abs(dx.x)>.5) dx.x=0.; if(abs(dy.x)>.5) dy.x=0.; c=pow(textureGrad(tex,u,dx,dy).rgb,vec3(2.2)); if(flag==3){ float k=clamp((u.x-um+.012)/.024,0.,1.); c=mix(pow(textureGrad(tex2,u,dx,dy).rgb,vec3(2.2)),c,k); em2=vec3(1.,.97,.80)*3.2*k*textureGrad(tex3,u,dx,dy).r; } }
 if(nz.w>0.) c=mix(c,nc,smoothstep(nz.x-nz.y,nz.x+nz.y,Q.z+(fb(Q*nz.z)-.5)*nz.w));
 if(var>0.) c*=1.+var*clamp((fb(Q*esc)-.5)*3.6,-1.,1.);
 if(bump>0.){ float e=.35/esc,z=fb(Q*esc); vec3 g=vec3(fb((Q+vec3(e,0,0))*esc)-z,fb((Q+vec3(0,e,0))*esc)-z,fb((Q+vec3(0,0,e))*esc)-z); n=normalize(n-g*bump*1.1); }
 float nv=max(dot(n,v),.02),a=max(ro*ro,.004); vec3 F0=mix(vec3(.04),c,me),df=c*(1.-me); vec3 r=reflect(-v,n);
 vec3 L=vec3(0.); float sk=luz(smB,n);
 vec3 am=ent(n,1.)*.92*(1.-oc); L+=df*am; vec3 Fe=F0+(max(vec3(1.-ro),F0)-F0)*pow(1.-nv,5.); vec3 en=ent(r,ro); if(me>.5){ float cj=smoothstep(.12,.34,r.z)*(1.-smoothstep(.62,.86,r.z))*(.55+.45*sin(atan(r.y,r.x)*3.)); en=en*.55+cG*.35*step(r.z,0.)+vec3(1.,.97,.9)*cj*met; } L+=Fe*en*(1.-oc*.8)*(me>.5?1.25:.42);
 float Fc=co*(.04+.55*pow(1.-nv,5.)); L=L*(1.-Fc)+Fc*ent(r,.1)*(1.-oc);
 for(int i=0;i<nl;i++){ vec3 l; float at=1.,an; if(lp[i].w<.5){ l=ld[i].xyz; an=ld[i].w; } else { vec3 d=lp[i].xyz-P; float q=dot(d,d); l=d/sqrt(q); at=1./max(q,.25); if(lp[i].w<1.5) at*=max(0.,dot(-l,ld[i].xyz)); an=ld[i].w/sqrt(q); }
  float nl_=dot(n,l); float wr=clamp(nl_*(1./(1.+an*.5))+an*.22,0.,1.); if(wr<=0.) continue; float s=i==0?sk:1.; vec3 E=lc[i]*at*wr*s; vec3 h=normalize(l+v); float nh=max(dot(n,h),0.),hv=max(dot(h,v),0.); float a2=clamp(a+an*.35,0.,1.); vec3 F=F0+(1.-F0)*pow(1.-hv,5.);
  L+=E*(df*.3183*(1.-F)+D_(nh,a2)*V_(nv,max(nl_,.02),a2)*F*pow(a/a2,1.)); if(co>0.){ float b2=clamp(.035+an*.35,0.,1.); L+=E*co*D_(nh,b2)*V_(nv,max(nl_,.02),b2)*(.04+.96*pow(1.-hv,5.))*(.035/b2+.25); } }
 L+=emi+em2; float al=1.; if(tr>0.){ float f=.03+.97*pow(1.-nv,4.); vec3 R=ent(r,.03)*f; for(int i=0;i<nl;i++){ vec3 l=lp[i].w<.5?ld[i].xyz:normalize(lp[i].xyz-P); R+=lc[i]*pow(max(dot(r,l),0.),220.)*(lp[i].w<.5?1.2:.02); } al=clamp(max(R.r,max(R.g,R.b))+.05,0.,1.); o=vec4(srgb(tono(R/max(al,.01)))*al,al); return; }
 o=vec4(srgb(tono(L)),1.); if(alf<1.) o*=alf;
}'''
VZ='''#version 330
in vec3 p; uniform mat4 MVP; void main(){ gl_Position=MVP*vec4(p,1.); }'''
FZ='''#version 330
void main(){}'''
def m4(M): return np.array(M,dtype='f4').T.tobytes()
class GL:
    def __init__(s,W,H,quien,placa,recep,cap):
        """quien: objetos vivos · placa: decorado (tapa y recibe sombra)"""
        s.W,s.H=W,H; c=s.c=moderngl.create_standalone_context(backend='egl'); s.p=c.program(vertex_shader=VS,fragment_shader=FS); s.z=c.program(vertex_shader=VZ,fragment_shader=FZ)
        sm=min(4,c.info['GL_MAX_SAMPLES']); s.fb=c.framebuffer([c.renderbuffer((W,H),4,samples=sm)],c.depth_renderbuffer((W,H),samples=sm)); s.out=c.framebuffer([c.renderbuffer((W,H),4)])
        s.SM=[]; s.ts=3072
        for _ in range(2): t=c.depth_texture((s.ts,s.ts)); t.compare_func='<='; t.repeat_x=t.repeat_y=False; s.SM.append((t,c.framebuffer(depth_attachment=t)))
        s.tex={}; s.dg=bpy.context.evaluated_depsgraph_get(); s.mesh={}; s.V=[]; s.R=[]; s.T=[]
        for o in quien: s.mete(o,s.V)
        for o in placa: s.mete(o,s.R,True)
        s.estat=[r for r in s.R]
    def geo(s,o,din=False):
        k=(o.data.name,o.type,len(o.modifiers) and o.name)
        if not din and k in s.mesh: return s.mesh[k]
        e=o.evaluated_get(s.dg); m=e.to_mesh(); m.calc_loop_triangles(); nt=len(m.loop_triangles); L=[]
        if nt:
            nv=len(m.vertices); co=np.empty(nv*3,'f4'); m.vertices.foreach_get('co',co); co=co.reshape(-1,3); tr=np.empty(nt*3,'i4'); m.loop_triangles.foreach_get('vertices',tr); lp=np.empty(nt*3,'i4'); m.loop_triangles.foreach_get('loops',lp); nn=np.empty(len(m.loops)*3,'f4'); m.corner_normals.foreach_get('vector',nn); nn=nn.reshape(-1,3); mi=np.empty(nt,'i4'); m.loop_triangles.foreach_get('material_index',mi)
            A=np.hstack([co[tr],nn[lp]]).astype('f4').reshape(nt,3,6)
            for q in np.unique(mi): B=A[mi==q]; b=s.c.buffer(B.tobytes()); L.append((s.c.vertex_array(s.p,[(b,'3f 3f','p','n')]),s.c.vertex_array(s.z,[(b,'3f 12x','p')]),int(q)))
            bb=(co.min(0),co.max(0))
        else: bb=(np.zeros(3),np.zeros(3))
        mats=[x for x in e.data.materials]; e.to_mesh_clear(); s.mesh[k]=(L,bb); return L,bb
    def mete(s,o,D,rec=False):
        if o.type not in('MESH','CURVE','FONT'): return
        dina=not rec and o.type=='MESH' and (o.get('np') or o.get('din'))
        if dina:
            n=len(o.data.vertices); m=o.data; m.calc_loop_triangles(); tr=np.empty(len(m.loop_triangles)*3,'i4'); m.loop_triangles.foreach_get('vertices',tr); b=s.c.buffer(reserve=len(tr)*24,dynamic=True); L=[(s.c.vertex_array(s.p,[(b,'3f 3f','p','n')]),s.c.vertex_array(s.z,[(b,'3f 12x','p')]),0)]; D.append(dict(o=o,L=L,bb=None,m=[s.mat(o.data.materials[0])],din=(b,tr,n,bool(o.get('np'))))); return
        L,bb=s.geo(o); 
        if L: D.append(dict(o=o,L=L,bb=bb,m=[s.mat(x) for x in o.data.materials] or [None],din=None))
    def mat(s,m):
        if m is None: return dict(col=(.8,.8,.8))
        if m.name in s.tex: return s.tex[m.name]
        N=m.node_tree.nodes; b=next((x for x in N if x.type=='BSDF_PRINCIPLED'),None)
        if b is None or any(x.type=='BSDF_TRANSPARENT' for x in N): d=dict(tr=1.,col=(1,1,1)); s.tex[m.name]=d; return d
        g=lambda k:b.inputs[k].default_value; e=g('Emission Strength'); d=dict(col=tuple(g('Base Color'))[:3],ro=g('Roughness'),me=g('Metallic'),co=g('Coat Weight'),al=g('Alpha'),emi=tuple(c*e for c in tuple(g('Emission Color'))[:3]) if e else (0,0,0))
        im=next((x for x in N if x.type=='TEX_IMAGE'),None)
        if im:
            a=np.array(im.image.pixels[:],'f4').reshape(im.image.size[1],im.image.size[0],-1); t=s.c.texture(im.image.size[:],a.shape[2],(np.clip(a,0,1)*255).astype('u1').tobytes()); t.build_mipmaps(); t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); t.anisotropy=4.; t.repeat_y=False; mp=next((x for x in N if x.type=='MAPPING'),None)
            if mp: t.repeat_x=False; d.update(tex=t,fuv=(mp.inputs['Scale'].default_value[0],mp.inputs['Location'].default_value[0],0,0),fl=1)
            else:
                ims=[x for x in N if x.type=='TEX_IMAGE']; d.update(tex=t,fuv=(0,0,0,0),fl=2)
                if len(ims)==3:
                    o3=[]
                    for y in ims[1:]: a=np.array(y.image.pixels[:],'f4').reshape(y.image.size[1],y.image.size[0],-1); q=s.c.texture(y.image.size[:],a.shape[2],(np.clip(a,0,1)*255).astype('u1').tobytes()); q.build_mipmaps(); q.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); q.repeat_y=False; o3.append(q)
                    d.update(fl=3,t2=o3[0],t3=o3[1],um=next(x for x in N if x.type=='MATH' and x.operation=='SUBTRACT').inputs[1],emi=(0,0,0))
        no=next((x for x in N if x.type=='TEX_NOISE'),None)
        if no: d['esc']=no.inputs['Scale'].default_value; bu=next((x for x in N if x.type=='BUMP'),None); d['bump']=bu.inputs['Strength'].default_value if bu else 0; hu=next((x for x in N if x.type=='MAP_RANGE'),None); d['var']=(hu.inputs[4].default_value-1) if hu else 0
        if m.get('nz'): d['nz']=tuple(m['nz']); d['nc']=tuple(m['nc'])
        s.tex[m.name]=d; return d
    def luces(s,suelo=(.35,.33,.30),foco=(0,1,1),rebote=.07):
        """lee las luces de la escena; la principal manda la sombra"""
        L=[]; F=Vector(foco)
        for o in bpy.context.scene.objects:
            if o.type!='LIGHT' or o.data.energy<=0: continue
            l=o.data; d=-(o.matrix_world.to_quaternion()@Vector((0,0,1))); c=Vector(l.color)
            if l.type=='SUN': L.append((l.energy*max(.05,-d.z),0,(0,0,0),tuple(-d),max(.03,l.angle*.5),tuple(c*l.energy)))
            else:
                p=o.matrix_world.translation; q=(p-F).length_squared; I=l.energy/math.pi if l.type=='AREA' else l.energy/(4*math.pi)*1.0; I=I*(.32 if l.type=='POINT' else 1.); co=max(0,(F-p).normalized().dot(d)) if l.type=='AREA' else 1; L.append((I*co/q,1 if l.type=='AREA' else 2,tuple(p),tuple(d),l.size*.5 if l.type=='AREA' else l.shadow_soft_size,tuple(c*I)))
        L.sort(key=lambda a:-a[0]); s.L=L[:6]; w=bpy.context.scene.world; b=next(q for q in w.node_tree.nodes if q.type=='BACKGROUND'); f=b.inputs[1].default_value; e=next(q for q in w.node_tree.nodes if q.type=='VALTORGB').color_ramp.elements; s.cB=tuple(x*f for x in e[0].color[:3]); s.cA=tuple(x*f for x in e[1].color[:3])
        am=sum(.5*(a+b) for a,b in zip(s.cA,s.cB))/3; kE=sum(a[0] for a in s.L); s.cG=tuple(min(.34,g*(am*.8+kE*(.30 if s.L[0][1]==0 else .12))) for g in suelo); s.F=F
        if not any(a[1]==0 for a in s.L): q=sum(a[0] for a in s.L)*rebote; s.cA=tuple(x+q*g for x,g in zip(s.cA,(1,.97,.94))); s.cB=tuple(x+q*g for x,g in zip(s.cB,(1,.97,.94))); am+=q
        s.amb=am*math.pi*.9+sum(a[0]*.33*sum(a[5])/max(1e-6,max(a[5]))*.0+a[0] for a in s.L[1:])*.75
    def pinta(s,cam,lens,vis,esferas,centro=None,radio=9.,todo=False,espejo=None):
        """cam: matriz de mundo de la cámara. Devuelve RGBA de pantalla (premultiplicado)"""
        c=s.c; p=s.p; W,H=s.W,s.H; n,f=.08,420.; fx=lens/36*2; fy=fx*W/H; PR=np.array([[fx,0,0,0],[0,fy,0,0],[0,0,-(f+n)/(f-n),-2*f*n/(f-n)],[0,0,-1,0]],'f8'); V=np.linalg.inv(np.array(cam)); VP=PR@V
        cp=np.array(cam)[:3,3]; k=s.L[0]; D=Vector(k[3]) if k[1]==0 else (Vector(k[2])-s.F); d=D.normalized(); C_=Vector(centro or (0,1,1)); R=radio
        ej=Vector((0,0,1)) if abs(d.z)<.95 else Vector((0,1,0)); X=ej.cross(d).normalized(); Y=d.cross(X); LV=np.eye(4)
        LV[0,:3],LV[1,:3],LV[2,:3]=X,Y,d; 
        if k[1]==0: q=C_+d*60; LP=np.diag([1/R,1/R,-2/119.,1.]); LP[2,3]=-(120+1)/119.
        else:
            q=Vector(k[2]); fo=1.05; LP=np.array([[1/fo,0,0,0],[0,1/fo,0,0],[0,0,-(40+.3)/(39.7),-2*40*.3/39.7],[0,0,-1,0]])
        LV[:3,3]=-LV[:3,:3]@np.array(q); LS=LP@LV
        MV=[]; 
        for r in vis: 
            if r['din']: s.sube(r)
            MV.append(np.array(r['o'].matrix_world))
        if not hasattr(s,'MR'): s.MR=[np.array(r['o'].matrix_world) for r in s.R]
        c.enable(moderngl.DEPTH_TEST); c.disable(moderngl.BLEND); c.disable(moderngl.CULL_FACE)
        tran=[bool(r['m'][0] and (r['m'][0].get('tr') or r['m'][0].get('al',1)<.99)) for r in vis]
        for i,(t,fb) in enumerate(s.SM):
            fb.use(); c.viewport=(0,0,s.ts,s.ts); fb.clear(depth=1.)
            for r,M,x in zip(vis,MV,tran):
                if x or r['o'].get('nosom'): continue
                s.z['MVP'].write((LS@M).astype('f4').T.tobytes()); [a[1].render() for a in r['L']]
            if i==1:
                for r,M in zip(s.R,s.MR): 
                    if r['o'].get('nosom'): continue
                    s.z['MVP'].write((LS@M).astype('f4').T.tobytes()); [a[1].render() for a in r['L']]
        s.fb.use(); c.viewport=(0,0,W,H); s.fb.clear(0,0,0,0,1.)
        def u(k_,v):
            if k_ in p: p[k_].value=v
        p['VP'].write(VP.astype('f4').T.tobytes()); p['LS'].write(LS.astype('f4').T.tobytes()); u('cam',tuple(cp)); u('kd',tuple(d)); ke=k[0]/max(.05,d.z) if k[1]==0 else k[0]; mx=max(k[5]); u('kc',tuple(x/mx*ke for x in k[5])); u('amb',float(s.amb)); u('met',min(1.6,.25+sum(l[0] for l in s.L)*.16)); u('nl',len(s.L)); P_=np.zeros((6,4),'f4'); D_=np.zeros((6,4),'f4'); Cc=np.zeros((6,3),'f4')
        for i,l in enumerate(s.L): P_[i]=(*l[2],l[1]); D_[i]=(*l[3],l[4]); Cc[i]=l[5]
        p['lp'].write(P_.tobytes()); p['ld'].write(D_.tobytes()); p['lc'].write(Cc.tobytes()); u('cA',s.cA); u('cB',s.cB); u('cG',s.cG); E=sorted(esferas,key=lambda e:-e[3]/max(.5,math.dist(e[:3],cp)))[:14]; u('ns',len(E)); Z=np.zeros((14,4),'f4'); 
        if E: Z[:len(E)]=E
        p['es'].write(Z.tobytes()); s.SM[0][0].use(1); s.SM[1][0].use(2); u('smA',1); u('smB',2); u('tex',0); u('tx',1./s.ts); u('blando',(max(k[4],.02)*(s.ts/(2*R))*1.6 if k[1]==0 else k[4]*s.ts*.05)+2.2)
        # 1) el decorado: sólo profundidad y oscurecimiento
        u('zc',-1e6); u('recep',1); u('alf',1.)
        for r,M in (zip(s.R,s.MR) if not todo else ()):
            p['M'].write(M.astype('f4').T.tobytes()); p['N'].write(np.linalg.inv(M[:3,:3]).astype('f4').tobytes()); [a[0].render() for a in r['L']]
        u('recep',0)
        def una(r,M):
            p['M'].write(M.astype('f4').T.tobytes()); p['N'].write(np.linalg.inv(M[:3,:3]+np.eye(3)*1e-9).astype('f4').tobytes())
            for a in r['L']:
                m=r['m'][min(a[2],len(r['m'])-1)]; u('col',m['col']); u('ro',float(m.get('ro',.5))); u('me',float(m.get('me',0))); u('co',float(m.get('co',0))); u('emi',m.get('emi',(0,0,0))); u('bump',float(m.get('bump',0))); u('var',float(m.get('var',0))); u('esc',float(m.get('esc',10))); u('tr',float(m.get('tr',0))); t=m.get('tex'); u('flag',m.get('fl',1) if t else 0); u('alf',float(m.get('al',1))); u('nz',m.get('nz',(0,0,0,0))); u('nc',m.get('nc',(1,1,1)))
                if t: t.use(0); u('fuv',m['fuv'])
                if m.get('fl')==3: m['t2'].use(3); m['t3'].use(4); u('tex2',3); u('tex3',4); u('um',float(m['um'].default_value))
                a[0].render()
        if todo: [una(r,M) for r,M in zip(s.R,s.MR)]
        for r,M,x in zip(vis,MV,tran):
            if not x: una(r,M)
        if any(tran):
            c.enable(moderngl.BLEND); c.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA); s.fb.depth_mask=False
            for r,M,x in sorted([z for z in zip(vis,MV,tran) if z[2]],key=lambda z:-math.dist(z[1][:3,3],cp)): una(r,M)
            s.fb.depth_mask=True; c.disable(moderngl.BLEND)
        c.copy_framebuffer(s.out,s.fb); I=np.frombuffer(s.out.read(components=4),'u1').reshape(H,W,4)[::-1]
        if not espejo or todo: return I,None
        # reflejo en suelos brillantes
        z0,sel=espejo; w2,h2=W//2,H//2
        if not hasattr(s,'f2'): s.f2=c.framebuffer([c.renderbuffer((w2,h2),4)],c.depth_renderbuffer((w2,h2)))
        s.f2.use(); c.viewport=(0,0,w2,h2); s.f2.clear(0,0,0,0,1.); u('recep',2)
        for G_ in (list(zip(s.R,s.MR)),[a for a,x in zip(zip(vis,MV),tran) if not x]):
            for r,M in G_: u('col',(1.,1.,1.) if r in s.R and r['o'].get('c')=='suelo' and M[2,3]+r['bb'][1][2]<z0+.12 else (0.,0.,0.)); p['M'].write(M.astype('f4').T.tobytes()); p['N'].write(np.eye(3,dtype='f4').tobytes()); [a[0].render() for a in r['L']]
        ma=np.frombuffer(s.f2.read(components=4),'u1').reshape(h2,w2,4)[::-1,:,0]; Mi=np.diag([1.,1.,-1.,1.]); Mi[2,3]=2*z0; p['VP'].write((VP@Mi).astype('f4').T.tobytes()); u('cam',(cp[0],cp[1],2*z0-cp[2])); u('recep',0); u('zc',z0); s.f2.clear(0,0,0,0,1.)
        for r,M,x in zip(vis,MV,tran):
            if not x: una(r,M)
        E2=np.frombuffer(s.f2.read(components=4),'u1').reshape(h2,w2,4)[::-1]; u('zc',-1e6); return I,(E2,ma)
    def sube(s,r):
        b,tr,n,plano=r['din']; co=np.empty(n*3,'f4'); r['o'].data.vertices.foreach_get('co',co); co=co.reshape(-1,3); T=co[tr].reshape(-1,3,3)
        if plano: nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; nn=np.repeat(nn[:,None],3,1)
        else: nn=T/ (np.linalg.norm(T,axis=2,keepdims=True)+1e-9)
        b.write(np.concatenate([T,nn],2).astype('f4').tobytes())
