from common import *
import json
DEF=dict(root=(0,0,0),rpos=(0,0,0),hip=(0,0,0),hrot=(0,0,0),tors=(0,0,0),head=(0,0,0),eye=1.,sq=1.,hr=(.3,.2,.9),wd=(1,0,0),wu=(0,0,1),hl=(.2,-.3,.8),grip=0.,fr=(0,.1,0,0,0),fl=(0,-.1,0,0,0),ex={},wd2=(1,0,0),wu2=(0,0,1),stf=0.)
def lerp(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def slerpv(a,b,t):
    a=V(a);b=V(b); la,lb=a.length,b.length
    if la<1e-5 or lb<1e-5: return tuple(a.lerp(b,t))
    a=a/la;b=b/lb; an=a.angle(b)
    if an<1e-3: v=b
    elif an>3.1: v=a.lerp(b,t).normalized()
    else: v=(a*math.sin((1-t)*an)+b*math.sin(t*an))/math.sin(an)
    return tuple(v*(la+(lb-la)*t))
def blend(A,B,t,C):
    o={}
    for k in A:
        a,b=A[k],B[k]
        if k in('eye','sq','grip','stf'): o[k]=a+(b-a)*t
        elif k in('wd','wu','wd2','wu2'): o[k]=slerpv(a,b,t)
        elif k in('hr','hl'): o[k]=tuple(x+y for x,y in zip(slerpv([x-y for x,y in zip(a,C)],[x-y for x,y in zip(b,C)],t),C))
        elif k=='ex': o[k]={n:a.get(n,0)*(1-t)+b.get(n,0)*t for n in set(a)|set(b)}
        elif k in('fr','fl'): o[k]=lerp(tuple(a)+(0,)*(5-len(a)),tuple(b)+(0,)*(5-len(b)),t)
        else: o[k]=lerp(a,b,t)
    return o
EASE=dict(s=lambda t:t*t*(3-2*t),i=lambda t:t*t,o=lambda t:1-(1-t)**2.2,l=lambda t:t,b=lambda t:1+2.2*(t-1)**3+1.2*(t-1)**2)
def keys(st,C,ks):
    """ks: [(klatka, zmiany, ease)], zmiany '=' -> od pozycji bazowej"""
    ps=[];cur=dict(st)
    for k in ks:
        f,ch=k[0],dict(k[1]); e=k[2] if len(k)>2 else 's'
        cur=dict(st) if ch.pop('S',0) else dict(cur); cur.update(ch); ps.append((f,cur,e))
    def at(f):
        if f<=ps[0][0]: return ps[0][1]
        for (f0,a,_),(f1,b,e) in zip(ps,ps[1:]):
            if f<=f1: return blend(a,b,EASE[e]((f-f0)/(f1-f0)),C)
        return ps[-1][1]
    return at,ps[-1][0]
def theta(d,up=0): a=math.radians(d); return dict(wd=(math.cos(a),math.sin(a),up),wu=(-math.sin(a),math.cos(a),0))
def phi(d): a=math.radians(d); return dict(wd=(math.cos(a),0,math.sin(a)),wu=(-math.sin(a),0,math.cos(a)))
def common_clips(st,H,C,lie):
    """ruch i reakcje, wspolne; H - skala"""
    K={}; T=2*math.pi
    def cyc(n,fn): return (lambda f:{**st,**fn(f/n*T)},n)
    fr,fl=tuple(st['fr'])+(0,)*(5-len(st['fr'])),tuple(st['fl'])+(0,)*(5-len(st['fl'])); hp=st['hip']; tr=st['tors']; hr=st['hr']; hl=st['hl']
    K['idle']=cyc(48,lambda p:dict(hip=(hp[0],hp[1]+.012*H*math.sin(p),hp[2]-.014*H*(1-math.cos(p*2))/2),tors=(tr[0]+2*math.sin(p),tr[1]+1.5*math.sin(p*2),tr[2]),hr=(hr[0],hr[1],hr[2]+.018*H*math.sin(p*2)),hl=(hl[0],hl[1],hl[2]+.02*H*math.sin(p*2+.6)),eye=.12 if .3<p<.55 else 1))
    def step(n,ax,amp,lift,lean=0,bob=.02):
        def fn(p):
            a=math.sin(p);la=max(0,math.cos(p));b=-a;lb=max(0,-math.cos(p)); d=[0,0]; d[ax]=1
            F=lambda f,s,l:(f[0]+d[0]*amp*H*s,f[1]+d[1]*amp*H*s,lift*H*l,f[3],25*l if ax==0 else 0)
            return dict(fr=F(fr,a,la),fl=F(fl,b,lb),hip=(hp[0]+lean*.004,hp[1],hp[2]+bob*H*abs(math.sin(p+.8))),tors=(tr[0]+4*a,tr[1]+lean,tr[2]+3*math.cos(p)),hr=(hr[0]+.02*a,hr[1],hr[2]+.02*H*math.sin(2*p)))
        return cyc(n,fn)
    K['walk']=step(16,0,.12,.07,3); K['side']=step(16,1,.10,.07,2)
    def run(p):
        a=math.sin(p); c=math.cos(p)
        return dict(fr=(.26*H*a,.07*H,.17*H*max(0,c),0,40*max(0,c)),fl=(-.26*H*a,-.07*H,.17*H*max(0,-c),0,40*max(0,-c)),hip=(.06,0,-.05+.05*H*abs(math.sin(p+.8))),hrot=(10*a,14,0),tors=(tr[0]*.4-12*a,26,0),head=(0,6,0))
    K['run']=cyc(14,run)
    back=lambda a,h,**k:dict(tors=(tr[0],-a,4),head=(0,-a*1.1,6),hip=(hp[0]-.06*H,0,hp[2]-.02),eye=.15,**k)
    fling=dict(hr=(.1*H,.42*H,1.0*H),wd=(.4,.8,.5),hl=(.1*H,-.42*H,1.05*H),grip=0.)
    K['hit']=keys(st,C,[(0,{}),(3,{**back(24,0),'sq':.93},'o'),(6,back(20,0)),(15,dict(S=1))])
    K['hit2']=keys(st,C,[(0,{}),(3,dict(tors=(tr[0]+55,-6,-14),head=(50,-8,-10),hip=(-.05*H,0,hp[2]),eye=.15,sq=.94),'o'),(7,{}),(16,dict(S=1))])
    pr=dict(root=(0,-88,0),rpos=(-.30*H,0,lie),hip=(0,0,0),hrot=(0,0,0),tors=(0,-4,0),head=(0,-2,0),hr=(.15*H,.5*H,.75*H),wd=(.05,1,-.5),wu=(1,0,0),hl=(.1*H,-.5*H,.8*H),grip=0.,fr=(.05*H,.15*H,.0,-25,-20),fl=(.08*H,-.15*H,.0,25,-20),eye=.12)
    K['launch']=keys(st,C,[(0,{}),(5,{**fling,'root':(0,-38,0),'rpos':(-.05,0,.34*H),'tors':(0,-16,0),'head':(0,20,0),'fr':(.32*H,.1*H,.1*H,0,-30),'fl':(.36*H,-.12*H,.16*H,0,-30),'eye':1.2,'sq':1.06},'o'),(12,pr,'i'),(14,dict(sq=.86)),(17,dict(rpos=(-.3*H,0,lie+.10*H),sq=1.03),'o'),(21,dict(rpos=(-.3*H,0,lie),sq=.95),'i'),(25,dict(sq=1.))])
    K['getup']=keys({**st,**pr},C,[(0,{}),(7,dict(root=(0,-55,0),rpos=(-.24*H,0,lie*.7),tors=(0,40,0),head=(0,10,0),eye=1.,fr=(.12*H,.12*H,.12*H,0,0),fl=(.16*H,-.12*H,.16*H,0,0))),(14,dict(root=(0,-12,0),rpos=(-.05,0,0),hip=(-.06*H,0,-.2*H),tors=(0,34,0),fr=fr,fl=fl)),(22,{**{k:st[k] for k in st}})])
    sl={**DEF,**st,**pr,'hr':(.24*H,.10*H,.68*H),'wd':(.2,1,-.25),'hl':(.24*H,-.08*H,.76*H),'eye':.08,'head':(18,-4,10)}
    K['sleep']=(lambda f:{**sl,'sq':1+.05*math.sin(f/60*T),'tors':(0,-4-3*math.sin(f/60*T),0),'head':(18,-4+3*math.sin(f/60*T),10)},60)
    K['stun']=(lambda f:{**st,'tors':(tr[0]*.3+8*math.sin(f/36*T),14+5*math.cos(f/36*T),9*math.sin(f/36*T)),'head':(22*math.sin(f/36*T),16,16*math.cos(f/36*T)),'hr':(.2*H,.32*H,.55*H),'wd':(.6,.4,-.6),'wu':(0,0,1),'hl':(.12*H,-.3*H,.5*H),'grip':0.,'eye':.4,'hip':(hp[0],.04*H*math.sin(f/36*T),hp[2]-.05*H)},36)
    return K
def naparstek():
    st={**DEF,'hip':(0,0,-.05),'hrot':(35,2,0),'tors':(46,7,0),'head':(6,4,0),'hr':(.46,.08,.92),'wd':(1,-.08,.16),'hl':(-.32,-.20,1.10),'fr':(.21,.05,0,-5),'fl':(-.20,-.09,0,55)}
    C=(0,0,.92); K=common_clips(st,1.,C,.17)
    a1e=dict(hr=(.34,-.26,.90),wd=(.30,-1,-.08),tors=(78,8,0),hrot=(45,4,0),hip=(.08,0,-.08),fr=(.30,.05,0,0),hl=(-.30,-.12,.95))
    K['a1']=keys(st,C,[(0,{}),(5,dict(hr=(.10,.42,1.08),wd=(.15,.95,.35),tors=(-6,4,0),hrot=(15,0,0),hip=(-.03,0,-.05)),'o'),(8,dict(hr=(.52,.14,.96),wd=(1,.15,.02),tors=(45,10,0),hip=(.07,0,-.08),fr=(.30,.05,0,0)),'i'),(11,a1e,'o'),(16,{}),(24,dict(S=1))])
    s2={**st,**a1e}
    a2e=dict(hr=(.26,.44,.98),wd=(.10,1,.02),tors=(-14,8,0),hrot=(15,3,0),hip=(.14,0,-.09),fr=(.34,.05,0,0),hl=(.05,-.42,.95))
    K['a2']=keys(s2,C,[(0,{}),(4,dict(hr=(.18,-.34,1.0),wd=(-.25,-1,.25),tors=(88,4,0)),'o'),(7,dict(hr=(.53,.0,.97),wd=(1,0,.02),tors=(35,10,0),hip=(.12,0,-.09)),'i'),(10,a2e,'o'),(15,{}),(24,{**st})])
    s3={**st,**a2e}
    lunge=dict(hr=(.78,.04,.95),wd=(1,0,.0),tors=(74,12,0),hrot=(55,6,0),hip=(.26,0,-.17),fr=(.56,.05,0,0),fl=(-.24,-.10,0,65,15),hl=(-.38,-.10,.80),head=(4,-4,0),sq=.97)
    K['a3']=keys(s3,C,[(0,{}),(6,dict(hr=(.04,.34,1.0),wd=(1,-.10,.04),tors=(-20,2,0),hip=(-.05,0,-.08),fr=(.12,.05,.05,0,-20)),'o'),(9,lunge,'i'),(15,{}),(28,{**st})])
    K['b1']=keys(st,C,[(0,{}),(8,dict(hr=(-.02,.20,1.38),wd=(-.55,.05,1),tors=(20,-10,0),head=(6,2,0),hip=(-.04,0,0),sq=1.08,fr=(.12,.05,.08,0,-15)),'o'),(11,dict(hr=(.42,.08,1.15),wd=(.9,0,.6),tors=(40,8,0),sq=1.),'i'),(13,dict(hr=(.50,.04,.68),wd=(1,0,-.30),tors=(50,28,0),hip=(.16,0,-.15),fr=(.40,.05,0,0),sq=.90,hl=(-.35,-.15,.95)),'o'),(19,{}),(30,dict(S=1))])
    K['k']=keys(st,C,[(0,{}),(4,dict(fl=(.10,-.03,.30,0,30),tors=(20,-4,0),hrot=(10,0,0),hr=(.05,.38,.95),wd=(.2,1,.4)),'o'),(7,dict(fl=(.52,.0,.44,0,-65),hrot=(-15,-16,0),tors=(-10,-20,0),hip=(.10,0,-.01),head=(6,8,0)),'o'),(11,{}),(19,dict(S=1))])
    g=dict(hr=(.36,.10,.84),wd=(.10,-.42,1),wu=(1,0,0),tors=(22,8,0),hrot=(20,3,0),hip=(-.04,0,-.10),hl=(.16,-.16,1.0),head=(6,10,0),eye=.7)
    K['guard']=(lambda f:{**st,**g,'hip':(-.04,0,-.10-.008*math.sin(f/24*6.283))},24)
    K['block']=keys({**st,**g},C,[(0,{}),(3,dict(hip=(-.14,0,-.13),tors=(26,-8,0),hr=(.24,.10,.88),wd=(-.15,-.45,1),eye=.15,sq=.95),'o'),(12,{**g,'sq':1.})])
    K['parry']=keys(st,C,[(0,g),(4,dict(hr=(.44,-.26,1.12),wd=(.15,-1,.75),tors=(70,4,0),hip=(.06,0,-.08),eye=1.),'o'),(9,{}),(18,dict(S=1))])
    # super: scieg
    ks=[(0,{}),(8,dict(hr=(.24,.06,1.05),wd=(0,0,1),wu=(1,0,0),tors=(20,0,0),hrot=(10,0,0),head=(0,-6,0),hip=(0,0,0),sq=1.04),'o'),(18,{})]
    f=18
    for i,(r,u) in enumerate(((.14,1.15),(-.12,.75),(.16,.8),(-.12,1.12),(.02,.95),(.12,1.05))):
        ks+=[(f+2,dict(hr=(.08,.30,.96),wd=(1,-r*.4,(u-.95)*.5),wu=(0,0,1),tors=(-8,4,0),hip=(.0,0,-.08)),'o'),(f+4,dict(hr=(.70,r,u),wd=(1,r*.8,(u-.95)*.8),tors=(70,8,0),hip=(.17,0,-.12),fr=(.40,.05,0,0)),'i')]; f+=4
    ks+=[(f+9,dict(hr=(-.08,.30,1.0),wd=(1,-.1,.02),tors=(-34,0,0),hip=(-.10,0,-.12),fr=(.06,.05,.0,0),sq=.95),'o'),(f+12,lunge,'i'),(f+24,{}),(f+36,dict(S=1))]
    K['super']=keys(st,C,ks)
    K['win']=keys(st,C,[(0,{}),(10,dict(hr=(.30,.30,1.05),wd=(.2,.2,1),wu=(1,0,0),tors=(0,-4,0),hrot=(0,0,0),hip=(0,0,0),head=(0,-6,0),fr=(.05,.10,0,-20),fl=(-.03,-.10,0,20),hl=(.05,-.26,.70)),'b'),(24,{}),(36,dict(tors=(0,42,0),head=(0,26,0),hr=(.26,.36,.72),wd=(.5,.9,-.3),hl=(.24,.06,.80),eye=.12,hip=(-.08,0,-.02))),(52,{}),(66,dict(tors=(0,-4,0),head=(0,-8,0),hr=(.12,.30,1.30),wd=(.1,.15,1),hl=(.05,-.28,.72),eye=1.,hip=(0,0,0)),'b'),(90,{})])
    mv=dict(a1=dict(act=[6,11],reach=2.05,arc=75,dmg=8,kind='h'),a2=dict(act=[5,10],reach=2.05,arc=75,dmg=8,kind='h'),a3=dict(act=[8,12],reach=2.5,arc=13,dmg=16,kind='v',launch=1),b1=dict(act=[10,14],reach=2.1,arc=15,dmg=17,kind='v'),k=dict(act=[6,9],reach=1.25,arc=32,dmg=6,kind='k'),super=dict(act=[20,f+15],reach=2.6,arc=30,dmg=6,kind='s'))
    return st,K,mv
def piernat():
    H=1.3
    st={**DEF,'hip':(0,0,-.06),'hrot':(-22,2,0),'tors':(-30,8,0),'head':(-4,6,0),'hr':(.20,.34,.90),'wd':(.55,-.42,.66),'wu':(-.55,.2,.6),'hl':(.4,-.1,1.1),'grip':1.,'fr':(-.24,.17,0,-40),'fl':(.24,-.13,0,0)}
    C=(0,0,1.15); K=common_clips(st,H,C,.30)
    a1e=dict(hr=(.34,-.22,1.02),**theta(-88,.0),tors=(52,8,0),hrot=(30,4,0),hip=(.14,0,-.10),fr=(-.18,.17,0,-10,15),fl=(.32,-.13,0,10))
    K['a1']=keys(st,C,[(0,{}),(9,dict(hr=(-.02,.42,1.05),**theta(118,.18),tors=(-72,2,0),hrot=(-42,0,0),hip=(-.10,0,-.08),head=(4,4,0),sq=.97),'o'),(13,dict(hr=(.44,.14,1.02),**theta(5),tors=(0,12,0),hrot=(0,4,0),hip=(.10,0,-.10),sq=1.),'i'),(17,a1e,'o'),(23,{}),(34,dict(S=1))])
    s2={**st,**a1e}; a2e=dict(hr=(.30,.46,1.05),**theta(100,.05),tors=(-58,8,0),hrot=(-35,2,0),hip=(.16,0,-.10))
    K['a2']=keys(s2,C,[(0,{}),(6,dict(hr=(.16,-.30,1.1),**theta(-128,.15),tors=(72,2,0),hip=(.05,0,-.08)),'o'),(10,dict(hr=(.46,.06,1.02),**theta(0),tors=(5,12,0),hrot=(0,4,0),hip=(.14,0,-.10)),'i'),(14,a2e,'o'),(20,{}),(32,{**st})])
    s3={**st,**a2e}; sp=dict(hr=(.44,.20,1.0),**theta(20,-.03),tors=(-10,6,0),hrot=(-5,2,0),fr=(-.12,.20,0,-10),fl=(.14,-.20,0,10),hip=(0,0,-.10))
    K['a3']=keys(s3,C,[(0,{}),(7,dict(hr=(.0,.44,1.0),**theta(125,.1),tors=(-80,4,0),hrot=(-50,2,0),sq=.94,hip=(0,0,-.14)),'o'),(11,{**sp,'root':(60,0,0),'sq':1.},'i'),(17,dict(root=(240,0,0)),'l'),(23,dict(root=(360,0,0),hr=(.36,-.18,1.0),**theta(-80,0),tors=(48,8,0),hrot=(25,2,0)),'o'),(30,{}),(42,{**st,'root':(360,0,0)})])
    smash=dict(hr=(.48,.05,.74),**phi(-17),tors=(10,34,0),hrot=(5,10,0),head=(0,14,0),hip=(.14,0,-.18),sq=.86,fl=(.40,-.13,0,5))
    K['b1']=keys(st,C,[(0,{}),(11,dict(hr=(-.04,.14,1.62),**phi(128),tors=(-10,-14,0),hrot=(-8,-4,0),head=(0,-6,0),hip=(-.05,0,.0),sq=1.08,fl=(.20,-.13,.10,0,-20)),'o'),(14,dict(hr=(.34,.08,1.45),**phi(50),tors=(0,8,0),sq=1.02),'i'),(16,smash,'o'),(18,dict(sq=.9)),(26,{}),(40,dict(S=1))])
    K['k']=keys(st,C,[(0,{}),(5,dict(hip=(-.16,0,-.12),tors=(-20,24,0),hrot=(-10,8,0),sq=.92,hr=(-.05,.45,.95),wd=(-.2,.9,.5)),'o'),(8,dict(hip=(.34,0,.0),tors=(-10,-26,0),hrot=(-5,-12,0),head=(0,-14,0),sq=1.05,fl=(.40,-.13,0,5),fr=(-.10,.17,0,-20,20)),'i'),(13,{}),(23,dict(S=1))])
    g=dict(hr=(.34,.10,.66),wd=(.14,-.08,1),wu=(-1,0,.14),tors=(-6,12,0),hrot=(-6,3,0),hip=(-.05,0,-.13),head=(0,12,0),eye=.7)
    K['guard']=(lambda f:{**st,**g,'hip':(-.05,0,-.13-.01*math.sin(f/24*6.283))},24)
    K['block']=keys({**st,**g},C,[(0,{}),(3,dict(hip=(-.18,0,-.17),tors=(-6,-6,0),hr=(.22,.10,.70),wd=(-.1,-.08,1),eye=.15,sq=.93),'o'),(13,{**g,'sq':1.})])
    K['parry']=keys(st,C,[(0,g),(4,dict(hr=(.50,.06,.92),wd=(.45,-.1,1),wu=(-1,0,.45),tors=(0,14,0),hip=(.16,0,-.10),eye=1.),'o'),(9,{}),(19,dict(S=1))])
    ks=[(0,{}),(10,dict(hr=(.0,.44,1.0),**theta(125,.05),tors=(-84,4,0),hrot=(-50,2,0),sq=.9,hip=(0,0,-.18)),'o'),(18,{}),(22,{**sp,'root':(90,0,0),'sq':1.},'i')]
    for i in range(1,5): ks.append((22+i*5,dict(root=(90+i*180,0,0)),'l'))
    ks+=[(47,dict(root=(1080,0,0),hr=(-.04,.14,1.62),**phi(128),tors=(-10,-16,0),hip=(0,0,.05),sq=1.12,rpos=(0,0,.34),fr=(-.1,.17,.12,0,30),fl=(.1,-.17,.14,0,30)),'o'),(52,{**smash,'rpos':(0,0,0),'fr':(-.24,.17,0,-20),'sq':.82},'i'),(56,dict(sq=.9)),(68,{}),(82,{**st,'root':(1080,0,0)})]
    K['super']=keys(st,C,ks)
    K['win']=keys(st,C,[(0,{}),(12,dict(hr=(.10,.50,.86),wd=(.12,.10,1),wu=(-1,0,0),grip=0.,hl=(.18,-.42,.85),tors=(0,-2,0),hrot=(0,0,0),hip=(0,0,0),head=(0,0,0),fr=(0,.17,0,-15),fl=(0,-.17,0,15)),'s'),(24,dict(tors=(0,-16,0),head=(0,-28,8),hl=(.34,-.05,1.36),eye=.08,sq=1.07),'s'),(48,{}),(60,dict(tors=(0,8,0),head=(0,10,0),hl=(.18,-.42,.85),eye=1.,sq=1.),'s'),(90,{})])
    mv=dict(a1=dict(act=[11,17],reach=2.35,arc=80,dmg=12,kind='h'),a2=dict(act=[8,14],reach=2.35,arc=80,dmg=12,kind='h'),a3=dict(act=[10,22],reach=2.35,arc=180,dmg=20,kind='h',launch=1),b1=dict(act=[14,18],reach=2.4,arc=17,dmg=24,kind='v',ground=1),k=dict(act=[7,11],reach=1.25,arc=38,dmg=8,kind='k'),super=dict(act=[20,54],reach=2.5,arc=180,dmg=7,kind='s'))
    return st,K,mv
CYC=('idle','walk','side','run','sleep','stun','guard','idle_m','walk_m','run_m','guard_m')
def bake(R,K,names=None):
    R.ob.animation_data_create(); L={}
    for n,(at,N) in K.items():
        if names and n not in names: continue
        act=bpy.data.actions.new(n); R.ob.animation_data.action=act; R.last={}
        R.sim=None; R.fresh=True
        for f in range(-24 if 'chain' in R.D else 0,0): R.apply(at(f%N if n in CYC else 0)); R.fresh=False
        R.last={}
        for f in range(N+1): R.apply(at(f),f); R.fresh=False
        L[n]=N
        tr=R.ob.animation_data.nla_tracks.new(); tr.name=n; s=tr.strips.new(n,0,act); s.name=n; tr.mute=True; R.ob.animation_data.action=None
    return L
