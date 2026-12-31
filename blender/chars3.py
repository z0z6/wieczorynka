# Szescioro z legend i dawnej literatury (domena publiczna). Wyglad zaprojektowany od zera.
from chars2 import *
def ogonek(P,pts,rad,col,bones,cuts,mat='scale',seg=16):
    """ogon wzdluz krzywej; bones przelaczane wedlug polozenia na krzywej"""
    p=curve(pts,40); r=np.interp(np.linspace(0,1,40),np.linspace(0,1,len(rad)),rad)
    def w(v):
        k=np.argmin(((v[:,None,:]-p[None])**2).sum(-1),1)/39.; o={}; left=np.ones(len(v))
        for b,c in zip(bones,list(cuts)+[None]):
            if c is None: o[b]=left
            else: s=S(c-.06,c+.06,k); o[b]=left*(1-s); left=left*s
        return o
    tube(P,p,r,col,w,mat,seg); return p,r,w
def twarz(P,c,r,skora,z_oczu,nos,brwi,rumien='#d98a6a'):
    """ludzka kukielka: glowa, nos, uszy; zwraca y powierzchni twarzy"""
    c=np.array(c,float); f=srgb(skora); hs=union([ell(c,r),ell(c+np.array((0,-r[1]*.18,-r[2]*.42)),(r[0]*.82,r[1]*.80,r[2]*.62))]+[ell(c+np.array((sg*r[0]*.98,.01,-.01)),(.022,.030,.042)) for sg in(1,-1)],.04)
    def col(v): k=np.exp(-(((abs(v[:,0])-r[0]*.55)/.045)**2+((v[:,2]-c[2]+r[2]*.30)/.035)**2))*(v[:,1]<c[1]-.05); return mix(np.tile(f,(len(v),1)),srgb(rumien),k*.7)
    P.sdf(hs,.0135,col,'head','leather')
    P.sdf(cone(c-np.array((0,0,r[2]*.8)),c-np.array((0,0,r[2]*1.75)),.062,.075),.0135,skora,'head','leather')
def pazury(P,D,col,bn,left,n=4,l=.30):
    O,yf=wframe(D,left)
    for i in range(n):
        x=(i-(n-1)/2)*.040; tube(P,curve([O+np.array((x,.02,.01)),O+np.array((x*1.25,-l*.45,.045)),O+np.array((x*1.35,-l,.0))],10),np.linspace(.019,.002,10),col,bn,'gloss',7)
    P.lathe([(.052,-.03),(.066,-.02),(.066,.05),(.052,.06)],'#eeb04a',bn,'hammered',18,yf)

def smok():
    D=dict(hip=.56,spine=.72,chest=.98,neck=1.26,sh=1.10,shx=.27,ua=.29,fa=.28,hpx=.17,th=.23,shn=.22,ank=.11,grip=.2,w2=1,obr=(.215,1.24),eyes=(0,-.24,1.52),extra=[('wgL','chest',(.09,.20,1.12)),('wgL2','wgL',(.42,.34,1.30)),('wgR','chest',(-.09,.20,1.12)),('wgR2','wgR',(-.42,.34,1.30)),('tl1','hips',(0,.24,.56)),('tl2','tl1',(0,.52,.34)),('tl3','tl2',(0,.84,.26)),('tl4','tl3',(0,1.12,.40))])
    R=Rig('smok',D); P=Parts(); a=srgb('#a8482c');b=srgb('#6b2a22');zl=srgb('#e8bf68')
    hs=union([ell((0,.0,1.50),(.215,.225,.20)),cone((0,-.10,1.44),(0,-.40,1.40),.165,.105),ell((0,-.42,1.42),(.115,.075,.085)),cone((0,.02,1.38),(0,.05,1.16),.150,.185)],.06)
    def hc(v): c=mix(a,b,S(-.05,.16,v[:,1]+.25*(v[:,2]-1.5))); c=mix(c,zl,S(1.385,1.345,v[:,2])*(v[:,1]<-.02)); m=(abs(v[:,2]-1.372-.05*np.sin(abs(v[:,0])*14))<.008)&(v[:,1]<-.12); c[m]=srgb('#3a1614'); return c
    P.sdf(hs,.0155,hc,lambda v:{'head':S(1.24,1.36,v[:,2]),'chest':1-S(1.24,1.36,v[:,2])},'scale')
    for sg in(1,-1):
        P.sphere((sg*.045,-.483,1.455),(.018,.012,.015),'#2a0f0e','head','gloss',8); P.sphere((sg*.128,-.150,1.565),(.050,.040,.052),'#f3d85a','eyes','gloss',14); P.sphere((sg*.133,-.188,1.568),(.014,.010,.034),'#15100e','eyes','gloss',9); P.sphere((sg*.142,-.194,1.585),.008,'#ffffff','eyes','gloss',5)
        P.sdf(cone((sg*.05,-.20,1.605),(sg*.19,-.13,1.655),.026,.016),.011,'#6b2a22','head','scale'); tube(P,curve([(sg*.10,.06,1.64),(sg*.17,.14,1.78),(sg*.15,.28,1.86),(sg*.10,.36,1.82)],12),np.linspace(.045,.005,12),'#f0e2bd','head','gloss',9)
        for i in range(3): P.sdf(cone((sg*(.05+.028*i),-.455+.03*i,1.375),(sg*(.052+.028*i),-.462+.03*i,1.335),.012,.002),.006,'#fffaf0','head','gloss')
        for i in range(3): spike(P,np.array((sg*.20,.03+.03*i,1.52-.06*i)),np.array((sg*1.,.7,.15)),.10,.022,'head','#6b2a22','#e8bf68')
    ts=union([ell((0,-.02,.74),(.315,.30,.29)),ell((0,.0,1.02),(.275,.235,.24))],.09)
    def tc(v): x=abs(v[:,0]);z=v[:,2]; bel=S(.21,.17,x)*(v[:,1]<0); c=mix(mix(b,a,S(.05,-.12,v[:,1])),zl,bel); rz=abs(((z*15)%1)-.5)<.07; c[rz&(bel>.6)]*=.72; return c
    P.sdf(ts,.019,tc,torso_w(D),'scale')
    # sliniak z owieczka
    G=np.array([[(math.sin(q)*(.255-.03*t),-math.cos(q)*(.262-.02*t)-.030,.90+.26*t) for q in np.linspace(-.72+.10*t,.72-.10*t,30)] for t in rows(22)]); cc=np.tile(srgb('#f7ecd0'),(22,30,1)); u=np.linspace(-1,1,30)[None,:]; t=rows(22)[:,None]; owca=((u/.42)**2+((t-.52)/.22)**2<1.+.18*np.cos(9*np.arctan2((t-.52)*2,u*1.))); glo=((u+.46)/.14)**2+((t-.60)/.11)**2<1; nog=(abs(abs(u)-.2)<.045)&(t>.16)&(t<.36); cc[np.broadcast_to(owca,(22,30))]=srgb('#ffffff'); cc[np.broadcast_to(glo|nog,(22,30))]=srgb('#2a1712'); cc[np.broadcast_to((t<.07)|(abs(u)>.94),(22,30))]=srgb('#2f6f64'); sheet(P,G,cc,torso_w(D),'linen',.014); tube(P,[(math.sin(q)*.215,.02-math.cos(q)*.225,1.175) for q in np.linspace(0,2*math.pi,30)],.015,'#2f6f64','chest','linen',6)
    def wk(v): return zl
    p,r,w=ogonek(P,[(0,.10,.62),(0,.34,.44),(0,.64,.26),(0,.96,.28),(0,1.24,.48),(0,1.36,.72)],[.225,.185,.135,.095,.060,.026],lambda v:mix(b,a,S(-.05,.09,v[:,2]*0+abs(v[:,0]))),['tl1','tl2','tl3','tl4'],[.28,.52,.76])
    for i in range(3,39,3): spike(P,p[i]+np.array((0,0,r[i]*.85)),np.array((0,.55,1.)),.13-.0018*i,.040-.0006*i,['tl1','tl2','tl3','tl4'][int(np.searchsorted([.28,.52,.76],i/39))],'#6b2a22','#e8bf68')
    P.sdf(union([cone((0,1.35,.70),(sg*.10,1.44,.86),.030,.012) for sg in(1,-1)]+[cone((0,1.35,.70),(0,1.46,.95),.030,.010)],.02),.011,'#e8bf68','tl4','gloss')
    for i,z in enumerate((1.60,1.46,1.30,1.14,.98,.82)): spike(P,np.array((0,[.18,.20,.215,.215,.255,.275][i],z)),np.array((0,1.,.55)),.17,.05,'head' if i<2 else 'chest' if z>.9 else 'spine','#6b2a22','#e8bf68')
    for sg,L in((1,'L'),(-1,'R')):
        A=np.array((.09,.20,1.12)); tips=np.array([(.40,.34,1.62),(.82,.44,1.52),(.80,.42,1.14),(.52,.34,.92)]); nu,nv=30,14; G=np.zeros((nv,nu,3))
        for j,u_ in enumerate(np.linspace(0,1,nu)):
            k=u_*3; i=min(int(k),2); q=k-i; e=tips[i]*(1-q)+tips[i+1]*q; e=A+(e-A)*(1-.20*math.sin(q*math.pi))
            for n_,tt in enumerate(np.linspace(0,1,nv)): G[n_,j]=(A+(e-A)*tt+np.array((0,.06*math.sin(tt*math.pi),0)))*np.array((sg,1,1))
        wf=lambda v,L=L:{'wg'+L:1-S(.30,.44,abs(v[:,0])),'wg'+L+'2':S(.30,.44,abs(v[:,0]))}; sheet(P,G,mix(srgb('#c97a3a'),b,np.broadcast_to(np.linspace(0,1,nv)[:,None]**2,(nv,nu))),wf,'leather',.012)
        for q in tips: tube(P,curve([A,A+(q-A)*.5+np.array((0,.065,.03)),q],12)*np.array((sg,1,1)),np.linspace(.026,.008,12),'#6b2a22',wf,'scale',8)
    def foot(P,x,k,bn): P.sdf(union([ell((x,-.05,k-.06),(.105,.15,.055)),cone((x,0,k+.05),(x,0,k-.02),.095,.10)],.05),.018,lambda v:mix(a,b,S(.0,.1,v[:,1])),bn,'scale'); [spike(P,np.array((x+o,-.17,k-.065)),np.array((o*1.5,-1,-.12)),.085,.026,bn,'#f0e2bd','#fffaf0') for o in(-.062,0,.062)]
    limbs(P,D,.082,lambda v:mix(a,b,S(.5,.9,abs(v[:,0]))),'#6b2a22',.112,lambda v:np.tile(a,(len(v),1)),foot,'scale','scale','scale')
    pazury(P,D,'#f0e2bd','weapon',False); pazury(P,D,'#f0e2bd','weaponL',True); return R,P,D

def babajaga():
    D=dict(hip=.52,spine=.66,chest=.88,neck=1.10,sh=1.02,shx=.19,ua=.29,fa=.29,hpx=.10,th=.23,shn=.21,ank=.08,grip=.44,obr=(.13,1.10),eyes=(0,-.19,1.32),extra=[('cp1','chest',(0,.16,1.0)),('cp2','cp1',(0,.24,.78)),('sc1','head',(.05,.16,1.20)),('sc2','sc1',(.07,.24,1.08))])
    R=Rig('babajaga',D); P=Parts(); twarz(P,(0,-.02,1.28),(.165,.165,.175),'#d9ad84',1.32,0,0,'#c2603f')
    P.sdf(union([cone((0,-.17,1.30),(0,-.29,1.25),.030,.036),ell((0,-.305,1.235),(.036,.040,.032)),cone((0,-.14,1.135),(0,-.215,1.115),.040,.026)],.025),.0105,'#cf9670','head','leather'); P.sphere((.025,-.325,1.262),(.012,.012,.012),'#8a4a3a','head','leather',7)
    eyes(P,D,.072,-.160,1.335,.026,'#b9b0a6',.048,.018,.014); tube(P,curve([(-.06,-.180,1.175),(0,-.205,1.162),(.07,-.175,1.185)],12),.006,'#6b2f28','head','felt',5); P.sphere((.03,-.200,1.158),(.010,.007,.014),'#fffaf0','head','gloss',6)
    for i in range(34): q=2.0*(i/33-.5); d=np.array((math.sin(q*1.3),-.75,.18-.25*abs(q))); spike(P,np.array((math.sin(q*1.15)*.150,-math.cos(q*1.15)*.150,1.405-.045*abs(q))),d,.06+.05*rng.random(),.010,'head','#8d867e','#e6e0d6')
    # chusta w kwiaty
    def kw(v):
        c=np.tile(srgb('#7a1f3a'),(len(v),1)); X=np.stack([np.arctan2(v[:,0],v[:,1])*2.9,v[:,2]*10.],-1); X[:,0]+=.5*(np.floor(X[:,1])%2); q=X%1-.5; d=np.hypot(q[:,0],q[:,1]); a_=np.arctan2(q[:,1],q[:,0]); c[d<.34*(.68+.32*np.cos(5*a_))]=srgb('#e9b44c'); c[d<.10]=srgb('#f4e7cb'); return c
    kr=ell((0,.012,1.300),(.188,.182,.190))
    def ch(p): return np.maximum(kr(p),-(p[...,1]+.052+.42*np.maximum(p[...,2]-1.30,0)))
    ch.b=kr.b; P.sdf(ch,.0125,kw,'head','linen'); P.sdf(union([ell((0,-.125,1.115),(.036,.030,.030)),cone((.01,-.13,1.11),(.075,-.165,1.02),.018,.034),cone((-.01,-.13,1.11),(-.065,-.165,1.03),.018,.030)],.02),.011,kw,'head','linen'); P.sdf(cone((0,.17,1.24),(.07,.26,1.04),.075,.02),.014,kw,lambda v:{'sc1':1-S(1.16,1.08,v[:,2]),'sc2':S(1.16,1.08,v[:,2])},'linen')
    ts=union([ell((0,.03,.94),(.205,.185,.20)),ell((0,.10,1.03),(.165,.13,.13)),ell((0,0,.70),(.19,.17,.16))],.08); P.sdf(ts,.016,'#2f4a3e',torso_w(D),'knit')
    # szal na ramionach, z fredzlami
    G=np.array([[(math.sin(q)*(.20+.14*t),(.03-math.cos(q)*(.185+.10*t)),1.10-.30*t-.04*math.cos(q)) for q in np.linspace(.42,2*math.pi-.42,54)] for t in rows(16)]); t=rows(16)[:,None]; q=np.arange(54)[None,:]; c=np.tile(srgb('#8a5a2c'),(16,54,1)); c[np.broadcast_to(((q//3)%2==0)&(t>.0),(16,54))]=srgb('#a9793f'); c[np.broadcast_to((t>.74)&(t<.86),(16,54))]=srgb('#2a1c16'); sheet(P,G,c,lambda v:{'chest':1-S(-.02,.16,v[:,1])*S(.98,.86,v[:,2]),'cp1':S(-.02,.16,v[:,1])*S(.98,.86,v[:,2])},'knit',.024); [tube(P,[G[-1,j],G[-1,j]*np.array((1.04,1.04,1))-np.array((0,0,.075))],.007,'#a9793f','chest' if G[-1,j][1]<.05 else 'cp1','knit',4) for j in range(0,54,2)]
    # spodnica i fartuch z latami
    G=np.array([[((.165+.195*t**.8+.018*t*math.cos(q*13))*math.cos(q),(.150+.180*t**.8+.018*t*math.cos(q*13))*math.sin(q),.74-.58*t+.012*math.cos(q*9)*t**5) for q in np.linspace(0,2*math.pi,79)] for t in rows(22)]); t=rows(22)[:,None]; q=np.arange(79)[None,:]; c=np.tile(srgb('#3b2f52'),(22,79,1)); c[np.broadcast_to((t>.80)&(t<.86),(22,79))]=srgb('#c94a3b'); c[np.broadcast_to((t>.89)&(t<.93),(22,79))]=srgb('#e9b44c')
    for a0,t0,cl in((10,.55,'#7a3a30'),(44,.62,'#5b6b3a'),(66,.35,'#8a6a34')): c[np.broadcast_to((abs(q-a0)<5)&(abs(t-t0)<.10),(22,79))]=srgb(cl)
    def ws(v): k=S(.70,.40,v[:,2])*.8; l=S(-.12,.12,v[:,0]); return {'hips':1-k,'thighL':k*l,'thighR':k*(1-l)}
    sheet(P,G,c,ws,'linen',.012); G=np.array([[(math.sin(q)*(.180+.16*t),-math.cos(q)*(.168+.155*t)-.014,.73-.44*t) for q in np.linspace(-.66,.66,20)] for t in rows(18)]); c=np.tile(srgb('#d9cdb4'),(18,20,1)); c[15:17]=srgb('#7a1f3a'); c[6:10,4:9]=srgb('#6d93a0'); sheet(P,G,c,ws,'linen',.012); stitch(P,[G[9,4]+(0,-.01,0),G[9,8]+(0,-.01,0)],'#2a1712','hips',4,.014,.004)
    for i,(x,cl) in enumerate(((-.12,'#c94a3b'),(-.07,'#e9d9a0'),(-.02,'#6b8f3a'))): P.sdf(union([ell((x,-.205,.66-.02*(i%2)),(.020,.020,.030)),cone((x,-.205,.69),(x,-.195,.73),.006,.005)],.01),.008,cl,'hips','skin')
    limbs(P,D,.052,lambda v:np.where((abs(v[:,0])>.62)[:,None],srgb('#d9cdb4'),srgb('#2f4a3e')),'#d9ad84',.052,'#8d867e',boot('#4a2f22','#1f1410',sz=(.068,.135,.052)),'knit','leather','knit')
    O,yf=wframe(D); P.lathe([(0,-.52),(.022,-.515),(.026,-.44),(.021,-.1),(.024,.3),(.020,.62),(.026,.90)],'#7a4f2a','weapon','wood',12,yf,); weapon_wrap(P,yf,.024,-.10,.12,'#7a1f3a',8,mat='linen'); P.lathe([(.024,.78),(.055,.84),(.060,.90),(.052,.97)],'#5b3a1c','weapon','straw',18,yf)
    for i in range(150): q=2*math.pi*rng.random(); k=math.sqrt(rng.random()); d=np.array((math.cos(q)*k*.38,-1.,math.sin(q)*k*.38)); o=O+np.array((math.cos(q)*k*.045,-.86,math.sin(q)*k*.045)); l=.42+.20*rng.random(); tube(P,curve([o,o+d*l*.55,o+d*l+np.array((math.cos(q),0,math.sin(q)))*.05*k],5),np.linspace(.010,.003,5),['#a9793f','#c79a55','#7d5526'][i%3],'weapon','straw',4)
    for y0 in(.93,1.01): P.lathe([(.066+.3*(y0-.90),y0-.012),(.078+.3*(y0-.90),y0),(.066+.3*(y0-.90),y0+.012)],'#c94a3b','weapon','linen',22,yf)
    return R,P,D

def bazyliszek():
    D=dict(hip=.60,spine=.74,chest=.95,neck=1.18,sh=1.06,shx=.21,ua=.28,fa=.28,hpx=.12,th=.25,shn=.24,ank=.11,grip=.2,w2=1,obr=(.165,1.14),eyes=(0,-.18,1.48),extra=[('wgL','chest',(.07,.16,1.06)),('wgL2','wgL',(.40,.30,1.18)),('wgR','chest',(-.07,.16,1.06)),('wgR2','wgR',(-.40,.30,1.18)),('tl1','hips',(0,.20,.62)),('tl2','tl1',(0,.46,.40)),('tl3','tl2',(0,.74,.40)),('tl4','tl3',(0,.90,.70))])
    R=Rig('bazyliszek',D); P=Parts(); f=srgb('#3a2f55');g=srgb('#4f7a4a');gz=srgb('#c9c06a'); pal=['#3a2f55','#2f5a5a','#6b3a6e','#274038']
    P.sdf(union([ell((0,0,1.46),(.170,.175,.165)),cone((0,0,1.40),(0,.03,1.12),.135,.175)],.06),.0145,lambda v:mix(g,f,S(1.10,1.30,v[:,2])),lambda v:{'head':S(1.16,1.28,v[:,2]),'chest':1-S(1.16,1.28,v[:,2])},'feather')
    P.sdf(union([cone((0,-.13,1.46),(0,-.27,1.44),.068,.040),cone((0,-.27,1.44),(0,-.335,1.37),.038,.006)],.02),.0105,'#c9a13a','head','gloss'); P.sdf(cone((0,-.12,1.40),(0,-.245,1.375),.040,.012),.010,'#8f6f24','head','gloss')
    for i in range(6): spike(P,np.array((0,-.12+.055*i,1.60+.02*math.sin(i*.6))),np.array((0,-.25+.22*i,1.)),[.13,.18,.21,.19,.15,.11][i],.034,'head','#8a1f2c','#e0523a')
    P.sdf(union([ell((sg*.032,-.155,1.315),(.022,.020,.066)) for sg in(1,-1)],.01),.010,'#8a1f2c','head','skin')
    for sg in(1,-1): P.sphere((sg*.098,-.128,1.505),(.042,.034,.042),'#2a1712','head','gloss',12); P.sphere((sg*.103,-.150,1.507),(.032,.022,.033),'#ffe34a','eyes','glow',12); P.sphere((sg*.106,-.171,1.507),(.007,.006,.026),'#15100e','eyes','gloss',7); P.sdf(cone((sg*.035,-.175,1.555),(sg*.15,-.115,1.60),.020,.012),.0095,'#1f1a30','head','feather')
    for k in range(3):
        for i in range(15): q=2*math.pi*(i+.5*(k%2))/15; r0=.135+.018*k; spike(P,np.array((math.cos(q)*r0,.02+math.sin(q)*r0,1.20-.045*k)),np.array((math.cos(q),math.sin(q),-1.0)),.13,.036,'chest',pal[(i+k)%4],'#8f86b8' if (i+k)%3 else '#c9c06a')
    ts=union([ell((0,0,.78),(.235,.225,.21)),ell((0,0,.98),(.215,.190,.18))],.08)
    def tc(v): x=abs(v[:,0]);bel=S(.17,.13,x)*(v[:,1]<0); c=mix(g*.85,gz,bel); rz=abs(((v[:,2]*17)%1)-.5)<.08; c[rz&(bel>.5)]*=.68; return c
    P.sdf(ts,.017,tc,torso_w(D),'scale')
    p,r,w=ogonek(P,[(0,.10,.66),(0,.30,.46),(0,.58,.34),(0,.82,.48),(0,.86,.80),(0,.74,1.06)],[.155,.130,.100,.080,.064,.055],lambda v:mix(g,srgb('#2f4f38'),(np.sin(v[:,1]*30+v[:,2]*30)>.2)*1.),['tl1','tl2','tl3','tl4'],[.26,.50,.74])
    P.sdf(union([ell((0,.69,1.10),(.062,.105,.052)),ell((0,.60,1.095),(.046,.05,.038))],.03),.0115,'#4f7a4a','tl4','scale'); [P.sphere((sg*.045,.635,1.128),(.013,.013,.013),'#ffe34a','tl4','glow',7) for sg in(1,-1)]; tube(P,curve([(0,.56,1.085),(0,.50,1.080),(.02,.455,1.095)],6),[.006]*5+[.002],'#c8322b','tl4','gloss',5); tube(P,curve([(0,.56,1.085),(0,.50,1.080),(-.02,.455,1.070)],6),[.006]*5+[.002],'#c8322b','tl4','gloss',5)
    for sg,L in((1,'L'),(-1,'R')):
        A=np.array((.07,.16,1.06)); wf=lambda v,L=L:{'wg'+L:1-S(.32,.46,abs(v[:,0])),'wg'+L+'2':S(.32,.46,abs(v[:,0]))}; tube(P,curve([A,np.array((.34,.27,1.30)),np.array((.62,.34,1.28))],12)*np.array((sg,1,1)),np.linspace(.05,.022,12),'#3a2f55',wf,'feather',9)
        for i in range(9):
            q=i/8; o=np.array((.12+.50*q,.19+.15*q,1.16+.13*math.sin(q*2.4))); e=o+np.array((.10+.40*q,.10,-.50+.34*q)); pp=curve([o,(o+e)/2+np.array((.03,.05,.0)),e],10); G=np.array([[z+np.array(((u-.5)*.115*math.sin(min(1,k/9*1.1+.12)*math.pi)**.5,0,(u-.5)*.05)) for u in rows(4)] for k,z in enumerate(pp)])*np.array((sg,1,1)); c=mix(srgb(pal[i%4]),srgb('#8f86b8'),np.broadcast_to(np.linspace(0,1,10)[:,None]**3,(10,4))); sheet(P,G,c,wf,'feather',.012)
    def foot(P,x,k,bn): P.sdf(union([cone((x,0,k+.04),(x,0,k-.06),.034,.038)]+[cone((x,-.01,k-.07),(x+o,-.18+abs(o)*.3,k-.09),.030,.021) for o in(-.08,0,.08)]+[cone((x,0,k-.07),(x,.10,k-.09),.028,.018)],.025),.012,'#8f8a3a',bn,'scale'); [spike(P,np.array((x+o,-.185+abs(o)*.3,k-.088)),np.array((o,-1,-.15)),.075,.019,bn,'#2a2016','#6b5a3a') for o in(-.08,0,.08)]
    limbs(P,D,.060,lambda v:mix(f,g,S(.40,.56,abs(v[:,0]))),'#4f7a4a',.062,lambda v:mix(srgb('#8f8a3a'),g,S(.30,.42,v[:,2])),foot,'feather','scale','scale')
    pazury(P,D,'#d8d0a0','weapon',False,3,.34); pazury(P,D,'#d8d0a0','weaponL',True,3,.34); return R,P,D

def twardowski():
    D=dict(hip=.68,spine=.82,chest=1.02,neck=1.25,sh=1.17,shx=.19,ua=.31,fa=.30,hpx=.10,th=.30,shn=.28,ank=.10,grip=.2,obr=(.13,1.23),eyes=(0,-.19,1.47),extra=[('cp1','chest',(0,.18,1.12)),('cp2','cp1',(0,.26,.84)),('cp3','cp2',(0,.31,.56)),('cap1','head',(-.10,.02,1.66)),('cap2','cap1',(-.16,.08,1.82))])
    R=Rig('twardowski',D); P=Parts(); cr=srgb('#8f1f2c');zl=srgb('#e3b04b');gr=srgb('#1f3d4a'); twarz(P,(0,-.01,1.44),(.155,.155,.170),'#e2b58c',1.47,0,0)
    P.sdf(union([cone((0,-.155,1.465),(0,-.205,1.415),.022,.030),ell((0,-.205,1.410),(.028,.028,.022))],.02),.0095,'#d29c74','head','leather'); eyes(P,D,.066,-.143,1.488,.024,'#2a1a14',.046,.015,.012)
    for sg in(1,-1): tube(P,curve([(sg*.008,-.190,1.375),(sg*.07,-.185,1.365),(sg*.135,-.150,1.392),(sg*.165,-.135,1.44)],14),np.r_[np.linspace(.020,.024,7),np.linspace(.022,.003,7)],'#2a1a14','head','fur',8)
    P.sdf(cone((0,-.155,1.315),(0,-.175,1.245),.026,.005),.0095,'#2a1a14','head','fur')
    # czapka z futrem i czaple piora
    P.sdf(torus((0,.0,1.545),.150,.044,(1.04,1.04)),.0135,'#4a3022','head','fur'); P.lathe([(.150,.0),(.158,.07),(.135,.14),(.07,.175),(0,.18)],'#8f1f2c','head','velvet',30,lambda p:p*np.array((1.03,1.03,1))+np.array((0,0,1.555))); disc(P,np.array((-.085,-.150,1.575)),.032,.012,'#eeb04a','head','hammered'); P.sphere((-.085,-.168,1.575),(.015,.010,.015),'#2f8a7a','head','gloss',8)
    for i,(dx,l) in enumerate(((-.02,.34),(-.06,.30),(.02,.29))): pp=curve([(-.085,-.140,1.59),(-.10+dx,-.08,1.59+l*.55),(-.13+dx*2.2,.03,1.59+l)],12); G=np.array([[z+np.array(((u-.5)*.055*math.sin((k/11*.9+.1)*math.pi)**.6,0,0)) for u in rows(4)] for k,z in enumerate(pp)]); sheet(P,G,np.broadcast_to(srgb('#f1ece0' if i!=1 else '#3a4a55'),(12,4,3)).copy(),lambda v:{'cap1':1-S(1.72,1.82,v[:,2]),'cap2':S(1.72,1.82,v[:,2])},'feather',.010)
    # zupan z petlicami, pas kontuszowy
    ts=union([ell((0,0,.86),(.175,.150,.16)),ell((0,0,1.06),(.190,.150,.18)),ell((0,0,.74),(.17,.15,.12))],.06); P.sdf(ts,.0145,lambda v:np.where((abs(v[:,0])<.012)[:,None]&(v[:,1]<0)[:,None],srgb('#5a121c'),cr),torso_w(D),'velvet')
    for z in np.linspace(.93,1.17,6): button(P,(0,-.156+.02*max(0,z-1.1)*4,z),'#eeb04a','chest' if z>1 else 'spine',.013); [tube(P,[(sg*.015,-.156+.02*max(0,z-1.1)*4,z),(sg*.075,-.146+.02*max(0,z-1.1)*4,z+.004)],.0055,'#e3b04b','chest' if z>1 else 'spine','brushed',5) for sg in(1,-1)]
    def pas(v): q=np.arctan2(v[:,0],-v[:,1]); c=np.where(((np.floor(q*6)%2)==0)[:,None],zl,gr); c[abs(((q*6)%1)-.5)<.10]=cr; c[abs(v[:,2]-.845)>.052]=srgb('#f4e7cb'); return c
    P.lathe([(.168,.782),(.184,.79),(.188,.845),(.184,.90),(.170,.908)],pas,'spine','velvet',90,lambda p:p*np.array((1.,.885,1)))
    for dx,l in((.045,.36),(.095,.29)): G=np.array([[(dx+(u-.5)*.062,-.170-.045*t,.82-l*t) for u in rows(6)] for t in rows(16)]); c=np.array([[gr if i%4<2 else zl if u%2 else cr for u in range(6)] for i in range(16)]); c[14:]=srgb('#f4e7cb'); sheet(P,G,c,lambda v:{'hips':1-S(.80,.60,v[:,2])*.6,'thighL':S(.80,.60,v[:,2])*.6},'velvet',.012)
    G=np.array([[((.165+.125*t+.012*t*math.cos(q*8))*math.sin(q),-(.148+.115*t+.012*t*math.cos(q*8))*math.cos(q),.80-.36*t) for q in np.linspace(.12,2*math.pi-.12,64)] for t in rows(16)]); c=np.tile(cr,(16,64,1)); c[14:]=zl; c[:,:2]=zl; c[:,-2:]=zl; sheet(P,G,c,lambda v:(lambda k,l:{'hips':1-k,'thighL':k*l,'thighR':k*(1-l)})(S(.76,.50,v[:,2])*.75,S(-.1,.1,v[:,0])),'velvet',.014)
    # delia: plaszcz z futrzanym kolnierzem i gwiazdami
    G=np.array([[(math.sin(q)*(.215+.17*t),math.cos(q)*(.17+.17*t)+.02,1.215-.98*t) for q in np.linspace(-1.62+.1*t,1.62-.1*t,46)] for t in rows(40)]); t=rows(40)[:,None]; u=np.linspace(0,1,46)[None,:]; c=np.tile(srgb('#17263f'),(40,46,1)); X=u*8; Y=t*9; X=X+.5*(np.floor(Y)%2); d=np.hypot((X%1)-.5,(Y%1)-.5); an=np.arctan2((Y%1)-.5,(X%1)-.5); c[np.broadcast_to(d<.17*(.62+.38*np.cos(5*an)),(40,46))]=zl; c[np.broadcast_to((t>.955)|(u<.03)|(u>.97),(40,46))]=srgb('#4a3022'); w3=lambda v:(lambda a,b,e:{'chest':1-a,'cp1':a*(1-b),'cp2':b*(1-e),'cp3':e})(S(1.16,1.00,v[:,2]),S(.92,.76,v[:,2]),S(.64,.46,v[:,2])); sheet(P,G,c,w3,'velvet',.020)
    for i in range(60): q=2*math.pi*i/60; o=np.array((math.sin(q)*.165,.02-math.cos(q)*.145,1.205+.012*math.cos(q))); spike(P,o,np.array((math.sin(q),-math.cos(q),.05-.5*(i%2))),.10,.030,'chest','#33211a','#7a5a42')
    tube(P,[(math.sin(q)*.140,.02-math.cos(q)*.125,1.215) for q in np.linspace(0,2*math.pi,36)],.042,'#4a3022','chest','fur',9); disc(P,np.array((0,-.185,1.175)),.028,.010,'#eeb04a','chest','hammered')
    limbs(P,D,.048,lambda v:np.where((abs(abs(v[:,0])-.74)<.035)[:,None],zl,cr),'#e2b58c',.056,'#1f3d4a',boot('#c9942f','#3a2016',sz=(.060,.135,.052),up=.12),'velvet','leather','linen')
    # szabla
    O,yf=wframe(D); P.lathe([(0,-.10),(.022,-.095),(.026,-.07),(.021,-.03),(.021,.06)],'#2a1712','weapon','leather',14,yf); weapon_wrap(P,yf,.021,-.06,.05,'#e3b04b',9,mat='brushed',th=.005); tube(P,curve([(O[0],-.075,O[2]),(O[0],-.07,O[2]-.075),(O[0],.03,O[2]-.085),(O[0],.09,O[2]-.03)],14),.010,'#eeb04a','weapon','hammered',8); tube(P,[(O[0],-.075,O[2]-.075),(O[0],-.075,O[2]+.075)],.013,'#eeb04a','weapon','hammered',8); P.sphere((O[0],-.075,O[2]+.082),.018,'#eeb04a','weapon','hammered',8)
    n=34; G=[]; 
    for t in rows(n): y=.075+1.16*t; z=.20*t**2.2; w_=.030*(1-.25*t)+(.010 if t>.72 else 0)*math.sin((t-.72)/.28*math.pi) if t<.985 else .004; G.append([(O[0]+(1-abs(2*u-1))*.0045,-y,O[2]+z+(u-.5)*2*w_) for u in rows(5)])
    G=np.array(G); c=np.tile(srgb('#d6dde1'),(n,5,1)); c[:,0]=srgb('#ffffff'); c[4:12,2]=zl; sheet(P,G,c,'weapon','brushed',.011); return R,P,D

def boruta():
    D=dict(hip=.70,spine=.88,chest=1.14,neck=1.42,sh=1.30,shx=.31,ua=.35,fa=.34,hpx=.15,th=.30,shn=.28,ank=.12,grip=.44,obr=(.20,1.40),eyes=(0,-.21,1.64),extra=[('tl1','hips',(0,.24,.76)),('tl2','tl1',(0,.46,.56)),('tl3','tl2',(0,.66,.62)),('cp1','chest',(0,.26,1.02)),('cp2','cp1',(0,.34,.76))])
    R=Rig('boruta',D); P=Parts(); fu=srgb('#3a2a26');fs=srgb('#6b4a3a');sk=srgb('#a85a3e')
    P.sdf(union([ell((0,0,1.60),(.205,.20,.205)),cone((0,-.10,1.54),(0,-.265,1.50),.115,.085),ell((0,.02,1.46),(.18,.16,.11))]+[cone((sg*.17,0,1.62),(sg*.32,.05,1.66),.045,.012) for sg in(1,-1)],.05),.0155,lambda v:mix(fu,sk,S(-.07,-.14,v[:,1])*S(1.75,1.70,v[:,2])*S(.17,.14,abs(v[:,0]))),'head','fur')
    for sg in(1,-1):
        P.sphere((sg*.040,-.335,1.520),(.020,.012,.016),'#2a0f0e','head','gloss',8); P.sphere((sg*.088,-.160,1.645),(.036,.030,.030),'#1a0f0c','head','gloss',12); P.sphere((sg*.090,-.180,1.645),(.024,.016,.019),'#ff7a1a','eyes','glow',10); P.sdf(cone((sg*.02,-.215,1.680),(sg*.155,-.155,1.735),.030,.018),.0115,'#1f1512','head','fur')
        q=curve([(sg*.11,-.03,1.76),(sg*.23,-.02,1.88),(sg*.30,-.07,2.03),(sg*.24,-.15,2.12)],20); tube(P,q,np.linspace(.056,.006,20)*(1+.10*np.cos(np.arange(20)*2.1)),'#d9c49a','head','gloss',11); P.sdf(cone((sg*.055,-.300,1.445),(sg*.062,-.315,1.505),.013,.003),.0065,'#fffaf0','head','gloss')
        tube(P,curve([(sg*.01,-.335,1.475),(sg*.09,-.300,1.462),(sg*.17,-.215,1.49),(sg*.20,-.185,1.545)],14),np.r_[np.linspace(.022,.028,7),np.linspace(.024,.004,7)],'#1f1512','head','fur',8)
    P.lathe([(.020,-.004),(.026,0),(.020,.004)],'#eeb04a','head','brushed',16,lambda p:np.c_[p[:,0],p[:,2]-.350,p[:,1]+1.487])
    for i in range(40): q=(i/39-.5)*2.2; spike(P,np.array((math.sin(q)*.12,-math.cos(q)*.16-.03,1.42)),np.array((math.sin(q)*.4,-.35,-1.)),.17+.08*math.cos(q)+.03*rng.random(),.024,'head','#1f1512','#5a3a2c')
    ts=union([ell((0,-.03,.92),(.33,.295,.28)),ell((0,.0,1.20),(.335,.255,.24)),ell((0,0,.74),(.28,.25,.16))],.09)
    kt=srgb('#1f2a26'); zl=srgb('#c99a3a')
    def tc(v): x=abs(v[:,0]);op=.10+.10*np.clip(1.25-v[:,2],0,.5); c=np.tile(kt,(len(v),1)); m=(v[:,1]<0)&(x<op); c[m]=(mix(fs,fu,S(.0,.12,x)))[m]; e=(v[:,1]<0)&(x>=op)&(x<op+.022); c[e]=zl; return c
    P.sdf(ts,.020,tc,torso_w(D),'velvet')
    for i in range(70): x=rng.normal()*.055;z=rng.uniform(.88,1.30); spike(P,np.array((x,-.255-.07*math.exp(-((z-.95)/.2)**2),z)),np.array((x*3,-.7,-1.)),.09,.015,'chest' if z>1.05 else 'spine','#2a1c18','#7a5644')
    P.lathe([(.322,.800),(.345,.81),(.350,.87),(.345,.925),(.325,.935)],lambda v:np.where((np.sin(np.arctan2(v[:,0],-v[:,1])*18)>0)[:,None],srgb('#8f1f2c'),zl),'spine','velvet',80,lambda p:p*np.array((1.,.905,1))+np.array((0,-.025,0))); disc(P,np.array((0,-.352,.868)),.066,.018,'#c99a3a','spine','hammered')
    G=np.array([[((.29+.12*t)*math.sin(q),-(.265+.10*t)*math.cos(q),.82-.40*t+.02*math.sin(q*13)*t**3) for q in np.linspace(.55,2*math.pi-.55,60)] for t in rows(16)]); c=np.tile(kt,(16,60,1)); c[13:15]=zl; c[:,:2]=zl; c[:,-2:]=zl; sheet(P,G,c,lambda v:(lambda k,l:{'hips':1-k,'thighL':k*l,'thighR':k*(1-l)})(S(.78,.50,v[:,2])*.7,S(-.12,.12,v[:,0])),'velvet',.018)
    p,r,w=ogonek(P,[(0,.18,.78),(0,.38,.58),(0,.60,.52),(0,.76,.72),(0,.72,.98)],[.052,.044,.036,.030,.026],'#3a2a26',['tl1','tl2','tl3'],[.38,.68],'fur',9); P.sdf(union([cone((0,.72,.98),(0,.70,1.10),.055,.03),cone((0,.70,1.08),(0,.67,1.20),.032,.003)],.02),.012,'#1f1512','tl3','fur')
    def foot(P,x,k,bn): P.sdf(union([cone((x,0,k+.06),(x,-.03,k-.07),.070,.085),cone((x-.036,-.03,k-.06),(x-.040,-.09,k-.085),.055,.045),cone((x+.036,-.03,k-.06),(x+.040,-.09,k-.085),.055,.045)],.012),.0145,'#1a1412',bn,'gloss'); [spike(P,np.array((x+math.cos(q)*.075,math.sin(q)*.075-.01,k+.04)),np.array((math.cos(q)*.5,math.sin(q)*.5,-1.)),.11,.030,bn,'#2a1c18','#5a3a2c') for q in np.linspace(0,2*math.pi,15)[:-1]]
    limbs(P,D,.085,lambda v:np.where((abs(v[:,0])>.84)[:,None],zl,kt),'#6b4a3a',.100,'#3a2a26',foot,'velvet','fur','fur')
    O,yf=wframe(D); nz=lambda p:yf(p*np.c_[1+.10*np.sin(p[:,2]*9),1+.10*np.cos(p[:,2]*11),np.ones(len(p))]); P.lathe([(0,-.44),(.034,-.435),(.040,-.38),(.030,-.30),(.032,.2),(.045,.55),(.085,.85),(.118,1.10),(.115,1.30),(.075,1.42),(0,1.45)],'#5b3a22','weapon','wood',26,nz); weapon_wrap(P,yf,.033,-.14,.14,'#2a1712',9); weapon_wrap(P,yf,.036,.34,.52,'#2a1712',6)
    for y0,rr in((.80,.082),(1.18,.120)): P.lathe([(rr-.004,y0-.03),(rr+.014,y0-.026),(rr+.014,y0+.026),(rr-.004,y0+.03)],'#6f757a','weapon','rust',28,yf)
    for i in range(22): q=i*2.4; y0=.90+.022*i; rr=float(np.interp(y0,[.85,1.10,1.30,1.42],[.08,.112,.11,.07])); d=np.array((math.cos(q),0,math.sin(q))); spike(P,O+d*rr+np.array((0,-y0,0)),d,.10,.018,'weapon','#4c5156','#c9d0d3'); P.items[-1]=P.items[-1][:4]+('brushed',)
    return R,P,D

def koszalek():
    D=dict(hip=.36,spine=.45,chest=.60,neck=.76,sh=.70,shx=.155,ua=.22,fa=.21,hpx=.085,th=.15,shn=.14,ank=.07,grip=.2,obr=(.115,.75),eyes=(0,-.19,.94),extra=[('cap1','head',(0,.02,1.08)),('cap2','cap1',(0,.08,1.30)),('cap3','cap2',(0,.20,1.46)),('sc1','head',(0,-.17,.80)),('sc2','sc1',(0,-.21,.62)),('cp1','chest',(0,.17,.62))])
    R=Rig('koszalek',D); P=Parts(); twarz(P,(0,-.01,.91),(.175,.165,.165),'#ecc09a',.94,0,0,'#e07a5a')
    P.sdf(union([ell((0,-.195,.900),(.050,.045,.042))],.01),.0105,'#e2946e','head','leather'); eyes(P,D,.070,-.150,.955,.026,'#f7f2e6',.050,.021,.010)
    for sg in(1,-1): tube(P,[(sg*.070+.048*math.cos(q),-.186+.012*abs(math.cos(q)),.950+.044*math.sin(q)) for q in np.linspace(0,2*math.pi,26)],.0065,'#eeb04a','eyes','brushed',7); tube(P,[(sg*.117,-.172,.955),(sg*.178,-.02,.960)],.0055,'#eeb04a','eyes','brushed',5)
    tube(P,[(-.022,-.190,.955),(.022,-.190,.955)],.0055,'#eeb04a','eyes','brushed',5)
    # broda
    for k in range(5):
        for i in range(19): q=(i/18-.5)*2.7*(1-.10*k); o=np.array((math.sin(q)*(.150-.017*k),-math.cos(q)*(.135-.010*k)-.030,.845-.055*k)); spike(P,o,np.array((math.sin(q)*.30,-.30,-1.)),.17+.05*math.cos(q)+.02*rng.random(),.032,'head' if k<2 else 'sc1' if k<4 else 'sc2','#d8d2c4','#ffffff')
    for sg in(1,-1): tube(P,curve([(sg*.008,-.215,.868),(sg*.075,-.215,.850),(sg*.135,-.175,.868),(sg*.165,-.150,.905)],12),np.r_[np.linspace(.024,.026,6),np.linspace(.022,.004,6)],'#fbf8f0','head','fur',8)
    # czapka z atramentowa plama
    pts=curve([(0,-.005,1.00),(0,.0,1.08),(0,.03,1.20),(0,.08,1.33),(0,.17,1.44),(0,.28,1.44),(0,.35,1.36)],40); rad=np.interp(np.linspace(0,1,40),[0,.15,.4,.65,.85,1],[.186,.178,.130,.080,.045,.022])
    def cw(v): z=v[:,2]; y=v[:,1]; a=S(1.10,1.20,z); b=S(1.28,1.36,z)*S(.02,.08,y); e=S(.17,.25,y); return {'head':1-a,'cap1':a*(1-b),'cap2':b*(1-e),'cap3':b*e}
    def cc(v): c=np.tile(srgb('#3f6f8a'),(len(v),1)); c[np.sin(v[:,2]*60+v[:,1]*30)>.93]=srgb('#8fc0cf'); c[np.hypot(v[:,0]-.09,(v[:,2]-1.16)*1.2)<.036*(1+.25*np.sin(np.arctan2(v[:,2]-1.16,v[:,0]-.09)*5))]=srgb('#161626'); return c
    tube(P,pts,rad,cc,cw,'knit',34); P.sdf(torus((0,-.005,1.005),.180,.030,(1.02,.98)),.0125,'#2f5468','head','knit'); P.sphere((0,.365,1.335),(.042,.042,.042),'#e9b44c','cap3','fur',12)
    # kaftan, pas z kalamarzem, torba z ksiega
    ts=union([ell((0,-.01,.48),(.185,.170,.15)),ell((0,0,.62),(.165,.140,.14))],.06); P.sdf(ts,.014,lambda v:np.where((abs(v[:,0])<.014)[:,None]&(v[:,1]<0)[:,None],srgb('#3a2418'),np.where((v[:,2]<.375)[:,None],srgb('#e9b44c'),srgb('#7a4f8a'))),torso_w(D),'linen')
    tube(P,[(math.sin(q)*.192,-math.cos(q)*.178-.008,.455) for q in np.linspace(0,2*math.pi,34)],.019,'#4a2a1c','spine','leather',7); disc(P,np.array((0,-.198,.455)),.030,.010,'#eeb04a','spine','hammered')
    P.lathe([(0,0),(.040,0),(.046,.012),(.046,.060),(.030,.074),(.020,.078),(.020,.096),(.026,.100)],'#2a3a5a','spine','gloss',20,lambda p:p+np.array((-.135,-.165,.375))); P.lathe([(0,0),(.019,0)],'#0a0a14','spine','gloss',12,lambda p:p+np.array((-.135,-.165,.472)))
    def ksiega(c,sz,cl,bn): c=np.array(c,float); w_,h_,d_=sz; [P.add([c+np.array((x,y,z))*np.array((w_,d_,h_))*k for k in(1,) for x in(-.5,.5) for y in(yo,yo+.12) for z in(-.5,.5)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],cl,bn,'leather') for yo in(-.5,.38)]; P.add([c+np.array((x,y,z))*np.array((w_,d_,h_)) for x in(-.46,.46) for y in(-.40,.40) for z in(-.46,.46)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],'#efe2c0',bn,'planks'); [disc(P,c+np.array((sx*w_*.36,d_*.52,sz_*h_*.36)),.016,.007,'#eeb04a',bn,'hammered',seg=10) for sx in(1,-1) for sz_ in(1,-1)]
    ksiega((0,.215,.60),(.235,.300,.10),'#8a2f2c','cp1'); P.sphere((0,.272,.60),(.036,.012,.036),'#eeb04a','cp1','hammered',12); [tube(P,curve([(sg*.075,-.140,.70),(sg*.115,-.02,.755),(sg*.09,.155,.70)],12),.013,'#4a2a1c','chest','leather',6) for sg in(1,-1)]
    limbs(P,D,.044,lambda v:np.where((abs(abs(v[:,0])-.525)<.022)[:,None],srgb('#e9b44c'),srgb('#7a4f8a')),'#ecc09a',.056,'#5a4632',boot('#8a4b23','#3a2016',sz=(.066,.125,.050)),'linen','leather','knit')
    # gesie pioro
    O,yf=wframe(D); p=curve([(O[0],.20,O[2]),(O[0],-.10,O[2]),(O[0],-.55,O[2]+.02),(O[0],-.98,O[2]-.02)],30); tube(P,p[::-1],np.linspace(.013,.020,30),'#f3e9cf','weapon','gloss',10)
    tube(P,curve([(O[0],-.96,O[2]-.018),(O[0],-1.06,O[2]-.03),(O[0],-1.17,O[2]-.055)],8),np.linspace(.024,.002,8),'#c99a3a','weapon','brushed',8); P.sphere((O[0],-1.165,O[2]-.055),(.012,.020,.012),'#161626','weapon','gloss',7); weapon_wrap(P,yf,.020,-.05,.07,'#8a2f2c',7,mat='linen')
    for sg in(1,-1):   # choragiewka: przy dloni, za plecami piszacego
        G=[]
        for t in rows(26): y=-.16-.62*t; z0=.02*math.sin(t*2.2); w_=.135*math.sin(min(1,t*.92+.08)*math.pi)**.55; G.append([(O[0]+sg*(.010+w_*u*(1+.10*math.sin(t*31))),y-.13*u,O[2]+z0+.045*u*u) for u in rows(8)])
        G=np.array(G); c=mix(srgb('#ffffff'),srgb('#6f93ab'),np.broadcast_to(rows(8)[None,:]**1.6,(26,8))); c[::6]*=.86; sheet(P,G,c,'weapon','feather',.008)
    return R,P,D
