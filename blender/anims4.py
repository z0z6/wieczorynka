# Ruch trzynastu nowych postaci. Ten sam generator co wczesniej, inne postawy, rytm i zasieg.
from anims3 import *
def lewa(k,st,H,L,R):
    """ten sam cios druga reka, dla postaci z dwiema broniami"""
    stm=mirror(st)
    def f(n,fn,**x): q=Kit(stm,H,'dual',k.t,L,reach=R); fn(q); at,N=q.K['t']; k.K[n]=(lambda f,at=at:mirror(at(f)),N); k.mv[n]={**q.mv['t'],**x}
    return f
def dwureczna(H,hr=(.10,.30,.78),wd=(.70,-.30,.65),wu=(-.6,.1,.7),tors=(-30,12,0),hrot=(-24,4,0),hip=-.05,fr=(-.19,.14),fl=(.19,-.12)):
    return {**DEF,'hip':(0,0,hip*H),'hrot':hrot,'tors':tors,'head':(-6,0,0),'hr':tuple(x*H for x in hr),'wd':wd,'wu':wu,'hl':(.4*H,-.1*H,.9*H),'grip':1.,'fr':(fr[0]*H,fr[1]*H,0,-42),'fl':(fl[0]*H,fl[1]*H,0,0)}
def jednoreczna(H,hr=(.38,.20,.96),wd=(.8,-.1,.6),wu=(-.6,0,.8),hl=(-.10,-.28,.88),tors=(28,5,0),hrot=(20,2,0),hip=-.05,fr=(.18,.07),fl=(-.17,-.10)):
    return {**DEF,'hip':(0,0,hip*H),'hrot':hrot,'tors':tors,'head':(4,-2,0),'hr':tuple(x*H for x in hr),'wd':wd,'wu':wu,'hl':tuple(x*H for x in hl),'fr':(fr[0]*H,fr[1]*H,0,-5),'fl':(fl[0]*H,fl[1]*H,0,45)}
def podwojna(H,hr=(.32,.30,.94),hl=(.40,-.26,.95),u=.6,tors=(-14,10,0),hrot=(-12,4,0),hip=-.06):
    return {**DEF,'hip':(0,0,hip*H),'hrot':hrot,'tors':tors,'head':(-2,-3,0),'hr':tuple(x*H for x in hr),'wd':(.8,-.1,u),'wu':(-u,0,.8),'hl':tuple(x*H for x in hl),'wd2':(.8,.1,u),'wu2':(-u,0,.8),'fr':(-.15*H,.16*H,0,-30),'fl':(.17*H,-.15*H,0,5)}
def skarbnik(D):
    H=reg(D); st=dwureczna(H,hr=(.08,.32,.76),wd=(.55,-.25,.80),tors=(-32,14,0)); k=Kit(st,H,'two',1.28,1.2,reach=2.05)
    k.smash('a1',112,-16,(7,3,4,11),adv=.12); k.slash('a2',78,-66,.95,(6,4,4,12)); k.smash('a3',128,-32,(8,4,5,14),jump=.28,adv=.22); k.smash('b1',126,-24,(10,4,5,14)); k.smash('b2',118,-30,(7,4,5,13)); k.upper('bb',(7,4,5,14)); k.thrust('fa',.85,(6,4,4,13),reach=1.08); k.smash('fb',jump=.40,T=(11,4,6,15),adv=.28); k.slash('ba',82,-66,.38,(7,4,4,13),drop=.15,low=1); k.spin('sa',(5,10,4,12)); k.kicks(); k.body(); superseq(k,[('s',76,1.0),('s',-76,.85),('s',76,1.1),('o',0,.9)],'smash')
    return finish(k,base(st,H,.27),dict(hr=(.32*H,.22*H,.86*H),wd=(.10,-.85,.65),wu=(-1,0,0),tors=(-10,14,0),hrot=(-10,5,0),head=(-2,8,0),eye=.7),'boast')
def utopiec(D):
    H=reg(D); st=jednoreczna(H,hr=(.28,.34,1.04),wd=(.55,.25,.9),wu=(0,1,0),hl=(.34,-.24,.84),tors=(-18,16,4),hrot=(-14,6,0),fr=(-.17,.13),fl=(.18,-.12)); k=Kit(st,H,'one',1.12,1.1,arc=1.1,chain=True,reach=2.1)
    k.slash('a1',82,-58,.98,(7,3,4,12),arc=92); k.slash('a2',-66,78,.90,(6,3,4,12),arc=92); k.smash('a3',124,-24,(8,4,5,13),adv=.24); k.smash('b1',126,-22,(9,4,5,13)); k.spin('b2',(5,11,4,13)); k.upper('bb',(6,4,5,13)); k.slash('fa',88,-68,.92,(7,4,4,13),adv=.26,arc=105); k.smash('fb',jump=.46,T=(10,5,5,14),adv=.24); k.slash('ba',84,-64,.44,(6,4,4,13),drop=.14,low=1,arc=100); k.spin('sa',(4,10,3,11)); k.kicks(); k.body(); superseq(k,[('s',80,1.0),('o',0,.85),('s',-80,1.0),('o',0,1.05)],'smash')
    return finish(k,base(st,H,.18),dict(hr=(.34*H,.20*H,1.06*H),wd=(-.1,-1,.2),wu=(1,0,0),hl=(.36*H,-.18*H,.92*H),tors=(-8,14,0),hrot=(-8,4,0),head=(0,10,0),eye=.7),'boast')
def strzyga(D):
    H=reg(D); st=podwojna(H,hr=(.36,.30,.90),hl=(.30,-.34,.98),u=.75,tors=(18,6,0),hrot=(14,2,0),hip=-.03); k=Kit(st,H,'dual',.86,.8,reach=1.72); L=lewa(k,st,H,.8,1.72)
    k.slash('a1',78,-48,1.0,(5,3,3,10)); L('a2',lambda q:q.slash('t',78,-48,.94,(4,3,3,10))); k.spin('a3',(5,10,3,12)); k.smash('b1',122,-24,(7,4,4,11)); L('b2',lambda q:q.smash('t',122,-26,(6,4,4,12))); k.upper('bb',(5,3,4,12)); k.slash('fa',86,-56,1.0,(5,3,3,11),adv=.32); k.smash('fb',jump=.80,T=(8,6,4,12),adv=.28); k.slash('ba',78,-56,.50,(5,3,3,11),drop=.13,low=1); k.spin('sa',(4,8,3,10)); k.kicks(); k.body(); superseq(k,[('s',74,1.05),('s',-66,.85),('o',0,1.0),('o',0,.8),('s',72,1.1)],'upper')
    return finish(k,base(st,H,.17),dict(hr=(.36*H,.08*H,1.02*H),wd=(.1,-.7,1),wu=(-1,0,0),hl=(.36*H,-.10*H,.96*H),wd2=(.1,.7,1),wu2=(-1,0,0),tors=(6,10,0),hrot=(5,3,0),head=(2,8,0),eye=.7,hip=(-.03*H,0,-.10*H)),'spin')
def lajkonik(D):
    H=reg(D); st=jednoreczna(H,hr=(.34,.34,1.12),wd=(.55,.0,.95),wu=(-.9,0,.5),hl=(.30,-.32,1.0),tors=(12,2,0),hrot=(8,0,0),hip=-.02); k=Kit(st,H,'one',1.0,1.05,reach=1.9,lean=.6)
    k.slash('a1',80,-54,1.10,(5,3,3,12)); k.slash('a2',-62,78,1.05,(5,3,3,12)); k.smash('a3',124,-4,(7,4,4,13),adv=.24); k.smash('b1',122,-2,(8,4,4,13)); k.upper('b2',(6,4,4,12)); k.upper('bb',(6,3,5,13)); k.slash('fa',86,-60,1.1,(5,4,4,12),adv=.34,reach=1.15); k.smash('fb',118,0,jump=.70,T=(9,6,5,13),adv=.30); k.slash('ba',76,-56,.62,(6,3,3,12),drop=.10,low=1); k.spin('sa',(4,9,3,11),z=1.05); k.kicks(); k.body(); superseq(k,[('s',76,1.12),('s',-76,1.0),('o',0,1.08),('o',0,1.0),('s',76,1.15)],'smash')
    return finish(k,base(st,H,.30),dict(hr=(.38*H,.12*H,1.10*H),wd=(.10,-.75,.70),wu=(-1,0,0),hl=(.32*H,-.24*H,1.06*H),tors=(8,4,0),hrot=(6,1,0),head=(2,6,0),eye=.7),'spin')
def liczyrzepa(D):
    H=reg(D); st=dwureczna(H,hr=(.14,.34,.84),wd=(.35,-.20,1.0),wu=(-.95,.1,.3),tors=(-30,12,0)); k=Kit(st,H,'two',1.36,1.35,reach=2.3)
    k.slash('a1',80,-62,.98,(7,4,4,12)); k.smash('a2',116,-16,(7,4,4,13)); k.spin('a3',(7,12,5,14)); k.smash('b1',126,-20,(11,4,6,15)); k.upper('b2',(8,4,5,14)); k.upper('bb',(7,4,5,15)); k.thrust('fa',.90,(7,4,5,14),reach=1.06,adv=.26); k.smash('fb',jump=.34,T=(12,4,6,15),adv=.28); k.slash('ba',82,-68,.38,(8,4,4,14),drop=.15,low=1); k.spin('sa',(5,11,4,13)); k.kicks(); k.body(); superseq(k,[('s',78,1.0),('o',0,.9),('s',-78,.8)],'smash')
    return finish(k,base(st,H,.30),dict(hr=(.34*H,.22*H,.88*H),wd=(.10,-.70,.85),wu=(-1,0,0),tors=(-10,12,0),hrot=(-10,4,0),head=(-2,8,0),eye=.7),'boast')
def rusalka(D):
    H=reg(D); st=jednoreczna(H,hr=(.38,.28,1.06),wd=(.85,.1,.55),wu=(0,0,1),hl=(.02,-.38,1.04),tors=(26,2,0),hrot=(20,0,0),hip=-.02); k=Kit(st,H,'one',.92,1.25,arc=1.1,chain=True,reach=2.35)
    k.slash('a1',76,-58,1.02,(5,3,3,11),arc=86); k.slash('a2',-64,78,.92,(5,3,3,11),arc=86); k.thrust('a3',1.0,(6,3,4,12),reach=1.16,adv=.22,arc=18); k.smash('b1',122,-16,(8,4,4,12)); k.spin('b2',(5,10,3,12)); k.upper('bb',(5,4,4,12)); k.thrust('fa',.95,(5,3,4,12),reach=1.2,adv=.24,arc=18); k.smash('fb',jump=.72,T=(9,6,4,12),adv=.24); k.slash('ba',78,-64,.40,(5,3,3,12),drop=.10,low=1,arc=95); k.spin('sa',(4,9,3,10)); k.kicks(); k.body(); superseq(k,[('s',74,1.08),('t',12,.9),('o',0,1.0),('s',-74,.85),('o',0,1.1)],'upper')
    return finish(k,base(st,H,.17),dict(hr=(.38*H,.14*H,1.10*H),wd=(0,-1,.1),wu=(1,0,0),hl=(.30*H,-.26*H,.96*H),tors=(12,6,0),hrot=(10,1,0),head=(2,8,0),eye=.7),'spin')
def lupina(D):
    H=reg(D); st=dwureczna(H,hr=(.14,.28,.80),wd=(.85,-.28,.50),wu=(-.5,0,.9),tors=(-26,2,0),hrot=(-22,0,0),hip=-.02); k=Kit(st,H,'two',1.04,1.5,reach=2.35,lean=.5)
    k.thrust('a1',.96,(5,3,3,11),reach=1.02,arc=20); k.mv['a1']['kind']='h'; k.slash('a2',78,-62,.98,(6,4,4,12)); k.smash('a3',126,-16,(7,4,5,13),adv=.22); k.smash('b1',124,-16,(9,4,5,13)); k.thrust('b2',.82,(6,3,4,13),reach=1.06); k.upper('bb',(6,4,5,13)); k.thrust('fa',.95,(5,3,5,13),reach=1.14,adv=.30); k.smash('fb',jump=.45,T=(10,5,5,14),adv=.26); k.slash('ba',80,-66,.36,(7,4,3,13),drop=.12,low=1); k.spin('sa',(4,10,4,11)); k.kicks(); k.body(); superseq(k,[('t',8,1.0),('t',-8,.8),('t',0,1.1),('s',76,.95),('o',0,.95)],'thrust')
    return finish(k,base(st,H,.16),dict(hr=(.28*H,.22*H,.90*H),wd=(.12,-.9,.50),wu=(-.5,0,1),tors=(-12,4,0),hrot=(-12,1,0),head=(-4,6,0),eye=.8),'bow')
def klepsydra(D):
    H=reg(D); st=jednoreczna(H,hr=(.46,.12,.96),wd=(1,-.05,.10),wu=(0,0,1),hl=(-.26,-.22,1.10),tors=(40,0,0),hrot=(30,0,0),hip=-.02); k=Kit(st,H,'one',.88,1.32,reach=2.0,lean=.6)
    k.thrust('a1',1.02,(5,3,3,9),reach=1.06,arc=20); k.mv['a1']['kind']='h'; k.thrust('a2',.80,(4,3,3,9),reach=1.06,arc=20); k.mv['a2']['kind']='h'; k.slash('a3',-66,76,1.0,(6,3,4,12),adv=.20); k.smash('b1',120,-12,(8,3,4,12)); k.slash('b2',74,-60,.95,(5,3,3,12)); k.upper('bb',(5,3,5,12)); k.thrust('fa',.95,(5,3,4,11),reach=1.24,adv=.30); k.smash('fb',jump=.55,T=(9,5,4,13),adv=.24); k.thrust('ba',.46,(5,3,3,11),reach=1.05,low=1,arc=22); k.spin('sa',(4,8,3,10)); k.kicks(); k.body(); superseq(k,[('t',14,1.1),('t',-14,.85),('t',8,1.0),('t',-8,.75),('o',0,1.0),('t',0,1.1)],'thrust')
    return finish(k,base(st,H,.16),dict(hr=(.42*H,.08*H,.84*H),wd=(.14,-.35,1),wu=(1,0,0),hl=(-.10*H,-.28*H,1.0*H),tors=(24,3,0),hrot=(18,1,0),head=(4,6,0),eye=.7),'bow')
def ambrozy(D):
    H=reg(D); st={**podwojna(H,hr=(.14,.38,.98),hl=(.42,-.16,.96),u=.9,tors=(-28,10,0),hrot=(-22,4,0),hip=-.06),'wd':(.35,.15,1),'wu':(-1,0,.35),'wd2':(1,-.1,.05),'wu2':(0,0,1)}; k=Kit(st,H,'one',1.16,.85,reach=1.72); k.free=lambda q=0:(.34*H,-.28*H,.94*H)
    k.slash('a1',78,-50,.98,(6,3,3,12)); k.slash('a2',-60,74,.94,(5,3,4,12)); k.smash('a3',124,-24,(8,4,5,13),adv=.22); k.smash('b1',124,-24,(9,4,5,13)); k.smash('b2',118,-28,(7,4,4,13)); k.upper('bb',(6,4,5,13)); k.thrust('fa',.92,(6,3,5,13),reach=1.14,adv=.28); k.smash('fb',jump=.30,T=(11,4,5,14),adv=.24); k.slash('ba',78,-58,.48,(6,4,3,12),drop=.12,low=1); k.spin('sa',(5,10,4,12)); k.kicks(); k.body(); superseq(k,[('s',72,.98),('o',0,.9),('o',0,.8),('s',-70,1.0)],'smash')
    return finish(k,base(st,H,.34),dict(hr=(.02*H,.40*H,.86*H),wd=(-.2,.25,1),wu=(-1,0,0),hl=(.46*H,-.02*H,.94*H),wd2=(1,.05,.05),tors=(-36,12,0),hrot=(-26,3,0),head=(0,10,0),eye=.7,hip=(-.03*H,0,-.12*H)),'boast')
def serafina(D):
    H=reg(D); st=dwureczna(H,hr=(.16,.30,.86),wd=(.75,-.20,.60),tors=(-22,8,0),hrot=(-18,3,0),hip=-.07); k=Kit(st,H,'two',.88,1.3,reach=1.95)
    k.slash('a1',76,-58,.98,(5,3,3,10)); k.slash('a2',-66,76,.92,(4,3,3,10)); k.smash('a3',122,-20,(6,4,4,12),jump=.45,adv=.24); k.smash('b1',122,-20,(7,4,4,11)); k.spin('b2',(5,9,3,12)); k.upper('bb',(5,4,4,11)); k.thrust('fa',.90,(5,3,4,11),reach=1.2,adv=.30); k.smash('fb',jump=.80,T=(8,6,4,11),adv=.28); k.slash('ba',78,-64,.42,(5,3,3,11),drop=.13,low=1); k.spin('sa',(3,8,3,9)); k.kicks(); k.body(); superseq(k,[('s',74,1.05),('s',-74,.85),('t',0,1.0),('o',0,.9),('s',74,1.1)],'upper')
    return finish(k,base(st,H,.17),dict(hr=(.30*H,.18*H,.92*H),wd=(.12,-.8,.7),wu=(-1,0,0),tors=(-8,10,0),hrot=(-8,3,0),head=(-2,8,0),eye=.7),'spin')
def grudzien(D):
    H=reg(D); st=jednoreczna(H,hr=(.42,.30,1.00),wd=(.85,-.15,.45),wu=(-.45,0,.85),hl=(.16,-.48,1.10),tors=(14,3,0),hrot=(10,1,0),hip=-.03); k=Kit(st,H,'one',1.10,1.1,reach=1.95,lean=.7)
    k.slash('a1',80,-54,1.02,(6,3,3,12)); k.slash('a2',-64,78,.95,(5,3,4,12)); k.spin('a3',(6,11,4,13)); k.smash('b1',122,-20,(9,4,4,13)); k.slash('b2',80,-60,1.05,(6,4,4,12)); k.upper('bb',(6,4,5,13)); k.thrust('fa',.95,(6,3,5,13),reach=1.15,adv=.26); k.smash('fb',jump=.42,T=(10,5,5,14),adv=.26); k.slash('ba',-64,74,.48,(6,3,3,12),drop=.10,low=1); k.spin('sa',(5,9,4,11)); k.kicks(); k.body(); superseq(k,[('s',76,1.05),('s',-76,.9),('o',0,1.0),('t',0,.9),('s',76,1.1)],'smash')
    return finish(k,base(st,H,.30),dict(hr=(.44*H,.16*H,1.02*H),wd=(.12,-.80,.65),wu=(1,0,0),hl=(.24*H,-.42*H,1.0*H),tors=(6,5,0),hrot=(5,1,0),head=(2,6,0),eye=.7),'boast')
def borowik(D):
    H=reg(D); st=jednoreczna(H,hr=(.34,.32,1.0),wd=(.65,.0,.8),wu=(-.8,0,.6),hl=(.14,-.38,.72),tors=(16,8,0),hrot=(12,3,0),hip=-.05); k=Kit(st,H,'one',1.0,.95,reach=1.72)
    k.slash('a1',78,-52,.95,(5,3,3,11)); k.smash('a2',112,-22,(5,3,4,12)); k.slash('a3',-68,82,.95,(6,4,4,12),adv=.22); k.smash('b1',118,-26,(8,4,4,12)); k.upper('b2',(5,4,4,12)); k.upper('bb',(6,3,5,12)); k.thrust('fa',.90,(5,3,4,12),reach=1.2,adv=.32); k.smash('fb',116,-24,jump=.55,T=(9,5,4,13),adv=.28); k.slash('ba',78,-58,.40,(5,3,3,12),drop=.12,low=1); k.spin('sa',(4,9,3,10)); k.kicks(); k.body(); superseq(k,[('s',76,.95),('s',-76,.8),('o',0,.9),('t',0,.9),('s',76,1.0)],'smash')
    return finish(k,base(st,H,.24),dict(hr=(.40*H,.14*H,.94*H),wd=(.10,-.75,.75),wu=(1,0,0),hl=(.24*H,-.30*H,.82*H),tors=(8,10,0),hrot=(6,4,0),head=(2,8,0),eye=.7),'bow')
def barnaba(D):
    H=reg(D); st=podwojna(H,hr=(.40,.36,.92),hl=(.48,-.32,.92),u=.25,tors=(-10,4,0),hrot=(-8,2,0),hip=-.05); k=Kit(st,H,'dual',.96,.4,reach=1.45); L=lewa(k,st,H,.4,1.45)
    k.thrust('a1',.98,(5,3,3,9),reach=1.10,arc=26,adv=.14); k.mv['a1']['kind']='h'; L('a2',lambda q:q.thrust('t',.95,(4,3,3,10),reach=1.12,arc=26,adv=.16)); k.mv['a2']['kind']='h'; k.spin('a3',(5,11,4,12),reach=1.15); k.smash('b1',114,-28,(8,4,4,12)); L('b2',lambda q:q.upper('t',(6,4,4,12))); k.mv['b2'].pop('pop',None); k.upper('bb',(5,4,5,12)); L('fa',lambda q:q.slash('t',82,-46,.98,(6,3,3,12),adv=.30,reach=1.15)); k.smash('fb',jump=.40,T=(9,5,5,13),adv=.28); k.slash('ba',76,-46,.50,(5,3,3,12),drop=.12,low=1); k.spin('sa',(4,10,3,11),reach=1.1); k.kicks(); k.body(); superseq(k,[('s',66,1.0),('s',-60,.95),('s',66,.85),('o',0,.95),('o',0,.95)],'upper')
    return finish(k,base(st,H,.36),dict(hr=(.48*H,.16*H,1.00*H),wd=(.4,-.4,.9),wu=(-1,0,0),hl=(.50*H,-.14*H,.96*H),wd2=(.4,.4,.9),wu2=(-1,0,0),tors=(-4,4,0),hrot=(-4,2,0),head=(0,0,0),eye=.7,hip=(-.03*H,0,-.10*H)),'boast')
