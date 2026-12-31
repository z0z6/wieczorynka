# Zestaw ciosow: wspolny generator + parametry kazdej postaci. Klatki przy 30 kl./s.
from anims import *
import anims
def polar(a,rho,z): q=math.radians(a); return (rho*math.cos(q),rho*math.sin(q),z)
def mirror(p):
    o=dict(p); m=lambda v:(v[0],-v[1],v[2])
    o['hr'],o['hl']=m(p['hl']),m(p['hr']); o['wd'],o['wd2']=m(p['wd2']),m(p['wd']); o['wu'],o['wu2']=m(p['wu2']),m(p['wu'])
    f=lambda v:(v[0],-v[1],v[2])+((-v[3],)+tuple(v[4:]) if len(v)>3 else ()); o['fr'],o['fl']=f(p['fl']),f(p['fr'])
    for k in('hrot','tors','head','root'): o[k]=(-p[k][0],p[k][1],-p[k][2])
    for k in('hip','rpos'): o[k]=(p[k][0],-p[k][1],p[k][2])
    return o
class Kit:
    def __init__(s,st,H,typ,tempo=1.,L=1.2,arc=1.,lean=1.,chain=False,reach=2.):
        s.st=st; s.H=H; s.C=(0,0,.92*H); s.typ=typ; s.t=tempo; s.L=L; s.arc=arc; s.lean=lean; s.ch=chain; s.R=reach; s.K={}; s.mv={}
    def T(s,*f): return [max(1,round(x*s.t)) for x in f]
    def two(s): return 1. if s.typ=='two' else s.st['grip']
    def free(s,k=0): H=s.H; return (.10*H-.3*H*k,-.42*H,.88*H) if s.typ!='dual' else s.st['hl']
    def put(s,n,ks,act,reach,arc,kind,**x):
        if s.ch: ks=[(k[0],{**k[1],**({'stf':.0} if i in(0,) else {})},*k[2:]) for i,k in enumerate(ks)]
        s.K[n]=keys(s.st,s.C,ks); s.mv[n]=dict(act=act,reach=round(reach,2),arc=arc,kind=kind,**x)
    def slash(s,n,a0,a1,z=.98,T=(6,3,3,12),frm=None,adv=.10,drop=.0,zz=0.,reach=1.,arc=76,**x):
        H=s.H;w,h1,h2,r=s.T(*T); sg=1 if a0>a1 else -1; rho=.50*H; am=(a0+a1)/2; tw=lambda a:-a*.78; two=s.two(); lag=28*sg
        th=lambda a,l,up:dict(hr=polar(a*.92,rho*(.80 if abs(a)>60 else 1.),(z+up)*H),**theta(a+l,up*.9),stf=.8)
        A=dict(th(a0*s.arc,lag,zz),tors=(tw(a0),2,0),hrot=(tw(a0)*.5,0,0),hip=(-.04*H,0,-.06*H-drop*.6),head=(4,4,0),sq=.97,grip=two,hl=s.free(.4))
        Bm=dict(th(am,-lag*.1,0),tors=(tw(am),10*s.lean,0),hrot=(tw(am)*.5,4,0),hip=(adv*H,0,-.08*H-drop),fr=(.22*H,.06*H,0,0),sq=1.02,hl=s.free(1))
        E=dict(th(a1*s.arc,-lag,-zz),tors=(tw(a1),9*s.lean,0),hrot=(tw(a1)*.5,4,0),hip=(adv*1.2*H,0,-.08*H-drop),hl=s.free(1.2),sq=.98)
        s.put(n,[(0,frm or {}),(w,A,'o'),(w+h1,Bm,'i'),(w+h1+h2,E,'o'),(w+h1+h2+3,{}),(w+h1+h2+3+r,dict(S=1))],[w+h1-2,w+h1+h2],s.R*reach,arc,'h',**x)
    def smash(s,n,p0=122,p1=-20,T=(9,4,5,12),jump=0,frm=None,adv=.15,reach=1.04,arc=16,r=0,**x):
        H=s.H;w,h1,h2,rr=s.T(*T); two=s.two()
        s.put(n,[(0,frm or {}),(w,dict(hr=(-.02*H,(.16+r)*H,1.36*H),**phi(p0),tors=(8,-12,0),hrot=(4,-4,0),head=(2,-2,0),hip=(-.04*H,0,0),rpos=(0,0,jump*H),sq=1.08,stf=.6,grip=two,hl=s.free(.8),fr=(.12*H,.06*H,.08*H+0,0,-15)),'o'),
          (w+h1-1,dict(hr=(.40*H,.08*H,1.14*H),**phi(35),tors=(8,8,0),sq=1.),'i'),(w+h1+1,dict(hr=(.48*H,.05*H,.66*H),**phi(p1),tors=(10,30*s.lean,0),hrot=(6,8,0),head=(0,12,0),hip=(adv*H,0,-.15*H),rpos=(0,0,0),fr=(.36*H,.06*H,0,0),sq=.89,hl=s.free(1.1),stf=.8),'o'),(w+h1+h2+2,{}),(w+h1+h2+2+rr,dict(S=1))],[w+h1-1,w+h1+3],s.R*reach,arc,'v',**x)
    def upper(s,n,T=(6,4,4,13),frm=None,reach=.92,arc=24,**x):
        H=s.H;w,h1,h2,r=s.T(*T); two=s.two()
        s.put(n,[(0,frm or {}),(w,dict(hr=(.12*H,.30*H,.55*H),**phi(-62),tors=(-20,24,0),hrot=(-10,8,0),hip=(-.02*H,0,-.17*H),head=(4,0,0),sq=.9,stf=.5,grip=two,hl=s.free(.4)),'o'),(w+h1,dict(hr=(.50*H,.08*H,.95*H),**phi(15),tors=(16,4,0),hip=(.12*H,0,-.05*H),fr=(.30*H,.06*H,0,0),sq=1.02,stf=.8),'i'),(w+h1+h2,dict(hr=(.22*H,-.02*H,1.50*H),**phi(96),tors=(34,-16,0),hrot=(20,-6,0),head=(0,-12,0),hip=(.14*H,0,.03*H),sq=1.10,hl=s.free(1.3)),'o'),(w+h1+h2+4,{}),(w+h1+h2+4+r,dict(S=1))],[w+h1-2,w+h1+3],s.R*reach,arc,'v',pop=1,**x)
    def thrust(s,n,z=.95,T=(6,3,5,12),frm=None,reach=1.2,adv=.25,arc=13,**x):
        H=s.H;w,h1,h2,r=s.T(*T); two=s.two()
        s.put(n,[(0,frm or {}),(w,dict(hr=(-.02*H,.32*H,z*H),wd=(1,-.10,.03),wu=(0,0,1),tors=(-22,2,0),hrot=(-10,2,0),hip=(-.07*H,0,-.08*H),fr=(.12*H,.06*H,.05*H,0,-20),sq=.98,stf=1.,grip=two,hl=s.free(-.2)),'o'),(w+h1,dict(hr=(.74*H,.04*H,z*H),wd=(1,0,.0),tors=(62,12,0),hrot=(46,6,0),hip=(adv*H,0,-.16*H),fr=(.54*H,.06*H,0,0),fl=(-.24*H,-.10*H,0,60,15),hl=s.free(1.4),head=(4,-4,0)),'i'),(w+h1+h2,{}),(w+h1+h2+r,dict(S=1))],[w+h1-1,w+h1+3],s.R*reach,arc,'v',**x)
    def spin(s,n,T=(7,12,4,12),turns=1,z=.95,reach=1.,dirn=1,**x):
        H=s.H;w,h1,h2,r=s.T(*T); two=s.two(); A=dict(hr=polar(70,.42*H,z*H),**theta(108,.05),tors=(-60,4,0),hrot=(-36,2,0),sq=.94,hip=(0,0,-.12*H),stf=.6,grip=two); sp=dict(hr=polar(18,.52*H,z*H),**theta(18,0),tors=(-10,6,0),hrot=(-5,2,0),fr=(-.10*H,.16*H,0,-10),fl=(.12*H,-.16*H,0,10),hip=(0,0,-.09*H),sq=1.,hl=s.free(1.2))
        ks=[(0,{}),(w,A,'o')]+[(w+round(h1*q),{**sp,'root':(360*turns*q,0,0)},'l') for q in np.linspace(.2,1,1+4*turns)]+[(w+h1+h2,dict(tors=(40,8,0),hr=polar(-30,.45*H,z*H),**theta(-78,0)),'o'),(w+h1+h2+r,dict(S=1,root=(360*turns,0,0)))]
        s.put(n,ks,[w+1,w+h1],s.R*reach,180,'h',**x)
    def kicks(s):
        H=s.H; arm=dict(hr=(.02*H,.40*H,.95*H),wd=(.2,1,.5),grip=0. if s.typ!='two' else s.st['grip'],hl=s.free(.3),stf=.2)
        s.put('k',[(0,{}),(4,dict(fl=(.10*H,-.03*H,.30*H,0,30),tors=(16,-4,0),hrot=(10,0,0),**arm),'o'),(7,dict(fl=(.52*H,0,.46*H,0,-65),hrot=(-15,-16,0),tors=(-10,-20,0),hip=(.10*H,0,-.01),head=(6,8,0)),'o'),(11,{}),(19,dict(S=1))],[6,9],1.05+.22*H,34,'k')
        s.put('k2',[(0,{}),(5,dict(hip=(0,0,-.24*H),fr=(.02*H,.05*H,0,0),fl=(-.12*H,-.32*H,.03*H,-60),tors=(-26,26,0),hrot=(-24,10,0),sq=.94,**arm),'o'),(9,dict(fl=(.50*H,-.06*H,.05*H,-10),tors=(16,26,0),hrot=(12,10,0)),'i'),(12,dict(fl=(.34*H,.32*H,.05*H,30),tors=(36,22,0),hrot=(30,10,0)),'o'),(15,{}),(26,dict(S=1))],[7,12],1.15+.25*H,62,'k',low=1,trip=1)
        s.put('fk',[(0,{}),(5,dict(hip=(-.04*H,0,-.20*H),tors=(0,24,0),sq=.9,**arm),'o'),(10,dict(rpos=(0,0,.36*H),hip=(.05*H,0,0),fl=(.20*H,-.04*H,.30*H,0,20),fr=(-.18*H,.08*H,.22*H,0,45),tors=(0,-6,0),sq=1.06),'o'),(13,dict(fl=(.60*H,0,.50*H,0,-70),hrot=(-20,-26,0),tors=(-14,-26,0),head=(4,10,0)),'o'),(17,{}),(21,dict(rpos=(0,0,0),fl=(.24*H,-.10*H,0,0,0),fr=(-.18*H,.12*H,0,0,0),tors=(0,18,0),hrot=(0,4,0),hip=(.04*H,0,-.16*H),sq=.9),'i'),(30,dict(S=1))],[11,18],1.35+.3*H,30,'k',adv=1.7)
    def body(s):
        H=s.H; st=s.st; two=s.two(); fr=tuple(st['fr'])+(0,)*(5-len(st['fr'])); fl=tuple(st['fl'])+(0,)*(5-len(st['fl'])); k=s.K
        k['throw']=keys(st,s.C,[(0,{}),(5,dict(hl=(.50*H,-.12*H,.92*H),tors=(-14,12,0),hrot=(-10,4,0),hip=(.14*H,0,-.06*H),fr=(.30*H,.08*H,0,0),grip=0.,hr=(.10*H,.42*H,.70*H),wd=(.2,.7,-.5)),'o'),(9,{}),(14,dict(hl=(.18*H,-.18*H,1.42*H),tors=(-40,-20,0),hrot=(-24,-8,0),hip=(-.06*H,0,.0),sq=1.08,head=(-8,-10,0)),'o'),(18,dict(hl=(.42*H,-.05*H,.40*H),tors=(26,40,0),hrot=(14,12,0),hip=(.08*H,0,-.16*H),sq=.9,head=(0,14,0)),'i'),(24,{}),(34,dict(S=1))]); s.mv['throw']=dict(act=[5,8],reach=1.0+.2*H,arc=40,kind='t')
        k['cast']=keys(st,s.C,[(0,{}),(7,dict(hl=(-.10*H,-.30*H,1.02*H),tors=(-34,-6,0),hrot=(-14,0,0),hip=(-.08*H,0,-.05*H),sq=1.03,grip=0.,hr=(.24*H,.30*H,1.12*H),wd=(.25,.2,1),wu=(1,0,0),stf=.3),'o'),(11,dict(hl=(.60*H,-.06*H,1.0*H),tors=(-50,12,0),hrot=(-30,4,0),hip=(.14*H,0,-.10*H),fl=(.30*H,-.10*H,0,0),fr=(-.16*H,.12*H,0,-30),hr=(-.16*H,.40*H,.92*H),wd=(-.4,1,.3)),'i'),(19,{}),(29,dict(S=1))]); s.mv['cast']=dict(act=[11,11],reach=0,arc=0,kind='x')
        k['slam']=keys(st,s.C,[(0,{}),(10,dict(hr=(.05*H,.16*H,1.46*H),wd=(-.1,0,1),wu=(1,0,0),hl=(.05*H,-.16*H,1.46*H),grip=two,tors=(0,-14,0),hrot=(0,-4,0),head=(0,-14,0),rpos=(0,0,.14*H),sq=1.1,stf=.2),'o'),(14,dict(hr=(.42*H,.12*H,.48*H),wd=(.3,.2,-1),hl=(.40*H,-.14*H,.40*H),tors=(0,46,0),hrot=(0,12,0),head=(0,14,0),hip=(.02*H,0,-.24*H),rpos=(0,0,0),sq=.84,fr=(.10*H,.22*H,0,-20),fl=(.10*H,-.22*H,0,20)),'i'),(24,{}),(36,dict(S=1))]); s.mv['slam']=dict(act=[14,14],reach=0,arc=0,kind='x')
        k['leap']=keys(st,s.C,[(0,{}),(5,dict(hip=(-.04*H,0,-.26*H),tors=(0,34,0),sq=.84,hr=(-.1*H,.35*H,.7*H),wd=(-.5,.4,-.5),grip=two),'o'),(13,dict(rpos=(0,0,.95*H),hip=(0,0,0),tors=(0,-14,0),head=(0,16,0),sq=1.10,hr=(0,.18*H,1.46*H),**phi(125),fr=(.02*H,.12*H,.28*H,0,30),fl=(.10*H,-.12*H,.24*H,0,30),stf=.4),'o'),(20,dict(rpos=(0,0,.16*H),hr=(.40*H,.08*H,1.15*H),**phi(40),tors=(0,20,0)),'i'),(22,dict(rpos=(0,0,0),hr=(.46*H,.05*H,.60*H),**phi(-30),tors=(0,40,0),hrot=(0,10,0),hip=(.10*H,0,-.24*H),sq=.82,fr=(.26*H,.14*H,0,0),fl=(-.10*H,-.16*H,0,20),stf=.8),'l'),(31,{}),(42,dict(S=1))]); s.mv['leap']=dict(act=[20,24],reach=1.7+.2*H,arc=180,kind='g')
        k['dash']=keys(st,s.C,[(0,{}),(6,dict(hr=(-.10*H,.36*H,.98*H),**theta(118,0),tors=(-46,16,0),hrot=(-26,6,0),hip=(-.06*H,0,-.20*H),sq=.9,grip=two,stf=.5),'o'),(9,dict(hr=(.55*H,.16*H,.92*H),**theta(40),tors=(4,30,0),hrot=(0,12,0),hip=(.12*H,0,-.20*H),fr=(.42*H,.08*H,.04*H,0,0),fl=(-.40*H,-.10*H,.06*H,20,40),stf=1.),'i'),(15,dict(hr=(.30*H,-.30*H,.95*H),**theta(-95),tors=(66,24,0),hrot=(34,10,0))),(20,{}),(31,dict(S=1))]); s.mv['dash']=dict(act=[8,16],reach=1.75,arc=60,kind='h')
        roll=lambda sg:keys(st,s.C,[(0,{}),(4,dict(hip=(0,.10*H*sg,-.16*H),hrot=(st['hrot'][0]*.4,4,-14*sg),tors=(st['tors'][0]*.4,16,-26*sg),sq=.92,fr=(.10*H,.14*H,.0,0),fl=(-.06*H,-.14*H,0,0)),'o'),(9,dict(hip=(0,.06*H*sg,-.05*H),tors=(st['tors'][0]*.6,10,-16*sg),hrot=(st['hrot'][0]*.6,2,-6*sg),fr=(.14*H,(.10+.12*(sg>0))*H,.06*H,0),fl=(-.10*H,(-.10-.12*(sg<0))*H,.06*H,0),sq=1.04)),(16,dict(S=1))])
        k['dodR']=roll(1); k['dodL']=roll(-1)
        k['dodB']=keys(st,s.C,[(0,{}),(3,dict(hip=(.02*H,0,-.16*H),tors=(st['tors'][0],20,0),sq=.92),'o'),(8,dict(rpos=(0,0,.20*H),hip=(-.06*H,0,0),tors=(st['tors'][0],-16,0),head=(0,8,0),fr=(.22*H,.08*H,.12*H,0,-20),fl=(.02*H,-.10*H,.10*H,0,-10),sq=1.05),'o'),(13,dict(rpos=(0,0,0),hip=(-.02*H,0,-.15*H),tors=(st['tors'][0],16,0),fr=fr,fl=fl,sq=.93),'i'),(18,dict(S=1))])
        # wersja „mordobicie”: nizsza, szersza postawa, zywszy balans
        d=dict(st); d['hip']=(st['hip'][0],0,st['hip'][2]-.055*H); d['tors']=(st['tors'][0]*1.12,st['tors'][1]+9,0); d['head']=(st['head'][0],st['head'][1]-2,0); w=lambda f:(f[0]*1.35,f[1]*1.25)+tuple(f[2:]); d['fr']=w(fr); d['fl']=w(fl)
        c=common_clips(d,H,s.C,.2); T=2*math.pi
        k['idle_m']=(lambda f:{**d,'hip':(d['hip'][0]+.02*H*math.sin(f/22*T),0,d['hip'][2]-.022*H*(1-math.cos(f/11*T))/2),'tors':(d['tors'][0]+3*math.sin(f/22*T),d['tors'][1]+2*math.sin(f/11*T),0),'hr':(d['hr'][0]+.02*H*math.sin(f/22*T),d['hr'][1],d['hr'][2]+.02*H*math.sin(f/11*T+.5))},22)
        k['walk_m']=c['walk']; k['run_m']=c['run']
def extend(name,R,st,K,mv,typ,H,L,reach,tempo=1.,**o):
    """uzupelnia recznie zrobione klipy brakujacymi z generatora"""
    kit=Kit(st,H,typ,tempo,L,reach=reach,**o); kit.kicks(); kit.body(); return kit
def base(st,H,lie): return common_clips(st,H,(0,0,.92*H),lie)
def guard_of(st,H,C,g):
    K={}; hz=g.get('hip',(-.04*H,0,-.10*H)); g={**g,'hip':hz}
    K['guard']=(lambda f:{**st,**g,'hip':(hz[0],hz[1],hz[2]-.008*H*math.sin(f/24*6.283))},24)
    K['block']=keys({**st,**g},C,[(0,{}),(3,dict(hip=(hz[0]-.11*H,0,hz[2]-.03*H),tors=(g['tors'][0]+3,g['tors'][1]-15,0),eye=.15,sq=.94),'o'),(12,{**g,'sq':1.})])
    K['parry']=keys(st,C,[(0,g),(4,dict(hr=(.46*H,-.10*H,1.06*H),wd=(.4,-.7,.9),tors=(g['tors'][0]+30,4,0),hip=(.08*H,0,-.08*H),eye=1.,hl=(.42*H,-.2*H,1.02*H)),'o'),(9,{}),(18,dict(S=1))]); return K
def win(st,H,C,v):
    up=dict(tors=(0,-6,0),hrot=(0,0,0),hip=(0,0,0),head=(0,-8,0),fr=(.04*H,.11*H,0,-18),fl=(-.02*H,-.11*H,0,18),eye=1.)
    if v=='spin': ks=[(0,{}),(8,dict(tors=(-30,10,0),sq=.92,hip=(0,0,-.1*H)),'o'),(24,{**up,'root':(720,0,0),'hr':(.10*H,.34*H,1.36*H),'wd':(0,.3,1),'wu':(1,0,0),'hl':(.05*H,-.36*H,1.30*H),'grip':0.},'o'),(44,dict(sq=1.03)),(60,dict(tors=(0,30,0),head=(0,20,0),hr=(.2*H,.4*H,.7*H),wd=(.4,.8,-.3),hl=(.2*H,-.1*H,.8*H))),(90,dict(tors=(0,-4,0),head=(0,-6,0)))]
    elif v=='boast': ks=[(0,{}),(12,{**up,'hr':(.06*H,.40*H,.62*H),'wd':(.2,.35,-1),'grip':0.,'hl':(.18*H,-.30*H,.70*H)},'o'),(26,dict(tors=(0,-18,0),head=(0,-26,0),sq=1.08,eye=.1)),(40,dict(sq=.96,tors=(0,-10,0),head=(0,-14,0))),(54,dict(sq=1.08,tors=(0,-20,0),head=(0,-28,0))),(70,dict(sq=1.,tors=(0,0,0),head=(0,0,0),eye=1.)),(90,{})]
    else: ks=[(0,{}),(12,{**up,'hr':(.24*H,.26*H,1.10*H),'wd':(.1,.1,1),'wu':(1,0,0),'grip':0.,'hl':(.06*H,-.30*H,.74*H)},'b'),(30,dict(tors=(0,34,0),head=(0,22,0),hl=(.24*H,.02*H,.84*H),eye=.12)),(48,{}),(62,dict(tors=(0,-8,0),head=(0,-10,0),hr=(.10*H,.30*H,1.36*H),eye=1.),'b'),(90,{})]
    return {'win':keys(st,C,ks)}
def superseq(kit,steps,fin):
    """seria szybkich ciec, na koncu finisz"""
    H=kit.H; two=kit.two(); ks=[(0,{}),(8,dict(hr=(.20*H,.12*H,1.18*H),wd=(0,.05,1),wu=(1,0,0),tors=(10,-6,0),hrot=(6,0,0),head=(0,-8,0),hip=(0,0,0),sq=1.05,stf=.3,grip=two,hl=(.12*H,-.2*H,1.1*H)),'o'),(18,{})]; f=18; root=0
    for t,a,z in steps:
        if t=='s': ks+=[(f+2,dict(hr=polar(a*.9,.44*H,z*H),**theta(a*1.3,.05),tors=(-a*.8,8,0),stf=.8,root=(root,0,0),hip=(.06*H,0,-.08*H)),'o'),(f+5,dict(hr=polar(-a*.6,.52*H,z*H),**theta(-a*1.1,-.03),tors=(a*.6,10,0),hip=(.15*H,0,-.10*H)),'i')]; f+=5
        elif t=='t': ks+=[(f+2,dict(hr=(.05*H,.30*H,.95*H),wd=(1,-.05,(z-.95)*.5),wu=(0,0,1),tors=(-10,4,0),hip=(0,0,-.08*H),stf=1.,root=(root,0,0)),'o'),(f+4,dict(hr=(.72*H,a/300*H,z*H),wd=(1,a/400,(z-.95)*.8),tors=(56,10,0),hip=(.17*H,0,-.12*H),fr=(.40*H,.06*H,0,0)),'i')]; f+=4
        elif t=='o': root+=360; ks+=[(f+1,dict(hr=polar(20,.52*H,z*H),**theta(20),tors=(-10,6,0),stf=1.)),(f+8,dict(root=(root,0,0),fr=(-.10*H,.16*H,0,-10),fl=(.12*H,-.16*H,0,10)),'l')]; f+=8
    e=f
    if fin=='smash': ks+=[(f+7,dict(hr=(-.03*H,.14*H,1.46*H),**phi(126),tors=(0,-16,0),hip=(0,0,.04*H),rpos=(0,0,.45*H),sq=1.12,fr=(-.05*H,.14*H,.12*H,0,30),fl=(.1*H,-.14*H,.14*H,0,30)),'o'),(f+11,dict(rpos=(0,0,0),hr=(.48*H,.05*H,.60*H),**phi(-24),tors=(6,38,0),hrot=(4,10,0),hip=(.14*H,0,-.20*H),sq=.82,fr=(.30*H,.10*H,0,0),fl=(-.16*H,-.12*H,0,20)),'i'),(f+22,{}),(f+34,dict(S=1,root=(root,0,0)))]; e=f+12
    elif fin=='thrust': ks+=[(f+7,dict(hr=(-.08*H,.32*H,1.0*H),wd=(1,-.1,.02),wu=(0,0,1),tors=(-34,0,0),hip=(-.10*H,0,-.12*H),sq=.95),'o'),(f+10,dict(hr=(.78*H,.04*H,.95*H),wd=(1,0,0),tors=(66,12,0),hrot=(48,6,0),hip=(.27*H,0,-.17*H),fr=(.56*H,.06*H,0,0),fl=(-.24*H,-.10*H,0,60,15)),'i'),(f+22,{}),(f+33,dict(S=1,root=(root,0,0)))]; e=f+12
    else: ks+=[(f+6,dict(hr=(.10*H,.32*H,.50*H),**phi(-65),tors=(-24,28,0),hip=(0,0,-.22*H),sq=.86),'o'),(f+10,dict(hr=(.20*H,0,1.52*H),**phi(98),tors=(36,-20,0),head=(0,-14,0),hip=(.10*H,0,.05*H),rpos=(0,0,.30*H),sq=1.12),'i'),(f+16,{}),(f+22,dict(rpos=(0,0,0))),(f+33,dict(S=1,root=(root,0,0)))]; e=f+12
    kit.K['super']=keys(kit.st,kit.C,ks); kit.mv['super']=dict(act=[19,e],reach=kit.R*1.18,arc=50 if fin=='thrust' else 180,kind='s',last=e-3)
def finish(kit,base_,g,wv):
    K=base_; K.update(guard_of(kit.st,kit.H,kit.C,g)); K.update(win(kit.st,kit.H,kit.C,wv)); K.update(kit.K); 
    K['guard_m']=K['guard']; return kit.st,K,kit.mv
def reg(D): return D['sh']/.95
def naparstek(D):
    st,K,mv=anims.naparstek(); k=extend('n',None,st,K,mv,'one',1.,1.42,1.95,.9); k.slash('b2',-60,70,1.0,(5,3,3,12)); k.upper('bb',(5,3,4,12)); k.thrust('fa',.95,(5,3,4,12),reach=1.25); k.smash('fb',jump=.34,T=(9,4,5,12),adv=.2); k.slash('ba',70,-60,.62,(5,3,3,12),drop=.14,low=1); k.spin('sa',(4,9,3,10))
    x=dict(k.K); x.update({n:K[n] for n in K if n not in('k',)}); m=dict(k.mv); m.update({n:v for n,v in mv.items() if n!='k'}); m['super']['last']=52; x['guard_m']=x['guard']; return st,x,m
def piernat(D):
    st,K,mv=anims.piernat(); k=extend('p',None,st,K,mv,'two',1.3,1.5,2.2,1.25); k.smash('b2',118,-30,(7,4,5,13)); k.upper('bb',(8,4,4,14)); k.thrust('fa',.95,(7,3,4,14),reach=1.08); k.smash('fb',jump=.40,T=(10,4,6,14),adv=.24); k.slash('ba',80,-70,.60,(8,4,4,13),drop=.16,low=1); k.spin('sa',(5,9,4,12))
    x=dict(k.K); x.update({n:K[n] for n in K if n!='k'}); x['k']=K['k']; m=dict(k.mv); m.update(mv); m['super']['last']=50; x['guard_m']=x['guard']; return st,x,m
def chochla(D):
    H=reg(D); st={**DEF,'hip':(0,0,-.10*H),'hrot':(-24,3,0),'tors':(-30,10,0),'head':(-4,2,0),'hr':(.10*H,.36*H,.96*H),'wd':(.35,.15,1),'wu':(-1,0,.35),'hl':(.40*H,-.12*H,.92*H),'wd2':(1,-.2,.05),'wu2':(0,0,1),'fr':(-.18*H,.14*H,0,-45),'fl':(.20*H,-.13*H,0,-5)}
    k=Kit(st,H,'one',.95,1.1,reach=1.75); k.free=lambda q=0:(.30*H,-.26*H,.92*H); k.slash('a1',78,-50,1.0); k.slash('a2',-60,72,.95,(5,3,3,12)); k.smash('a3',124,-24,(6,4,5,13),jump=.42,adv=.2); k.smash('b1'); k.upper('b2',(5,4,4,12)); k.upper('bb',(6,3,5,13)); k.thrust('fa',.9,(5,3,5,12),reach=1.12,adv=.2); k.smash('fb',jump=.62,T=(9,5,5,13),adv=.26); k.slash('ba',74,-60,.55,(5,3,3,12),drop=.14,low=1); k.spin('sa',(4,9,3,11)); k.kicks(); k.body(); superseq(k,[('s',70,1.0),('s',-70,.8),('s',60,1.1),('o',0,.95),('s',-60,.9)],'smash')
    return finish(k,base(st,H,.20),dict(hr=(.0,.36*H,.80*H),wd=(-.2,.2,1),wu=(-1,0,0),hl=(.46*H,.02*H,.92*H),wd2=(1,.05,.05),tors=(-44,12,0),hrot=(-30,3,0),head=(0,10,0),eye=.75,hip=(-.03*H,0,-.15*H)),'boast')
def klemens(D):
    H=reg(D); st={**DEF,'hip':(0,0,-.03*H),'hrot':(30,1,0),'tors':(42,2,0),'head':(4,-2,0),'hr':(.44*H,.10*H,.86*H),'wd':(1,-.05,.02),'wu':(0,0,1),'hl':(-.22*H,-.18*H,.78*H),'fr':(.18*H,.04*H,0,-5),'fl':(-.17*H,-.08*H,0,60)}
    k=Kit(st,H,'one',.95,1.46,reach=2.05); k.thrust('a1',1.0,(5,3,3,10),reach=1.08,arc=20); k.mv['a1']['kind']='h'; k.slash('a2',62,-58,1.05,(5,3,3,12)); k.thrust('a3',.98,(6,3,5,13),reach=1.25,adv=.28); k.smash('b1',118,-14); k.upper('b2',(5,4,4,12)); k.upper('bb',(5,4,4,13)); k.thrust('fa',.72,(5,3,5,12),reach=1.2); k.smash('fb',jump=.70,T=(9,6,5,12),adv=.24); k.slash('ba',-60,66,.70,(5,3,3,12),drop=.10,low=1); k.spin('sa',(4,9,3,10)); k.kicks(); k.body(); superseq(k,[('t',20,1.1),('t',-20,.8),('t',10,.95),('o',0,1.05),('t',-10,1.1),('t',20,.75)],'thrust')
    return finish(k,base(st,H,.17),dict(hr=(.40*H,.10*H,.70*H),wd=(.15,-.25,1),wu=(1,0,0),tors=(24,6,0),hrot=(18,2,0),head=(4,8,0),eye=.7,hl=(.20*H,-.18*H,.9*H)),'bow')
def walenty(D):
    H=reg(D); st={**DEF,'hip':(0,0,-.05*H),'hrot':(-20,2,0),'tors':(-26,4,0),'head':(-2,-2,0),'hr':(.18*H,.34*H,1.08*H),'wd':(.45,.35,1),'wu':(0,1,0),'hl':(.36*H,-.18*H,.92*H),'fr':(-.17*H,.13*H,0,-40),'fl':(.19*H,-.11*H,0,-5)}
    k=Kit(st,H,'one',1.12,1.2,arc=1.12,chain=True,reach=2.05); k.slash('a1',84,-56,1.02,(7,3,4,12),arc=95); k.slash('a2',-66,80,.98,(6,3,4,12),arc=95); k.spin('a3',(6,12,4,13)); k.smash('b1',126,-20,(9,4,5,13)); k.smash('b2',120,-28,(7,4,5,13)); k.upper('bb',(6,4,5,13)); k.smash('fb',jump=.5,T=(10,5,5,14),adv=.24); k.slash('fa',90,-70,.95,(8,4,4,13),adv=.24,arc=110); k.slash('ba',84,-64,.50,(6,4,4,13),drop=.14,low=1,arc=100); k.spin('sa',(4,10,3,11)); k.kicks(); k.body(); superseq(k,[('s',80,1.05),('s',-80,.9),('o',0,.95),('o',0,1.05)],'smash')
    return finish(k,base(st,H,.19),dict(hr=(.34*H,.18*H,1.10*H),wd=(-.1,-1,.2),wu=(1,0,0),hl=(.34*H,-.20*H,.98*H),tors=(-10,10,0),hrot=(-10,3,0),head=(0,10,0),eye=.7),'boast')
def kolatek(D):
    H=reg(D); st={**DEF,'hip':(0,0,-.08*H),'hrot':(-14,4,0),'tors':(-18,12,0),'head':(-2,-2,0),'hr':(.26*H,.30*H,.96*H),'wd':(.5,-.1,1),'wu':(-1,0,.5),'hl':(.36*H,-.24*H,.98*H),'wd2':(.5,.1,1),'wu2':(-1,0,.5),'fr':(-.14*H,.15*H,0,-30),'fl':(.16*H,-.14*H,0,5)}
    k=Kit(st,H,'dual',.82,.6,reach=1.5); k.slash('a1',76,-40,1.0,(5,3,3,10)); stm=mirror(st)
    def left(n,fn,**x):   # ten sam cios lewa reka
        q=Kit(stm,H,'dual',k.t,.6,reach=1.5); fn(q); at,N=q.K['t']; k.K[n]=(lambda f,at=at:mirror(at(f)),N); k.mv[n]={**q.mv['t'],**x}
    left('a2',lambda q:q.slash('t',76,-40,.92,(4,3,3,10))); k.smash('a3',124,-30,(5,4,5,12),jump=.25); k.smash('b1',120,-26,(8,4,4,12)); left('b2',lambda q:q.smash('t',120,-26,(6,4,4,12))); k.upper('bb',(5,3,4,12)); left('fa',lambda q:q.slash('t',84,-50,1.0,(5,3,3,11),adv=.26)); k.smash('fb',jump=.45,T=(8,5,5,12),adv=.26); k.slash('ba',80,-50,.52,(5,3,3,11),drop=.12,low=1); k.spin('sa',(4,8,3,10)); k.kicks(); k.body(); superseq(k,[('s',70,1.0),('s',-60,.8),('s',70,1.1),('s',-60,.9),('s',70,.8),('s',-60,1.05)],'smash')
    return finish(k,base(st,H,.24),dict(hr=(.36*H,-.02*H,1.06*H),wd=(.15,-1,.55),wu=(-1,0,0),hl=(.40*H,.0,.88*H),wd2=(.15,1,.55),wu2=(-1,0,0),tors=(-6,14,0),hrot=(-6,4,0),head=(0,10,0),eye=.7,hip=(-.03*H,0,-.13*H)),'boast')
def szpulka(D):
    H=reg(D); st={**DEF,'hip':(0,0,-.10*H),'hrot':(26,4,0),'tors':(34,12,0),'head':(4,-4,0),'hr':(.36*H,.20*H,.98*H),'wd':(.9,.1,.5),'wu':(0,0,1),'hl':(.12*H,-.30*H,.92*H),'fr':(.18*H,.08*H,0,-5),'fl':(-.18*H,-.10*H,0,50)}
    k=Kit(st,H,'one',.84,1.15,arc=1.05,chain=True,lean=1.2,reach=2.25); k.thrust('a1',.95,(5,3,3,9),reach=1.05,arc=22); k.mv['a1']['kind']='h'; k.slash('a2',74,-60,.95,(5,3,3,10),arc=90); k.spin('a3',(4,10,3,11)); k.smash('b1',120,-18,(7,4,4,11)); k.smash('b2',118,-26,(6,4,4,11)); k.upper('bb',(5,4,4,11)); k.thrust('fa',.98,(5,3,4,11),reach=1.3,adv=.2); k.smash('fb',jump=.75,T=(8,6,4,11),adv=.26); k.slash('ba',76,-64,.42,(5,3,3,11),drop=.14,low=1,arc=95); k.spin('sa',(3,8,3,9)); k.kicks(); k.body(); superseq(k,[('t',15,1.1),('s',70,.95),('o',0,.8),('s',-70,1.05),('o',0,1.1)],'upper')
    return finish(k,base(st,H,.18),dict(hr=(.34*H,.14*H,1.10*H),wd=(0,-1,.1),wu=(1,0,0),hl=(.34*H,-.20*H,.84*H),tors=(10,16,0),hrot=(8,5,0),head=(0,8,0),eye=.7,hip=(-.03*H,0,-.16*H)),'spin')
def firanka(D):
    H=reg(D); st={**DEF,'hip':(0,0,.0),'hrot':(26,0,0),'tors':(32,2,0),'head':(2,-2,0),'hr':(.30*H,.18*H,.86*H),'wd':(.75,-.25,.70),'wu':(-.6,.3,.7),'hl':(.4*H,0,1.*H),'grip':1.,'fr':(.12*H,.06*H,.02*H,-5,18),'fl':(-.13*H,-.07*H,.02*H,50,18)}
    k=Kit(st,H,'two',.95,1.32,reach=1.95); k.slash('a1',80,-60,1.02); k.slash('a2',-70,80,.95,(5,3,3,11)); k.spin('a3',(5,10,3,12)); k.smash('b1',122,-16,(8,4,4,12)); k.upper('b2',(5,4,4,12)); k.upper('bb',(5,4,5,12)); k.thrust('fa',.98,(5,3,4,12),reach=1.18); k.smash('fb',jump=.75,T=(9,6,5,12),adv=.24); k.slash('ba',-70,76,.60,(5,3,3,12),drop=.10,low=1); k.spin('sa',(4,8,3,10)); k.kicks(); k.body(); superseq(k,[('s',74,1.05),('s',-74,.85),('o',0,1.0),('o',0,.85),('s',70,1.1)],'upper')
    return finish(k,base(st,H,.16),dict(hr=(.32*H,.10*H,.70*H),wd=(.10,-.30,1),wu=(-1,0,.1),tors=(16,6,0),hrot=(12,1,0),head=(2,8,0),eye=.7),'spin')
def slomislaw(D):
    H=reg(D); st={**DEF,'hip':(0,0,-.05*H),'hrot':(-28,3,0),'tors':(-36,12,4),'head':(-8,2,-10),'hr':(.06*H,.30*H,.76*H),'wd':(1,-.35,.32),'wu':(-.3,0,1),'hl':(.4*H,-.1*H,.9*H),'grip':1.,'fr':(-.20*H,.13*H,0,-45),'fl':(.20*H,-.10*H,0,0)}
    k=Kit(st,H,'two',1.18,1.56,reach=2.45); k.thrust('a1',.90,(6,3,4,12),reach=1.02,arc=20); k.mv['a1']['kind']='h'; k.slash('a2',80,-62,.95,(7,4,4,12)); k.thrust('a3',.95,(6,3,5,13),reach=1.12,adv=.26); k.smash('b1',124,-14,(10,4,5,13)); k.upper('b2',(7,4,4,13)); k.upper('bb',(7,4,5,14)); k.thrust('fa',.62,(6,3,5,13),reach=1.1); k.smash('fb',jump=.35,T=(11,4,6,14),adv=.26); k.slash('ba',84,-70,.40,(8,4,4,13),drop=.16,low=1); k.spin('sa',(5,10,4,12)); k.kicks(); k.body(); superseq(k,[('t',10,1.0),('t',-10,.75),('s',76,.95),('s',-76,1.05),('t',0,.9)],'smash')
    return finish(k,base(st,H,.15),dict(hr=(.24*H,.26*H,.92*H),wd=(.12,-1,.30),wu=(-.2,0,1),tors=(-14,8,0),hrot=(-14,3,0),head=(-4,8,-8),eye=.7),'boast')
