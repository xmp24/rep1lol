import math
cl=lambda x,a=0,b=1:min(b,max(a,x)); ss=lambda x:(lambda x:x*x*(3-2*x))(cl(x)); eo=lambda x:1-(1-cl(x))**3
def mue(x,f=2.0,k=5): return 0 if x<=0 else 1-math.exp(-k*x)*math.cos(2*math.pi*f*x)
def bola(x,y,r,t,fase=0,z0=0,salta=0,ancho=1.):
    """bola apoyada: respiración + saltito"""
    k=1+.022*math.sin(t*3.1+fase); h=salta; q=1+.10*min(1,h/.25) if h>0 else k; return (x,y,z0+r*q+h),(r*ancho/q**.5,r/q**.5,r*q)
def salto(t,t0,h=.35,d=.42):
    u=(t-t0)/d; return h*4*u*(1-u) if 0<u<1 else 0
def corta(t,L):
    """L=[(t0,f(u,q))]; elige plano: u 0..1 dentro del plano, q s desde el corte"""
    i=max(k for k,(a,*_) in enumerate(L) if a<=t+1e-6); return i,t-L[i][0]
def vib(t,L): return sum(k*math.exp(-6*(t-b))*math.sin((t-b)*52) for b,k in L if 0<t-b<1)
