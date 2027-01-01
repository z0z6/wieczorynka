# Siedmioro nowych wojownikow. Wszystkie projekty wlasne.
from chars import *
S=smooth
def wframe(D,left=False):
    hx=(1 if left else -1)*(D['shx']+D['ua']+D['fa']); O=np.array((hx,0,D['sh'])); return O,(lambda p:np.c_[p[:,0],-p[:,2],p[:,1]]+O)
def tube(P,pts,rad,col,w,mat='felt',seg=10,vals=None):
    pts=np.array(pts,float); n=len(pts); rad=np.broadcast_to(np.array(rad,float),(n,)); v=[];f=[]; x0=None
    for i in range(n):
        t=pts[min(i+1,n-1)]-pts[max(i-1,0)]; t/=np.linalg.norm(t)+1e-9
        if x0 is None: x0=np.cross(t,(0,0,1.) if abs(t[2])<.9 else (0,1.,0))
        x0=x0-t*(x0@t); x0/=np.linalg.norm(x0); y0=np.cross(t,x0)
        for j in range(seg): a=2*math.pi*j/seg; v.append(pts[i]+rad[i]*(x0*math.cos(a)+y0*math.sin(a)))
    for i in range(n-1):
        for j in range(seg): a=i*seg+j;b=i*seg+(j+1)%seg; f.append((a,b,b+seg,a+seg))
    f.append(tuple(range(seg))[::-1]); f.append(tuple(range((n-1)*seg,n*seg)))
    P.add(v,f,col,w,mat,orient=True)
def curve(pts,n=24):
    p=np.array(pts,float); m=len(p); t=np.linspace(0,m-1,n); q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for s in t: i=min(int(s),m-2); u=s-i; a,b,c,d=q[i:i+4]; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(o)
def sheet(P,G,col,w,mat,th=.012):
    """dwustronny plat z siatki punktow G[i,j]"""
    a,b,_=G.shape; nx=np.cross(np.gradient(G,axis=0),np.gradient(G,axis=1)); nx/=np.linalg.norm(nx,axis=-1,keepdims=True)+1e-9; v=np.concatenate([(G+nx*th/2).reshape(-1,3),(G-nx*th/2).reshape(-1,3)]); N=a*b; f=[]
    for i in range(a-1):
        for j in range(b-1): k=i*b+j; f.append((k,k+b,k+b+1,k+1)); f.append((N+k,N+k+1,N+k+b+1,N+k+b))
    for i in range(a-1): k=i*b; f.append((k,N+k,N+k+b,k+b)[::1]); k+=b-1; f.append((k,k+b,N+k+b,N+k))
    for j in range(b-1): k=j; f.append((k,k+1,N+k+1,N+k)); k=(a-1)*b+j; f.append((k,N+k,N+k+1,k+1))
    cc=np.concatenate([col.reshape(-1,3)]*2) if not isinstance(col,str) else col
    P.add(v,f,cc if isinstance(cc,str) else (lambda _:cc),w,mat,orient=False)
def disc(P,c,r,h,col,bone,mat,axis='y',seg=24):
    xf=dict(y=lambda p:np.c_[p[:,0],-p[:,2],p[:,1]]+c,z=lambda p:p+c,x=lambda p:np.c_[p[:,2],p[:,0],p[:,1]]+c)[axis]; P.lathe([(0,-h),(r*.9,-h),(r,-h*.4),(r,h*.4),(r*.9,h),(0,h)],col,bone,mat,seg,xf)
def button(P,c,col,bone,r=.024): disc(P,np.array(c,float),r,.009,col,bone,'gloss',seg=14)
def stitch(P,pts,col,bone,n=7,l=.022,r=.0045):
    q=curve(pts,n*4); 
    for i in range(n): a=q[i*4];t=q[min(i*4+1,len(q)-1)]-a; t/=np.linalg.norm(t)+1e-9; s=np.cross(t,(0,-1,0)); s/=np.linalg.norm(s)+1e-9; tube(P,[a-s*l,a+np.array((0,-.004,0)),a+s*l],r,col,bone,'felt',5)
def boot(col,sole,mat='leather',sz=(.075,.125,.055),up=.05):
    def f(P,x,a,b): P.sdf(union([ell((x,-sz[1]*.4,a-.07+sz[2]),sz),cone((x,0,a+up),(x,0,a-.01),sz[0]*.95,sz[0]*.92)],.04),.017,lambda v,a=a:np.where((v[:,2]<a-.045)[:,None],srgb(sole),srgb(col)),b,mat)
    return f
def rows(n): return np.linspace(0,1,n)

def chochla():
    D=dict(hip=.46,spine=.58,chest=.78,neck=1.00,sh=.90,shx=.21,ua=.27,fa=.27,hpx=.13,th=.20,shn=.18,ank=.08,grip=.2,w2=1,eyes=(0,-.13,1.36),extra=[('cp1','head',(.0,.20,1.22)),('cp2','cp1',(.0,.30,1.10))])
    R=Rig('chochla',D); P=Parts(); g=srgb('#7f9a3c');g2=srgb('#54702c');be=srgb('#ecdca6'); skin=lambda v,b=0:None
    hs=union([ell((0,-.02,1.14),(.31,.25,.165)),ell((0,-.10,1.07),(.29,.21,.12)),ell((.165,-.08,1.30),(.095,.095,.09)),ell((-.165,-.08,1.30),(.095,.095,.09))],.05)
    def hc(v):
        c=mix(be,g,S(1.045,1.10,v[:,2]+.10*np.clip(v[:,1],0,.3))); sp=np.sin(v[:,0]*31+1)*np.sin(v[:,1]*27)*np.sin(v[:,2]*33); c=mix(c,g2,S(.28,.5,sp)*(v[:,2]>1.09)); m=(abs(v[:,2]-1.065-.10*v[:,0]**2*4)<.010)&(v[:,1]<-.05); c[m]=srgb('#5b2f22'); return c
    P.sdf(hs,.0155,hc,'head','skin')
    for sg in(1,-1):
        P.sphere((sg*.165,-.135,1.315),(.062,.050,.062),'#e9c94f','eyes','gloss',14); P.sphere((sg*.162,-.176,1.315),(.044,.016,.026),'#15100e','eyes','gloss',10); P.sphere((sg*.162+.018,-.189,1.333),.010,'#ffffff','eyes','gloss',6)
        P.sdf(cone((sg*.10,-.165,1.355),(sg*.24,-.13,1.40),.022,.016),.012,'#54702c','head','skin'); P.sphere((sg*.035,-.292,1.135),(.010,.006,.008),'#3b4d1d','head','gloss',6)
        P.sphere((sg*.21,-.215,1.10),(.045,.02,.03),'#d98a5a','head','skin',8)
    # chusta w grochy
    def sc(v): q=np.stack([v[:,0]*15,v[:,1]*15+v[:,2]*9],-1); d=np.hypot(*(np.abs((q%1)-.5)).T); return mix(srgb('#fbf0d6'),srgb('#b9302a'),S(.17,.22,d))
    kr=ell((0,.035,1.150),(.322,.240,.190))
    def kt(p): return np.maximum(np.maximum(kr(p),-(p[...,1]-.005+.35*np.maximum(1.2-p[...,2],0))),1.085-p[...,2])
    kt.b=kr.b; P.sdf(kt,.0155,sc,'head','linen')
    P.sdf(union([ell((0,.27,1.13),(.05,.045,.045)),cone((.02,.27,1.12),(.10,.34,.98),.028,.05),cone((-.02,.27,1.12),(-.09,.35,1.0),.028,.045)],.03),.013,sc,lambda v:{'cp1':1-S(1.09,1.02,v[:,2]),'cp2':S(1.09,1.02,v[:,2])},'linen')
    ts=union([ell((0,-.01,.60),(.25,.225,.2)),ell((0,0,.80),(.215,.18,.2))],.08); P.sdf(ts,.018,lambda v:mix(be,g,S(-.10,-.02,v[:,1])),torso_w(D),'skin')
    # fartuch z haftem
    G=np.array([[(math.sin(a)*(.262-.05*t),-math.cos(a)*(.238-.045*t)-.012,.42+.40*t) for a in np.linspace(-1.15+.45*t,1.15-.45*t,40)] for t in np.linspace(0,1,34)]); z=G[...,2];x=np.arange(40)[None,:]/40*0+np.linspace(0,1,40)[None,:]
    c=np.tile(srgb('#f7ecd0'),(34,40,1)); hem=(z<.50)&(z>.44); zig=abs(((x*12)%1)-.5)*2; c[hem&(abs((z-.44)/.06-zig)<.28)]=srgb('#b9302a'); c[(z>.51)&(z<.522)]=srgb('#2f6f64'); c[(z<.432)]=srgb('#b9302a'); sheet(P,G,c,torso_w(D),'linen',.016)
    for sg in(1,-1): tube(P,curve([(sg*.09,-.195,.82),(sg*.13,-.13,.95),(sg*.10,.06,.99),(sg*.02,.18,.90)],14),.013,'#f7ecd0','chest','linen',6)
    tube(P,[(math.sin(a)*.253,-math.cos(a)*.228,.60) for a in np.linspace(.8,5.48,30)],.012,'#b9302a','spine','linen',6); P.sdf(union([ell((.05,.24,.60),(.055,.02,.03)),ell((-.05,.24,.60),(.055,.02,.03))],.01),.011,'#b9302a','spine','linen')
    def foot(P,x,a,b): P.sdf(union([ell((x,-.05,a-.045),(.075,.11,.035)),cone((x,0,a+.03),(x,0,a-.02),.05,.05)]+[cone((x,-.08,a-.05),(x+o,-.215,a-.055),.03,.030) for o in(-.075,0,.075)],.03),.0145,lambda v:mix(g,g2,S(.0,.25,np.sin(v[:,1]*40))*.5),b,'skin')
    limbs(P,D,.056,lambda v:mix(be*1.0,srgb('#f7ecd0'),S(.44,.40,abs(v[:,0]))) if 0 else mix(g,srgb('#f7ecd0'),S(.42,.40,abs(v[:,0]))),'#7f9a3c',.066,lambda v:np.tile(g,(len(v),1)),foot,'linen','skin','skin')
    # chochla
    O,yf=wframe(D); P.lathe([(0,-.30),(.022,-.295),(.028,-.25),(.020,-.20),(.018,.10),(.016,.55),(.014,.80)],'#7a3f22','weapon','wood',14,yf); weapon_wrap(P,yf,.021,-.14,.09,'#b9302a',9,mat='linen'); tube(P,curve([(O[0],.29,O[2]),(O[0],.36,O[2]+.02),(O[0],.39,O[2]-.03),(O[0],.35,O[2]-.05)],10),.010,'#c9d2d6','weapon','brushed',8)
    for y0 in(.16,.19,.70): P.lathe([(.018,y0-.01),(.026,y0),(.018,y0+.01)],'#d7893f','weapon','hammered',14,yf)
    tube(P,curve([(O[0],-.76,O[2]),(O[0],-.88,O[2]+.01),(O[0],-.96,O[2]+.06)],10),.014,'#d7893f','weapon','brushed',8)
    bc=O+np.array((0,-1.06,-.02)); pr=[(.03,-.155)]+[(.165*math.sin(a),-.155*math.cos(a)) for a in np.linspace(.2,math.pi/2,12)]+[(.178,.004),(.178,.014),(.158,.012)]+[(.150*math.sin(a),-.140*math.cos(a)) for a in np.linspace(math.pi/2,.2,10)]+[(.0,-.14)]
    P.lathe([(0,-.156)]+pr,'#d7893f','weapon','hammered',40,lambda p:p+bc+np.array((0,0,.09))); P.lathe([(0,.0),(.145,.0)],'#ff9a3a','weapon','glow',28,lambda p:p+bc+np.array((0,0,.055)))
    # pokrywka
    O2,y2=wframe(D,True); lid=lambda p:np.c_[p[:,0],-p[:,2]-.09,p[:,1]]+O2
    P.lathe([(0,.075),(.05,.072),(.14,.055),(.21,.02),(.235,-.01),(.262,-.014),(.262,-.03),(.23,-.03),(.13,.02),(0,.045)],'#d7893f','weaponL','hammered',48,lid)
    P.lathe([(0,.13),(.028,.125),(.036,.105),(.028,.085),(.018,.07)],'#7a3f22','weaponL','wood',18,lid); [P.sphere(lid(np.array([(.225*math.cos(a),.225*math.sin(a),.012)]))[0],(.011,.008,.011),'#f4d08a','weaponL','metal',6) for a in np.linspace(0,2*math.pi,14)[:-1]]
    tube(P,[(.17*math.cos(a)+O2[0],-.133+.004,.17*math.sin(a)+O2[2]) for a in np.linspace(0,2*math.pi,40)],.006,'#8b4a20','weaponL','brushed',6)
    return R,P,D

def klemens():
    D=dict(hip=.64,spine=.78,chest=.96,neck=1.18,sh=1.11,shx=.17,ua=.30,fa=.30,hpx=.095,th=.29,shn=.27,ank=.08,grip=.2,eyes=(0,-.21,1.37),extra=[('wgL','chest',(.07,.13,1.06)),('wgL2','wgL',(.42,.30,1.22)),('wgR','chest',(-.07,.13,1.06)),('wgR2','wgR',(-.42,.30,1.22)),('cp1','hips',(0,.13,.76)),('cp2','cp1',(0,.20,.55))])
    R=Rig('klemens',D); P=Parts(); f1=srgb('#4d4058');f2=srgb('#7d6a86');sk=srgb('#c79a96')
    P.sdf(union([ell((0,0,1.36),(.195,.185,.19)),ell((0,-.13,1.30),(.115,.10,.085)),ell((0,.03,1.28),(.17,.16,.14))],.05),.0145,lambda v:mix(f1,f2,S(-.08,-.18,v[:,1])),'head','fur')
    for sg in(1,-1):   # uszy
        G=np.array([[(sg*(.10+.115*u+.10*t*(1-.2*u)+.0),-.02+.05*(1-abs(2*u-1))*(1-t)*1.0+.02*t,1.47+.36*t*(1-.9*abs(u-.42)**1.4)) for u in np.linspace(0,1,12)] for t in np.linspace(0,1,14)]); t=np.linspace(0,1,14)[:,None];u=np.linspace(0,1,12)[None,:]; c=mix(sk,f1,np.broadcast_to(np.clip(abs(u-.5)*2.4-.25+t*.35,0,1),(14,12))); sheet(P,G,c,'head','leather',.022)
        P.sdf(cone((sg*.018,-.225,1.262),(sg*.020,-.232,1.222),.010,.002),.005,'#fffaf0','head','felt')
    P.sphere((0,-.235,1.325),(.038,.022,.026),'#2a1a20','head','gloss',10); eyes(P,D,.082,-.176,1.385,.031,'#2c2234',.045,.014,.013); tube(P,curve([(-.06,-.205,1.262),(0,-.232,1.250),(.06,-.205,1.268)],12),.005,'#2a1a20','head','felt',5)
    tube(P,[(.082+.052*math.cos(a),-.212,1.385+.052*math.sin(a)) for a in np.linspace(0,2*math.pi,26)],.007,'#eeb04a','eyes','brushed',7); tube(P,curve([(.132,-.205,1.37),(.17,-.14,1.22),(.12,-.17,1.05)],14),.004,'#eeb04a','head','brushed',5)
    # frak, kamizelka, zabot
    bur=srgb('#6e1f35');gld=srgb('#d9a441'); ts=union([ell((0,0,.80),(.155,.13,.15)),ell((0,0,1.00),(.175,.135,.17)),ell((0,0,.70),(.15,.13,.12))],.06)
    def tc(v): x=abs(v[:,0]);z=v[:,2];op=np.clip((z-.78)*.42,0,.12)+.03; c=np.tile(bur,(len(v),1)); m=(v[:,1]<0)&(x<op); c[m]=gld*.85; e=(v[:,1]<0)&(x>=op)&(x<op+.013); c[e]=gld; return c
    P.sdf(ts,.0145,tc,torso_w(D),'velvet')
    for z in(.80,.87,.94): button(P,(0,-.152,z),'#2a1712','spine' if z<.9 else 'chest',.016)
    for i,(z,w_) in enumerate(((1.13,.05),(1.085,.062),(1.04,.05))): P.sdf(union([ell((sg*.028,-.145-.01*i,z),(w_*.75,.022,.030)) for sg in(1,-1)],.012),.010,'#fbf4e4','chest','linen')
    P.sdf(torus((0,0,1.155),.105,.028),.013,'#fbf4e4','chest','linen')
    for sg in(1,-1):   # poly fraka
        G=np.array([[(sg*(.02+.15*u*(1-.15*t)),.10+.05*u*(1-u)*2-.02*u+.10*t,.76-.44*t+.05*u*t) for u in np.linspace(0,1,10)] for t in np.linspace(0,1,18)]); sheet(P,G,np.broadcast_to(bur,(18,10,3)).copy(),lambda v:{'hips':1-S(.76,.68,v[:,2]),'cp1':S(.76,.68,v[:,2])*(1-S(.60,.50,v[:,2])),'cp2':S(.60,.50,v[:,2])},'velvet',.018)
    # skrzydla z palcami
    for sg,L in((1,'L'),(-1,'R')):
        A=np.array((.07,.13,1.06)); tips=np.array([(.50,.32,1.50),(1.02,.40,1.36),(.98,.36,.92),(.72,.30,.66),(.34,.22,.62)]); nu=34; nv=16; G=np.zeros((nv,nu,3))
        for j,u in enumerate(np.linspace(0,1,nu)):
            k=u*4; i=min(int(k),3); q=k-i; e=tips[i]*(1-q)+tips[i+1]*q; e=A+(e-A)*(1-.22*math.sin(q*math.pi)) if i>0 else e
            for n_,t in enumerate(np.linspace(0,1,nv)): p=A+(e-A)*t; p=p+np.array((0,.07*math.sin(t*math.pi)*(.4+math.sin(q*math.pi)*.6),0)); G[n_,j]=p*np.array((sg,1,1))
        c=mix(srgb('#5d3a4c'),srgb('#2f2438'),np.broadcast_to(np.linspace(0,1,nv)[:,None],(nv,nu))); wf=lambda v,L=L:{'wg'+L:1-S(.36,.50,abs(v[:,0])),'wg'+L+'2':S(.36,.50,abs(v[:,0]))}; sheet(P,G,c,wf,'leather',.010)
        for q in tips: qq=curve([A,A+(q-A)*.5+np.array((0,.075,.03)),q],14)*np.array((sg,1,1)); tube(P,qq,np.linspace(.020,.007,14),'#4d4058',wf,'fur',7)
        P.sdf(cone(tips[0]*np.array((sg,1,1)),(tips[0]+np.array((.02,-.03,.07)))*np.array((sg,1,1)),.012,.003),.007,'#efe3cf','wg'+L+'2','gloss')
    limbs(P,D,.046,lambda v:np.where((abs(abs(v[:,0])-.70)<.025)[:,None],srgb('#fbf4e4'),bur),'#4d4058',.052,'#2c2234',boot('#1c161e','#0c090c',sz=(.058,.115,.05)),'velvet','fur','linen')
    O,yf=wframe(D)   # parasol
    tube(P,curve([(O[0],.10,O[2]),(O[0],.22,O[2]),(O[0],.30,O[2]-.02),(O[0],.32,O[2]-.09),(O[0],.27,O[2]-.13),(O[0],.22,O[2]-.10)],24),.020,'#8a4b23','weapon','wood',12); P.lathe([(.016,-.12),(.017,.2),(.012,1.2),(.009,1.32),(0,1.46)],'#cfd6da','weapon','brushed',14,yf); weapon_wrap(P,yf,.018,-.10,.05,'#2a1712',8)
    P.lathe([(.017,-.13),(.03,-.12),(.03,-.10),(.017,-.09)],'#eeb04a','weapon','hammered',18,yf)
    n=64; m=26; G=[]
    for t in np.linspace(0,1,m): R0=(.075+.018*math.sin(t*3))*(1-t)**.65+.013; G.append([(R0*(1+.30*math.cos(8*a+t*2.4))*math.cos(a),R0*(1+.30*math.cos(8*a+t*2.4))*math.sin(a),.22+.92*t) for a in np.linspace(0,2*math.pi,n)])
    G=np.array(G); c=mix(srgb('#6e1f35'),srgb('#1f1524'),(.5+.5*np.cos(8*np.linspace(0,2*math.pi,n)[None,:]+np.linspace(0,1,m)[:,None]*2.4))); G2=yf(G.reshape(-1,3)).reshape(m,n,3); f=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(m-1) for j in range(n-1)]; P.add(G2.reshape(-1,3),f,lambda _:c.reshape(-1,3),'weapon','velvet')
    P.lathe([(.055,.50),(.066,.505),(.066,.535),(.055,.54)],'#eeb04a','weapon','brushed',20,yf); button(P,O+np.array((0,-.52,.07)),'#eeb04a','weapon',.013)
    for i in range(8): a=2*math.pi*i/8; P.sphere(yf(np.array([(.098*math.cos(a),.098*math.sin(a),.215)]))[0],.010,'#cfd6da','weapon','metal',6)
    return R,P,D

def walenty():
    D=dict(hip=.60,spine=.72,chest=.92,neck=1.12,sh=1.03,shx=.20,ua=.27,fa=.27,hpx=.10,th=.25,shn=.25,ank=.10,grip=.15,chain=(.30,.52,4),kula=0.17,eyes=(0,-.17,1.42),extra=[('tl1','hips',(0,.17,.74)),('tl2','tl1',(0,.36,.92))])
    R=Rig('walenty',D); P=Parts(); cr=srgb('#f3dfae');rst=srgb('#b9552a');dk=srgb('#233f3b')
    P.sdf(union([ell((0,0,1.40),(.165,.165,.165)),cone((0,.0,1.33),(0,.02,1.08),.135,.17)],.06),.015,lambda v:mix(rst,cr,S(1.10,1.28,v[:,2])),lambda v:{'head':S(1.10,1.20,v[:,2]),'chest':1-S(1.10,1.20,v[:,2])},'feather')
    P.sdf(union([cone((0,-.13,1.40),(0,-.305,1.365),.062,.012),ell((0,-.14,1.40),(.06,.06,.045))],.02),.010,'#e8a62e','head','leather'); P.sdf(cone((0,-.13,1.355),(0,-.235,1.335),.038,.012),.010,'#c98724','head','leather')
    P.sdf(union([ell((0,-.10+.075*i,1.555+[.02,.055,.06,.03,-.01][i]),(.028,.05,[.055,.075,.08,.065,.05][i])) for i in range(5)],.022),.0125,'#c8322b','head','skin')
    P.sdf(union([ell((sg*.03,-.165,1.275),(.024,.022,.058)) for sg in(1,-1)],.012),.010,'#c8322b','head','skin'); eyes(P,D,.088,-.135,1.44,.031,'#7a2f1c',.045,.015,.012)
    for i in range(20): a=2*math.pi*i/20; P.sdf(cone((math.cos(a)*.14,.01+math.sin(a)*.14,1.14),(math.cos(a)*.235,.015+math.sin(a)*.235,1.0),.034,.010),.016,'#f3dfae' if i%2 else '#dfae5e','chest','feather')
    ts=union([ell((0,-.01,.76),(.21,.195,.19)),ell((0,-.02,.94),(.195,.175,.18))],.07)
    def tc(v): x=abs(v[:,0]);z=v[:,2];op=np.clip((z-.80)*.5,0,.2)+.012; c=np.tile(dk,(len(v),1)); a=(np.sin(v[:,0]*70)>.86)|(np.sin(z*70)>.86); c[a]=srgb('#c98d3a'); c[(v[:,1]<0)&(x<op)]=cr; c[z<.68]=rst; c[(z>.68)&(z<.70)]=srgb('#c98d3a'); return c
    P.sdf(ts,.0165,tc,torso_w(D),'knit')
    for z in(.75,.82,.89): button(P,(.04,-.200-.0*z,z),'#eeb04a','spine' if z<.85 else 'chest',.02)
    tube(P,curve([(.05,-.205,.80),(.10,-.205,.745),(.17,-.155,.80)],12),.005,'#eeb04a','spine','brushed',6)
    cols=['#1f5a50','#233f3b','#b9552a','#2f7a6c','#8f2f28','#e0a236','#1f5a50']
    for i in range(7):   # ogon
        a=(i-3)*.23; L=.62-.05*abs(i-3); p=curve([(a*.10,.15,.74),(a*.35,.34,.98+.05*(3-abs(i-3))),(a*.7,.55,1.02-.03*abs(i-3)),(a*.95,.66,.82-.05*abs(i-3))],16); G=np.array([[q+np.array(((u-.5)*.13*math.sin(min(1,k/15*1.15+.08)*math.pi)**.6,0,.03*(1-abs(2*u-1)))) for u in rows(5)] for k,q in enumerate(p)]); sheet(P,G,np.broadcast_to(srgb(cols[i]),(16,5,3)).copy(),lambda v:{'tl1':1-S(.30,.46,v[:,1]),'tl2':S(.30,.46,v[:,1])},'feather',.014)
    def foot(P,x,a,b):
        P.sdf(union([cone((x,0,a+.04),(x,0,a-.06),.026,.030)]+[cone((x,-.01,a-.07),(x+o,-.17+abs(o)*.25,a-.085),.024,.016) for o in(-.075,0,.075)]+[cone((x,0,a-.07),(x,.09,a-.085),.022,.014)],.02),.011,'#e0a236',b,'scale')
        for o in(-.075,0,.075): P.sdf(cone((x+o,-.17+abs(o)*.25,a-.08),(x+o*1.15,-.215+abs(o)*.25,a-.092),.013,.003),.007,'#3a2418',b,'gloss')
    limbs(P,D,.060,lambda v:mix(rst,cr,S(.52,.60,abs(v[:,0]))),'#f3dfae',.040,lambda v:mix(srgb('#e0a236'),rst,S(.38,.44,v[:,2])),foot,'feather','feather','scale')
    for sd,sg in(('L',1),('R',-1)):
        for k in range(6): x=D['shx']+D['ua']*.7+k*.05; P.sdf(cone((sg*x,.03,D['sh']-.03),(sg*(x+.05),.06,D['sh']-.15-.012*k),.028,.008),.013,cols[(k+1)%6],'farm'+sd if k>1 else 'uarm'+sd,'feather')
    O,yf=wframe(D); P.lathe([(0,-.17),(.026,-.165),(.032,-.13),(.024,-.09),(.022,.20),(.030,.24),(.030,.28),(.012,.30)],'#6a3a20','weapon','wood',16,yf); weapon_wrap(P,yf,.025,-.07,.14,'#8f2f28',10); P.lathe([(.024,.19),(.036,.195),(.036,.225),(.024,.23)],'#eeb04a','weapon','hammered',18,yf)
    h0,Lc,n=D['chain']; nl=9
    for i in range(nl):
        y=h0+Lc*(i+.5)/nl; b=f"ch{min(n-1,int((y-h0)/(Lc/n)))}"; P.sdf(lambda p,y=y,i=i:np.hypot(np.hypot(*( (p[...,0]-O[0],(p[...,1]+y)/1.5) if i%2 else ((p[...,1]+y)/1.5,p[...,2]-O[2])))-.022,(p[...,2]-O[2]) if i%2 else (p[...,0]-O[0]))-.0075,1,'#b8c0c4',b,'brushed') if 0 else tube(P,[O+np.array(((.022*math.cos(a),0,0) if i%2 else (0,0,.022*math.cos(a))))+np.array((0,-y+.040*math.sin(a),0)) for a in np.linspace(0,2*math.pi,18)],.0075,'#b8c0c4',b,'brushed',6)
    c=O+np.array((0,-(h0+Lc+.14),0)); b=f'ch{n-1}'; ck=lambda p:np.c_[p[:,0],-p[:,1],p[:,2]]+c   # budzik: tarcza w osi Z
    P.lathe([(0,-.075),(.10,-.075),(.145,-.055),(.155,-.02),(.155,.05),(.165,.058),(.165,.080),(.140,.080)],'#c8322b',b,'hammered',44,ck); P.lathe([(0,.066),(.140,.066)],'#f7ecd0',b,'linen',40,ck); P.lathe([(.138,.075),(.150,.086),(.162,.075)],'#eeb04a',b,'brushed',44,ck)
    for i in range(12): a=2*math.pi*i/12; P.sphere(c+np.array((.115*math.sin(a),-.115*math.cos(a),.069)),(.012,.012,.005) if i%3 else (.018,.018,.006),'#2a1712',b,'gloss',6)
    for a,l,w in((.6,.075,.009),(-1.05,.10,.006)): tube(P,[c+np.array((0,0,.073)),c+np.array((l*math.sin(a),-l*math.cos(a),.073))],w,'#2a1712',b,'gloss',6)
    for sg in(1,-1): bb=c+np.array((sg*.085,.150,0)); P.sphere(bb,(.062,.050,.062),'#eeb04a',b,'hammered',14); tube(P,[bb+np.array((0,-.02,0)),c+np.array((sg*.06,.10,0))],.010,'#b8c0c4',b,'brushed',8)
    for i in range(10): a=2*math.pi*i/10; d=np.array((math.cos(a),math.sin(a),0)); P.sdf(cone(c+d*.15,c+d*.205,.016,.003),.009,'#b8c0c4',b,'brushed')
    return R,P,D

def kolatek():
    D=dict(hip=.44,spine=.58,chest=.80,neck=1.05,sh=.94,shx=.25,ua=.27,fa=.26,hpx=.14,th=.19,shn=.17,ank=.08,grip=.2,w2=1,eyes=(0,-.24,1.27),extra=[('tl1','hips',(0,.24,.48)),('tl2','tl1',(0,.46,.34))])
    R=Rig('kolatek',D); P=Parts(); f1=srgb('#7a4a2a');f2=srgb('#b98554')
    hs=union([ell((0,0,1.22),(.25,.235,.21)),ell((0,-.13,1.14),(.20,.17,.125)),ell((.20,.03,1.38),(.05,.03,.05)),ell((-.20,.03,1.38),(.05,.03,.05))],.05); P.sdf(hs,.016,lambda v:mix(f1,f2,S(-.13,-.24,v[:,1]+.4*np.clip(v[:,2]-1.2,0,1))),'head','fur')
    P.sphere((0,-.300,1.205),(.052,.036,.038),'#1a1110','head','gloss',12); eyes(P,D,.095,-.212,1.28,.031,'#4a2a18',.055,.02,.016)
    for sg in(1,-1): P.sdf(union([ell((sg*.028,-.285,1.055),(.026,.012,.045))],.01),.009,'#f7edcf','head','gloss'); [P.sphere((sg*(.07+.03*k),-.285+.02*k,1.13-.02*(k%2)),.006,'#4a2a18','head','gloss',5) for k in range(3)]
    tube(P,curve([(-.11,-.255,1.095),(0,-.300,1.088),(.11,-.255,1.095)],14),.006,'#3a2016','head','felt',5)
    # okulary na czole, olowek za uchem
    for sg in(1,-1): tube(P,[(sg*.075+.056*math.cos(a),-.175-.018*math.sin(a),1.395+.052*math.sin(a)) for a in np.linspace(0,2*math.pi,24)],.009,'#eeb04a','head','brushed',7); P.sphere((sg*.075,-.178,1.395),(.05,.012,.047),'#9fd0cc','head','gloss',10); tube(P,curve([(sg*.13,-.165,1.40),(sg*.22,-.05,1.37),(sg*.24,.06,1.33)],10),.011,'#3a2016','head','leather',6)
    tube(P,[(.262,-.14,1.33),(.268,.10,1.37)],.013,'#d9992a','head','wood',6); tube(P,[(.262,-.14,1.33),(.260,-.18,1.323)],[.013,.002],'#efd9ae','head','wood',6)
    ts=union([ell((0,-.02,.62),(.28,.255,.23)),ell((0,0,.84),(.255,.215,.21))],.09)
    def tc(v): z=v[:,2]; st=(np.floor(z*17)%2)>0; c=np.where(st[:,None],srgb('#2f6f7a'),srgb('#efe2c4')); return c
    P.sdf(ts,.019,tc,torso_w(D),'knit')
    G=np.array([[(math.sin(a)*(.296-.05*t),-math.cos(a)*(.272-.05*t)-.012,.42+.46*t) for a in np.linspace(-1.05+.35*t,1.05-.35*t,34)] for t in rows(26)]); sheet(P,G,np.broadcast_to(srgb('#8a5128'),(26,34,3)).copy(),torso_w(D),'leather',.020)
    for sg in(1,-1): tube(P,curve([(sg*.13,-.215,.87),(sg*.16,-.10,1.02),(sg*.13,.10,1.02),(sg*.05,.23,.80)],16),.018,'#6b3b1c','chest','leather',6); disc(P,np.array((sg*.13,-.236,.87)),.022,.008,'#eeb04a','chest','brushed')
    G=np.array([[(math.sin(a)*.300,-math.cos(a)*.280-.022,.52+.13*t) for a in np.linspace(-.42,.42,14)] for t in rows(7)]); sheet(P,G,np.broadcast_to(srgb('#74421f'),(7,14,3)).copy(),'spine','leather',.022)
    for x,h,cl,m in((-.07,.15,'#c9d2d6','brushed'),(-.02,.12,'#d9992a','wood'),(.05,.17,'#c9d2d6','hammered')): tube(P,[(x,-.300,.60),(x,-.302,.60+h)],.012,cl,'spine',m,7)
    stitch(P,[(-.12,-.315,.645),(0,-.33,.648),(.12,-.315,.645)],'#efd9ae','spine',8,.004,.004)
    # plaski ogon
    G=np.array([[((u-.5)*2*(.07+.15*math.sin(min(1,t*1.05)*math.pi*.82+.12)),.20+.52*t,.50-.24*math.sin(t*1.5)+.02*math.cos((u-.5)*3)) for u in rows(14)] for t in rows(24)]); sheet(P,G,np.broadcast_to(srgb('#4a3226'),(24,14,3)).copy(),lambda v:{'tl1':1-S(.38,.54,v[:,1]),'tl2':S(.38,.54,v[:,1])},'scale',.05)
    limbs(P,D,.068,lambda v:np.where(((np.floor(abs(v[:,0])*17)%2)>0)[:,None],srgb('#2f6f7a'),srgb('#efe2c4')),'#7a4a2a',.082,'#3b4a52',boot('#5b3218','#2a1712',sz=(.085,.135,.06)),'knit','fur','linen')
    for L,bn in((False,'weapon'),(True,'weaponL')):
        O,yf=wframe(D,L); P.lathe([(0,-.20),(.024,-.195),(.030,-.15),(.021,-.08),(.020,.30),(.026,.46),(.024,.56)],'#c08a4c','%s'%bn,'wood',14,yf); weapon_wrap(P,yf,.024,-.13,.07,'#3a2016',9,bn)
        q=O+np.array((0,-.50,0)); hx=lambda p,q=q:np.c_[p[:,0],p[:,1],p[:,2]]+q
        P.lathe([(0,.155),(.050,.155),(.064,.140),(.064,.105),(.046,.085),(.046,-.05),(.040,-.08),(.022,-.15),(0,-.165)],'#8e979c',bn,'hammered',24,hx); P.lathe([(.047,.06),(.054,.055),(.054,.035),(.047,.03)],'#eeb04a',bn,'brushed',24,hx); P.lathe([(.047,-.02),(.054,-.025),(.054,-.045),(.045,-.05)],'#eeb04a',bn,'brushed',24,hx); disc(P,O+np.array((0,-.565,0)),.026,.010,'#eeb04a',bn,'brushed')
    return R,P,D

def szpulka():
    D=dict(hip=.46,spine=.57,chest=.73,neck=.92,sh=.87,shx=.145,ua=.24,fa=.24,hpx=.09,th=.20,shn=.19,ank=.07,grip=.2,chain=(.10,.95,6),kula=0.135,eyes=(0,-.21,1.15),extra=[('tl1','hips',(0,.14,.52)),('tl2','tl1',(0,.34,.62)),('tl3','tl2',(0,.40,.92)),('tl4','tl3',(0,.30,1.20)),('sc1','chest',(-.05,.13,.90)),('sc2','sc1',(-.10,.24,.80))])
    R=Rig('szpulka',D); P=Parts(); r1=srgb('#c2562a');r2=srgb('#8e3418');cr=srgb('#f6e3c0')
    hs=union([ell((0,0,1.11),(.205,.19,.18)),cone((0,-.11,1.07),(0,-.245,1.06),.095,.040),cone((.12,.02,1.23),(.155,.04,1.37),.055,.018),cone((-.12,.02,1.23),(-.155,.04,1.37),.055,.018)],.045)
    P.sdf(hs,.0135,lambda v:mix(mix(r1,cr,S(1.085,1.045,v[:,2]-.12*(v[:,1]+.2))*(v[:,1]<.0)),r2,S(1.30,1.36,v[:,2])),'head','fur')
    for sg in(1,-1): P.sdf(cone((sg*.155,.04,1.36),(sg*.172,.055,1.44),.018,.003),.008,'#8e3418','head','fur')
    P.sphere((0,-.278,1.075),(.028,.022,.022),'#1a1110','head','gloss',10); eyes(P,D,.083,-.165,1.15,.033,'#6b2612',.045,.012,.012); tube(P,curve([(-.05,-.215,1.02),(0,-.232,1.012),(.05,-.215,1.02)],10),.005,'#5b2414','head','felt',5)
    # kapelusz z guzika
    hc=lambda p:np.c_[p[:,0]*math.cos(.22)+p[:,2]*math.sin(.22),p[:,1],p[:,2]*math.cos(.22)-p[:,0]*math.sin(.22)]+np.array((.035,-.01,1.285))
    P.lathe([(0,-.018),(.150,-.018),(.170,-.008),(.176,.014),(.166,.034),(.146,.030),(.138,.014),(0,.012)],'#2f7f86','head','gloss',44,hc)
    for k in range(4): a=k*math.pi/2+.78; q=hc(np.array([(.048*math.cos(a),.048*math.sin(a),.014)]))[0]; P.sphere(q,(.017,.017,.006),'#16393d','head','gloss',8)
    for a in(.78,.78+math.pi/2): tube(P,hc(np.array([(.048*math.cos(a)*k,.048*math.sin(a)*k,.022+.010*(1-k*k)) for k in np.linspace(-1,1,9)])),.008,'#ff5a3c','head','knit',6)
    tube(P,hc(np.array([(.048,-.048,.02),(.12,-.12,.03),(.165,-.15,-.03),(.17,-.13,-.12)])),.006,'#ff5a3c','head','knit',5)
    ts=union([ell((0,0,.56),(.15,.135,.13)),ell((0,0,.74),(.14,.12,.15))],.06); P.sdf(ts,.0135,lambda v:np.where((v[:,2]<.60)[:,None],srgb('#3f4f6b'),np.where((np.sin(v[:,0]*85)>.3)[:,None],srgb('#e8b23c'),srgb('#f6e3c0'))),torso_w(D),'knit')
    P.sdf(torus((0,-.0,.925),.108,.036),.0135,'#3a9187','chest','knit')
    G=np.array([[(-.05-.05*t+(u-.5)*.085,.12+.16*t,.91-.24*t) for u in rows(5)] for t in rows(12)]); sheet(P,G,np.array([[srgb('#3a9187') if i%4<3 else cr for _ in range(5)] for i in range(12)]),lambda v:{'sc1':1-S(.84,.74,v[:,2]),'sc2':S(.84,.74,v[:,2])},'knit',.018)
    for sg in(1,-1): tube(P,[(sg*.10,-.095,.86),(sg*.095,-.125,.62)],.014,'#6b3b1c','chest','leather',6)
    p=curve([(0,.12,.52),(0,.28,.50),(0,.42,.68),(0,.42,.95),(0,.30,1.20),(0,.36,1.40),(0,.50,1.42)],46); rad=.055+.135*np.sin(np.linspace(.05,1.0,46)*math.pi)**.55
    tw=lambda v:(lambda z:{'tl1':1-S(.52,.66,z),'tl2':S(.52,.66,z)*(1-S(.84,.98,z)),'tl3':S(.84,.98,z)*(1-S(1.12,1.26,z)),'tl4':S(1.12,1.26,z)})(np.interp(np.zeros(len(v)),[0],[0])+v[:,2]+(v[:,1]<.2)*(-.3))
    v0=len(P.items); tube(P,p,rad,lambda v:mix(r2,r1,S(-.10,.14,v[:,0]*np.sign(v[:,0]))),tw,'fur',22)
    for i in range(460):   # kosmyki
        k=rng.integers(4,44); t=p[min(k+1,45)]-p[k-1]; t/=np.linalg.norm(t); d=rng.normal(size=3); d-=t*(d@t); d/=np.linalg.norm(d); spike_=p[k]+d*rad[k]*.90; dd=d*.55+t*1.1; F=np.array(frame(dd,(0,0,1))); l=.085; vv=[spike_+F@np.array((math.cos(a)*.020,0,math.sin(a)*.020)) for a in np.linspace(0,2*math.pi,6)[:-1]]+[spike_+F@np.array((0,l,0))]; c0=mix(r1,cr,np.array(k/60)); P.add(vv,[(j,(j+1)%5,5) for j in range(5)],lambda _,c0=c0:np.array([r2*.8+r1*.2]*5+[c0]),tw,'fur')
    limbs(P,D,.042,lambda v:mix(srgb('#f6e3c0'),r1,S(.42,.44,abs(v[:,0]))),'#c2562a',.058,lambda v:mix(r1,srgb('#3f4f6b'),S(.24,.26,v[:,2])),boot('#6b3b1c','#2a1712',sz=(.056,.10,.045)),'knit','fur','linen')
    O,yf=wframe(D); P.sdf(torus((O[0],-.035,O[2]),.036,.012),.0075,'#eeb04a','weapon','brushed'); h0,Lc,n=D['chain']
    for i in range(n): tube(P,[O+np.array((0,-(h0+Lc/n*(i+q)),0)) for q in(0,.5,1.02)],.0075,'#ff5a3c',f'ch{i}','knit',6)
    c=O+np.array((0,-(h0+Lc+.09),0)); b=f'ch{n-1}'; ck=lambda p:p+c
    P.lathe([(0,-.085),(.10,-.085),(.118,-.076),(.118,-.056),(.052,-.034),(.050,.034),(.118,.056),(.118,.076),(.10,.085),(0,.085)],'#d79a55',b,'wood',36,ck); P.lathe([(.072+.008*math.cos(i*math.pi),z) for i,z in enumerate(np.linspace(-.044,.044,14))],'#ff5a3c',b,'knit',32,ck)
    for sg in(1,-1): P.lathe([(.036,sg*.086),(.046,sg*.094),(.056,sg*.086)],'#eeb04a',b,'brushed',26,ck); P.lathe([(.110,sg*.066-.012),(.127,sg*.066),(.110,sg*.066+.012)],'#b8c0c4',b,'brushed',36,ck)
    for i in range(8): a=2*math.pi*i/8; [P.sphere(c+np.array((.085*math.cos(a),.085*math.sin(a),sg*.086)),(.009,.009,.005),'#8a4b23',b,'gloss',5) for sg in(1,-1)]
    return R,P,D

def firanka():
    D=dict(hip=.60,spine=.74,chest=.92,neck=1.12,sh=1.05,shx=.15,ua=.29,fa=.29,hpx=.085,th=.27,shn=.25,ank=.08,grip=.24,eyes=(0,-.17,1.30),extra=[('wgL','chest',(.06,.12,1.02)),('wgL2','wgL',(.45,.28,1.15)),('wgR','chest',(-.06,.12,1.02)),('wgR2','wgR',(-.45,.28,1.15)),('cp1','hips',(0,.0,.62)),('an1','head',(0,-.05,1.44))])
    R=Rig('firanka',D); P=Parts(); pale=srgb('#e7dccb');gr=srgb('#8f8794');ros=srgb('#a8566a');dk=srgb('#352c3d')
    P.sdf(union([ell((0,0,1.29),(.165,.16,.165)),ell((0,-.08,1.23),(.11,.09,.08))],.05),.0135,lambda v:mix(pale,srgb('#cdbfae'),S(-.05,.1,v[:,1])),'head','fur')
    for sg in(1,-1):
        P.sphere((sg*.088,-.118,1.305),(.054,.048,.062),'#3a1420','eyes','gloss',14); P.sphere((sg*.080,-.160,1.330),.012,'#ffffff','eyes','gloss',6); P.sdf(cone((sg*.04,-.165,1.375),(sg*.145,-.115,1.405),.010,.006),.0065,'#6b3a4a','head','fur')
        q=curve([(sg*.05,-.07,1.43),(sg*.13,-.13,1.56),(sg*.26,-.14,1.63),(sg*.37,-.10,1.60)],18); tube(P,q,np.linspace(.010,.004,18),'#6b3a4a','an1','fur',6)
        for i in range(3,18): 
            t=q[min(i+1,17)]-q[i-1]; t/=np.linalg.norm(t); up=np.cross(t,(0,1,0)); [tube(P,[q[i],q[i]+up*s*(.055*math.sin(i/18*3.0)+.01)+t*.02],[.005,.001],'#b98a94','an1','fur',4) for s in(1,-1)]
    tube(P,curve([(-.03,-.165,1.205),(0,-.172,1.199),(.03,-.165,1.205)],8),.006,'#8a2f40','head','felt',5)
    for i in range(46):  # futrzany kolnierz
        a=2*math.pi*i/46+(i%2)*.05; r0=.10+.02*(i%3); o=np.array((math.cos(a)*r0,.01+math.sin(a)*r0,1.10-.012*(i%3))); d=np.array((math.cos(a),math.sin(a),-.45-.25*(i%3))); spike(P,o,d,.15,.034,'chest','#cdbfae','#fbf3e6')
    P.sdf(union([ell((0,0,.96),(.135,.11,.15)),ell((0,0,.78),(.10,.09,.13))],.05),.0125,lambda v:np.where(((v[:,1]<-.03)&(abs(v[:,0])<.035))[:,None],pale,ros),torso_w(D),'velvet')
    stitch(P,[(0,-.112,1.03),(0,-.118,.92),(0,-.100,.80)],'#fbf3e6','chest',9,.03,.005)
    # suknia z koronka
    for L_,(r0,r1,z0,z1,cl,al) in enumerate(((.10,.36,.76,.30,ros,0),(.10,.32,.74,.44,pale,1))):
        G=np.array([[((r0+(r1-r0)*t**.85+.022*t*math.cos(a*11))*math.cos(a),(r0+(r1-r0)*t**.85+.022*t*math.cos(a*11))*.92*math.sin(a),z0+(z1-z0)*t+(.018*math.cos(a*22)*t**6)) for a in np.linspace(0,2*math.pi,89)] for t in rows(24)]); t=rows(24)[:,None]; a=np.linspace(0,2*math.pi,89)[None,:]; c=np.broadcast_to(cl,(24,89,3)).copy(); lace=(t>.72)&((np.sin(a*22)*np.sin(t*70))>.25); c[np.broadcast_to(lace,(24,89))]=(dk if al else pale); c[np.broadcast_to((t>.955),(24,89))]=srgb('#fbf3e6')
        def ww(v): k=S(.74,.42,v[:,2])*.75; l=S(-.12,.12,v[:,0]); return {'hips':1-k,'thighL':k*l*.75,'thighR':k*(1-l)*.75,'cp1':k*.25}
        sheet(P,G,c,ww,'linen' if al else 'velvet',.010)
    P.lathe([(.104,.755),(.120,.76),(.120,.795),(.104,.80)],'#352c3d','spine','leather',30,lambda p:p*np.array((1,.92,1))); disc(P,np.array((0,-.115,.777)),.030,.010,'#eeb04a','spine','hammered')
    # skrzydla: dwie pary z okiem
    for sg,L in((1,'L'),(-1,'R')):
        wf=lambda v,L=L:{'wg'+L:1-S(.38,.54,abs(v[:,0])),'wg'+L+'2':S(.38,.54,abs(v[:,0]))}
        for (A,E,spn,eye) in((np.array((.05,.12,1.05)),[(.35,.24,1.60),(.86,.34,1.66),(1.02,.36,1.38),(.82,.32,1.08),(.30,.20,.98)],1,(.70,1.38,.105)),(np.array((.05,.12,.98)),[(.40,.22,1.00),(.78,.30,.96),(.74,.30,.66),(.48,.26,.48),(.18,.18,.70)],0,(.52,.76,.080))):
            nu,nv=56,30; e=curve(E,nu); G=np.zeros((nv,nu,3)); C=np.zeros((nv,nu,3))
            for i,t in enumerate(rows(nv)):
                for j in range(nu): p=A+(e[j]-A)*t*(1+.025*math.sin(j*.9)*t); G[i,j]=p*np.array((sg,1,1))+np.array((0,.03*math.sin(t*3),0)); q=math.hypot(p[0]-eye[0],p[2]-eye[1])/eye[2]; b=mix(srgb('#d9c7b2'),srgb('#9b7f86'),np.array(.5+.5*math.sin(t*17+math.sin(j*.35)))); b=mix(b,ros,np.array(float(S(.80,.88,t)*(1-S(.92,.96,t))))); b=mix(b,dk,np.array(float(S(.94,.97,t)))); C[i,j]=(dk if q<.34 else srgb('#eeb04a') if q<.58 else srgb('#8a2f40') if q<.80 else dk if q<1 else b)
            sheet(P,G,C,wf,'fur',.010)
            for j in(0,10,22,34,45,55): tube(P,[G[i,j] for i in range(0,nv,3)],np.linspace(.011,.004,10),'#6b5560',wf,'fur',5)
    limbs(P,D,.040,lambda v:np.where((abs(v[:,0])>.42)[:,None],dk,pale),'#352c3d',.045,'#352c3d',boot('#352c3d','#1c161e',sz=(.050,.105,.045),up=.07),'velvet','leather','knit')
    O,yf=wframe(D)  # nozyce
    for sg in(1,-1):
        G=[]; n=22
        for t in rows(n): y=.30+1.02*t; w_=.052*(1-t)**.55+.004; x0=sg*(.005+.012*(1-t)); G.append([(x0+sg*w_*u,y,(.016*(1-abs(2*u-1))+.003)*(1)) for u in rows(6)])
        G=np.array(G); G=np.stack([O[0]+G[...,0],-G[...,1],O[2]+G[...,2]+sg*.010],-1); c=np.broadcast_to(srgb('#d3dade'),(n,6,3)).copy(); c[:,0 if 1 else 5]=srgb('#ffffff'); sheet(P,G,c,'weapon','brushed',.012)
        tube(P,curve([(O[0]+sg*.02,-.34,O[2]),(O[0]+sg*.035,-.20,O[2]),(O[0]+sg*.045,-.05,O[2]),(O[0]+sg*.06,.05,O[2])],14),.019,'#eeb04a','weapon','hammered',10)
        tube(P,[(O[0]+sg*.085+.062*math.cos(a),.13+.085*math.sin(a),O[2]) for a in np.linspace(0,2*math.pi,30)],.018,'#eeb04a','weapon','hammered',10); [P.sphere((O[0]+sg*.085+.062*math.cos(a),.13+.085*math.sin(a),O[2]+.017),.007,'#8a2f40','weapon','gloss',5) for a in np.linspace(0,2*math.pi,9)[:-1]]
    disc(P,O+np.array((0,-.335,.0)),.034,.034,'#eeb04a','weapon','brushed','z'); P.sphere(O+np.array((0,-.335,.036)),(.016,.016,.010),'#8a2f40','weapon','gloss',8); weapon_wrap(P,yf,.050,-.075,.05,'#352c3d',7,th=.012)
    return R,P,D

def slomislaw():
    D=dict(hip=.76,spine=.90,chest=1.10,neck=1.34,sh=1.27,shx=.22,ua=.34,fa=.34,hpx=.10,th=.34,shn=.32,ank=.10,grip=.46,eyes=(0,-.19,1.56),extra=[('cp1','hips',(0,.12,.84)),('cp2','cp1',(0,.18,.62)),('cap1','head',(0,0,1.72)),('cap2','cap1',(0,.08,1.92))])
    R=Rig('slomislaw',D); P=Parts(); sack=srgb('#cda768');st=srgb('#d9b04a'); 
    P.sdf(union([ell((0,0,1.55),(.195,.19,.205)),ell((0,-.05,1.46),(.165,.15,.13)),cone((0,0,1.40),(0,0,1.33),.09,.075)],.05),.0145,lambda v:mix(sack,sack*.72,np.clip(np.sin(v[:,0]*23+v[:,2]*11)*.5+.2,0,1)),'head','linen')
    for sg,cl in((1,'#2a1712'),(-1,'#8f2f28')): disc(P,np.array((sg*.082,-.196,1.575)),.042,.012,cl,'eyes','gloss'); [P.sphere((sg*.082+a,-.210,1.575+b),.007,'#f4e7cb','eyes','gloss',5) for a in(-.013,.013) for b in(-.013,.013)]; P.sdf(cone((sg*.02,-.195,1.625),(sg*.145,-.165,1.665),.012,.008),.007,'#5b3a1c','head','straw')
    tube(P,curve([(-.12,-.165,1.455),(-.04,-.205,1.432),(.05,-.205,1.436),(.13,-.160,1.47)],20),.006,'#3a2016','head','felt',5); stitch(P,[(-.12,-.170,1.455),(-.04,-.210,1.432),(.05,-.210,1.436),(.13,-.165,1.47)],'#3a2016','head',8,.020,.005)
    P.sdf(cone((0,-.185,1.525),(0,-.26,1.515),.026,.010),.010,'#c96a2a','head','felt'); tube(P,[(.055+.075*math.cos(a)*.0,-.0,0) for a in(0,1)],.001,'#000000','head','felt',3) if 0 else None
    G=np.array([[(.105+(u-.5)*.11,-.152-.004,1.62+(t-.5)*.0-.02+.09*t) for u in rows(5)] for t in rows(5)]); 
    # kapelusz
    hat=lambda p:np.c_[p[:,0],p[:,1]*math.cos(.12)+p[:,2]*math.sin(.12),p[:,2]*math.cos(.12)-p[:,1]*math.sin(.12)]+np.array((0,.0,1.685)); wav=lambda p:hat(np.c_[p[:,0],p[:,1],p[:,2]+.030*np.sin(np.arctan2(p[:,1],p[:,0])*3+.6)*np.clip(np.hypot(p[:,0],p[:,1])-.2,0,1)*4])
    P.lathe([(.18,0),(.26,.006),(.36,-.012),(.40,-.03),(.395,-.045),(.35,-.03),(.18,-.018)],'#8f6a2c','cap1','straw',56,wav); P.lathe([(.198,-.01),(.196,.06),(.180,.15),(.150,.235),(.10,.262),(0,.252)],'#9c7430',lambda v:{'cap1':1-S(1.82,1.92,v[:,2]),'cap2':S(1.82,1.92,v[:,2])},'straw',40,hat); P.lathe([(.199,.0),(.210,.012),(.207,.055),(.196,.06)],'#5a2036','cap1','velvet',40,hat)
    G=np.array([[(.20+.03*t+(u-.5)*.075*math.sin(min(1,t+.12)*math.pi),.02+.13*t,1.72+.26*t) for u in rows(5)] for t in rows(14)]); sheet(P,G,np.broadcast_to(srgb('#1c1a22'),(14,5,3)).copy(),'cap1','feather',.010)
    for i in range(70):  # sloma spod kapelusza i kolnierza
        a=2*math.pi*rng.random(); lo=i%2; r0=.16 if lo else .10; z=1.67 if lo else 1.36; d=np.array((math.cos(a),math.sin(a),-1.6 if lo else -.5+rng.random()*.5)); 
        if lo and math.sin(a)<-.45: continue
        spike(P,np.array((math.cos(a)*r0,math.sin(a)*r0,z)),d,.15+.07*rng.random(),.009,'head' if lo else 'chest','#a87f2e','#ecd084')
    pal=['#5b6b3a','#6e4a2a','#7a3a30','#4b5866','#8a6a34']
    ts=union([ell((0,0,.92),(.165,.135,.16)),ell((0,0,1.16),(.225,.155,.19)),ell((0,0,.80),(.16,.135,.13))],.07)
    def pat(v):
        i=np.floor(v[:,0]*8.5+.37*np.floor(v[:,2]*7)).astype(int); j=np.floor(v[:,2]*7).astype(int); k=(i*3+j*5+(i*j)%3)%5; c=np.array([srgb(x) for x in pal])[k]; fx=(v[:,0]*8.5+.37*np.floor(v[:,2]*7))%1; fz=(v[:,2]*7)%1; e=np.minimum(np.minimum(fx,1-fx),np.minimum(fz,1-fz))<.07; c[e]*=.45; return c
    P.sdf(ts,.0155,pat,torso_w(D),'linen'); stitch(P,[(-.13,-.145,1.20),(-.05,-.165,1.10),(-.09,-.15,.98)],'#ecd084','chest',7,.018); stitch(P,[(.06,-.16,1.02),(.13,-.14,.94)],'#ecd084','spine',4,.018)
    for z in(1.22,1.10,.98): button(P,(.0,-.155-.012*(z<1.2),z),['#8f2f28','#f4e7cb','#2a1712'][int(z*50)%3],'chest' if z>1.05 else 'spine',.026)
    tube(P,[(math.sin(a)*.178,-math.cos(a)*.150,.86) for a in np.linspace(0,2*math.pi,36)],.018,'#c9a65c','spine','straw',7); tube(P,curve([(.05,-.155,.86),(.09,-.19,.76),(.07,-.18,.62)],12),.014,'#c9a65c','hips','straw',6)
    for k in range(9):  # poszarpane poly
        a=-2.35+k*.587; w_=.15; G=np.array([[((.165+.10*t)*math.sin(a+(u-.5)*.62*(1-.25*t)),(.140+.10*t)*-math.cos(a+(u-.5)*.62*(1-.25*t)),.84-(.40+.10*(k%3)*.6-.14*abs(u-.5)*(1+k%2))*t) for u in rows(6)] for t in rows(12)]); sheet(P,G,np.array([pat(r) for r in G]),lambda v,a=a:(lambda q,b:{'hips':1-q,'cp1':q*(1-b)*(math.cos(a)<0) ,'cp2':q*b*(math.cos(a)<0),'thighL':q*.7*(math.cos(a)>=0)*(math.sin(a)>=0),'thighR':q*.7*(math.cos(a)>=0)*(math.sin(a)<0)})(S(.84,.66,v[:,2]),S(.66,.50,v[:,2])),'linen',.014)
    def tuft(P,x,z,b,up):
        for i in range(22): a=2*math.pi*i/22; 
    limbs(P,D,.054,lambda v:pat(np.c_[abs(v[:,0])*1.0,v[:,1],v[:,2]+abs(v[:,0])*.6]),'#b8925a',.060,lambda v:mix(srgb('#4b5866'),srgb('#38424d'),(np.sin(v[:,2]*60)>.5)*1.),boot('#3a2a20','#1c1410',sz=(.072,.145,.055),up=.10),'linen','leather','linen')
    for sd,sg in(('L',1),('R',-1)):
        x=D['shx']+D['ua']+D['fa']-.05
        for i in range(24): a=2*math.pi*i/24; spike(P,np.array((sg*x,math.cos(a)*.045,D['sh']+math.sin(a)*.045)),np.array((sg*1.3,math.cos(a)*.7,math.sin(a)*.7)),.11+.04*rng.random(),.008,'farm'+sd,'#a87f2e','#ecd084')
        for i in range(20): a=2*math.pi*i/20; spike(P,np.array((sg*D['hpx']+math.cos(a)*.055,math.sin(a)*.055,.21)),np.array((math.cos(a)*.8,math.sin(a)*.8,-1.)),.09+.04*rng.random(),.008,'shin'+sd,'#a87f2e','#ecd084')
    O,yf=wframe(D); P.lathe([(0,-.52),(.026,-.515),(.028,-.4),(.024,.0),(.025,.5),(.026,.98)],'#6b4a2a','weapon','wood',14,yf); weapon_wrap(P,yf,.028,-.10,.10,'#4a2a1c',8); weapon_wrap(P,yf,.029,.38,.56,'#c9a65c',9,mat='straw'); P.lathe([(.026,.88),(.042,.885),(.040,1.04),(.026,1.07)],'#7d6a5e','weapon','rust',18,yf); [disc(P,O+np.array((0,-y0,.040)),.010,.008,'#a59488','weapon','rust','z',10) for y0 in(.92,1.0)]
    for i,x in enumerate((-.13,-.045,.045,.13)): tube(P,curve([(O[0],-1.03,O[2]),(O[0]+x*.75,-1.09,O[2]+.0),(O[0]+x,-1.18,O[2]-.02),(O[0]+x*1.03,-1.36,O[2]-.012),(O[0]+x*.96,-1.56,O[2]+.045)],22),np.r_[np.full(16,.0145),np.linspace(.0145,.002,6)],'#8a776a','weapon','rust',9)
    return R,P,D

# ---------- wyposazenie na wersje mroczna: osobna siatka, wlaczana w grze ----------
def mrok(R,D,kind):
    P=Parts(); H=D['sh']/.95; z=D['sh']; O=None; ir='#6f757a'; rd='#7a1c18'
    r=dict(piernat=.125,kolatek=.105,chochla=.09).get(kind,.078)*1.0
    for sd,sg in(('L',1),('R',-1)):
        x=D['shx']; 
        for k in range(3):   # naramienniki z trzech plyt
            c=np.array((sg*(x+.02+k*.060*H),0,z+.012-.010*k)); q=r*(1.42-.14*k); f=lambda p,c=c,q=q,sg=sg:np.maximum(np.maximum(np.linalg.norm((p-c)/np.array((.9,1.12,1.)),axis=-1)-q,-(np.linalg.norm((p-c)/np.array((.9,1.12,1.)),axis=-1)-q*.86)),c[2]-.012-p[...,2])
            f.b=(c-q*1.15,c+q*1.15); P.sdf(f,.0125,ir if k%2==0 else '#4c5156','uarm'+sd,'hammered')
        for k in range(3): a=.95+k*.42; o=np.array((sg*(x+.02+.05*H*k),(k-1)*.045*H,z+r*1.28-.012*k)); spike(P,o,np.array((sg*.45,(k-1)*.35,1.)),.13*H,.026*H,'uarm'+sd,'#4c5156','#d9dee0'); P.items[-1]=P.items[-1][:4]+('brushed',)
        e=x+D['ua']; h=e+D['fa']   # karwasze
        xf=lambda p,sg=sg:np.c_[sg*p[:,2],p[:,0],p[:,1]]+np.array((0,0,z))
        a=r*.78; P.lathe([(a*.98,e+.05),(a*1.12,e+.055),(a*1.08,h-.07),(a*1.2,h-.045),(a*.98,h-.04)],'#3a2a22','farm'+sd,'leather',22,xf)
        for y in(e+.075,(e+h)/2,h-.075): P.lathe([(a*1.06,y-.010),(a*1.20,y-.006),(a*1.20,y+.006),(a*1.06,y+.010)],ir,'farm'+sd,'rust',22,xf)
        for k in range(4): b=.4+k*.75; spike(P,xf(np.array([(a*1.1*math.cos(b),a*1.1*math.sin(b),(e+h)/2)]))[0],np.array((0,math.cos(b),math.sin(b))),.05*H,.014*H,'farm'+sd,'#4c5156','#d9dee0'); P.items[-1]=P.items[-1][:4]+('brushed',)
        x2=sg*D['hpx']; kn=D['hip']-D['th']; w=dict(piernat=.105,kolatek=.10,chochla=.085,walenty=.055).get(kind,.075)
        P.sdf(union([ell((x2,-w*.72,kn),(w*.72,w*.50,w*.85))],.01),.0125,ir,'shin'+sd,'hammered'); spike(P,np.array((x2,-w*1.12,kn)),(0,-1,.15),.06*H,.018*H,'shin'+sd,'#4c5156','#d9dee0'); P.items[-1]=P.items[-1][:4]+('brushed',)
    # obroza z kolcami i lancuch przez piers
    ty=dict(piernat=(.205,1.36),kolatek=(.175,1.06),chochla=(.20,.985),walenty=(.185,1.13),slomislaw=(.10,1.335),firanka=(.085,1.135),klemens=(.125,1.175),szpulka=(.135,.945),naparstek=(.185,1.01)).get(kind,D.get('obr'))
    P.sdf(torus((0,-.005,ty[1]),ty[0],.022*H,(1.05,1.0)),.010,'#2a1d18','chest','leather')
    for k in range(11): a=2*math.pi*k/11; d=np.array((math.cos(a)*1.05,math.sin(a),.12)); spike(P,np.array((0,-.005,ty[1]))+d*(ty[0]+.012),d,.062*H,.016*H,'chest','#4c5156','#d9dee0'); P.items[-1]=P.items[-1][:4]+('brushed',)
    return P
