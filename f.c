#include <math.h>
#include <stdint.h>
#include <omp.h>
typedef struct{const uint8_t*p[8];int w[8],h[8],n;float x0,y1,k;}T; // k texeles por grado; x0 lon izq, y1 lat sup; BGRA (A=tierra)
static inline void bil(const uint8_t*p,int w,int h,float x,float y,int wrap,float*o){x-=.5f;y-=.5f;int i=(int)floorf(x),j=(int)floorf(y);float a=x-i,b=y-j;int i1=i+1,j1=j+1;if(wrap){i=((i%w)+w)%w;i1=((i1%w)+w)%w;}else{i=i<0?0:i>=w?w-1:i;i1=i1<0?0:i1>=w?w-1:i1;}j=j<0?0:j>=h?h-1:j;j1=j1<0?0:j1>=h?h-1:j1;const uint8_t*A=p+4*((long)j*w+i),*B=p+4*((long)j*w+i1),*C=p+4*((long)j1*w+i),*D=p+4*((long)j1*w+i1);for(int q=0;q<4;q++)o[q]=(A[q]*(1-a)+B[q]*a)*(1-b)+(C[q]*(1-a)+D[q]*a)*b;}
static void tex(const T*t,float lon,float lat,float dpp,int wrap,float*o){float l=log2f(fmaxf(1.f,dpp*t->k));int a=(int)l;float f=l-a;if(a>=t->n-1){a=t->n-1;f=0;}float x=(lon-t->x0),y=(t->y1-lat);float u[4];float k=t->k/(1<<a);bil(t->p[a],t->w[a],t->h[a],x*k,y*k,wrap,o);if(f>.02f){bil(t->p[a+1],t->w[a+1],t->h[a+1],x*k*.5f,y*k*.5f,wrap,u);for(int q=0;q<4;q++)o[q]=o[q]*(1-f)+u[q]*f;}}
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
// D: radio km de México; g[3]: radios fantasma; ga alfa; bandera fl (fw,fh BGR) centrada en c0 con semiejes sx,sy (grados)
void globo(const T*G,const T*R,const double*cam,float foco,float ox,float oy,const float*dist,int dw,int dh,float D,const float*g,const float*ga,int ng,const uint8_t*fl,int fw,int fh,const float*fc,float noche,float tx,float br,float Dm,const uint8_t*luz,int lw,int lh,const float*bn,int nb,float ba,const uint8_t*bc,float t,int SS,int W,int H,const uint8_t*bg,uint8_t*out){
 const double*P=cam,*r=cam+3,*u=cam+6,*f=cam+9;double d2=P[0]*P[0]+P[1]*P[1]+P[2]*P[2],dd=sqrt(d2);
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float ac[3]={0,0,0};const uint8_t*b=bg+3*((long)y*W+x);
  for(int s=0;s<SS*SS;s++){double px=(x+(s%SS+.5)/SS-ox)/foco,py=-(y+(s/SS+.5)/SS-oy)/foco;double q[3];for(int k=0;k<3;k++)q[k]=f[k]+px*r[k]+py*u[k];double n=1/sqrt(q[0]*q[0]+q[1]*q[1]+q[2]*q[2]);for(int k=0;k<3;k++)q[k]*=n;
   double B=P[0]*q[0]+P[1]*q[1]+P[2]*q[2],h2=d2-B*B,ds=1-h2;float c[4];
   if(ds<0||B>0){float e=B>0?9:(float)(sqrt(h2)-1);float gl=expf(-e/.075f)*.75f+expf(-e/.26f)*.30f;float ed=1-ss(.004f,.007f,e);float gc[3]={255,205,140};for(int k=0;k<3;k++){float v=b[k]+(gc[k]-b[k])*fminf(1,gl)*(1-.35f*noche);v=v*(1-ed)+(k==0?70:k==1?36:18)*ed;ac[k]+=v;}continue;}
   double tt=-B-sqrt(ds);float N[3]={(float)(P[0]+tt*q[0]),(float)(P[1]+tt*q[1]),(float)(P[2]+tt*q[2])};float lon=atan2f(N[1],N[0])*57.29578f,lat=asinf(N[2]>1?1:N[2]<-1?-1:N[2])*57.29578f;float mu=-(N[0]*q[0]+N[1]*q[1]+N[2]*q[2]);float dpp=(float)(tt/foco)*57.29578f/sqrtf(fmaxf(mu,.05f))*.75f;
   int in=lon>R->x0+.3f&&lon<R->x0+R->w[0]/R->k-.3f&&lat<R->y1-.3f&&lat>R->y1-R->h[0]/R->k+.3f&&dpp*G->k<1.6f;tex(in?R:G,lon,lat,dpp,!in,c);float Ar=c[3]/255,A=fminf(1.f,Ar*1.28f);
   // mar: degradado suave y ondas de dibujo
   float w=.5f+.5f*sinf(lat*2.1f+sinf(lon*.55f+t*.5f)*1.4f+t*.35f);w=w>.93f?(w-.93f)/.07f:0;float sea[3]={246-46*(1-mu),180-66*(1-mu),82-42*(1-mu)};for(int k=0;k<3;k++)sea[k]+=w*13;
   float col[3];float dk=0;
   if(A>.004f||1){float X=(lon+180)/360*dw-.5f,Y=(90-lat)/180*dh-.5f;int i=(int)floorf(X),j=(int)floorf(Y);float a=X-i,bb=Y-j;int i0=((i%dw)+dw)%dw,i1=(i0+1)%dw,j0=j<0?0:j>=dh?dh-1:j,j1=j0+1>=dh?dh-1:j0+1;dk=(dist[(long)j0*dw+i0]*(1-a)+dist[(long)j0*dw+i1]*a)*(1-bb)+(dist[(long)j1*dw+i0]*(1-a)+dist[(long)j1*dw+i1]*a)*bb;}
   for(int k=0;k<3;k++)col[k]=c[k];
   float pk=(float)(tt/foco)*6371.f; // km por pixel
   float M[3];{float X=((lon-fc[0])/fc[2]*.5f+.5f)*fw-.5f,Y=((fc[1]-lat)/fc[3]*.5f+.5f)*fh-.5f;X=X<0?0:X>fw-1.01f?fw-1.01f:X;Y=Y<0?0:Y>fh-1.01f?fh-1.01f:Y;int i=(int)X,j=(int)Y;float a=X-i,bb=Y-j;const uint8_t*p=fl+3*((long)j*fw+i),*z=p+3*fw;for(int k=0;k<3;k++)M[k]=(p[k]*(1-a)+p[k+3]*a)*(1-bb)+(z[k]*(1-a)+z[k+3]*a)*bb;}
   for(int i=ng-1;i>=0;i--)if(g[i]>0){float m=1-ss(g[i]-pk,g[i]+pk,dk);float l=1-ss(1.6f*pk,3.0f*pk,fabsf(dk-g[i]));int st=((int)floorf((lon+lat)*1.1f/fmaxf(1.f,pk*.14f)+t*3))&1;for(int k=0;k<3;k++){col[k]+=(M[k]-col[k])*m*ga[i]*(st?1.f:.72f);col[k]+=((k==0?66:k==1?208:255)-col[k])*l*fminf(1,ga[i]*1.8f);}}
   if(D>0){float m=1-ss(D-pk,D+pk,dk);float il=(1-ss(110,190,c[0]+c[1]+c[2]))*(Ar<.90f?.85f:dk>30?.12f:0);for(int k=0;k<3;k++)col[k]+=(M[k]*(1-il)-col[k])*m;float l=1-ss(1.9f*pk,3.1f*pk,fabsf(dk-D));float l2=1-ss(.6f*pk,1.4f*pk,fabsf(dk-D));for(int k=0;k<3;k++){col[k]+=((k==0?56:k==1?26:20)-col[k])*l;if(D>8)col[k]+=((k==0?90:k==1?214:255)-col[k])*l2;}}
   for(int i=0;i<ng;i++)if(g[i]>0&&g[i]<D){float l=1-ss(2.2f*pk,3.6f*pk,fabsf(dk-g[i])),l2=1-ss(4.2f*pk,5.6f*pk,fabsf(dk-g[i]));for(int k=0;k<3;k++){col[k]+=((k==0?56:k==1?26:20)-col[k])*l2*ga[i]*ss(0,1.f,dk);col[k]+=((k==0?70:k==1?208:255)-col[k])*l*ga[i]*ss(0,1.f,dk);}}
   if(nb>0&&ba>0){int q=0;while(q<nb&&dk>bn[q])q++;if(q<nb){float ed=0;for(int i=0;i<nb;i++){float e=1-ss(.8f*pk,2.2f*pk,fabsf(dk-bn[i]));ed=ed>e?ed:e;}float lin=1-ss(110,190,c[0]+c[1]+c[2]);for(int k=0;k<3;k++){float v=bc[3*q+k]*(1-.55f*lin);v+=(255-v)*ed;col[k]+=(v-col[k])*ba;}}}
   if(Dm>0){float m=1-ss(Dm-pk*2,Dm+pk*2,dk),l=1-ss(2*pk,6*pk,fabsf(dk-Dm));float wv=.90f+.10f*w;for(int k=0;k<3;k++){sea[k]+=(M[k]*.86f*wv-sea[k])*m;sea[k]+=((k==0?120:k==1?225:255)-sea[k])*l*.8f;}}
   if(br>0&&D>0){float z=(D-dk)/(pk*46);float g2=dk<=D?expf(-z*z):expf(-(dk-D)/(pk*16));for(int k=0;k<3;k++){float o_=k==0?40:k==1?170:255;col[k]+=o_*g2*br*.85f;sea[k]+=(k==0?-95.f:k==1?120.f:235.f)*g2*br*.62f;}}
   float sh=.80f+.20f*ss(0,.55f,mu),rim=1-ss(.0f,.10f,mu);float nl=noche,wa=0,lz=0;if(tx<900){float q=lon-tx;q-=360*floorf((q+180)/360);nl=noche*ss(-10,14,q);wa=noche*expf(-(q/9)*(q/9));}
   if(nl>.05f&&luz&&A>.5f){float X=(lon+180)/360*lw,Y=(90-lat)/180*lh;int i=(int)X%lw,j=(int)Y;if(j>=lh-1)j=lh-2;float a=X-(int)X,bb=Y-j;int i1=(i+1)%lw;lz=((luz[(long)j*lw+i]*(1-a)+luz[(long)j*lw+i1]*a)*(1-bb)+(luz[(long)(j+1)*lw+i]*(1-a)+luz[(long)(j+1)*lw+i1]*a)*bb)/255;lz=ss(.35f,.95f,lz)*.8f*fminf(1,.25f+pk/9);}
   for(int k=0;k<3;k++){float v=(sea[k]*(1-A)+col[k]*A);v*=sh;v+=((k==0?255:k==1?226:190)-v)*rim*.35f;
     float nt=k==0?.80f:k==1?.60f:.56f;v*=1-nl*(1-nt);v+=((k==0?90:k==1?150:255)-v)*wa*.62f;if(nl>0)v+=lz*nl*(1-ba)*(k==0?90:k==1?190:235);ac[k]+=v;}
  }
  uint8_t*o=out+3*((long)y*W+x);for(int k=0;k<3;k++){float v=ac[k]/(SS*SS);o[k]=v>255?255:v<0?0:(uint8_t)(v+.5f);}
 }}
