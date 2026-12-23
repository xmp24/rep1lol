import sys,os,time,math,bpy,argparse
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit
a=argparse.ArgumentParser();a.add_argument('--st',type=int,default=7);a.add_argument('--jobs',required=True,help='A:12.5,B:30 (segundos) o A#0-99 (fotogramas)');a.add_argument('--res',default='540x960');a.add_argument('--spp',type=int,default=8);a.add_argument('--out',default='o');a.add_argument('--mb',type=int,default=0);a.add_argument('--fmt',default='png');a=a.parse_args()
kit.STAGE=a.st
bpy.ops.wm.read_factory_settings(use_empty=True)
import addon_utils;addon_utils.enable("cycles",default_set=True)
import story
from ritmo import tau
sc=bpy.context.scene;cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam;cd.sensor_fit='VERTICAL';cd.clip_end=2000;cd.clip_start=.05
S=story.Stage(a.st);W,Hh=map(int,a.res.split('x'));r=sc.render;r.engine='CYCLES';c=sc.cycles;c.samples=a.spp;c.use_denoising=True;c.max_bounces=3;c.diffuse_bounces=1;c.transmission_bounces=1;c.glossy_bounces=2;c.transparent_max_bounces=24;c.min_transparent_bounces=24;c.use_adaptive_sampling=False;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4;c.denoising_prefilter='FAST'
r.resolution_x=W;r.resolution_y=Hh;r.use_persistent_data=True;sc.view_settings.view_transform='Standard';r.image_settings.file_format='PNG' if a.fmt=='png' else 'JPEG';r.image_settings.quality=97
J=[]
for j in a.jobs.split(','):
    if '#' in j:
        b,q=j.split('#');q=q.split('-');J+=[(b,tau(f/30),f'{b}{f:05d}',f) for f in range(int(q[0]),int(q[-1])+1)]
    else: b,q=j.split(':');J.append((b,float(q),f'{b}_{float(q):05.2f}',None))
os.makedirs(a.out,exist_ok=True)
for b,t,n,f0 in J:
    fn=os.path.abspath(f'{a.out}/{n}.{"png" if a.fmt=="png" else "jpg"}')
    if os.path.exists(fn): continue
    t0=time.time();f=(f0 if f0 is not None else int(round(t*30)))+100;mb=0
    if a.mb:
        a_,z_=(tau(f0/30-1/30),tau(f0/30+1/30)) if f0 is not None else (t-1/26,t+1/26);p0,d0,_=story.cam_at(b,a_);p1,d1,_=story.cam_at(b,z_);mb=(p1-p0).length>.25 or d0.angle(d1)>.035
    cam.animation_data_clear();S.update(b,t,(W,Hh));r.use_motion_blur=bool(mb)
    if mb:
        r.motion_blur_shutter=.26;l=cam.location.copy();e=cam.rotation_euler.copy()
        for k,(p,d) in((-1,(p0,d0)),(1,(p1,d1))):
            cam.location=l+(p-(p0+p1)/2);x=d.to_track_quat('-Z','Y').to_euler('XYZ',e);cam.rotation_euler=x;cam.keyframe_insert('location',frame=f+k);cam.keyframe_insert('rotation_euler',frame=f+k)
        cam.location=l;cam.rotation_euler=e;cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
    sc.frame_set(f);r.filepath=fn;bpy.ops.render.render(write_still=True);print('OK',n,'%.1fs'%(time.time()-t0),'mb' if mb else '',flush=True)
import resource;print('MEM GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
