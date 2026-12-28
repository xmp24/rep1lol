#include <math.h>
#include <stdint.h>
#define PI 3.14159265358979f
#define ND 10
typedef struct{const uint8_t*p[4];int w[4],h[4];const float*a;int aw,ah;float b[4];float k;int on;}Det; /* b en grados lo0 lo1 la0 la1; k px/rad */
typedef struct{const uint8_t*b[6];int w[6],h[6],nl;const uint8_t*noc;int nw,nh;const uint8_t*nub;int cw,ch;const float*alt;int aw,ah;Det d[ND];int nd;}Mundo;
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline void s3(const uint8_t*p,int w,int h,float u,float v,int wr,float*o){float x=u*w-.5f,y=v*h-.5f;int xi=(int)floorf(x),yi=(int)floorf(y);float fx=x-xi,fy=y-yi;int x0,x1;
 if(wr){x0=((xi%w)+w)%w;x1=(x0+1)%w;}else{x0=xi<0?0:xi>w-1?w-1:xi;x1=xi+1<0?0:xi+1>w-1?w-1:xi+1;}int y0=yi<0?0:yi>h-1?h-1:yi,y1=yi+1<0?0:yi+1>h-1?h-1:yi+1;
 const uint8_t*a=p+3L*((long)y0*w+x0),*b=p+3L*((long)y0*w+x1),*c=p+3L*((long)y1*w+x0),*d=p+3L*((long)y1*w+x1);for(int k=0;k<3;k++)o[k]=(a[k]*(1-fx)+b[k]*fx)*(1-fy)+(c[k]*(1-fx)+d[k]*fx)*fy;}
static inline float s1(const uint8_t*p,int w,int h,float u,float v){float x=u*w-.5f,y=v*h-.5f;int xi=(int)floorf(x),yi=(int)floorf(y);float fx=x-xi,fy=y-yi;int x0=((xi%w)+w)%w,x1=(x0+1)%w,y0=yi<0?0:yi>h-1?h-1:yi,y1=yi+1>h-1?h-1:yi+1<0?0:yi+1;return(p[(long)y0*w+x0]*(1-fx)+p[(long)y0*w+x1]*fx)*(1-fy)+(p[(long)y1*w+x0]*(1-fx)+p[(long)y1*w+x1]*fx)*fy;}
static inline float sf(const float*p,int w,int h,float u,float v,int wr){float x=u*w-.5f,y=v*h-.5f;int xi=(int)floorf(x),yi=(int)floorf(y);float fx=x-xi,fy=y-yi;fx=fx*fx*(3-2*fx)*.5f+fx*.5f;fy=fy*fy*(3-2*fy)*.5f+fy*.5f;int x0,x1;if(wr){x0=((xi%w)+w)%w;x1=(x0+1)%w;}else{x0=xi<0?0:xi>w-1?w-1:xi;x1=xi+1<0?0:xi+1>w-1?w-1:xi+1;}int y0=yi<0?0:yi>h-1?h-1:yi,y1=yi+1<0?0:yi+1>h-1?h-1:yi+1;return(p[(long)y0*w+x0]*(1-fx)+p[(long)y0*w+x1]*fx)*(1-fy)+(p[(long)y1*w+x0]*(1-fx)+p[(long)y1*w+x1]*fx)*fy;}
static inline float borde(const Det*d,float lo,float la){float mx=(d->b[1]-d->b[0])*.12f,my=(d->b[3]-d->b[2])*.12f;float e=fminf(fminf((lo-d->b[0])/mx,(d->b[1]-lo)/mx),fminf((la-d->b[2])/my,(d->b[3]-la)/my));return ss(0,1,e);}
float alt(const Mundo*m,float lon,float lat){float h=sf(m->alt,m->aw,m->ah,lon/(2*PI)+.5f,.5f-lat/PI,1);float lo=lon*180/PI,la=lat*180/PI;for(int j=0;j<m->nd;j++){const Det*d=&m->d[j];if(!d->on||lo<=d->b[0]||lo>=d->b[1]||la<=d->b[2]||la>=d->b[3])continue;float w=borde(d,lo,la);h+=(sf(d->a,d->aw,d->ah,(lo-d->b[0])/(d->b[1]-d->b[0]),(d->b[3]-la)/(d->b[3]-d->b[2]),0)-h)*w;}return h;}
void altv(const Mundo*m,const float*lo,const float*la,int n,float*o){for(int i=0;i<n;i++)o[i]=alt(m,lo[i],la[i]);}
static void color(const Mundo*m,float lon,float lat,float fp,float*c){ /* fp huella en rad */
 float U=lon/(2*PI)+.5f,V=.5f-lat/PI,tx=fp*m->w[0]/(2*PI),lv=cl(log2f(tx>1e-9f?tx:1e-9f)+.05f,0,m->nl-1.001f);int l=(int)lv;float f=lv-l,q[3];s3(m->b[l],m->w[l],m->h[l],U,V,1,c);if(f>.01f){s3(m->b[l+1],m->w[l+1],m->h[l+1],U,V,1,q);for(int k=0;k<3;k++)c[k]+=(q[k]-c[k])*f;}
 float lo=lon*180/PI,la=lat*180/PI;for(int j=0;j<m->nd;j++){const Det*d=&m->d[j];if(!d->on||lo<=d->b[0]||lo>=d->b[1]||la<=d->b[2]||la>=d->b[3])continue;float t=fp*d->k;float w=ss(7.f,3.2f,t);if(w<=0)continue;w*=borde(d,lo,la);float lv=cl(log2f(t>1e-6f?t:1e-6f)+.05f,0,2.99f);int l=(int)lv;float f=lv-l,u=(lo-d->b[0])/(d->b[1]-d->b[0]),v=(d->b[3]-la)/(d->b[3]-d->b[2]),r[3];s3(d->p[l],d->w[l],d->h[l],u,v,0,q);if(f>.01f){s3(d->p[l+1],d->w[l+1],d->h[l+1],u,v,0,r);for(int k=0;k<3;k++)q[k]+=(r[k]-q[k])*f;}for(int k=0;k<3;k++)c[k]+=(q[k]-c[k])*w;}}
static float relieve(const Mundo*m,float lon,float lat,float fp,float h0,float cs){float d=fmaxf(fp*1.1f,1.2e-6f),mts=2*d*6371000;float gx=(alt(m,lon+d/cs,lat)-alt(m,lon-d/cs,lat))/mts,gy=(alt(m,lon,lat+d)-alt(m,lon,lat-d))/mts;float km=fp*6371;float s=6.2f*powf(cl(km/5,1e-5f,2.2f),.62f);if(s>9)s=9;return (gx*.72f-gy*.72f)*s;}
#ifdef BORR
#define N1 44
#define NMIN 9
#define PASO_ .018f
#else
#define N1 150
#define NMIN 22
#define PASO_ .006f
#endif
static int choque(const Mundo*m,const float*P,const float*d,float pd,float q,float R0,float ex,float hm,float*T){float Rb=1+R0,Rm=Rb+ex*hm;if(pd>=0||q>=Rm*Rm)return 0;float tb=q<Rb*Rb?-pd-sqrtf(Rb*Rb-q):-1;if(ex<=0){*T=tb;return tb>0;}
 float pp=q+pd*pd,t0=-pd-sqrtf(Rm*Rm-q),t1=tb>0?tb:-pd+sqrtf(Rm*Rm-q);if(pp<Rm*Rm)t0=1e-6f;int N=(int)cl((t1-t0)/(t0*PASO_+1e-7f),NMIN,N1);float dt=(t1-t0)/N,lt=t0,hit=-1;
 #define DENTRO(tt) ({float p[3]={P[0]+d[0]*(tt),P[1]+d[1]*(tt),P[2]+d[2]*(tt)};float rr=sqrtf(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]);float h=alt(m,atan2f(p[1],p[0]),asinf(cl(p[2]/rr,-1,1)));if(h<0)h=0;rr<=Rb+ex*h;})
 for(int s=1;s<=N;s++){float tt=t0+dt*s;if(DENTRO(tt)){hit=tt;break;}lt=tt;}
 if(hit>0){for(int s=0;s<7;s++){float tt=.5f*(lt+hit);if(DENTRO(tt))hit=tt;else lt=tt;}*T=hit;return 1;}if(tb>0){*T=tb;return 1;}return 0;}
static int choque2(const Mundo*m,const float*P,const float*d,float ex,float tr,float dl,float*T){float Rb=1;float lt=tr-dl,hit=tr+dl;if(lt<1e-6f)lt=1e-6f;if(DENTRO(lt)||!DENTRO(hit))return 0;for(int s=0;s<5;s++){float tt=.5f*(lt+hit);if(DENTRO(tt))hit=tt;else lt=tt;}*T=hit;return 1;}
/* globo completo sobre fondo out; ll: lon,lat,t (9=nada) ; sh: dia, luz, _ */
void globo(const Mundo*m,const double*camd,float foco,float ocx,float ocy,float ex,float hm,const float*sol,float rot,float nubes,float noche,int SS,int W,int H,uint8_t*out,float*ll,float*sh){
 float cam[12];for(int i=0;i<12;i++)cam[i]=camd[i];const float*P=cam,*r=cam+3,*u=cam+6,*f=cam+9;double ppd=camd[0]*camd[0]+camd[1]*camd[1]+camd[2]*camd[2];float pp=ppd;
 #pragma omp parallel for schedule(dynamic,6)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){long i=(long)y*W+x;uint8_t*o=out+3*i;float A[3]={0,0,0},tr=-1;ll[2*i]=9;ll[2*i+1]=0;
  for(int s=0;s<SS;s++){static const float OX[4]={.375f,.875f,.125f,.625f},OY[4]={.125f,.375f,.625f,.875f};float ax=SS==1?.5f:OX[s],ay=SS==1?.5f:OY[s];
   float a=(x+ax-ocx)/foco,b=-(y+ay-ocy)/foco,d[3],n=1/sqrtf(1+a*a+b*b);for(int k=0;k<3;k++)d[k]=(f[k]+a*r[k]+b*u[k])*n;double pd_=camd[0]*(double)d[0]+camd[1]*(double)d[1]+camd[2]*(double)d[2];float pd=pd_,q=(float)(ppd-pd_*pd_);
   float c[3]={o[0],o[1],o[2]},t=-1;int hit=0;if(ex>0&&s>0&&tr>0)hit=choque2(m,P,d,ex,tr,tr*.012f,&t);if(!hit)hit=choque(m,P,d,pd,q,0,ex,hm,&t);if(s==0&&hit)tr=t;
   if(!hit){float bb=sqrtf(q>0?q:0),e=bb-1;if(pd<0&&e>0){float k=-pd;float N0[3]={P[0]+k*d[0],P[1]+k*d[1],P[2]+k*d[2]};float sl=(N0[0]*sol[0]+N0[1]*sol[1]+N0[2]*sol[2])/bb;float li=.30f+.70f*ss(-.55f,.75f,sl);
      float g=(expf(-e/.0085f)*.95f+expf(-e/.045f)*.30f)*li;float px=1.6f/foco*(-pd);float cap=(1-ss(.052f-px,.052f+px,e))*(.10f+.16f*ss(.0f,.052f,e))*li+expf(-powf((e-.0505f)/(.0022f+px*.6f),2))*.30f*li;c[0]+=(g+cap)*250;c[1]+=(g+cap)*172;c[2]+=(g+cap*.8f)*92;}}
   else{float p[3]={P[0]+d[0]*t,P[1]+d[1]*t,P[2]+d[2]*t},rr=1/sqrtf(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]);float N[3]={p[0]*rr,p[1]*rr,p[2]*rr};float lon=atan2f(N[1],N[0]),lat=asinf(cl(N[2],-1,1)),cs=fmaxf(cosf(lat),.05f);if(s==0||ll[2*i]>8){ll[2*i]=lon;ll[2*i+1]=lat;}
    float nv=cl(-(N[0]*d[0]+N[1]*d[1]+N[2]*d[2]),.02f,1),fp=t/foco/powf(nv,.42f)*(SS>1?.62f:1);color(m,lon,lat,fp,c);float h0=alt(m,lon,lat);int agua=c[0]>c[1]*1.06f&&c[0]>c[2]*1.5f;
    float rl=relieve(m,lon,lat,fp,h0,cs);rl=agua?cl(rl*1.25f,-.42f,.5f):cl(rl,-.45f,.45f);float nl=N[0]*sol[0]+N[1]*sol[1]+N[2]*sol[2],D=noche>0?1-(1-ss(-.16f,.20f,nl))*noche:1;float li=.70f+.42f*ss(-.1f,.95f,nl);float L=(.114f*c[0]+.587f*c[1]+.299f*c[2]);
    float nz=0;if(D<.99f){nz=s1(m->noc,m->nw,m->nh,lon/(2*PI)+.5f,.5f-lat/PI);nz=cl((nz-20)*2.3f,0,255);}
    for(int k=0;k<3;k++)c[k]*=1+rl;
    if(agua){float hv[3]={sol[0]-d[0],sol[1]-d[1],sol[2]-d[2]};float hn=1/sqrtf(hv[0]*hv[0]+hv[1]*hv[1]+hv[2]*hv[2]);float sp=(hv[0]*N[0]+hv[1]*N[1]+hv[2]*N[2])*hn;sp=powf(cl(sp,0,1),38)*34+powf(cl(sp,0,1),260)*46;c[0]+=sp;c[1]+=sp*.96f;c[2]+=sp*.8f;}
    float nc[3]={c[0]*.30f+24+nz*.45f,c[1]*.23f+11+nz*.95f,c[2]*.17f+8+nz*1.3f};for(int k=0;k<3;k++)c[k]=nc[k]*(1-D)+c[k]*li*D;
    if(nubes>0){float cu=lon/(2*PI)+.5f+rot,cv=.5f-lat/PI,cc=cl((s1(m->nub,m->cw,m->ch,cu,cv)-46)/200,0,1),so=cl((s1(m->nub,m->cw,m->ch,cu+.0014f,cv-.0014f)-46)/200,0,1);cc*=nubes;float w=1-.4f*so*nubes*D;for(int k=0;k<3;k++){c[k]*=w;c[k]+=((34+218*D*li)-c[k])*cc;}}
    float fr=powf(1-nv,3.4f),fs=(.22f+.78f*ss(-.5f,.7f,nl))*(pp>1.02f?1:.4f);c[0]+=fr*215*fs;c[1]+=fr*146*fs;c[2]+=fr*70*fs;
    if(ex>0){float hz=1-expf(-t*(pp<1.4f?1/.16f:.0f));hz*=ss(.10f,.015f,sqrtf(pp)-1);c[0]+=(238-c[0])*hz*.75f;c[1]+=(196-c[1])*hz*.75f;c[2]+=(150-c[2])*hz*.75f;}for(int k=0;k<3;k++)if(c[k]>196)c[k]=196+(c[k]-196)*.55f;
    if(s==0){sh[3*i]=D;sh[3*i+1]=li*(1+cl(rl*1.1f,-.3f,.3f));sh[3*i+2]=fr*fs;}}
   for(int k=0;k<3;k++)A[k]+=cl(c[k],0,255);}
  for(int k=0;k<3;k++)o[k]=(uint8_t)cl(A[k]/SS+.5f,0,255);}
}
/* pieza de país: color de bandera por rayo directo. mask, bis(mascara difuminada), Rm rotación (fila), cen, esc */
void pieza(const Mundo*m,const double*camd,float foco,float ocx,float ocy,float R0,float ex,float hm,const float*sol,float noche,int W,int x0,int y0,int x1,int y1,const uint8_t*mask,const uint8_t*bis,int bw,const uint8_t*fl,int fw,int fh,const float*Rm,const float*cen,float esc,float lon0,float lat0,float kx,float ky,float alfa,const float*ori,float wr,float mtn,float brillo,const float*lluz,uint8_t*out){
 float cam[12];for(int i=0;i<12;i++)cam[i]=camd[i];const float*P=cam,*r=cam+3,*u=cam+6,*f=cam+9;double ppd=camd[0]*camd[0]+camd[1]*camd[1]+camd[2]*camd[2];
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){long j=(long)(y-y0)*(x1-x0)+(x-x0);if(!mask[j])continue;uint8_t*o=out+3*((long)y*W+x);
  float a=(x+.5f-ocx)/foco,b=-(y+.5f-ocy)/foco,d[3],n=1/sqrtf(1+a*a+b*b);for(int k=0;k<3;k++)d[k]=(f[k]+a*r[k]+b*u[k])*n;double pd_=camd[0]*(double)d[0]+camd[1]*(double)d[1]+camd[2]*(double)d[2];float pd=pd_,q=(float)(ppd-pd_*pd_),t=-1;if(!choque(m,P,d,pd,q,R0,ex,hm,&t))t=-pd;
  float p[3]={P[0]+d[0]*t,P[1]+d[1]*t,P[2]+d[2]*t},rr=1/sqrtf(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]);float N[3]={p[0]*rr,p[1]*rr,p[2]*rr};float v[3];for(int k=0;k<3;k++)v[k]=Rm[k]*N[0]+Rm[3+k]*N[1]+Rm[6+k]*N[2]; /* Rm^T N */
  if(esc!=1){for(int k=0;k<3;k++)v[k]=cen[k]+(v[k]-cen[k])/esc;float z=1/sqrtf(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]);for(int k=0;k<3;k++)v[k]*=z;}
  float lon=atan2f(v[1],v[0]),lat=asinf(cl(v[2],-1,1));float A=mask[j]/255.f*alfa,luz=0;
  if(wr<9){float g=acosf(cl(v[0]*ori[0]+v[1]*ori[1]+v[2]*ori[2],-1,1));g*=1+.10f*sinf(atan2f(lat-asinf(ori[2]),lon-atan2f(ori[1],ori[0]))*7);if(g>wr)continue;luz=1-ss(0,.10f*wr+.004f,wr-g);}
  float dl=lon-lon0;if(dl>PI)dl-=2*PI;if(dl<-PI)dl+=2*PI;float U=cl(.5f+dl*kx,.001f,.999f),V=cl(.5f-(lat-lat0)*ky,.001f,.999f),c[3],g[3];s3(fl,fw,fh,U,V,0,c);
  float nv=cl(-(N[0]*d[0]+N[1]*d[1]+N[2]*d[2]),.05f,1),fp=t/foco/powf(nv,.42f);color(m,lon,lat,fp,g);float L=(.114f*g[0]+.587f*g[1]+.299f*g[2])/255;float h0=alt(m,lon,lat),cs=fmaxf(cosf(lat),.05f),rl=cl(relieve(m,lon,lat,fp,h0,cs)*1.15f,-.42f,.42f);
  float nl=N[0]*sol[0]+N[1]*sol[1]+N[2]*sol[2],D=noche>0?1-(1-ss(-.16f,.20f,nl))*noche:1,li=.62f+.30f*ss(-.1f,.95f,nl);
  float B=1,bv=0;if(bis){int bx=(x-x0)/2,by=(y-y0)/2,bh=(y1-y0+1)/2;bx=bx<1?1:bx>bw-2?bw-2:bx;by=by<1?1:by>bh-2?bh-2:by;float e=bis[by*bw+bx]/255.f;B=.70f+.30f*ss(.48f,.93f,e);bv=(bis[(by+1)*bw+bx+1]-bis[(by-1)*bw+bx-1])/255.f;}
  float mt=ss(700,2900,h0)*mtn;float k=(.83f+.40f*cl(L,0,.62f))*(1+rl)*li*B*(1+cl(bv*2.2f,-.25f,.45f));
  c[0]=c[0]*.93f+4;c[1]=c[1]*.965f+4;float C[3];float nz=0;if(D<.98f){nz=cl((s1(m->noc,m->nw,m->nh,lon/(2*PI)+.5f,.5f-lat/PI)-30)*1.5f,0,255);}
  float nk[3]={.40f,.33f,.31f},na[3]={24,10,6},nq[3]={.42f,.8f,1.1f};float fr=powf(1-nv,3.4f);float fc[3]={200,136,66};
  for(int w=0;w<3;w++){float dia=c[w]*k*(1-mt*.40f)+g[w]*(1+rl)*1.12f*li*mt*.40f;C[w]=dia*D+(c[w]*nk[w]*B+na[w]+nz*nq[w])*(1-D);C[w]+=fr*fc[w]*.8f+luz*lluz[w]+brillo*70;o[w]=(uint8_t)cl(o[w]*(1-A)+cl(C[w],0,255)*A+.5f,0,255);}}
}
static inline float rnd2(int a,int b){unsigned h=a*374761393u+b*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&65535)/65535.f;}
static inline float ruido(float x,float y){int a=(int)floorf(x),b=(int)floorf(y);float u=x-a,v=y-b;u=u*u*(3-2*u);v=v*v*(3-2*v);return(rnd2(a,b)*(1-u)+rnd2(a+1,b)*u)*(1-v)+(rnd2(a,b+1)*(1-u)+rnd2(a+1,b+1)*u)*v;}
/* una sola bandera que inunda la tierra firme: dist (km, rejilla dw×dh) <= Dk */
void mancha(const float*ll,const uint8_t*land,int lw,int lh,const float*dist,int dw,int dh,float Dk,float soft,float amp,const uint8_t*fl,int fw,int fh,float lon0,float lat0,float semi,float alfa,const float*sh,int W,int H,uint8_t*F,uint8_t*M){
 float s0=sinf(lat0),c0=cosf(lat0),asp=(float)fh/fw;
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){long i=(long)y*W+x;M[i]=0;float lo=ll[2*i],la=ll[2*i+1];if(lo>8)continue;float U=lo/(2*PI)+.5f,V=.5f-la/PI;float t=ss(.38f,.62f,s1(land,lw,lh,U,V)/255.f);if(t<=0)continue;
  float d=sf(dist,dw,dh,U,V,1);float n=(ruido(lo*22+7,la*22+3)-.5f)*.65f+(ruido(lo*60,la*60)-.5f)*.35f;d+=n*amp;float a=cl((Dk-d)/soft+.5f,0,1);if(a<=0)continue;a*=t*alfa;
  float dl=lo-lon0,sl=sinf(la),clat=cosf(la);float cc=cl(s0*sl+c0*clat*cosf(dl),-1,1),c=acosf(cc),k=c<1e-4f?1:c/sinf(c<3.1f?c:3.1f);float X=k*clat*sinf(dl),Y=k*(c0*sl-s0*clat*cosf(dl));float q[3];s3(fl,fw,fh,cl(.5f+X/(2*semi),.002f,.998f),cl(.5f-Y/(2*semi*asp),.002f,.998f),0,q);
  uint8_t*o=F+3*i;float L=(.114f*o[0]+.587f*o[1]+.299f*o[2])/255;float kk=(.80f+.34f*cl(L,0,.6f))*cl(sh[3*i+1],.55f,1.25f);float g=expf(-powf((Dk-d)/(soft*5+1),2));float gc[3]={90,215,255};
  for(int w=0;w<3;w++){float v=(q[w]*.94f+5)*kk;v+=(gc[w]-v)*g*.75f+(w==0?200:w==1?140:70)*sh[3*i+2]*.7f;o[w]=(uint8_t)cl(o[w]*(1-a)+cl(v,0,255)*a+.5f,0,255);}M[i]=(uint8_t)(a*255);}
}
