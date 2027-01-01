# Trzynascioro nowych: szescioro z ludowych podan (domena publiczna, wyglad wlasny) i siedmioro wymyslonych od zera.
from chars3 import *
Tx=lambda c,v:np.tile(srgb(c),(len(v),1))
def zamiast(c,m,h): c[m]=srgb(h); return c
def spodnica(P,z0,z1,r0,r1,kol,mat='linen',fal=9,amp=.018,prz=None,th=.012,ny=22,nx=78,sp=.92,nogi=.75):
    """rozkloszowany dol; kol(t,q)->barwy; prz: (polowa kata) rozciecia z przodu"""
    a0,a1=(0,2*math.pi) if prz is None else (prz-math.pi/2,1.5*math.pi-prz); q=np.linspace(a0,a1,nx+1); t=rows(ny)
    G=np.array([[((r0+(r1-r0)*u**.85+amp*u*math.cos(a*fal))*math.cos(a),(r0+(r1-r0)*u**.85+amp*u*math.cos(a*fal))*sp*math.sin(a),z0+(z1-z0)*u) for a in q] for u in t])
    def w(v): k=S(z0-.03,z0+(z1-z0)*.8,v[:,2])*nogi; l=S(-.12,.12,v[:,0]); return {'hips':1-k,'thighL':k*l,'thighR':k*(1-l)}
    c=np.stack([np.stack([np.asarray(kol(u,i/nx)) for i in range(nx+1)]) for u in t]); sheet(P,G,c,w,mat,th); return G
def peleryna(P,z0,z1,r0,r1,kol,mat='velvet',kat=1.6,th=.018,kosci=('cp1','cp2','cp3'),ny=34,nx=44,zab=0):
    """plaszcz na plecach, od ramion w dol"""
    G=np.array([[(math.sin(q)*(r0+(r1-r0)*t),math.cos(q)*(r0*.82+(r1-r0)*t)+.02,z0+(z1-z0)*t-zab*(t>.9)*abs(math.sin(q*9))) for q in np.linspace(-kat+.1*t,kat-.1*t,nx)] for t in rows(ny)]); n=len(kosci); h=(z0-z1)/(n+.4)
    def w(v):
        o={}; left=np.ones(len(v)); pr='chest'
        for i,b in enumerate(kosci): s=S(z0-.04-h*i,z0-.18-h*i,v[:,2]); o[pr]=left*(1-s); left=left*s; pr=b
        o[pr]=left; return o
    c=np.stack([np.stack([np.asarray(kol(t,j/(nx-1))) for j in range(nx)]) for t in rows(ny)]); sheet(P,G,c,w,mat,th)
def drzewce(P,yf,y0,y1,r,col='#7a4f2a',bn='weapon',mat='wood',seg=14): P.lathe([(0,y0),(r*1.1,y0+.005),(r*1.25,y0+.05),(r,y0+.10),(r*.95,(y0+y1)/2),(r,y1),(0,y1+.005)],col,bn,mat,seg,yf)
def obrecz(P,yf,y,r,h=.014,col='#eeb04a',bn='weapon',mat='hammered',g=.010): P.lathe([(r-.004,y-h),(r+g,y-h*.8),(r+g,y+h*.8),(r-.004,y+h)],col,bn,mat,26,yf)
def plyta(P,obr,y0,g,col,bn,mat,O,os='x'):
    """plaski ksztalt z obrysu [(a,b)], gruby na g; a wzdluz osi bocznej, b wzdluz broni"""
    n=len(obr); v=[];
    for s in(-1,1):
        for a,b in obr: v.append((O[0]+(s*g if os=='x' else a),-(b+y0),O[2]+(a if os=='x' else s*g)))
    c=np.mean(obr,0); v+=[(O[0]+(s*g*1.6 if os=='x' else c[0]),-(c[1]+y0),O[2]+(c[0] if os=='x' else s*g*1.6)) for s in(-1,1)]
    f=[(i,(i+1)%n,2*n) for i in range(n)]+[(n+(i+1)%n,n+i,2*n+1) for i in range(n)]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]; P.add(v,f,col,bn,mat)

# ---------------- z podan ludowych ----------------
def skarbnik():   # duch kopalni: korpus z bryl wegla, w szczelinach zar, krysztaly zamiast wlosow
    D=dict(hip=.60,spine=.76,chest=1.02,neck=1.30,sh=1.19,shx=.29,ua=.33,fa=.33,hpx=.155,th=.26,shn=.24,ank=.10,grip=.42,obr=(.20,1.30),eyes=(0,-.20,1.52),extra=[('sc1','head',(0,-.20,1.36)),('sc2','sc1',(0,-.26,1.16))])
    R=Rig('skarbnik',D); P=Parts(); w1=srgb('#2a2c33'); w2=srgb('#4a4e5a'); zar=srgb('#ff8a2a')
    def skala(v,k=11.): q=np.sin(v[:,0]*k+1.3*np.sin(v[:,2]*k*.8))*np.sin(v[:,2]*k*1.1+.7)*np.sin(v[:,1]*k*.9+2); return mix(w1,w2,S(-.25,.35,q))
    P.sdf(union([ell((0,0,1.48),(.215,.20,.19)),ell((0,-.09,1.40),(.17,.14,.11))],.03),.016,skala,'head','stone')
    for sg in(1,-1):
        P.sphere((sg*.085,-.178,1.515),(.040,.026,.030),'#0c0c10','head','gloss',10); P.sphere((sg*.085,-.196,1.515),(.024,.014,.018),'#ffb347','eyes','glow',9); P.sdf(cone((sg*.03,-.205,1.565),(sg*.165,-.155,1.590),.030,.016),.012,'#c9ccd6','head','fur')
        for k in range(3): P.sdf(cone((sg*(.12+.02*k),-.02+.07*k,1.60),(sg*(.19+.03*k),.0+.09*k,1.74-.05*k),.040,.004),.012,'#58d0c8','head','gloss')
    for k,(x,y,l) in enumerate(((0,-.07,.24),(-.06,.04,.19),(.07,.06,.21),(0,.13,.16))): P.lathe([(.045,0),(.050,l*.55),(0,l)],'#7fe6da' if k%2 else '#58d0c8','head','gloss',6,lambda p,x=x,y=y:p+np.array((x,y,1.62)))
    for k in range(3):   # broda w trzech warkoczach z drutu
        x=(k-1)*.085; p=curve([(x,-.20,1.37),(x*1.25,-.27,1.25),(x*1.3,-.285,1.10),(x*1.2,-.275,.98)],22); tube(P,p,.034*(1+.28*np.cos(np.arange(22)*1.5))*np.linspace(1,.7,22),'#c9ccd6',lambda v:{'head':S(1.28,1.38,v[:,2]),'sc1':(1-S(1.28,1.38,v[:,2]))*S(1.08,1.18,v[:,2]),'sc2':1-S(1.08,1.18,v[:,2])},'fur',9); P.sphere(p[-1],(.030,.030,.022),'#d7893f','sc2','hammered',8)
    ts=union([ell((0,-.01,.80),(.30,.265,.25)),ell((0,0,1.08),(.315,.245,.22))],.07); P.sdf(ts,.019,skala,torso_w(D),'stone')
    for k in range(9): a=k*2.4; z=.66+.06*k; r=.285+.02*math.sin(k); tube(P,curve([(math.sin(a)*r,-math.cos(a)*r*.86,z),(math.sin(a+.25)*r*1.02,-math.cos(a+.25)*r*.89,z+.05),(math.sin(a+.42)*r,-math.cos(a+.42)*r*.87,z+.03)],8),.0085,'#ff7a26','chest' if z>.98 else 'spine','glow',5)
    G=np.array([[(math.sin(q)*(.325+.01*t),-math.cos(q)*(.285+.01*t)-.006,1.20-.56*t) for q in np.linspace(.62,2*math.pi-.62,56)] for t in rows(20)]); c=np.tile(srgb('#6b4a2c'),(20,56,1)); c[:,:3]=srgb('#b98a4a'); c[:,-3:]=srgb('#b98a4a'); c[18:]=srgb('#3f2a1a'); sheet(P,G,c,torso_w(D),'leather',.020)
    tube(P,[(math.sin(q)*.325,-math.cos(q)*.285-.01,.74) for q in np.linspace(0,2*math.pi,40)],.026,'#2a1c14','spine','leather',7); P.lathe([(0,0),(.055,0),(.060,.02),(.045,.03),(.045,.12),(.060,.13),(.030,.17),(0,.17)],'#d7893f','spine','hammered',16,lambda p:p+np.array((.17,-.285,.60))); P.lathe([(.047,.035),(.047,.115)],'#ffd27a','spine','glow',16,lambda p:p+np.array((.17,-.285,.60)))
    limbs(P,D,.082,skala,'#3a3d47',.104,lambda v:mix(skala(v),srgb('#6b4a2c'),S(.40,.46,v[:,2])),boot('#3f2a1a','#15100c',sz=(.090,.145,.065)),'stone','stone','leather')
    O,yf=wframe(D); drzewce(P,yf,-.46,1.04,.026); weapon_wrap(P,yf,.028,-.12,.12,'#2a1c14',8); obrecz(P,yf,.94,.030,.03,'#8e979c','weapon','rust')
    p=curve([(0,.86,.44),(0,.97,.26),(0,1.02,0),(0,.97,-.26),(0,.86,-.44)],26); tube(P,np.c_[O[0]+p[:,0],-p[:,1],O[2]+p[:,2]],np.r_[np.linspace(.004,.040,13),np.linspace(.040,.004,13)],'#aab4bb','weapon','brushed',9); return R,P,D

def utopiec():   # topielec z jeziora: pletwy, wodorosty, siec i kotwica
    D=dict(hip=.55,spine=.68,chest=.90,neck=1.10,sh=1.00,shx=.215,ua=.29,fa=.29,hpx=.11,th=.235,shn=.225,ank=.09,grip=.15,chain=(.16,.62,5),kula=0.07,obr=(.165,1.07),eyes=(0,-.18,1.34),extra=[('cp1','head',(0,.15,1.28)),('cp2','cp1',(0,.24,1.06)),('cap1','head',(0,0,1.48))])
    R=Rig('utopiec',D); P=Parts(); a=srgb('#5f8f8a'); b=srgb('#2f5660'); br=srgb('#cfd9b8')
    def sk(v): return mix(mix(b,a,S(.10,-.08,v[:,1])),b*.8,(np.sin(v[:,0]*40)*np.sin(v[:,2]*38)>.62)*.6)
    P.sdf(union([ell((0,0,1.29),(.19,.185,.185)),ell((0,-.10,1.21),(.165,.115,.085))],.05),.015,lambda v:mix(sk(v),br,S(1.235,1.19,v[:,2])*(v[:,1]<0)),'head','skin')
    tube(P,curve([(-.13,-.155,1.215),(-.05,-.208,1.200),(.05,-.208,1.205),(.13,-.155,1.225)],14),.007,'#1f3a40','head','felt',5)
    for k in range(7): x=(k-3)*.032; P.sdf(cone((x,-.205+.5*x*x*6,1.203),(x,-.208+.5*x*x*6,1.232 if k%2 else 1.178),.009,.002),.0055,'#f2efd8','head','gloss')
    for sg in(1,-1):
        P.sphere((sg*.088,-.145,1.335),(.052,.042,.056),'#dfe86a','eyes','gloss',13); P.sphere((sg*.090,-.180,1.335),(.016,.012,.030),'#10201f','eyes','gloss',8); P.sdf(cone((sg*.03,-.175,1.392),(sg*.15,-.125,1.385),.020,.014),.010,'#2f5660','head','skin')
        G=np.array([[(sg*(.165+.17*t),.01+.06*t+.03*math.sin(u*6.28),1.24+.22*u+(u-.5)*.16*t-.02*abs(math.sin(u*12.5))*t) for u in rows(15)] for t in rows(9)]); sheet(P,G,mix(a,srgb('#d98a5a'),np.broadcast_to(rows(9)[:,None],(9,15))),'head','skin',.010)
    G=np.array([[(.02*math.sin(t*3)*u,-.10+.30*t,1.455+.02*math.sin(t*3.1)+u*(.17*math.sin(.25+t*2.7)-.016*abs(math.sin(t*15)))) for t in rows(22)] for u in rows(8)]); sheet(P,G,mix(b,srgb('#d98a5a'),np.broadcast_to(rows(8)[:,None],(8,22))),lambda v:{'head':1-S(1.46,1.52,v[:,2]),'cap1':S(1.46,1.52,v[:,2])},'skin',.011)
    for i in range(26):   # wodorosty na karku
        q=(i/25-.5)*3.0; o=np.array((math.sin(q)*.165,math.cos(q)*.150,1.36-.06*abs(q))); l=.42+.12*rng.random(); pp=curve([o,o+np.array((math.sin(q)*.06,.07,-l*.4)),o+np.array((math.sin(q)*.04+.03*rng.normal(),.09,-l))],9); g=np.array([[z+np.array(((u-.5)*.034,0,0)) for u in rows(3)] for z in pp]); sheet(P,g,np.broadcast_to(srgb(['#4f7a2f','#7a8f2f','#2f5a3a'][i%3]),(9,3,3)).copy(),lambda v:{'head':S(1.16,1.30,v[:,2]),'cp1':(1-S(1.16,1.30,v[:,2]))*S(.94,1.08,v[:,2]),'cp2':1-S(.94,1.08,v[:,2])},'feather',.007)
    P.sdf(union([ell((0,-.01,.73),(.215,.20,.19)),ell((0,0,.93),(.215,.175,.17))],.07),.017,lambda v:mix(sk(v),br,S(.15,.10,abs(v[:,0]))*(v[:,1]<0)),torso_w(D),'skin')
    for k in range(7):   # siec rybacka przez ramie
        pts=[(math.sin(q)*(.232),-math.cos(q)*.205,.70+.045*k+.13*math.sin(q+.4)) for q in np.linspace(0,2*math.pi,38)]; tube(P,pts,.0065,'#d9c48f','chest' if k>4 else 'spine','knit',4)
    for k in range(16): q=2*math.pi*k/16; tube(P,[(math.sin(q+.25*t)*.234,-math.cos(q+.25*t)*.207,.70+.27*t+.13*math.sin(q+.25*t+.4)) for t in rows(7)],.0055,'#d9c48f','spine' if k%2 else 'chest','knit',4)
    for k in range(4): q=k*1.55+.5; P.sphere((math.sin(q)*.240,-math.cos(q)*.212,.84+.13*math.sin(q+.4)),(.030,.030,.030),'#d9633a','chest','gloss',10)
    spodnica(P,.66,.40,.19,.25,lambda t,q:srgb('#3a4a5a') if t<.85 else srgb('#8fa0a8'),'linen',7,.02)
    def foot(P,x,k,bn): P.sdf(union([cone((x,0,k+.04),(x,0,k-.05),.038,.045)]+[cone((x,-.02,k-.06),(x+o,-.22+abs(o)*.3,k-.075),.032,.020) for o in(-.10,0,.10)],.05),.0125,lambda v:mix(a,b,S(-.12,.02,v[:,1])),bn,'skin')
    limbs(P,D,.054,sk,'#5f8f8a',.060,sk,foot,'skin','skin','skin')
    O,yf=wframe(D); tube(P,[(O[0]+.040*math.cos(q),O[1]-.03+.040*math.sin(q),O[2]) for q in np.linspace(0,2*math.pi,18)],.012,'#8e979c','weapon','rust',7); tube(P,[O+np.array((0,-.06,0)),O+np.array((0,-.17,0))],.012,'#8e979c','weapon','rust',7); h0,Lc,n=D['chain']
    for i in range(10): y=h0+Lc*(i+.5)/10; bn=f'ch{min(n-1,int((y-h0)/(Lc/n)))}'; q=np.linspace(0,2*math.pi,13); tube(P,[(O[0]+(.021*math.cos(z) if i%2 else 0),-y+.040*math.sin(z),O[2]+(0 if i%2 else .021*math.cos(z))) for z in q],.0085,'#8e979c',bn,'rust',5)
    c=O+np.array((0,-(h0+Lc),0)); bn=f'ch{n-1}'; tube(P,[c,c+np.array((0,-.30,0))],[.020,.026],'#6f757a',bn,'rust',9); tube(P,[c+np.array((-.10,-.05,0)),c+np.array((.10,-.05,0))],.014,'#7a4f2a',bn,'wood',8); p=curve([(-.17,-.14,0),(-.12,-.27,0),(0,-.32,0),(.12,-.27,0),(.17,-.14,0)],20); tube(P,p+c,np.r_[np.linspace(.008,.030,10),np.linspace(.030,.008,10)],'#6f757a',bn,'rust',9)
    for sg in(1,-1): P.sdf(cone(c+np.array((sg*.165,-.16,0)),c+np.array((sg*.185,-.08,0)),.034,.004),.010,'#aab4bb',bn,'brushed')
    return R,P,D

def strzyga():   # dwa serca, dwa sierpy: porcelanowa twarz, piora z czarnego papieru
    D=dict(hip=.64,spine=.78,chest=.97,neck=1.18,sh=1.11,shx=.17,ua=.30,fa=.30,hpx=.09,th=.28,shn=.27,ank=.09,grip=.2,w2=1,obr=(.115,1.17),eyes=(0,-.17,1.38),extra=[('cp1','chest',(0,.16,1.08)),('cp2','cp1',(0,.24,.84)),('cp3','cp2',(0,.28,.60)),('cap1','head',(0,.04,1.50))])
    R=Rig('strzyga',D); P=Parts(); por=srgb('#efe6dc'); cz=srgb('#1d1a26'); mal=srgb('#a01f4a')
    P.sdf(union([ell((0,-.01,1.35),(.150,.150,.175)),ell((0,-.05,1.24),(.092,.085,.07))],.04),.0125,lambda v:mix(por,mal,np.exp(-(((abs(v[:,0])-.085)/.030)**2+((v[:,2]-1.30)/.022)**2))*(v[:,1]<-.05)*.8),'head','gloss'); P.sdf(cone((0,0,1.24),(0,0,1.10),.055,.065),.0125,'#efe6dc','head','gloss')
    tube(P,[(.02,-.157,1.50),(.045,-.150,1.45),(.02,-.161,1.42),(.05,-.155,1.36)],.0035,'#4a3a44','head','felt',4)   # pekniecie na porcelanie
    for sg in(1,-1): P.sphere((sg*.062,-.135,1.375),(.033,.024,.038),'#120e18','head','gloss',11); P.sphere((sg*.062,-.153,1.375),(.019,.012,.023),'#ff5a6a','eyes','glow',9); P.sdf(cone((sg*.02,-.160,1.425),(sg*.115,-.120,1.462),.010,.005),.0065,'#1d1a26','head','felt')
    for z,n in((1.262,7),(1.240,7)): [P.sdf(cone(((k-3)*.0125,-.130+.012*abs(k-3)*.5,z),((k-3)*.0125,-.133+.012*abs(k-3)*.5,z-.016),.006,.0015),.0036,'#fffdf4','head','gloss') for k in range(n)]
    tube(P,curve([(-.05,-.118,1.262),(0,-.132,1.255),(.05,-.118,1.262)],9),.005,'#a01f4a','head','felt',5)
    for i in range(44): q=(i/43-.5)*4.4; k=i%3; spike(P,np.array((math.sin(q)*.140,.03+math.cos(q)*.135,1.44-.03*abs(q))),np.array((math.sin(q)*.8,.55*math.cos(q)+.2,.9-.28*abs(q))),.24+.05*k,.030,'cap1' if abs(q)<1.2 else 'head','#1d1a26',['#4a3f6a','#6b2f5a','#2f2a42'][k])
    P.sdf(union([ell((0,0,1.02),(.150,.118,.15)),ell((0,0,.82),(.108,.095,.12)),ell((0,0,.70),(.135,.12,.10))],.05),.0125,lambda v:np.where(((abs(v[:,0])<.012+.05*np.clip(v[:,2]-.86,0,1))&(v[:,1]<0))[:,None],mal,cz),torso_w(D),'velvet')
    for sg in(1,-1): P.sdf(union([ell((sg*.040,-.118,1.035),(.030,.012,.030)),ell((sg*.040+.018,-.118,1.058),(.016,.011,.016)),ell((sg*.040-.018,-.118,1.058),(.016,.011,.016))],.012),.0075,'#e0405f','chest','gloss')   # dwa serca
    spodnica(P,.76,.16,.11,.36,lambda t,q:mal if t>.93 else mix(cz,srgb('#3a2a4a'),np.array(.5+.5*math.sin(q*6.283*13))),'velvet',13,.028,prz=.16)
    for k in range(5):   # peleryna z papierowych pior
        for i in range(17):
            q=(i/16-.5)*(2.9-.25*k); r0=.155+.035*k; o=np.array((math.sin(q)*r0,.02+math.cos(q)*r0*.85,1.16-.15*k)); e=o+np.array((math.sin(q)*.075,math.cos(q)*.06+.02,-.27)); pp=curve([o,(o+e)/2+np.array((math.sin(q)*.03,math.cos(q)*.03,0)),e],8); d=np.array((math.cos(q),-math.sin(q),0)); g=np.array([[z+d*(u-.5)*.085*math.sin(min(1,j/7*.95+.15)*math.pi)**.5 for u in rows(4)] for j,z in enumerate(pp)]); bn='chest' if k==0 else 'cp1' if k<3 else 'cp2'; sheet(P,g,mix(cz,srgb(['#4a3f6a','#2f2a42','#6b2f5a'][(i+k)%3]),np.broadcast_to(rows(8)[:,None]**2,(8,4))),bn,'feather',.009)
    limbs(P,D,.042,lambda v:np.where((abs(v[:,0])>.60)[:,None],por,cz),'#efe6dc',.050,'#1d1a26',boot('#3a1a2a','#0c0a10',sz=(.052,.120,.046),up=.10),'velvet','gloss','velvet')
    for L,bn in((False,'weapon'),(True,'weaponL')):
        O,yf=wframe(D,L); drzewce(P,yf,-.16,.16,.019,'#4a2a22',bn); weapon_wrap(P,yf,.020,-.10,.08,'#a01f4a',7,bn,'linen'); obrecz(P,yf,.16,.020,.012,'#c9d2d6',bn,'brushed'); n=30; G=[]
        for t in rows(n): q=-.5+3.55*t; c=np.array((O[0],-.40,O[2]+.02)); rr=.225; w_=.030*math.sin(min(1,t*.95+.12)*math.pi)**.7+.002; G.append([(O[0]+(1-abs(2*u-1))*.005,-(.16+.235-math.cos(q)*(rr+(u-.5)*2*w_)),O[2]+math.sin(q)*(rr+(u-.5)*2*w_)*.95) for u in rows(5)])
        c=np.tile(srgb('#c3ccd4'),(n,5,1)); c[:,0]=srgb('#ffffff'); sheet(P,np.array(G),c,bn,'brushed',.010)
    return R,P,D

def lajkonik():   # jezdziec w konstrukcji z wikliny i sukna; kon jest noszony na biodrach
    D=dict(hip=.60,spine=.76,chest=.97,neck=1.20,sh=1.11,shx=.20,ua=.30,fa=.30,hpx=.10,th=.26,shn=.25,ank=.09,grip=.2,obr=(.135,1.18),eyes=(0,-.18,1.40),extra=[('tl1','hips',(0,.50,.74)),('tl2','tl1',(0,.62,.50)),('cap1','head',(0,.01,1.60))])
    R=Rig('lajkonik',D); P=Parts(); tur=srgb('#1f6f8a'); zl=srgb('#e3b04b'); mal=srgb('#b0352a'); kr=srgb('#f4e7cb'); twarz(P,(0,-.01,1.36),(.150,.150,.160),'#d9a07a',1.39,0,0); eyes(P,D,.062,-.142,1.395,.023,'#2a1a14',.046,.016,.010); P.sdf(union([cone((0,-.150,1.385),(0,-.205,1.335),.020,.030)],.02),.0095,'#c98d66','head','leather')
    for i in range(40): q=(i/39-.5)*2.5; spike(P,np.array((math.sin(q)*.135,-math.cos(q)*.130-.012,1.275+.02*abs(q))),np.array((math.sin(q)*.35,-.45,-1.)),.17+.06*math.cos(q),.026,'head','#2a1a14','#5a3a28')
    for sg in(1,-1): tube(P,curve([(sg*.01,-.188,1.315),(sg*.07,-.185,1.300),(sg*.13,-.150,1.325)],10),np.linspace(.018,.005,10),'#2a1a14','head','fur',7)
    P.lathe([(.158,0),(.176,.01),(.176,.06),(.160,.07)],'#f4e7cb','head','fur',34,lambda p:p+np.array((0,0,1.455))); P.lathe([(.158,.05),(.125,.17),(.072,.32),(.022,.46),(0,.47)],lambda v:np.where((np.floor(np.arctan2(v[:,0],v[:,1])*4/math.pi)%2==0)[:,None],mal,tur),lambda v:{'head':1-S(1.58,1.70,v[:,2]),'cap1':S(1.58,1.70,v[:,2])},'velvet',48,lambda p:p+np.array((0,0,1.455)))
    for k in range(8): q=2*math.pi*k/8; P.sphere((math.sin(q)*.178,-math.cos(q)*.178,1.49),(.018,.018,.018),'#eeb04a','head','hammered',8)
    P.sphere((0,0,1.935),(.030,.030,.030),'#eeb04a','cap1','hammered',10); G=np.array([[(.0+.13*t,0+.05*math.sin(u*6.28)*(1-t),2.00+.05*t+(u-.5)*.11) for u in rows(5)] for t in rows(7)]); tube(P,[(0,0,1.93),(0,0,2.06)],.006,'#eeb04a','cap1','brushed',5); sheet(P,G,np.broadcast_to(mal,(7,5,3)).copy(),'cap1','linen',.008)
    P.sdf(union([ell((0,0,1.03),(.190,.150,.17)),ell((0,0,.84),(.165,.145,.16))],.06),.0145,lambda v:np.where(((abs(v[:,0])<.045)&(v[:,1]<0))[:,None],kr,mal),torso_w(D),'velvet')
    for z in(.84,.91,.98,1.05): [tube(P,[(sg*.05,-.150,z),(sg*.12,-.128,z+.012)],.008,'#e3b04b','chest' if z>.95 else 'spine','brushed',5) for sg in(1,-1)]
    # konstrukcja konia: owalna rama na biodrach, kropierz i osobna glowa na drazku
    def kf(t,q):
        if t>.90: return zl
        a=(q*18)%1; b=(t*6)%1; s=abs(a-.5)+abs(b-.5); return kr if s<.18 else mal if s<.27 else tur
    G=np.array([[((.235+.035*t+.012*t*math.cos(q*14))*math.cos(q),(.47+.05*t+.012*t*math.cos(q*14))*math.sin(q)+.03,.80-.40*t) for q in np.linspace(0,2*math.pi,97)] for t in rows(22)]); sheet(P,G,np.stack([np.stack([kf(t,i/96) for i in range(97)]) for t in rows(22)]),'hips','velvet',.016)
    top=ell((0,.03,.785),(.250,.485,.055)); dz=ell((0,0,.80),(.155,.140,.20))
    def siod(p): return np.maximum(top(p),-dz(p))
    siod.b=top.b; P.sdf(siod,.0165,lambda v:mix(mal,srgb('#7a1f1a'),S(.1,.4,v[:,1])),'hips','velvet')
    P.sdf(union([cone((0,-.43,.80),(0,-.60,1.02),.090,.070),ell((0,-.655,1.055),(.070,.115,.075)),ell((0,-.745,1.02),(.050,.060,.048))],.05),.0135,lambda v:mix(srgb('#e9dcc2'),srgb('#b9a587'),S(.90,1.08,v[:,2])*.5),'hips','felt')
    for sg in(1,-1): P.sphere((sg*.062,-.655,1.085),(.016,.020,.020),'#1a1210','hips','gloss',8); P.sdf(cone((sg*.040,-.60,1.115),(sg*.052,-.585,1.185),.022,.005),.0085,'#e9dcc2','hips','felt'); tube(P,curve([(sg*.055,-.755,1.01),(sg*.095,-.55,.95),(sg*.13,-.25,.90),(sg*.10,-.16,.92)],14),.008,'#8a2f1c','hips','leather',5)
    for k in range(14): t=k/13; spike(P,np.array((0,-.585+.16*t,1.13-.30*t)),np.array((.5*math.sin(k*2.4),.8,.55)),.12,.024,'hips','#8a2f1c','#e0762f')
    for i in range(34): q=rng.random()*6.28; r=.035*rng.random(); o=np.array((math.cos(q)*r,.50,.78+math.sin(q)*r)); tube(P,curve([o,o+np.array((math.cos(q)*.04,.12,-.10)),o+np.array((math.cos(q)*.07,.15,-.42-.08*rng.random()))],7),np.linspace(.010,.003,7),['#8a2f1c','#b5502a'][i%2],lambda v:{'tl1':S(.50,.66,v[:,2]),'tl2':1-S(.50,.66,v[:,2])},'fur',4)
    limbs(P,D,.052,lambda v:np.where((abs(abs(v[:,0])-.73)<.035)[:,None],zl,mal),'#d9a07a',.062,'#1f6f8a',boot('#e3b04b','#5a2a1c',sz=(.060,.140,.052),up=.11),'velvet','leather','linen')
    O,yf=wframe(D); drzewce(P,yf,-.16,.86,.021,'#7a2f22'); weapon_wrap(P,yf,.022,-.09,.09,'#1f6f8a',8,mat='linen'); [obrecz(P,yf,y,.022) for y in(.12,.30,.48,.66)]; c=O+np.array((0,-.98,0)); P.sphere(c,(.105,.115,.105),'#eeb04a','weapon','hammered',18); [P.sdf(union([ell(c+.100*np.array((math.cos(q),0,math.sin(q))),(.026+.026*abs(math.cos(q)),.095,.026+.026*abs(math.sin(q))))],.01),.0115,'#c98d2a','weapon','hammered') for q in np.linspace(0,2*math.pi,9)[:-1]]; P.sphere(c+np.array((0,-.125,0)),(.030,.030,.030),'#b0352a','weapon','gloss',10)
    for k in range(3): o=O+np.array((0,-.10,0)); tube(P,curve([o,o+np.array((.02*(k-1),.02,-.08)),o+np.array((.035*(k-1),.03,-.17))],6),[.008,.008,.009,.010,.013,.016],'#e3b04b','weapon','knit',6)
    return R,P,D

def liczyrzepa():   # duch gor: glazy, mech, korzenie. Kostur z wyrwanego swierka
    D=dict(hip=.72,spine=.90,chest=1.20,neck=1.47,sh=1.37,shx=.33,ua=.37,fa=.36,hpx=.17,th=.31,shn=.29,ank=.12,grip=.46,obr=(.21,1.46),eyes=(0,-.22,1.68),extra=[('sc1','head',(0,-.20,1.52)),('sc2','sc1',(0,-.27,1.26)),('cp1','chest',(0,.27,1.22)),('cp2','cp1',(0,.34,.94))])
    R=Rig('liczyrzepa',D); P=Parts(); k1=srgb('#8a8f8c'); k2=srgb('#565c5f'); mech=srgb('#5f7f2f'); gr=lambda v:mix(mix(k1,k2,S(-.3,.4,np.sin(v[:,0]*9+2*np.sin(v[:,2]*6))*np.sin(v[:,2]*11+v[:,1]*8))),mech,S(.1,.5,np.sin(v[:,0]*13+1)*np.sin(v[:,1]*12+v[:,2]*9))*.55)
    P.sdf(union([ell((0,0,1.64),(.205,.195,.195)),ell((0,-.06,1.72),(.20,.16,.07)),cone((0,-.17,1.66),(0,-.285,1.585),.040,.062)],.035),.0165,gr,'head','stone')
    for sg in(1,-1):
        P.sphere((sg*.088,-.180,1.672),(.030,.022,.026),'#12181a','head','gloss',10); P.sphere((sg*.088,-.196,1.672),(.018,.012,.016),'#8fe0f0','eyes','glow',9); P.sdf(cone((sg*.03,-.215,1.715),(sg*.18,-.15,1.735),.034,.022),.0125,'#5f7f2f','head','fur')
        p=curve([(sg*.10,.02,1.78),(sg*.20,.03,1.93),(sg*.27,-.02,2.05),(sg*.25,-.05,2.22)],20); tube(P,p,np.linspace(.040,.010,20),'#6b4a2f','head','wood',9); tube(P,curve([p[8],p[8]+np.array((sg*.13,-.02,.05)),p[8]+np.array((sg*.18,-.05,.16))],9),np.linspace(.024,.006,9),'#6b4a2f','head','wood',7); tube(P,curve([p[13],p[13]+np.array((-sg*.07,-.04,.08)),p[13]+np.array((-sg*.06,-.08,.17))],9),np.linspace(.019,.005,9),'#6b4a2f','head','wood',7)
        for q in(p[19],p[8]+np.array((sg*.18,-.05,.16))): [spike(P,np.array(q),np.array((math.cos(z),math.sin(z),.5)),.10,.026,'head','#3f6b2a','#9fc24a') for z in np.linspace(0,6.28,7)[:-1]]
    for i in range(54): q=(i%18/17-.5)*2.5; k=i//18; spike(P,np.array((math.sin(q)*(.155-.02*k),-math.cos(q)*.165-.01,1.53-.10*k)),np.array((math.sin(q)*.25,-.35,-1.)),.28+.08*math.cos(q),.040,'head' if k==0 else 'sc1' if k==1 else 'sc2','#4f6b2a',['#a9c24a','#7f9a3c','#c9cf8a'][i%3])
    P.sdf(union([ell((0,-.01,.96),(.335,.295,.28)),ell((0,0,1.25),(.355,.27,.24)),ell((.19,-.10,1.28),(.17,.16,.14)),ell((-.19,-.10,1.28),(.17,.16,.14))],.05),.021,gr,torso_w(D),'stone')
    for k in range(6): q0=k*1.05; tube(P,curve([(math.sin(q0+.5*t)*(.36-.02*t),-math.cos(q0+.5*t)*(.31-.02*t),.80+.55*t) for t in rows(6)],18),np.linspace(.026,.008,18),'#6b4a2f',torso_w(D),'wood',6)
    for i in range(70): q=rng.uniform(.9,5.38); z=1.50-.10*rng.random(); spike(P,np.array((math.sin(q)*.31,-math.cos(q)*.25,z-.05)),np.array((math.sin(q),-math.cos(q),-.35)),.15,.040,'chest','#4f6b2a',['#8faa3c','#6f8f2f'][i%2])
    for x,z,cl in((.20,1.50,'#c8322b'),(-.24,1.47,'#d9a441'),(-.16,1.51,'#c8322b')): P.lathe([(.016,0),(.014,.07)],'#f4ead0','chest','skin',9,lambda p,x=x,z=z:p+np.array((x,-.02,z))); P.lathe([(.052,.062),(.045,.088),(.022,.105),(0,.11)],cl,'chest','skin',16,lambda p,x=x,z=z:p+np.array((x,-.02,z)))
    peleryna(P,1.42,.42,.33,.52,lambda t,q:mix(srgb('#6b5a3a'),srgb('#3f4a2a'),np.array(.5+.5*math.sin(q*40+t*9))),'fur',1.25,.03,('cp1','cp2'),zab=.06); spodnica(P,.84,.44,.29,.37,lambda t,q:srgb('#6b5a3a') if int(q*26)%2 else srgb('#4f5a2f'),'fur',13,.03,th=.02)
    def foot(P,x,k,bn): P.sdf(union([ell((x,-.05,k-.055),(.115,.165,.060)),ell((x-.05,-.17,k-.07),(.055,.06,.045)),ell((x+.05,-.17,k-.07),(.055,.06,.045))],.02),.018,gr,bn,'stone')
    limbs(P,D,.094,gr,'#7a807d',.112,gr,foot,'stone','stone','stone')
    O,yf=wframe(D); nz=lambda p:yf(p*np.c_[1+.14*np.sin(p[:,2]*8),1+.14*np.cos(p[:,2]*10),np.ones(len(p))]+np.c_[.020*np.sin(p[:,2]*5),np.zeros((len(p),2))]); P.lathe([(0,-.46),(.030,-.45),(.034,0),(.040,.6),(.055,1.05),(.070,1.25),(0,1.30)],'#6b4a2f','weapon','wood',16,nz); weapon_wrap(P,yf,.036,-.12,.12,'#5f7f2f',7,mat='straw')
    for k in range(9): q=k*2*math.pi/9; d=np.array((math.cos(q),0,math.sin(q))); o=O+np.array((0,-1.20,0)); tube(P,curve([o,o+d*.11+np.array((0,-.08,0)),o+d*(.20+.04*(k%2))+np.array((0,-.02-.14*(k%3)*.6,0)),o+d*.19+np.array((0,.10-.10*(k%2),0))],12),np.linspace(.040,.008,12),'#5a3c26','weapon','wood',7)
    P.sphere(O+np.array((0,-1.27,0)),(.095,.085,.095),lambda v:gr(v),'weapon','stone',14); return R,P,D

def rusalka():   # duch wierzby znad rzeki: lodygi, baz kwiatowa, wlosy z lisci
    D=dict(hip=.62,spine=.75,chest=.93,neck=1.14,sh=1.06,shx=.155,ua=.29,fa=.29,hpx=.085,th=.27,shn=.26,ank=.09,grip=.15,chain=(.20,1.05,7),kula=0.05,obr=(.10,1.13),eyes=(0,-.17,1.33),extra=[('cp1','head',(0,.13,1.34)),('cp2','cp1',(0,.20,1.08)),('cp3','cp2',(0,.24,.82)),('an1','head',(0,0,1.46))])
    R=Rig('rusalka',D); P=Parts(); sk=srgb('#b9cfa0'); zi=srgb('#3f7a4a'); ro=srgb('#e9a0b0'); P.sdf(union([ell((0,-.01,1.31),(.150,.150,.160)),ell((0,-.05,1.22),(.095,.090,.07))],.04),.0125,lambda v:mix(sk,ro,np.exp(-(((abs(v[:,0])-.085)/.035)**2+((v[:,2]-1.265)/.028)**2))*(v[:,1]<-.05)*.8),'head','skin'); P.sdf(cone((0,0,1.20),(0,0,1.06),.050,.060),.0125,'#b9cfa0','head','skin')
    for sg in(1,-1): P.sphere((sg*.064,-.132,1.335),(.036,.026,.042),'#f4f2dc','eyes','gloss',12); P.sphere((sg*.064,-.152,1.332),(.021,.012,.027),'#7a3f8a','eyes','gloss',9); P.sphere((sg*.064+.008,-.163,1.345),.007,'#ffffff','eyes','gloss',5); P.sdf(cone((sg*.025,-.158,1.397),(sg*.115,-.118,1.400),.009,.005),.006,'#2f5a3a','head','felt'); G=np.array([[(sg*(.14+.15*t),.0+.04*t,1.32+.09*t+(u-.5)*.075*math.sin(min(1,t*.9+.15)*math.pi)) for u in rows(5)] for t in rows(10)]); sheet(P,G,np.broadcast_to(zi,(10,5,3)).copy(),'head','skin',.009)
    tube(P,curve([(-.03,-.148,1.238),(0,-.153,1.232),(.03,-.148,1.238)],7),.007,'#b0506a','head','felt',5)
    def wl(v): a=S(1.28,1.16,v[:,2])*S(-.02,.06,v[:,1]); b=S(1.02,.90,v[:,2]); c=S(.78,.66,v[:,2]); return {'head':1-a,'cp1':a*(1-b),'cp2':a*b*(1-c),'cp3':a*b*c}
    P.sdf(ell((0,.025,1.345),(.168,.155,.150)),.015,'#4f8a3f',lambda v:{'head':np.ones(len(v))},'feather')
    for i in range(38):   # witki z listkami
        q=.75+(i/37)*(2*math.pi-1.5); l=.62+.22*abs(math.sin(i*1.7)); o=np.array((math.sin(q)*.150,-math.cos(q)*.140+.02,1.42)); pp=curve([o,o+np.array((math.sin(q)*.07,-math.cos(q)*.07+.02,-.10)),o+np.array((math.sin(q)*.09,-math.cos(q)*.08+.04,-l*.55)),o+np.array((math.sin(q)*.07,-math.cos(q)*.07+.05,-l))],18); tube(P,pp,.0045,'#6f8f3a',wl,'straw',4)
        for k in range(3,18,2): sd=1 if k%4==1 else -1; d=np.array((math.cos(q)*sd,math.sin(q)*sd,-.9)); spike(P,pp[k],d,.085,.015,'head' if pp[k][2]>1.2 or pp[k][1]<.03 else 'cp1' if pp[k][2]>.96 else 'cp2' if pp[k][2]>.72 else 'cp3','#3f7a3a',['#9fc24a','#c9d86a'][i%2])
    for k in range(9): q=2*math.pi*k/9; c=np.array((math.sin(q)*.155,-math.cos(q)*.150+.015,1.445)); [P.sphere(c+.026*np.array((math.cos(z)*math.cos(q),math.cos(z)*math.sin(q),math.sin(z))),(.019,.019,.019),'#fbf4f0' if k%2 else '#e9a0b0','head','skin',6) for z in np.linspace(0,6.28,6)[:-1]]; P.sphere(c+np.array((math.sin(q),-math.cos(q),0))*.018,(.013,.013,.013),'#e9b44c','head','felt',6)
    P.sdf(union([ell((0,0,.97),(.140,.110,.145)),ell((0,0,.79),(.102,.090,.12)),ell((0,0,.69),(.125,.115,.09))],.05),.0125,lambda v:mix(zi,srgb('#2f5a3a'),(np.sin(v[:,2]*70)>.3)*.6),torso_w(D),'linen')
    for k in range(3): tube(P,curve([(math.sin(q)*(.130+.012*k),-math.cos(q)*.116,.74+.11*k+.04*math.sin(q*2+k)) for q in np.linspace(0,2*math.pi,10)],34),.009,'#7a9a4a','chest' if k==2 else 'spine','wood',5)
    for L_,(r1,z1,a,b) in enumerate(((.38,.14,'#2f6f5a','#8fd0c0'),(.31,.36,'#4f9a6a','#d9f0c0'),(.22,.54,'#9fc27a','#fbf4f0'))): spodnica(P,.74-.01*L_,z1,.105+.006*L_,r1,lambda t,q,a=a,b=b:mix(srgb(a),srgb(b),np.array(t**2)),'linen',7+2*L_,.030,ny=18,nx=70,th=.010)
    limbs(P,D,.040,lambda v:mix(zi,sk,S(.34,.42,abs(v[:,0]))),'#b9cfa0',.046,'#b9cfa0',boot('#4f8a3f','#2f5a3a','skin',sz=(.046,.115,.040)),'skin','skin','skin')
    O,yf=wframe(D); drzewce(P,yf,-.14,.20,.018,'#7a5a34'); weapon_wrap(P,yf,.019,-.08,.08,'#9fc24a',7,mat='straw'); h0,Lc,n=D['chain']
    for s_ in range(4):   # bicz ze splecionych witek
        for i in range(n): z=[h0+Lc/n*(i+u) for u in(-.02,.25,.5,.75,1.02)]; tube(P,[(O[0]+.017*(1-.6*(y-h0)/Lc)*math.cos(y*22+s_*1.57),-y,O[2]+.017*(1-.6*(y-h0)/Lc)*math.sin(y*22+s_*1.57)) for y in z],.0085*(1-.45*i/n),['#6f8f3a','#8a6f3a'][s_%2],f'ch{i}','straw',5)
    for i in range(44): y=h0+.10+Lc*.92*i/44; q=i*2.4; spike(P,O+np.array((.016*math.cos(q),-y,.016*math.sin(q))),np.array((math.cos(q),-.9,math.sin(q))),.095,.017,f'ch{min(n-1,int((y-h0)/(Lc/n)))}','#3f7a3a',['#9fc24a','#c9d86a'][i%2])
    c=O+np.array((0,-(h0+Lc+.03),0)); [spike(P,c,np.array((math.cos(q)*.7,-1,math.sin(q)*.7)),.16,.030,f'ch{n-1}','#8a3f6a','#f4b0c8') for q in np.linspace(0,6.28,8)[:-1]]; return R,P,D

# ---------------- wymysleni od zera ----------------
def lupina():   # zolnierz z warsztatu stolarza: szczeka na zawias, korpus toczony z drewna
    D=dict(hip=.68,spine=.82,chest=1.04,neck=1.27,sh=1.18,shx=.215,ua=.31,fa=.31,hpx=.10,th=.295,shn=.285,ank=.10,grip=.46,obr=(.135,1.245),eyes=(0,-.19,1.50),extra=[('cap1','head',(0,0,1.66)),('sc1','head',(0,-.14,1.38))])
    R=Rig('lupina',D); P=Parts(); dr=srgb('#d9a566'); zi=srgb('#2f5a4a'); ko=srgb('#f0e2c0'); mi=srgb('#d7893f'); wz=lambda v,b=dr:mix(np.tile(b,(len(v),1)),b*.72,S(.2,.9,np.sin(v[:,2]*60+4*np.sin(v[:,0]*14)))*.5)
    P.lathe([(0,0),(.135,0),(.155,.03),(.160,.16),(.155,.28),(.13,.31),(0,.31)],wz,'head','wood',34,lambda p:p*np.array((1,.95,1))+np.array((0,0,1.35)))
    jaw=[(x,y,z) for x in(-.078,.078) for y in(-.200,-.06) for z in(1.265,1.385)]; P.add(jaw,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],'#b9783f','sc1','wood'); [P.add([(k*.024+x,-.2045+y,1.345+z) for x in(-.010,.010) for y in(-.004,.02) for z in(0,.040)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],'#fffaf0','sc1','gloss') for k in range(-2,3)]
    for sg in(1,-1): disc(P,np.array((sg*.082,-.13,1.325)),.022,.008,'#d7893f','sc1','hammered','x'); P.sphere((sg*.060,-.148,1.525),(.030,.018,.034),'#fbf6e6','head','gloss',10); P.sphere((sg*.060,-.163,1.522),(.014,.008,.018),'#2f5a8a','eyes','gloss',8); P.sdf(cone((sg*.025,-.160,1.575),(sg*.105,-.130,1.585),.013,.008),.008,'#4a2f1c','head','wood'); disc(P,np.array((sg*.105,-.128,1.455)),.026,.004,'#d9705a','head','felt')
    P.sdf(cone((0,-.150,1.50),(0,-.225,1.465),.016,.024),.009,'#c98a4a','head','wood'); tube(P,[(-.095,-.170,1.415),(0,-.188,1.425),(.095,-.170,1.415)],[.010,.018,.010],'#4a2f1c','head','wood',8)
    P.lathe([(.150,0),(.168,.005),(.168,.035),(.150,.045),(.140,.12),(.158,.27),(.168,.28),(.168,.30),(0,.31)],lambda v:np.where((v[:,2]<1.69)[:,None],mi,np.where((v[:,2]>1.90)[:,None],mi,zi)),'head','velvet',40,lambda p:p+np.array((0,0,1.645))); disc(P,np.array((0,-.156,1.80)),.045,.010,'#d7893f','head','hammered')
    for i in range(22): q=i*2.4; o=np.array((.012*math.cos(q),-.10+.012*math.sin(q),1.94)); tube(P,curve([o,o+np.array((.04*math.cos(q),.04*math.sin(q),.13)),o+np.array((.09*math.cos(q),.09*math.sin(q)+.03,.21))],6),np.linspace(.013,.004,6),['#e9b44c','#f4e7cb'][i%2],'cap1','feather',5)
    P.lathe([(0,0),(.130,0),(.150,.03),(.140,.10),(.150,.19),(.200,.36),(.205,.44),(.165,.50),(.07,.52),(.07,.60)],lambda v:np.where((v[:,2]<.72)[:,None],ko,zi),torso_w(D),'velvet',44,lambda p:p*np.array((1,.86,1))+np.array((0,0,.69)))
    for z in(.86,.93,1.00,1.07): [button(P,(sg*(.055+.28*(z-.86)),-.132-.20*(z-.86),z),'#d7893f','chest' if z>.96 else 'spine',.017) for sg in(1,-1)]; tube(P,[(-(.055+.28*(z-.86)),-.137-.20*(z-.86),z),(0,-.148-.20*(z-.86),z-.012),((.055+.28*(z-.86)),-.137-.20*(z-.86),z)],.006,'#d7893f','chest' if z>.96 else 'spine','brushed',5)
    P.lathe([(.143,-.022),(.158,-.018),(.158,.018),(.143,.022)],'#f0e2c0','spine','leather',36,lambda p:p*np.array((1,.88,1))+np.array((0,0,.79))); spodnica(P,.78,.58,.145,.215,lambda t,q:mi if t>.88 else zi,'velvet',6,.008,prz=.35,ny=12)
    for sg in(1,-1): P.lathe([(0,.055),(.06,.05),(.095,.02),(.10,0),(.09,-.005)],'#d7893f','uarm'+('L' if sg>0 else 'R'),'hammered',26,lambda p,sg=sg:p+np.array((sg*.235,0,1.205))); [tube(P,[(sg*.235+.095*math.cos(q),.095*math.sin(q),1.205),(sg*.235+.10*math.cos(q),.10*math.sin(q),1.14)],.008,'#e9b44c','uarm'+('L' if sg>0 else 'R'),'knit',4) for q in np.linspace(0,6.28,17)[:-1]]
    limbs(P,D,.050,lambda v:np.where((abs(v[:,0])>.745)[:,None],ko,zi),'#d9a566',.056,'#f0e2c0',boot('#3a2618','#15100c','gloss',sz=(.062,.125,.055),up=.16),'velvet','wood','linen')
    O,yf=wframe(D); drzewce(P,yf,-.50,1.14,.020,'#8a5a30'); weapon_wrap(P,yf,.021,-.10,.10,'#2f5a4a',7,mat='linen'); obrecz(P,yf,.98,.022,.03,'#d7893f'); P.lathe([(.022,1.12),(.030,1.18),(.016,1.34),(0,1.50)],'#d6dde1','weapon','brushed',10,yf)
    plyta(P,[(.0,.02),(.07,.0),(.20,-.07),(.25,.05),(.25,.15),(.20,.26),(.07,.19),(0,.17)],.95,.006,'#d6dde1','weapon','brushed',O); plyta(P,[(0,.05),(-.10,.09),(-.19,.02),(-.10,.15),(0,.14)],.95,.006,'#b8c0c4','weapon','brushed',O); [P.sphere(O+np.array((0,-.95+.03*k,-.03)),(.014,.03,.014),'#b0352a','weapon','knit',6) for k in range(4)]; return R,P,D

def klepsydra():   # szklo, piasek i mosiadz; rapier ze wskazowki zegara
    D=dict(hip=.66,spine=.82,chest=1.02,neck=1.25,sh=1.17,shx=.185,ua=.30,fa=.30,hpx=.095,th=.29,shn=.27,ank=.10,grip=.2,obr=(.115,1.235),eyes=(0,-.17,1.46),extra=[('cp1','hips',(0,.16,.74)),('cp2','cp1',(0,.28,.46)),('cap1','head',(0,0,1.62))])
    R=Rig('klepsydra',D); P=Parts(); ms=srgb('#d9a441'); pi=srgb('#f2cf8a'); gn=srgb('#27406a'); P.lathe([(0,0),(.06,.0),(.11,.03),(.150,.10),(.158,.17),(.140,.25),(.09,.30),(0,.31)],lambda v:mix(np.tile(srgb('#e8ddc8'),(len(v),1)),srgb('#d9a08a'),np.exp(-(((abs(v[:,0])-.085)/.030)**2+((v[:,2]-1.405)/.024)**2))*(v[:,1]<0)*.8),'head','gloss',38,lambda p:p+np.array((0,0,1.30)))
    for k in range(12): q=2*math.pi*k/12; l=.030 if k%3 else .050; tube(P,[(math.sin(q)*.172,.03,1.47+math.cos(q)*.172),(math.sin(q)*(.172+l),.03,1.47+math.cos(q)*(.172+l))],.009 if k%3 else .014,'#d9a441','head','brushed',6)
    P.sdf(lambda p:np.hypot(np.hypot(p[...,0],p[...,2]-1.47)-.176,p[...,1]-.03)-.016,1,'#d9a441','head','hammered') if 0 else tube(P,[(.176*math.cos(q),.03,1.47+.176*math.sin(q)) for q in np.linspace(0,2*math.pi,40)],.016,'#d9a441','head','hammered',8)
    eyes(P,D,.060,-.140,1.475,.024,'#27406a',.040,.010,-.006); tube(P,curve([(-.035,-.140,1.372),(0,-.146,1.366),(.035,-.140,1.372)],7),.006,'#a0405a','head','felt',5); P.lathe([(.05,0),(.06,.02),(.04,.05),(.05,.09),(.02,.13),(0,.15)],'#d9a441','cap1','hammered',18,lambda p:p+np.array((0,.01,1.60))); P.lathe([(.045,-.10),(.050,.06)],'#e8ddc8','head','gloss',16,lambda p:p+np.array((0,0,1.27)))
    # klepsydra jako tulow: dwie banki, w srodku piasek
    bank=[(.040,0),(.060,-.05),(.120,-.11),(.150,-.17),(.148,-.22)]; P.lathe([(.150,.22),(.155,.17),(.130,.11),(.064,.05),(.042,0)]+bank,lambda v:mix(np.tile(srgb('#a9cfd6'),(len(v),1)),pi,S(.845,.80,v[:,2])+S(1.03,.99,v[:,2])*S(.90,.95,v[:,2])),torso_w(D),'gloss',44,lambda p:p*np.array((1,.9,1))+np.array((0,0,.93)))
    for z,bn in((1.155,'chest'),(.705,'hips')): P.lathe([(0,-.022),(.175,-.022),(.190,-.010),(.190,.010),(.175,.022),(0,.022)],'#d9a441',bn,'hammered',40,lambda p,z=z:p*np.array((1,.9,1))+np.array((0,0,z)))
    for q in(.6,2.54,3.74,5.68): tube(P,[(math.sin(q)*.168,-math.cos(q)*.150,.72+.43*t) for t in rows(9)],.011*(1+.35*np.cos(rows(9)*18)),'#d9a441',torso_w(D),'brushed',8)
    for k in range(10): P.sphere((.012*math.cos(k*2.4),.012*math.sin(k*2.4)-.0,.93-.018*k),(.010,.010,.012),'#ffe0a0','spine','glow',5)
    spodnica(P,.70,.12,.165,.37,lambda t,q:ms if t>.94 or (abs(((q*12)%1)-.5)<.04 and t>.1) else mix(gn,srgb('#4a6a9a'),np.array(t)),'velvet',12,.022,prz=.10); P.sdf(torus((0,0,1.205),.095,.030),.0125,'#27406a','chest','velvet')
    G=np.array([[((u-.5)*(.24+.30*t),.17+.22*t+.02*math.cos(u*18)*t,.74-.56*t) for u in rows(20)] for t in rows(22)]); sheet(P,G,mix(gn,ms,np.broadcast_to((rows(22)[:,None]>.93)*1.,(22,20))),lambda v:{'hips':S(.66,.74,v[:,2]),'cp1':(1-S(.66,.74,v[:,2]))*S(.40,.52,v[:,2]),'cp2':1-S(.40,.52,v[:,2])},'velvet',.014)
    for sg,sd in((1,'L'),(-1,'R')): P.sphere((sg*.205,0,1.165),(.075,.070,.065),'#27406a','uarm'+sd,'velvet',14); [obrecz(P,lambda p,sg=sg:np.c_[sg*p[:,2],p[:,0],p[:,1]]+np.array((0,0,1.17)),y,.042,.010,'#d9a441',b+sd) for y,b in((.47,'uarm'),(.52,'farm'),(.74,'farm'))]
    limbs(P,D,.038,'#e8ddc8','#e8ddc8',.044,'#e8ddc8',boot('#d9a441','#6b4a1c','hammered',sz=(.048,.115,.044)),'gloss','gloss','gloss')
    O,yf=wframe(D); P.lathe([(0,-.14),(.022,-.135),(.016,-.09),(.018,.05)],'#27406a','weapon','leather',14,yf); weapon_wrap(P,yf,.018,-.08,.04,'#d9a441',8,mat='brushed',th=.004); tube(P,[(O[0]+.075*math.cos(q),O[1]-.075,O[2]+.075*math.sin(q)) for q in np.linspace(0,2*math.pi,26)],.010,'#d9a441','weapon','hammered',7); disc(P,O+np.array((0,-.075,0)),.040,.010,'#d9a441','weapon','hammered')
    for q in range(6): z=q*math.pi/3; tube(P,[O+np.array((.03*math.cos(z),-.075,.03*math.sin(z))),O+np.array((.075*math.cos(z),-.075,.075*math.sin(z)))],.006,'#d9a441','weapon','brushed',5)
    P.lathe([(.013,.08),(.012,.50),(.010,.62)],'#e9eef0','weapon','brushed',10,yf); tube(P,[(O[0],-.72+.085*math.sin(q)*1.25,O[2]+.065*math.cos(q)) for q in np.linspace(0,2*math.pi,26)],.011,'#e9eef0','weapon','brushed',7); P.lathe([(.011,.82),(.028,.90),(.012,1.02),(0,1.32)],'#e9eef0','weapon','brushed',8,yf); return R,P,D

def ambrozy():   # zolw, nocny stroz: skorupa z drewnianych klepek, latarnia-wekiera i wieko beczki
    D=dict(hip=.46,spine=.60,chest=.82,neck=1.02,sh=.94,shx=.27,ua=.28,fa=.27,hpx=.15,th=.19,shn=.17,ank=.09,grip=.2,w2=1,obr=(.155,1.00),eyes=(0,-.33,1.27),extra=[('tl1','hips',(0,.28,.44)),('cap1','head',(0,-.06,1.36))])
    R=Rig('ambrozy',D); P=Parts(); z1=srgb('#8fa05a'); z2=srgb('#5f7038'); sk=lambda v:mix(z1,z2,S(.3,.7,np.sin(v[:,0]*46)*np.sin(v[:,1]*44)*np.sin(v[:,2]*42)+.25)); P.sdf(union([cone((0,.02,.96),(0,-.13,1.16),.105,.092),ell((0,-.20,1.215),(.155,.175,.135)),ell((0,-.325,1.18),(.095,.075,.075))],.05),.015,lambda v:mix(sk(v),srgb('#d9cf9a'),S(1.17,1.12,v[:,2])),lambda v:{'head':S(1.02,1.12,v[:,2]),'chest':1-S(1.02,1.12,v[:,2])},'skin')
    eyes(P,D,.098,-.305,1.265,.028,'#e9e2c8',.052,.020,-.006); tube(P,curve([(-.10,-.335,1.155),(0,-.402,1.145),(.10,-.335,1.155)],12),.006,'#4a4a24','head','felt',5); [P.sphere((sg*.022,-.392,1.205),(.007,.006,.007),'#4a4a24','head','gloss',5) for sg in(1,-1)]; [tube(P,curve([(sg*.02,-.392,1.168),(sg*.09,-.385,1.150),(sg*.15,-.33,1.115)],9),np.linspace(.018,.005,9),'#e9e2c8','head','fur',6) for sg in(1,-1)]
    P.lathe([(.215,0),(.222,.008),(.150,.022),(.138,.03),(.120,.12),(.085,.16),(0,.17)],lambda v:np.where((abs(v[:,2]-1.385)<.016)[:,None],srgb('#c8703a'),srgb('#4a5a6a')),lambda v:{'head':1-S(1.37,1.43,v[:,2]),'cap1':S(1.37,1.43,v[:,2])},'felt',38,lambda p:p*np.array((1,1.08,1))+np.array((0,-.17,1.335)))
    # skorupa: beczkowate klepki z mosieznymi obreczami
    def sk2(v): q=np.arctan2(v[:,0],v[:,2]-.72); f=(q*9/math.pi)%1; c=mix(np.tile(srgb('#8a5a30'),(len(v),1)),srgb('#6b4322'),((np.floor(q*9/math.pi)%2)==0)*.8); c[(f<.07)]=srgb('#2f1c10'); return c
    kor=ell((0,.10,.72),(.370,.330,.400))
    def sf(p): return np.maximum(np.maximum(kor(p),-(p[...,1]-.0)),-(kor(p)+.040)*1.)
    sf.b=(np.array((-.38,-.01,.31)),np.array((.38,.44,1.13))); P.sdf(sf,.0185,sk2,lambda v:{'spine':1-S(.74,.90,v[:,2]),'chest':S(.74,.90,v[:,2])},'wood')
    for y,k in((.06,1.),(.22,.905),(.34,.66)): tube(P,[(.374*k*math.sin(q),y+.012,.72+.404*k*math.cos(q)) for q in np.linspace(0,2*math.pi,48)],.018,'#c98d3a','spine','hammered',7)
    disc(P,np.array((0,.435,.72)),.055,.016,'#c98d3a','spine','hammered'); P.sdf(union([ell((0,-.01,.64),(.290,.215,.25)),ell((0,0,.86),(.265,.185,.17))],.08),.018,lambda v:np.where((abs(((v[:,2]*9)%1)-.5)<.06)[:,None]&(v[:,1]<-.05)[:,None],srgb('#a9925a'),mix(np.tile(srgb('#e3d6a0'),(len(v),1)),z2,S(-.06,.0,v[:,1]))),torso_w(D),'leather')
    G=np.array([[(math.sin(q)*(.155+.19*t),-math.cos(q)*(.150+.13*t)-.02,1.02-.16*t) for q in np.linspace(-1.5,1.5,34)] for t in rows(9)]); sheet(P,G,np.stack([[srgb('#c8703a') if (j//3+i//3)%2 else srgb('#f0e2c0') for j in range(34)] for i in range(9)]),'chest','knit',.018); P.sdf(cone((0,.26,.42),(0,.43,.34),.060,.012),.013,sk,'tl1','skin')
    def foot(P,x,k,bn): P.sdf(union([ell((x,-.02,k-.045),(.100,.120,.048)),cone((x,0,k+.04),(x,0,k-.03),.090,.095)],.04),.016,sk,bn,'skin'); [P.sphere((x+o,-.135,k-.068),(.021,.022,.018),'#f0e2c0',bn,'gloss',7) for o in(-.055,0,.055)]
    limbs(P,D,.070,sk,'#8fa05a',.092,sk,foot,'skin','skin','skin')
    O,yf=wframe(D); drzewce(P,yf,-.18,.56,.022,'#5a3a22'); weapon_wrap(P,yf,.023,-.10,.08,'#4a5a6a',8,mat='linen'); c=.72; P.lathe([(0,c-.17),(.095,c-.165),(.105,c-.14),(.085,c-.125)],'#4c5156','weapon','hammered',6,yf); P.lathe([(.072,c-.125),(.085,c),(.072,c+.125)],'#ffc85a','weapon','glow',6,yf); P.lathe([(.085,c+.125),(.115,c+.14),(.090,c+.18),(.03,c+.22),(0,c+.23)],'#4c5156','weapon','hammered',6,yf)
    for k in range(6): q=k*math.pi/3; tube(P,[O+np.array((.090*math.cos(q),-(c-.14),.090*math.sin(q))),O+np.array((.102*math.cos(q),-c,.102*math.sin(q))),O+np.array((.090*math.cos(q),-(c+.14),.090*math.sin(q)))],.010,'#4c5156','weapon','rust',6); spike(P,O+np.array((.10*math.cos(q),-(c+.14),.10*math.sin(q))),np.array((math.cos(q),-.3,math.sin(q))),.085,.018,'weapon','#4c5156','#c9d0d3')
    O2,y2=wframe(D,True); lid=lambda p:np.c_[p[:,0],-p[:,2]-.09,p[:,1]]+O2; P.lathe([(0,.030),(.245,.030),(.262,.015),(.262,-.015),(.245,-.030),(0,-.030)],lambda v:np.where((abs(((v[:,0]*13)%1)-.5)>.45)[:,None],srgb('#2f1c10'),mix(srgb('#8a5a30'),srgb('#a9753f'),(np.floor(v[:,0]*13)%2)*1.)),'weaponL','wood',44,lid); P.lathe([(.246,.034),(.276,.026),(.276,-.026),(.246,-.034)],'#8e979c','weaponL','rust',44,lid); P.lathe([(0,.085),(.045,.07),(.062,.040),(.070,.028)],'#c98d3a','weaponL','hammered',22,lid); return R,P,D

def serafina():   # mysz klucznica: klucz wiekszy od niej, pek kluczy u pasa, czepiec z koronki
    D=dict(hip=.48,spine=.59,chest=.76,neck=.94,sh=.88,shx=.155,ua=.25,fa=.25,hpx=.09,th=.21,shn=.20,ank=.07,grip=.34,obr=(.105,.935),eyes=(0,-.20,1.15),extra=[('tl1','hips',(0,.15,.50)),('tl2','tl1',(0,.40,.34)),('tl3','tl2',(0,.64,.44)),('cp1','head',(0,.14,1.06))])
    R=Rig('serafina',D); P=Parts(); f1=srgb('#8f8a9a'); f2=srgb('#d9d2d6'); ro=srgb('#e9a8a0'); P.sdf(union([ell((0,0,1.11),(.175,.170,.160)),cone((0,-.10,1.08),(0,-.270,1.055),.095,.030)],.05),.0135,lambda v:mix(f1,f2,S(1.07,1.02,v[:,2]-.10*(v[:,1]+.15))),'head','fur'); P.sphere((0,-.295,1.060),(.024,.020,.020),'#d9707a','head','gloss',9); eyes(P,D,.078,-.145,1.150,.030,'#5f5a6a',.040,.010,.0)
    for sg in(1,-1):
        G=np.array([[(sg*(.13+.19*t*(1+.15*math.sin(u*math.pi))),.02+.04*math.sin(u*math.pi)*t,1.17+.10*t+(u-.5)*.25*math.sin(min(1,t*.80+.25)*math.pi)**.7) for u in rows(12)] for t in rows(12)]); sheet(P,G,mix(ro,f1,np.broadcast_to(np.abs(rows(12)*2-1)[None,:]**3,(12,12))),'head','fur',.016)
        for k in range(3): tube(P,curve([(sg*.03,-.262,1.055),(sg*.12,-.26,1.07-.022*k),(sg*.20,-.22,1.085-.045*k)],7),.0028,'#f4f0ee','head','felt',4)
    def cz(p): k=ell((0,.045,1.175),(.170,.155,.125)); return np.maximum(k(p),-(p[...,1]+.055+.25*np.maximum(p[...,2]-1.18,0)))
    cz.b=(np.array((-.17,-.11,1.05)),np.array((.17,.20,1.30))); P.sdf(cz,.0125,lambda v:np.where((np.sin(v[:,0]*60)*np.sin(v[:,2]*60)>.72)[:,None],srgb('#c9b0c9'),srgb('#fbf4ea')),'head','linen'); [P.sphere((math.sin(q)*.160,-.060-.02*math.cos(q),1.175+math.cos(q)*.125),(.024,.016,.024),'#fbf4ea','head','linen',7) for q in np.linspace(-1.9,1.9,17)]; tube(P,curve([(0,.19,1.10),(.05,.24,1.02),(.03,.25,.90)],8),.016,'#7a3f6a','cp1','velvet',6); tube(P,curve([(0,.19,1.10),(-.05,.24,1.03),(-.05,.25,.93)],8),.016,'#7a3f6a','cp1','velvet',6)
    fi=srgb('#7a3f6a'); kr=srgb('#f0e2c0'); P.sdf(union([ell((0,0,.78),(.150,.125,.14)),ell((0,0,.61),(.140,.130,.11))],.06),.013,lambda v:np.where(((abs(v[:,0])<.05)&(v[:,1]<0))[:,None],kr,fi),torso_w(D),'velvet'); [stitch(P,[(0,-.128,.84),(0,-.132,.74),(0,-.130,.66)],'#d9a441','spine',6,.035,.0045)]
    spodnica(P,.60,.15,.135,.33,lambda t,q:kr if t>.92 else (srgb('#5a2c50') if int(q*20)%2 else fi),'velvet',10,.022); G=np.array([[(math.sin(q)*(.150+.155*t),-math.cos(q)*(.142+.145*t)-.016,.60-.36*t) for q in np.linspace(-.72,.72,20)] for t in rows(16)]); c=np.tile(srgb('#fbf4ea'),(16,20,1)); c[13]=srgb('#c9b0c9'); sheet(P,G,c,lambda v:(lambda k,l:{'hips':1-k,'thighL':k*l,'thighR':k*(1-l)})(S(.57,.24,v[:,2])*.75,S(-.1,.1,v[:,0])),'linen',.010)
    tube(P,[(math.sin(q)*.150,-math.cos(q)*.140,.60) for q in np.linspace(0,2*math.pi,30)],.014,'#4a2a1c','spine','leather',6)
    for k,(x,l) in enumerate(((.10,.10),(.13,.13),(.155,.09))): o=np.array((x,-.145,.56-.01*k)); tube(P,[o,o+np.array((.0,-.02,-l))],.006,['#d9a441','#8e979c','#c9703a'][k],'hips','brushed',5); tube(P,[o+np.array((.018*math.cos(q),-.0,.018*math.sin(q)+.012)) for q in np.linspace(0,6.28,11)],.005,['#d9a441','#8e979c','#c9703a'][k],'hips','brushed',4); P.sphere(o+np.array((.014,-.02,-l+.01)),(.014,.005,.012),['#d9a441','#8e979c','#c9703a'][k],'hips','brushed',5)
    ogonek(P,[(0,.10,.50),(0,.28,.36),(0,.50,.32),(0,.70,.46),(.05,.78,.66),(.10,.72,.80)],[.026,.022,.018,.014,.010,.005],lambda v:mix(ro,f1,(np.sin(v[:,1]*80+v[:,2]*80)>.6)*.35),['tl1','tl2','tl3'],[.34,.66],'skin',9)
    limbs(P,D,.040,lambda v:np.where((abs(v[:,0])>.60)[:,None],kr,fi),'#d9d2d6',.046,'#f0e2c0',boot('#4a2a3a','#1f1218',sz=(.050,.100,.042)),'velvet','fur','knit')
    O,yf=wframe(D); P.lathe([(.020,-.24),(.019,0),(.018,.86),(.024,.90),(0,.93)],'#8e979c','weapon','rust',14,yf); weapon_wrap(P,yf,.021,-.09,.09,'#7a3f6a',7,mat='velvet'); weapon_wrap(P,yf,.021,.24,.42,'#7a3f6a',7,mat='velvet'); [obrecz(P,yf,y,.021,.014,'#d9a441') for y in(-.21,.14,.50,.62)]
    for dx,dy in((0,-.085),(.070,-.005),(-.070,-.005)): tube(P,[(O[0],.285-dy*1.0+.055*math.sin(q)-.02,O[2]+dx+.055*math.cos(q)) for q in np.linspace(0,2*math.pi,20)],.014,'#d9a441','weapon','hammered',7)
    plyta(P,[(0,0),(.20,0),(.20,.06),(.12,.06),(.12,.10),(.20,.10),(.20,.19),(.14,.19),(.14,.24),(0,.24)],.64,.016,'#8e979c','weapon','rust',O); return R,P,D

def grudzien():   # lepiony ze sniegu dziadek od pierwszego mrozu: galezie, dzwonkowa czapka z filcu, szabla z sopla
    D=dict(hip=.44,spine=.62,chest=.90,neck=1.16,sh=1.02,shx=.25,ua=.31,fa=.30,hpx=.14,th=.18,shn=.17,ank=.09,grip=.2,obr=(.175,1.135),eyes=(0,-.19,1.38),extra=[('cap1','head',(0,.02,1.52)),('cap2','cap1',(0,.10,1.72)),('sc1','chest',(.10,-.17,1.10)),('sc2','sc1',(.13,-.24,.92))])
    R=Rig('grudzien',D); P=Parts(); sn=srgb('#eef4f8'); cn=srgb('#a9c4d6'); sb=lambda v:mix(sn,cn,S(.15,.75,np.sin(v[:,0]*23+1)*np.sin(v[:,1]*21)*np.sin(v[:,2]*25+2)+.3)*.6+.0); P.sdf(ell((0,0,1.32),(.215,.205,.195)),.0155,sb,'head','felt')
    P.sdf(cone((0,-.19,1.325),(.02,-.34,1.300),.034,.020),.0095,'#7a4a8a','head','skin'); eyes(P,D,.078,-.178,1.375,.026,'#8a6a4a',.050,.016,-.010); tube(P,curve([(-.09,-.185,1.255),(-.03,-.212,1.232),(.04,-.212,1.235),(.10,-.180,1.265)],12),.008,'#4a5a6a','head','felt',5)
    for i in range(26): q=(i/25-.5)*2.3; spike(P,np.array((math.sin(q)*.165,-math.cos(q)*.165,1.215)),np.array((math.sin(q)*.3,-.25,-1.)),.11+.10*math.cos(q)+.03*(i%2),.022,'head','#bfe0f0','#ffffff'); P.items[-1]=P.items[-1][:4]+('gloss',)
    pts=curve([(0,0,1.44),(0,.01,1.54),(0,.05,1.66),(0,.14,1.76),(0,.26,1.74)],26); tube(P,pts,np.interp(rows(26),[0,.25,.6,1],[.205,.165,.085,.030]),lambda v:np.where((np.sin(v[:,2]*58)>.55)[:,None],srgb('#f4e7cb'),srgb('#2f6a5a')),lambda v:{'head':1-S(1.50,1.58,v[:,2]),'cap1':S(1.50,1.58,v[:,2])*(1-S(.08,.15,v[:,1])),'cap2':S(1.50,1.58,v[:,2])*S(.08,.15,v[:,1])},'felt',30); P.lathe([(.055,0),(.045,.03),(.035,.06),(0,.08)],'#e9b44c','cap2','hammered',16,lambda p:p*np.array((1,1,1))+np.array((0,.285,1.655))); P.sdf(torus((0,0,1.435),.200,.032),.013,'#f4e7cb','head','fur')
    P.sdf(union([ell((0,0,.56),(.340,.320,.270)),ell((0,0,.95),(.265,.245,.205))],.05),.0195,sb,torso_w(D),'felt'); [P.sdf(union([ell((.01*k,-.300+.055*max(0,k-1)+.0,.60+.14*k),(.030,.020,.030))],.01),.009,['#b0502a','#e9b44c','#3f7a6a'][k],'spine' if k<2 else 'chest','wood') for k in range(3)]
    P.sdf(torus((0,0,1.125),.165,.050),.0145,'#c8683a','chest','knit'); G=np.array([[(.07+.05*t+(u-.5)*.11,-.185-.085*math.sin(t*1.8),1.11-.34*t) for u in rows(6)] for t in rows(14)]); sheet(P,G,np.stack([[srgb('#f4e7cb') if i%5==4 else srgb('#c8683a') for _ in range(6)] for i in range(14)]),lambda v:{'sc1':S(.88,1.0,v[:,2]),'sc2':1-S(.88,1.0,v[:,2])},'knit',.020)
    for sg,sd in((1,'L'),(-1,'R')):   # ramiona z galezi
        x0=D['shx']; e=x0+D['ua']; h=e+D['fa']; z=D['sh']; tube(P,curve([(sg*(x0-.04),0,z),(sg*(x0+.15),.012,z+.012),(sg*e,0,z)],9),np.linspace(.042,.032,9),'#6b4a30','uarm'+sd,'wood',9); tube(P,curve([(sg*(e-.01),0,z),(sg*(e+.14),-.012,z+.010),(sg*(h-.01),0,z)],9),np.linspace(.034,.026,9),'#6b4a30','farm'+sd,'wood',9); tube(P,curve([(sg*(e-.06),0,z),(sg*(e+.02),.05,z+.09),(sg*(e+.03),.06,z+.17)],7),np.linspace(.018,.005,7),'#6b4a30','uarm'+sd,'wood',6); [spike(P,np.array((sg*(e+.03),.06,z+.15)),np.array((math.cos(q),math.sin(q),.7)),.07,.018,'uarm'+sd,'#8a5a2a','#d9a441') for q in(0,2.1,4.2)]
        P.sdf(union([ell((sg*(h+.02),0,z),(.075,.066,.070)),cone((sg*h,-.03,z+.03),(sg*(h+.035),-.085,z+.055),.030,.030)],.03),.014,'#3f7a6a','hand'+sd,'knit'); P.sdf(lambda p,c=sg*(h-.055),z=z:np.hypot(np.hypot(p[...,1],p[...,2]-z)-.045,(p[...,0]-c)*.8)-.018,1,'#f4e7cb','farm'+sd,'fur') if 0 else tube(P,[(sg*(h-.055),.048*math.cos(q),z+.048*math.sin(q)) for q in np.linspace(0,6.283,18)],.020,'#f4e7cb','farm'+sd,'fur',7)
        x=sg*D['hpx']; k=D['hip']-D['th']; a=k-D['shn']; P.sdf(union([cone((x,0,D['hip']),(x,0,k),.105,.095),cone((x,0,k),(x,0,a),.095,.090)],.03),.019,sb,limb_w(lambda v:-v[:,2],-k,'thigh'+sd,'shin'+sd),'felt'); boot('#5a3a2a','#1f1410',sz=(.100,.145,.062))(P,x,a,'foot'+sd)
    O,yf=wframe(D); drzewce(P,yf,-.13,.07,.022,'#6b4a30'); weapon_wrap(P,yf,.022,-.08,.05,'#c8683a',7,mat='knit'); tube(P,curve([(O[0],.08,O[2]),(O[0],.05,O[2]-.09),(O[0],-.05,O[2]-.10),(O[0],-.09,O[2]-.02)],12),.013,'#6b4a30','weapon','wood',7); n=26; pp=np.array([(O[0],-(.07+1.10*t),O[2]+.13*t**2) for t in rows(n)]); tube(P,pp,.046*(1-rows(n))**.8+.002+.006*np.sin(rows(n)*40)*(1-rows(n)),lambda v:mix(srgb('#eafaff'),srgb('#7fc0dc'),(v[:,1]*-1)%.3/.3*.6),'weapon','gloss',8); [spike(P,pp[i],np.array((math.cos(i*2.1)*.8,-.9,math.sin(i*2.1)*.8)),.13,.022,'weapon','#9fd4ea','#ffffff') for i in range(3,18,2)]; [P.items.__setitem__(-k,P.items[-k][:4]+('gloss',)) for k in range(1,9)]; return R,P,D

def borowik():   # lesny hetman: kapelusz wiekszy od tulowia, pas z pajeczyny, buzdygan z szyszki
    D=dict(hip=.42,spine=.55,chest=.78,neck=1.02,sh=.90,shx=.215,ua=.27,fa=.27,hpx=.115,th=.175,shn=.165,ank=.08,grip=.2,obr=(.165,1.0),eyes=(0,-.19,1.14),extra=[('cap1','head',(0,0,1.30)),('sc1','head',(0,-.18,1.06)),('cp1','chest',(0,.20,.92)),('cp2','cp1',(0,.26,.64))])
    R=Rig('borowik',D); P=Parts(); tr=srgb('#eadcb8'); tr2=srgb('#c4ab7c'); br=srgb('#8a4a22'); br2=srgb('#5a2c14'); prazki=lambda v:mix(tr,tr2,S(.1,.8,np.sin(np.arctan2(v[:,0],v[:,1])*22+3*np.sin(v[:,2]*14)))*.7)
    P.sdf(union([ell((0,0,1.11),(.185,.180,.165)),cone((0,0,1.02),(0,0,.88),.155,.190)],.06),.015,prazki,lambda v:{'head':S(.94,1.02,v[:,2]),'chest':1-S(.94,1.02,v[:,2])},'skin')
    P.lathe([(.12,1.235),(.26,1.220),(.355,1.235),(.395,1.275),(.385,1.335),(.325,1.415),(.215,1.475),(.09,1.505),(0,1.51)],lambda v:np.where((v[:,2]<1.245)[:,None],srgb('#d9cf7a'),mix(br,br2,S(.15,.7,np.sin(v[:,0]*17+1)*np.sin(v[:,1]*15))*.8)),lambda v:{'head':1-.5*S(1.30,1.45,v[:,2]),'cap1':.5*S(1.30,1.45,v[:,2])},'skin',60,lambda p:p*np.array((1,.96,1))); [P.sphere((math.sin(q)*r,-math.cos(q)*r*.96,z),(s_,s_,s_*.5),'#f0e2c0','head','felt',7) for q,r,z,s_ in((.4,.30,1.425,.022),(2.1,.20,1.478,.028),(3.9,.32,1.41,.020),(5.3,.15,1.49,.024))]
    G=np.array([[(.24+.02*u+.03*math.sin(t*3),-.14+.05*u+.10*t,1.45+.30*t+(u-.5)*.10*math.sin(min(1,t*.9+.12)*math.pi)) for u in rows(5)] for t in rows(12)]); sheet(P,G,mix(srgb('#3f6b2a'),srgb('#c9a23a'),np.broadcast_to(rows(12)[:,None],(12,5))),'cap1','feather',.010); G=np.array([[(.25+.02*u-.05*t,-.12+.05*u+.05*t,1.45+.22*t+(u-.5)*.09*math.sin(min(1,t*.9+.12)*math.pi)) for u in rows(5)] for t in rows(12)]); sheet(P,G,mix(srgb('#a0402a'),srgb('#e9a23a'),np.broadcast_to(rows(12)[:,None],(12,5))),'cap1','feather',.010)
    eyes(P,D,.072,-.160,1.145,.027,'#f4ead0',.055,.022,.010); P.sdf(ell((0,-.195,1.095),(.036,.040,.032)),.0095,'#d9a07a','head','skin'); [tube(P,curve([(sg*.01,-.205,1.055),(sg*.09,-.205,1.030),(sg*.18,-.165,1.040),(sg*.235,-.140,1.095)],14),np.r_[np.linspace(.024,.030,7),np.linspace(.027,.004,7)],'#f4ead0',lambda v:{'head':np.ones(len(v))},'fur',8) for sg in(1,-1)]
    ku=srgb('#3f5a2a'); ts=union([ell((0,0,.57),(.235,.215,.19)),ell((0,0,.80),(.215,.180,.17))],.07); P.sdf(ts,.0155,lambda v:np.where(((abs(v[:,0])<.016)&(v[:,1]<0))[:,None],srgb('#26381a'),ku),torso_w(D),'velvet'); [P.sphere((.0,-.196-.012*(z<.7),z),(.022,.018,.026),'#a9753a','chest' if z>.72 else 'spine','wood',8) for z in(.63,.71,.79,.87)]
    P.lathe([(.232,-.045),(.246,-.04),(.250,0),(.246,.04),(.232,.045)],lambda v:np.where((np.sin(np.arctan2(v[:,0],v[:,1])*16+v[:,2]*60)>.2)[:,None],srgb('#e9e4d2'),srgb('#a0402a')),'spine','knit',64,lambda p:p*np.array((1,.92,1))+np.array((0,0,.52))); spodnica(P,.50,.24,.225,.315,lambda t,q:srgb('#c9a23a') if t>.88 else ku,'velvet',8,.016,prz=.28,ny=14); peleryna(P,.98,.30,.215,.36,lambda t,q:srgb('#c9a23a') if t>.94 or q<.03 or q>.97 else mix(srgb('#a0402a'),srgb('#6b2a1c'),np.array(.5+.5*math.sin(q*50))),'velvet',1.35,.018,('cp1','cp2'),ny=24)
    for i in range(44): q=.5+(i/43)*(2*math.pi-1.); spike(P,np.array((math.sin(q)*.20,-math.cos(q)*.175,.975)),np.array((math.sin(q),-math.cos(q),-.2)),.10,.030,'chest','#4f6b2a',['#9fb24a','#7f9a3c'][i%2])
    limbs(P,D,.052,lambda v:np.where((abs(abs(v[:,0])-.70)<.03)[:,None],srgb('#c9a23a'),ku),'#eadcb8',.064,'#a9753a',boot('#6b3b1c','#2a160c',sz=(.070,.130,.052),up=.07),'velvet','skin','linen')
    O,yf=wframe(D); drzewce(P,yf,-.15,.50,.021,'#6b4a2f'); weapon_wrap(P,yf,.022,-.08,.08,'#a0402a',8); obrecz(P,yf,.50,.024,.02); c=O+np.array((0,-.70,0)); P.sphere(c,(.085,.185,.085),'#5a3620','weapon','wood',16)
    for k in range(11):
        t=k/10; y=-.17+.32*t; r=.088*math.sqrt(max(.05,1-(y/.19)**2)); [spike(P,c+np.array((math.cos(q)*r,-y,math.sin(q)*r)),np.array((math.cos(q),-.55,math.sin(q))),.070,.030,'weapon','#6b4022','#c9965a') for q in np.linspace(0,2*math.pi,10)[:-1]+k*.35]
    return R,P,D

def barnaba():   # emaliowany czajnik na nogach: dziobek, pokrywka i dwie filizanki zamiast piesci
    D=dict(hip=.44,spine=.58,chest=.84,neck=1.10,sh=.92,shx=.31,ua=.28,fa=.27,hpx=.15,th=.185,shn=.175,ank=.09,grip=.2,w2=1,obr=(.20,1.13),eyes=(0,-.31,1.00),extra=[('cap1','head',(0,0,1.16)),('tl1','chest',(0,.30,.95))])
    R=Rig('barnaba',D); P=Parts(); em=srgb('#2f7f8f'); bi=srgb('#f6f0e0'); cz=srgb('#d9633a'); mi=srgb('#d7893f')
    def wz(v):
        c=np.tile(em,(len(v),1)); z=v[:,2]; q=np.arctan2(v[:,0],-v[:,1]); c[(z<.50)|(z>1.10)]=bi; zz=abs(((q*9/math.pi)%1)-.5)*2; c[(abs(z-(.555+.035*zz))<.011)]=cz
        for k in range(8): d=np.hypot((np.arctan2(np.sin(q-k*math.pi/4-.39),np.cos(q-k*math.pi/4-.39)))*.30,z-.66); a=np.arctan2(z-.66,np.arctan2(np.sin(q-k*math.pi/4-.39),np.cos(q-k*math.pi/4-.39))*.30); m=d<.052*(.65+.35*np.cos(a*6)); c[m]=bi; c[d<.014]=mi
        return c
    P.lathe([(0,.36),(.20,.365),(.245,.40),(.315,.52),(.350,.68),(.345,.82),(.300,.97),(.230,1.08),(.205,1.11),(.215,1.13),(.215,1.145),(.19,1.15)],wz,torso_w(D),'gloss',72)
    P.lathe([(.205,0),(.212,.012),(.190,.045),(.120,.095),(.040,.120),(0,.122)],lambda v:np.where((v[:,2]<1.175)[:,None],mi,em),'cap1','gloss',48,lambda p:p+np.array((0,0,1.15))); P.lathe([(.018,0),(.020,.03),(.046,.06),(.046,.085),(.020,.105),(0,.11)],'#d9633a','cap1','wood',20,lambda p:p+np.array((0,0,1.265)))
    p=curve([(0,-.325,.78),(0,-.44,.80),(0,-.50,.90),(0,-.60,.97)],20); tube(P,p,np.interp(rows(20),[0,.4,.8,1],[.090,.060,.040,.046]),lambda v:np.where((v[:,1]<-.575)[:,None],mi,em),'chest','gloss',18); G=curve([(0,.30,.98),(0,.46,1.00),(0,.53,.82),(0,.45,.64),(0,.32,.60)],26); tube(P,G,.030,'#f6f0e0','chest','gloss',12)
    for sg in(1,-1): P.sphere((sg*.105,-.283,.965),(.052,.034,.060),'#fbf8ee','chest','gloss',14); P.sphere((sg*.103,-.312,.962),(.026,.014,.034),'#2a1a14','eyes','gloss',10); P.sphere((sg*.103+.010,-.324,.978),.008,'#ffffff','eyes','gloss',5); P.sdf(cone((sg*.045,-.300,1.050),(sg*.165,-.235,1.065),.016,.010),.0095,'#d7893f','chest','hammered'); disc(P,np.array((sg*.185,-.275,.865)),.030,.004,'#d9705a','chest','felt')
    tube(P,curve([(-.15,-.315,.735),(-.05,-.352,.705),(.07,-.352,.708),(.16,-.312,.742)],14),.008,'#1f4a55','spine','felt',6)
    for q in np.linspace(.3,5.98,12): P.sphere((math.sin(q)*.322,-math.cos(q)*.322,.515),(.013,.013,.013),'#d7893f','hips','hammered',6)
    def foot(P,x,k,bn): P.lathe([(0,-.085),(.085,-.085),(.100,-.07),(.095,-.03),(.055,.01),(.050,.05)],'#d7893f',bn,'hammered',26,lambda p:p*np.array((1,1.25,1))+np.array((x,-.02,k)))
    limbs(P,D,.046,lambda v:np.where((np.sin(abs(v[:,0])*75)>0)[:,None],bi,mi),'#f6f0e0',.060,lambda v:np.where((np.sin(v[:,2]*75)>0)[:,None],bi,mi),foot,'linen','linen','linen')
    for L,bn in((False,'weapon'),(True,'weaponL')):   # filizanka: dno do przodu, ucho obejmuje dlon
        O,yf=wframe(D,L); cu=lambda p,yf=yf:yf(p); P.lathe([(.135,-.06),(.142,-.05),(.140,0),(.118,.10),(.075,.155),(.072,.175),(.088,.19),(.080,.20),(0,.195)],lambda v,O=O:np.where((abs(v[:,1]+.045)<.012)[:,None],cz,np.where(((v[:,1]<-.16)|(v[:,1]>.045))[:,None],mi,bi)),bn,'gloss',40,cu); P.lathe([(0,.14),(.066,.135),(.108,.085),(.128,0),(.135,-.06)],'#e9dcc0',bn,'gloss',36,cu); P.lathe([(.116,-.005),(0,-.005)],'#b5632a',bn,'gloss',30,cu); sg=1 if L else -1; tube(P,[O+np.array((sg*(.135+.055*math.sin(q)),-.045+.058*math.cos(q),0)) for q in np.linspace(0,math.pi,14)],.014,'#f6f0e0',bn,'gloss',8)
        for k in range(7): q=k*2*math.pi/7; spike(P,yf(np.array([(.055*math.cos(q),.055*math.sin(q),.19)]))[0],np.array((math.cos(q)*.25,-1,math.sin(q)*.25)),.065,.018,bn,'#d7893f','#f4d08a')
    return R,P,D
NOWE='skarbnik,utopiec,strzyga,lajkonik,liczyrzepa,rusalka,lupina,klepsydra,ambrozy,serafina,grudzien,borowik,barnaba'.split(',')
