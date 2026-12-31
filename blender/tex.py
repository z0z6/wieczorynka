from PIL import Image,ImageDraw,ImageFilter
import numpy as np, math
N=256; y,x=np.mgrid[0:N,0:N]; X=(x-N/2+.5)/(N/2);Y=(N/2-.5-y)/(N/2); r=np.hypot(X,Y); a=np.arctan2(Y,X)
P=dict(l=(238,225,196),r=(196,48,40),m=(231,160,40),g=(38,104,88),d=(24,60,54),k=(226,132,112))
img=np.zeros((N,N,3),float); img[:]=P['l']; sew=np.zeros((N,N),bool)
def put(m,c): img[m]=P[c]; sew[m]=True
def ring(n,R,off=0):
    s=2*np.pi/n; b=(a-off+s/2)%s-s/2; return r*np.cos(b)-R, r*np.sin(b)
# obwodka
put((r>.955)&(r<.975),'r'); s=(a/(2*np.pi)*48)%1; z=.885+.05*abs(s*2-1); put(abs(r-z)<.012,'g'); u,v=ring(48,.935); put(abs(u)+abs(v)<.014,'m')
# wieniec kwiatow
put(abs(r-(.66+.035*np.sin(a*12)))<.009,'g')
for n,R,off,sz in((12,.695,np.pi/24*2,1.),):
    u,v=ring(12,.70,np.pi/12)
    q=np.hypot(u,v); t=np.arctan2(v,u); put(q<.085*(.72+.28*np.cos(t*6)),'r'); put(q<.045*(.75+.25*np.cos(t*6)),'k'); put(q<.018,'m')
u,v=ring(12,.63,0); 
for sg in(1,-1): uu,vv=u*.7+sg*v*.7,-sg*u*.7+v*.7; put((uu/.055)**2+(vv/.02)**2<1,'g')
u,v=ring(12,.79,0); put(abs(u)+abs(v)<.026,'m'); put(abs(u)+abs(v)<.012,'r')
# ptaszki
u,v=ring(8,.46,np.pi/8); put((u/.035)**2+((v)/.062)**2<1,'g'); put(np.hypot(u-.03,v-.055)<.026,'g'); put((abs(u-.03)<.008)&(v>.078)&(v<.105),'m'); put((v<-.045)&(v>-.115)&(abs(u+(v+.045)*.5)<.012+.25*abs(v+.045)),'r'); put((u/.016)**2+((v+.005)/.035)**2<1,'m')
u,v=ring(8,.47,0); q=np.hypot(u,v);t=np.arctan2(v,u); put(q<.045*(.6+.4*np.cos(4*t)),'r')
put(abs(r-.335)<.008,'r'); put(abs(r-.31)<.005,'m')
# ksiezyc
m=(np.hypot(X,Y)<.23)&(np.hypot(X-.10,Y-.05)>.185); put(m,'m'); e=np.hypot(X+.135,Y-.0); put((abs(e-.035)<.008)&(Y<0.0),'d')
for (sx,sy,q) in((.10,.06,.05),(.02,.13,.028),(.15,-.07,.03)):
    d=np.hypot(X-sx,Y-sy);t=np.arctan2(Y-sy,X-sx); put(d<q*(.6+.4*np.cos(5*t-1.5)),'r')
C=8; S=N*C; big=np.repeat(np.repeat(img,C,0),C,1); sw=np.repeat(np.repeat(sew,C,0),C,1)
yy,xx=np.mgrid[0:S,0:S]; cx,cy=xx%C-3.5,yy%C-3.5
d1=abs(cx-cy);d2=abs(cx+cy); th=np.where(np.minimum(d1,d2)<1.7,1.12,.55); th=np.where((d1<1.7)|(d2<1.7),1.0+.16*np.cos((cx+cy)*1.2)*(d1<1.7),.5)
weave=.93+.07*np.sin(xx*np.pi/2)*np.sin(yy*np.pi/2)+np.random.default_rng(1).normal(0,.018,(S,S))
lin=np.array(P['l']); out=np.where(sw[...,None],big*th[...,None]+(1-np.clip(th,0,1))[...,None]*lin*.25,lin*weave[...,None])
Image.fromarray(np.clip(out,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)).save('tamborek.jpg',quality=86)
# tapeta
T=512; im=Image.new('RGB',(T*2,T*2),(20,58,52)); d=ImageDraw.Draw(im)
def star(cx,cy,R,c,n=8):
    p=[(cx+(R if i%2==0 else R*.42)*math.cos(math.pi*i/n-1.57),cy+(R if i%2==0 else R*.42)*math.sin(math.pi*i/n-1.57)) for i in range(2*n)]; d.polygon(p,fill=c)
for gx in range(4):
    for gy in range(4):
        X0,Y0=gx*256+128,gy*256+128
        if (gx+gy)%2: star(X0,Y0,46,(44,96,84)); star(X0,Y0,20,(196,120,84),4)
        else:
            d.arc((X0-60,Y0-60,X0+60,Y0+60),30,330,fill=(36,84,74),width=8); star(X0,Y0,22,(44,96,84),5)
im.resize((T,T),Image.LANCZOS).save('tapeta.jpg',quality=88)
