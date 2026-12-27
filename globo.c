#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <omp.h>
#define PI 3.14159265358979f
typedef struct{const uint8_t*p;int w,h;}T3;
typedef struct{T3 dia[4];const uint8_t*noc;int nw,nh;const uint8_t*nub;int cw,ch;const float*alt;int aw,ah;
 const uint8_t*det[2];int dw[2],dh[2];float db[2][4];}Mundo;
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline void s3(const uint8_t*p,int w,int h,float u,float v,int wrap,float*o){float x=u*w-.5f,y=v*h-.5f;int xi=(int)floorf(x),yi=(int)floorf(y);float fx=x-xi,fy=y-yi;int x0,x1;
 if(wrap){x0=((xi%w)+w)%w;x1=(x0+1)%w;}else{x0=xi<0?0:xi>w-1?w-1:xi;x1=xi+1<0?0:xi+1>w-1?w-1:xi+1;}int y0=yi<0?0:yi>h-1?h-1:yi,y1=yi+1<0?0:yi+1>h-1?h-1:yi+1;
 const uint8_t*a=p+3L*((long)y0*w+x0),*b=p+3L*((long)y0*w+x1),*c=p+3L*((long)y1*w+x0),*d=p+3L*((long)y1*w+x1);
 for(int k=0;k<3;k++)o[k]=(a[k]*(1-fx)+b[k]*fx)*(1-fy)+(c[k]*(1-fx)+d[k]*fx)*fy;}
static inline float s1(const uint8_t*p,int w,int h,float u,float v){float x=u*w-.5f,y=v*h-.5f;int xi=(int)floorf(x),yi=(int)floorf(y);float fx=x-xi,fy=y-yi;int x0=((xi%w)+w)%w,x1=(x0+1)%w,y0=yi<0?0:yi>h-1?h-1:yi,y1=yi+1>h-1?h-1:yi+1<0?0:yi+1;
 return (p[(long)y0*w+x0]*(1-fx)+p[(long)y0*w+x1]*fx)*(1-fy)+(p[(long)y1*w+x0]*(1-fx)+p[(long)y1*w+x1]*fx)*fy;}
static inline float sf(const float*p,int w,int h,float u,float v){float x=u*w-.5f,y=v*h-.5f;int xi=(int)floorf(x),yi=(int)floorf(y);float fx=x-xi,fy=y-yi;int x0=((xi%w)+w)%w,x1=(x0+1)%w,y0=yi<0?0:yi>h-1?h-1:yi,y1=yi+1>h-1?h-1:yi+1<0?0:yi+1;
 return (p[(long)y0*w+x0]*(1-fx)+p[(long)y0*w+x1]*fx)*(1-fy)+(p[(long)y1*w+x0]*(1-fx)+p[(long)y1*w+x1]*fx)*fy;}
float altura(const Mundo*m,float lon,float lat){return sf(m->alt,m->aw,m->ah,lon/(2*PI)+.5f,.5f-lat/PI);}
/* cam: pos[3] r[3] u[3] f[3] foco  ; modo 0 globo completo, 1 capa con máscara. bg de entrada en out */
void globo(const Mundo*m,const float*cam,float foco,float ocx,float ocy,float R0,float ex,const float*sol,float rot,float nubes,float vivo,int W,int H,int X0,int Y0,int X1,int Y1,const uint8_t*mask,uint8_t*out,float*ll,float*sh){
 const float*P=cam,*r=cam+3,*u=cam+6,*f=cam+9;float pp=P[0]*P[0]+P[1]*P[1]+P[2]*P[2];float Rb=1+R0,Rm=Rb+ex;
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=Y0;y<Y1;y++)for(int x=X0;x<X1;x++){long i=(long)y*W+x;if(mask&&!mask[i])continue;
  float a=(x+.5f-ocx)/foco,b=-(y+.5f-ocy)/foco,d[3],n=1/sqrtf(1+a*a+b*b);for(int k=0;k<3;k++)d[k]=(f[k]+a*r[k]+b*u[k])*n;
  float pd=P[0]*d[0]+P[1]*d[1]+P[2]*d[2],q=pp-pd*pd;float t=-1;uint8_t*o=out+3*i;
  if(!mask){ll[2*i]=9;}
  if(pd<0&&q<Rm*Rm){float tb=q<Rb*Rb?-pd-sqrtf(Rb*Rb-q):-1;
   if(ex<=1e-5f)t=tb;else{float t0=-pd-sqrtf(Rm*Rm-q),t1=tb>0?tb:-pd+sqrtf(Rm*Rm-q);if(t0<0)t0=0;int N=40;float dt=(t1-t0)/N,lt=t0,hit=-1;
    for(int s=1;s<=N;s++){float tt=t0+dt*s,p[3]={P[0]+d[0]*tt,P[1]+d[1]*tt,P[2]+d[2]*tt};float rr=sqrtf(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]);float h=altura(m,atan2f(p[1],p[0]),asinf(cl(p[2]/rr,-1,1)));if(rr<=Rb+ex*h+1e-6f){hit=tt;break;}lt=tt;}
    if(hit>0){for(int s=0;s<6;s++){float tt=.5f*(lt+hit),p[3]={P[0]+d[0]*tt,P[1]+d[1]*tt,P[2]+d[2]*tt};float rr=sqrtf(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]);float h=altura(m,atan2f(p[1],p[0]),asinf(cl(p[2]/rr,-1,1)));if(rr<=Rb+ex*h)hit=tt;else lt=tt;}t=hit;}else t=tb;}}
  float gl=0;if(!mask){float bb=sqrtf(q>0?q:0);if(pd<0||pp>1.0f){float e=(bb-1);if(t<0&&e>0&&pd<0){float s0=(P[0]-pd*d[0])*sol[0]+(P[1]-pd*d[1])*sol[1]+(P[2]-pd*d[2])*sol[2];float li=.45f+.55f*ss(-.5f,.6f,s0);gl=(expf(-e/.012f)*.75f+expf(-e/.055f)*.42f)*li;}}}
  if(t<0){if(!mask){o[0]=cl(o[0]+gl*255,0,255);o[1]=cl(o[1]+gl*178,0,255);o[2]=cl(o[2]+gl*96,0,255);}continue;}
  float p[3]={P[0]+d[0]*t,P[1]+d[1]*t,P[2]+d[2]*t},rr=1/sqrtf(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]);float N[3]={p[0]*rr,p[1]*rr,p[2]*rr};float lon=atan2f(N[1],N[0]),lat=asinf(cl(N[2],-1,1));float U=lon/(2*PI)+.5f,V=.5f-lat/PI;
  if(ll){ll[2*i]=lon;ll[2*i+1]=lat;}
  float nv=-(N[0]*d[0]+N[1]*d[1]+N[2]*d[2]);nv=cl(nv,.02f,1);
  float tex=t/foco/sqrtf(nv)*m->dia[0].w/(2*PI);float lv=cl(log2f(tex>1e-6f?tex:1e-6f)+.15f,0,2.999f);int l0=(int)lv;float fl=lv-l0;float c[3],c2[3];s3(m->dia[l0].p,m->dia[l0].w,m->dia[l0].h,U,V,1,c);if(fl>.01f){s3(m->dia[l0+1].p,m->dia[l0+1].w,m->dia[l0+1].h,U,V,1,c2);for(int k=0;k<3;k++)c[k]+=(c2[k]-c[k])*fl;}
  if(tex<.95f)for(int j=0;j<2;j++)if(m->det[j]){float lo=lon*180/PI,la=lat*180/PI;const float*B=m->db[j];if(lo>B[0]&&lo<B[1]&&la>B[2]&&la<B[3]){float e=fminf(fminf(lo-B[0],B[1]-lo),fminf(la-B[2],B[3]-la));float w=ss(0,1.2f,e)*ss(.95f,.6f,tex);s3(m->det[j],m->dw[j],m->dh[j],(lo-B[0])/(B[1]-B[0]),(B[3]-la)/(B[3]-B[2]),0,c2);for(int k=0;k<3;k++)c[k]+=(c2[k]-c[k])*w;}}
  /* relieve */
  float du=1.f/m->aw*1.5f,dv=1.f/m->ah*1.5f,h0=sf(m->alt,m->aw,m->ah,U,V);float gx=(sf(m->alt,m->aw,m->ah,U+du,V)-sf(m->alt,m->aw,m->ah,U-du,V)),gy=(sf(m->alt,m->aw,m->ah,U,V+dv)-sf(m->alt,m->aw,m->ah,U,V-dv));float rel=1+cl((gx+gy)*3.2f,-.38f,.42f)*cl(1.4f-lv*.35f,.3f,1);
  float nl=N[0]*sol[0]+N[1]*sol[1]+N[2]*sol[2],D=ss(-.16f,.22f,nl);
  int agua=c[0]>c[1]*1.12f&&c[0]>c[2]*1.35f&&h0<.004f;
  /* color vivo */
  float L=.114f*c[0]+.587f*c[1]+.299f*c[2];float sat=1+.42f*vivo;for(int k=0;k<3;k++)c[k]=L+(c[k]-L)*sat;
  if(agua){c[0]=c[0]*1.22f+12;c[1]=c[1]*1.12f+5;c[2]*=.85f;}else{for(int k=0;k<3;k++)c[k]=c[k]*1.18f*rel+3;}
  float li=.62f+.5f*ss(0,.9f,nl);float nz=s1(m->noc,m->nw,m->nh,U,V);nz=cl((nz-26)*1.55f,0,255);
  float nc[3]={c[0]*.13f+16+nz*.42f,c[1]*.10f+7+nz*.80f,c[2]*.08f+4+nz*1.12f};
  for(int k=0;k<3;k++)c[k]=nc[k]*(1-D)+c[k]*li*D;
  if(agua){float hv[3]={sol[0]-d[0],sol[1]-d[1],sol[2]-d[2]};float hn=1/sqrtf(hv[0]*hv[0]+hv[1]*hv[1]+hv[2]*hv[2]);float sp=(hv[0]*N[0]+hv[1]*N[1]+hv[2]*N[2])*hn;sp=powf(cl(sp,0,1),90)*70*D;c[0]+=sp;c[1]+=sp;c[2]+=sp*.9f;}
  if(nubes>0){float cu=U+rot;float cc=cl((s1(m->nub,m->cw,m->ch,cu,V)-40)/190,0,1);float som=cl((s1(m->nub,m->cw,m->ch,cu+.0012f,V-.0012f)-40)/190,0,1);cc*=nubes;float w=1-.35f*som*nubes*D;for(int k=0;k<3;k++){c[k]*=w;c[k]+=((30+225*D*li)-c[k])*cc;}}
  float fr=powf(1-nv,3.2f);c[0]+=fr*205*(.25f+.75f*D);c[1]+=fr*135*(.2f+.8f*D);c[2]+=fr*62*(.2f+.8f*D);
  if(sh){sh[3*i]=D;sh[3*i+1]=li*rel;sh[3*i+2]=L/255*(1-0)+fr*4;}
  if(!mask){float bb=sqrtf(q>0?q:0),px=t/foco;float cv=cl((1.0f+R0-bb)/px+.5f,0,1);if(ex>1e-5f)cv=1;for(int k=0;k<3;k++)o[k]=cl(o[k]*(1-cv)+c[k]*cv,0,255);}else for(int k=0;k<3;k++)o[k]=cl(c[k],0,255);}
}
/* bandera sobre el terreno: usa ll y sh ya calculados en capa */
void bandera(const uint8_t*mask,const float*ll,const float*sh,const float*nzll,const uint8_t*fl,int fw,int fh,float lon0,float lat0,float kx,float ky,float esc,float alfa,float wx,float wy,float wz,float wr,int borde,const Mundo*m,int W,int X0,int Y0,int X1,int Y1,uint8_t*out){
 #pragma omp parallel for schedule(static)
 for(int y=Y0;y<Y1;y++)for(int x=X0;x<X1;x++){long i=(long)y*W+x;if(!mask[i])continue;float lon=ll[2*i],lat=ll[2*i+1];if(lon>8)continue;float A=mask[i]/255.f*alfa;float luz=0;
  if(wr<9){float cx=cosf(lat)*cosf(lon),cy=cosf(lat)*sinf(lon),cz=sinf(lat);float g=acosf(cl(cx*wx+cy*wy+cz*wz,-1,1));g+=.012f*sinf(lon*90)+.012f*sinf(lat*110+lon*40);if(g>wr)continue;luz=1-ss(0,.03f,wr-g);}
  float dl=lon-lon0;if(dl>PI)dl-=2*PI;if(dl<-PI)dl+=2*PI;float u=.5f+dl/esc*kx,v=.5f-(lat-lat0)/esc*ky;u=cl(u,.001f,.999f);v=cl(v,.001f,.999f);float c[3];s3(fl,fw,fh,u,v,0,c);
  float D=sh[3*i],li=sh[3*i+1],L=sh[3*i+2];float hh=altura(m,lon,lat);float mt=ss(.14f,.42f,hh);float k=(.80f+.42f*cl(L,0,.75f))*(1+(li-1)*(1+.55f*mt))*1.04f;float nz=0;if(D<.98f){float z=s1(m->noc,m->nw,m->nh,lon/(2*PI)+.5f,.5f-lat/PI);nz=cl((z-30)*1.5f,0,255);}
  float C[3]={c[0]*k*D+(c[0]*.42f+24+nz*.45f)*(1-D),c[1]*k*D+(c[1]*.35f+10+nz*.8f)*(1-D),c[2]*k*D+(c[2]*.33f+6+nz*1.1f)*(1-D)};
  for(int q=0;q<3;q++){float z=C[q]*(1-mt*.42f)+out[3*i+q]*1.15f*mt*.42f+luz*190;uint8_t*o=out+3*i+q;*o=cl(*o*(1-A)+cl(z,0,255)*A,0,255);}}
}
