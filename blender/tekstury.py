# Tekstury kafelkowe: R,G = normalna, B = wysokość. Wszystkie bezszwowe.
import numpy as np
from PIL import Image
N=512; rng=np.random.default_rng(3); yy,xx=np.mgrid[0:N,0:N]/N
def noise(lo,hi,ax=1.,ay=1.,seed=None):
    r=np.random.default_rng(seed) if seed is not None else rng
    F=np.fft.fft2(r.normal(size=(N,N))); fy=np.fft.fftfreq(N)*N*ay; fx=np.fft.fftfreq(N)*N*ax; q=np.hypot(*np.meshgrid(fy,fx,indexing='ij'))
    a=np.fft.ifft2(F*np.exp(-(q/hi)**2)*(1-np.exp(-(q/max(lo,.01))**2))).real; a-=a.min(); return a/a.max()
def nz(a): a=a-a.min(); return a/max(a.max(),1e-9)
def strokes(n,l,w,ang,spread,curve=0,seed=1):
    r=np.random.default_rng(seed); h=np.zeros((N,N))
    for i in range(n):
        x,y=r.random(2)*N; a=ang+r.normal()*spread; c=r.normal()*curve; k=.35+.65*r.random(); L=int(l*(.6+.8*r.random()))
        t=np.arange(L); aa=a+c*t/L; px=x+np.cumsum(np.cos(aa)); py=y+np.cumsum(np.sin(aa)); nxx,nyy=-np.sin(aa),np.cos(aa); f=np.sin(np.pi*(t+.5)/L)**.4
        for o in np.arange(-w,w+.1,.7):
            v=k*f*np.sqrt(max(0,1-(o/(w+.4))**2)); ix=np.round(px+nxx*o).astype(int)%N; iy=np.round(py+nyy*o).astype(int)%N; h[iy,ix]=np.maximum(h[iy,ix]*.985,v)
    return h
def voro(n,seed,rand=1.):
    r=np.random.default_rng(seed); g=np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2); p=(g+.5+(r.random((n*n,2))-.5)*rand)/n; d1=np.full((N,N),9.);d2=d1.copy();idx=np.zeros((N,N),int)
    for i,(px,py) in enumerate(p):
        dx=abs(xx-px);dy=abs(yy-py);d=np.hypot(np.minimum(dx,1-dx),np.minimum(dy,1-dy))*n; m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); idx=np.where(m,i,idx); d1=np.where(m,d,d1)
    return d1,d2,idx
def save(name,h,k):
    h=nz(h); gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; l=np.sqrt(gx*gx+gy*gy+1); Image.fromarray(np.stack([(-gx/l*.5+.5)*255,(gy/l*.5+.5)*255,h*255],-1).astype('uint8')).save(f'../app/tex/{name}.jpg',quality=90)
save('felt',strokes(9000,46,1.0,0,3,2.5,1)*.8+noise(2,9)*.5,5)
u=xx*12; v=yy*16; cu=(u%1)-.5; vv=(v+abs(cu)*1.5)%1; ply=np.sin((vv*3+cu*np.sign(cu)*2)*2*np.pi)*.12
save('knit',np.sqrt(np.clip(1-((abs(cu)-.25)/.25)**2,0,1))*(.45+.55*np.sin(np.pi*vv))+ply+strokes(2500,20,.7,0,3,2,2)*.22,6)
m=40; a=np.sin(xx*m*np.pi)**2; b=np.sin(yy*m*np.pi)**2; ch=((np.floor(xx*m)+np.floor(yy*m))%2); save('linen',np.where(ch>0,a**.5*(.6+.4*b),b**.5*(.6+.4*a))*(.75+.4*noise(3,60,1,8))+noise(1,6)*.3,4.5)
save('fur',strokes(12000,64,1.3,np.pi/2,.28,.5,4)+noise(1,5)*.35,6)
d1,d2,_=voro(26,5); e1,e2,_=voro(60,6); save('leather',np.clip((d2-d1)*2.2,0,1)**.6+np.clip((e2-e1)*2,0,1)*.35+noise(1,7)*.7,3.5)
w=noise(1,5,1,5); g=np.sin((xx*9+w*1.6)*2*np.pi)*.5+.5; save('wood',g*.45+noise(20,220,1,18)*.9+noise(2,30,1,10)*.6,3.4)
d1,d2,_=voro(11,8,.9); save('hammered',np.clip(d1,0,.75)**1.6*1.3+noise(30,160)*.10,4.2)
scr=strokes(420,150,.5,0,1.6,.2,9); save('brushed',noise(40,256,.06,1)*.45-scr*.55+noise(1,6)*.5,2.6)
r=noise(3,22); save('rust',np.clip(r*2.2-.75,0,1)*.9+noise(20,150)*.45+noise(1,6)*.4,5.5)
save('straw',strokes(3600,190,3.0,np.pi/2,.16,.15,10),7)
u=(xx+yy)*7; v=(xx-yy)*7; q=(abs(np.sin(u*np.pi))*abs(np.sin(v*np.pi)))**.45; save('velvet',q+strokes(5000,16,.7,1.2,.6,.5,11)*.22,4.5)
h=np.zeros((N,N)); Y=yy*12
for j in (0,1,2):
    row=np.floor(Y)-j; ly=Y-row; lx=((xx*8-.5*(row%2))%1)-.5; m=(lx/.5)**2+(ly/2.6)**2<1
    h=np.where(m,.25+ly*.28+.08*np.sin((abs(lx)*70+ly*16))+.22*(abs(lx)<.035),h)
save('feather',h+noise(30,200)*.12,4.5)
d1,d2,_=voro(15,12); e1,_,_=voro(34,13); save('skin',np.clip(1-d1*1.9,0,1)**.7+np.clip(1-e1*1.8,0,1)*.4+noise(2,12)*.5,4.6)
d1,d2,_=voro(5,14); wob=noise(4,30); save('stone',np.clip((d2-d1)*7+wob*.8-.3,0,1)*.9+noise(4,40)*.7+noise(40,220)*.35,6)
P=5; px=(xx*P)%1; gap=np.clip(np.minimum(px,1-px)*26,0,1); pid=np.floor(xx*P); off=(pid*.37)%1; end=np.clip(abs(((yy+off)%1)-.5)*90,0,1); save('planks',gap*end*(.65+.2*np.sin(pid*2.3))+noise(20,200,1,16)*.35+noise(1,20,1,9)*.35,6)
d1,d2,idx=voro(9,15,.55); save('scale',np.sqrt(np.clip(1-d1*1.25,0,1))+noise(30,120)*.10,5)
print('ok')
