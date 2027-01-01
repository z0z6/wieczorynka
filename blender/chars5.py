# Dwunastka: piecioro z ludowych podan i obrzedow (domena publiczna, wyglad wlasny), siedmioro wymyslonych od zera.
# Na koncu groza(): charakteryzacja na Zlanocke dla wszystkich postaci.
from chars4 import *
def pudlo(P,c,sz,col,bn,mat='wood'):
    c=np.array(c,float); h=np.array(sz)/2; b=min(h)*.22; v=[];f=[]
    for z,k in((-h[2],b),(-h[2]+b,0),(h[2]-b,0),(h[2],b)): x,y=h[0]-k,h[1]-k; q=b*.9; v+=[(a*x-np.sign(a)*(0 if i else q),e*y-np.sign(e)*(q if i else 0),z) for a,e,i in((-1,-1,0),(1,-1,0),(1,-1,1),(1,1,1),(1,1,0),(-1,1,0),(-1,1,1),(-1,-1,1))]
    for i in range(3): f+=[(i*8+j,i*8+(j+1)%8,i*8+8+(j+1)%8,i*8+8+j) for j in range(8)]
    f+=[tuple(range(8))[::-1],tuple(range(24,32))]; P.add(np.array(v)+c,f,col,bn,mat)

def poludnica():   # duch letniego zaru: zgrzebna twarz, aureola z klosow, kosa
    D=dict(hip=.70,spine=.84,chest=1.03,neck=1.25,sh=1.17,shx=.17,ua=.31,fa=.31,hpx=.09,th=.31,shn=.29,ank=.10,grip=.44,obr=(.11,1.235),eyes=(0,-.16,1.45),extra=[('cp1','head',(0,.13,1.46)),('cp2','cp1',(0,.20,1.18)),('cp3','cp2',(0,.24,.90)),('sc1','chest',(.02,-.13,1.16))])
    R=Rig('poludnica',D); P=Parts(); zg=srgb('#d9bf8a'); bl=srgb('#f7efdc'); zl=srgb('#d9a032'); P.sdf(union([ell((0,-.01,1.42),(.145,.150,.170)),ell((0,-.06,1.31),(.095,.09,.07))],.04),.0125,lambda v:mix(zg,zg*.72,((np.sin(v[:,0]*130)>.3)|(np.sin(v[:,2]*130)>.3))*.5),'head','linen'); P.sdf(cone((0,0,1.32),(0,0,1.16),.050,.058),.0125,'#d9bf8a','head','linen')
    for sg in(1,-1): P.sphere((sg*.062,-.138,1.445),(.036,.022,.042),'#3a2410','head','gloss',11); P.sphere((sg*.062,-.153,1.445),(.016,.012,.020),'#ffd24a','eyes','glow',9); P.sdf(cone((sg*.02,-.158,1.505),(sg*.115,-.120,1.500),.010,.006),.0065,'#a87a2c','head','straw')
    stitch(P,[(-.055,-.145,1.335),(0,-.158,1.325),(.055,-.145,1.335)],'#7a2f1c','head',7,.016,.005)
    for i in range(34):   # promienie z klosow
        q=(i/33-.5)*4.5; d=np.array((math.sin(q),.10,math.cos(q))); o=np.array((math.sin(q)*.140,.03,1.45+math.cos(q)*.150)); l=.20+.06*(i%2); tube(P,[o,o+d*l],.0055,'#c9962f','head','straw',4); [spike(P,o+d*(l*(.55+.11*k)),d+np.array((math.cos(q)*s_,0,-math.sin(q)*s_))*.5,.075,.014,'head','#b57f1f','#f4d27a') for k in range(4) for s_ in(1,-1)]
    for i in range(30): q=(i/29-.5)*3.1; o=np.array((math.sin(q)*.135,math.cos(q)*.125+.01,1.47-.05*abs(q))); pp=curve([o,o+np.array((math.sin(q)*.06,.07,-.22)),o+np.array((math.sin(q)*.05,.11,-.55-.06*(i%3)))],12); tube(P,pp,np.linspace(.016,.004,12),['#e9cf8a','#c9a24a'][i%2],lambda v:{'head':S(1.28,1.40,v[:,2]),'cp1':(1-S(1.28,1.40,v[:,2]))*S(1.02,1.16,v[:,2]),'cp2':1-S(1.02,1.16,v[:,2])},'straw',5)
    P.sdf(union([ell((0,0,1.08),(.150,.118,.15)),ell((0,0,.90),(.110,.098,.12)),ell((0,0,.77),(.135,.122,.10))],.05),.0125,lambda v:mix(bl,zl,((abs(v[:,0])<.03)&(v[:,1]<0)&(np.sin(v[:,2]*90)>-.2))*.9),torso_w(D),'linen')
    for L_,(r1,z1,a,b) in enumerate(((.42,.12,'#f7efdc','#e0a23a'),(.34,.42,'#fbf6e8','#f0c870'))): spodnica(P,.82-.01*L_,z1,.112+.006*L_,r1,lambda t,q,a=a,b=b:mix(srgb(a),srgb(b),np.array(t**3)) if not(.70<t<.78) else zl,'linen',9+3*L_,.030,nx=84,th=.010)
    tube(P,[(math.sin(q)*.118,-math.cos(q)*.106,.845) for q in np.linspace(0,2*math.pi,30)],.016,'#c9962f','spine','straw',6)
    for k in range(5): o=np.array((.02+.03*(k-2),-.118,.84)); tube(P,curve([o,o+np.array((.02*(k-2),-.05,-.10)),o+np.array((.03*(k-2),-.07,-.24))],6),np.linspace(.007,.004,6),'#c9962f','hips','straw',4); P.sphere(o+np.array((.03*(k-2),-.07,-.24)),(.020,.020,.020),['#b9302a','#3f6fa0'][k%2],'hips','velvet',7)
    limbs(P,D,.040,lambda v:np.where((abs(v[:,0])>.66)[:,None],zg,bl),'#d9bf8a',.046,'#d9bf8a',boot('#b98a3a','#6b4a1c','straw',sz=(.048,.115,.042)),'linen','linen','linen')
    O,yf=wframe(D); drzewce(P,yf,-.48,1.10,.020,'#8a6a3a'); weapon_wrap(P,yf,.021,-.10,.10,'#b9302a',7,mat='linen'); tube(P,[O+np.array((0,-.44,0)),O+np.array((0,-.44,.10)),O+np.array((.05,-.44,.12))],.014,'#8a6a3a','weapon','wood',7); obrecz(P,yf,1.06,.020,.03,'#8e979c','weapon','brushed'); G=[]
    for t in rows(30): w_=.055*(1-t)**.55+.003; c=np.array((O[0],-(1.10+.16*math.sin(t*2.4)),O[2]+.02+.66*t)); G.append([(c[0]+(1-abs(2*u-1))*.005,c[1]+(u-.5)*2*w_,c[2]) for u in rows(5)])
    c=np.tile(srgb('#cfd6da'),(30,5,1)); c[:,4]=srgb('#ffffff'); sheet(P,np.array(G),c,'weapon','brushed',.011); return R,P,D

def licho():   # chude, garbate, z jednym okiem; na lancuchu wor z cudzym pechem
    D=dict(hip=.72,spine=.84,chest=1.02,neck=1.20,sh=1.14,shx=.185,ua=.34,fa=.35,hpx=.09,th=.32,shn=.30,ank=.10,grip=.15,chain=(.16,.50,4),kula=.17,obr=(.115,1.19),eyes=(0,-.17,1.38),extra=[('sc1','hips',(0,-.10,.78)),('sc2','sc1',(0,-.15,.54)),('cp1','chest',(0,.15,1.10)),('cp2','cp1',(0,.22,.84))])
    R=Rig('licho',D); P=Parts(); sk=srgb('#9aa08a'); s2=srgb('#666b58'); f=lambda v:mix(sk,s2,S(.15,.8,np.sin(v[:,0]*23+1)*np.sin(v[:,2]*19)*np.sin(v[:,1]*21)+.25)); P.sdf(union([ell((0,-.01,1.37),(.150,.155,.170)),ell((0,-.08,1.25),(.10,.10,.075)),cone((.13,0,1.36),(.27,.03,1.42),.040,.008),cone((-.13,0,1.36),(-.27,.03,1.42),.040,.008)],.035),.0125,f,'head','skin'); P.sdf(cone((0,.02,1.27),(0,.06,1.08),.052,.066),.013,f,'head','skin')
    P.sphere((0,-.135,1.415),(.078,.050,.072),'#f4efd8','eyes','gloss',18); P.sphere((0,-.172,1.412),(.044,.020,.044),'#c9a21f','eyes','gloss',14); P.sphere((0,-.187,1.412),(.015,.010,.034),'#120d08','eyes','gloss',9); P.sphere((.02,-.192,1.435),.009,'#ffffff','eyes','gloss',5); P.sdf(union([cone((-.095,-.120,1.470),(0,-.170,1.500),.018,.026),cone((0,-.170,1.500),(.095,-.120,1.470),.026,.018)],.02),.0105,f,'head','skin')
    tube(P,curve([(-.085,-.135,1.255),(-.02,-.178,1.232),(.05,-.172,1.245),(.095,-.130,1.275)],12),.008,'#2f2a20','head','felt',5); [P.sdf(cone((x,-.172+.9*x*x*6,1.238),(x+.003,-.176+.9*x*x*6,1.238+h),.010,.003),.006,'#e9dfb8','head','gloss') for x,h in((-.05,.034),(.015,-.030),(.06,.030))]
    for i in range(20): q=(i/19-.5)*3.2; o=np.array((math.sin(q)*.12,.05+math.cos(q)*.08,1.50-.03*abs(q))); tube(P,curve([o,o+np.array((math.sin(q)*.05,.06,-.10)),o+np.array((math.sin(q)*.08+.02*math.sin(i*3),.08,-.30-.07*(i%3)))],7),np.linspace(.008,.002,7),'#4a4a3a','head','fur',4)
    P.sdf(union([ell((0,.03,1.06),(.165,.145,.13)),ell((0,.0,.88),(.110,.100,.12)),ell((0,0,.76),(.120,.108,.09)),ell((0,.12,1.12),(.11,.07,.08))],.05),.0135,f,torso_w(D),'skin'); [tube(P,[(math.sin(q)*(.150-.02*k),-math.cos(q)*(.125-.012*k)+.02,1.05-.055*k-.03*abs(q)) for q in np.linspace(-1.1,1.1,14)],.009,'#7a7f6a','chest' if k<2 else 'spine','skin',5) for k in range(4)]
    G=np.array([[(math.sin(q)*(.175+.09*t),-math.cos(q)*(.155+.07*t)+.02,1.17-.42*t-.10*(t>.9)*abs(math.sin(q*6.5))) for q in np.linspace(.75,2*math.pi-.35,50)] for t in rows(22)]); c=np.tile(srgb('#5a4a5a'),(22,50,1)); c[6:12,10:18]=srgb('#7a5a3a'); c[10:16,30:37]=srgb('#3f5a52'); sheet(P,G,c,lambda v:{'chest':S(.86,1.06,v[:,2]),'spine':1-S(.86,1.06,v[:,2])},'linen',.014)
    for i in range(15): q=2*math.pi*i/15; l=.34+.10*(i*7%4); g=np.array([[((.125+.06*t)*math.sin(q)+(u-.5)*.085*math.cos(q)*(1-.5*t),-(.112+.06*t)*math.cos(q)+(u-.5)*.085*math.sin(q)*(1-.5*t),.80-l*t) for u in rows(4)] for t in rows(9)]); sheet(P,g,np.broadcast_to(srgb(['#5a4a5a','#4a3f4a','#6b5a4a'][i%3]),(9,4,3)).copy(),lambda v:(lambda k,m:{'hips':1-k,'thighL':k*m,'thighR':k*(1-m)})(S(.76,.50,v[:,2])*.7,S(-.1,.1,v[:,0])),'linen',.010)
    def foot(P,x,k,bn): P.sdf(union([cone((x,0,k+.04),(x,0,k-.06),.034,.042)]+[cone((x,-.02,k-.065),(x+o,-.19+abs(o)*.4,k-.08),.028,.016) for o in(-.06,0,.06)],.03),.012,f,bn,'skin')
    limbs(P,D,.038,f,'#9aa08a',.044,f,foot,'skin','skin','skin'); O,yf=wframe(D); drzewce(P,yf,-.16,.14,.019,'#5a4630'); weapon_wrap(P,yf,.020,-.09,.07,'#7a5a3a',6,mat='linen'); h0,Lc,n=D['chain']
    for i in range(9): y=h0+Lc*(i+.5)/9; bn=f'ch{min(n-1,int((y-h0)/(Lc/n)))}'; tube(P,[(O[0]+(.019*math.cos(z) if i%2 else 0),-y+.036*math.sin(z),O[2]+(0 if i%2 else .019*math.cos(z))) for z in np.linspace(0,2*math.pi,12)],.008,'#7a7f84',bn,'rust',5)
    c=O+np.array((0,-(h0+Lc),0)); bn=f'ch{n-1}'; tube(P,[c+np.array((0,.03,0)),c+np.array((0,-.03,0)),c+np.array((0,-.06,0))],[.055,.026,.045],'#8a6a44',bn,'linen',14); P.sdf(union([ell(c+np.array((0,-.20,0)),(.130,.140,.130)),ell(c+np.array((.05,-.25,.03)),(.09,.09,.09)),ell(c+np.array((-.06,-.22,-.04)),(.085,.09,.085))],.03),.0145,lambda v:mix(srgb('#8a6a44'),srgb('#5a4630'),S(.2,.8,np.sin(v[:,0]*50)*np.sin(v[:,1]*46))),bn,'linen')
    G=np.array([[c+np.array(((u-.5)*.11,-.16-.10*w,.128+.004*math.sin(u*9))) for u in rows(5)] for w in rows(5)]); sheet(P,G,np.broadcast_to(srgb('#7a3a34'),(5,5,3)).copy(),bn,'linen',.008); return R,P,D

def planetnik():   # pasterz chmur: kozuch z deszczu, broda jak cumulus, bosak do sciagania burz
    D=dict(hip=.60,spine=.76,chest=1.00,neck=1.24,sh=1.14,shx=.25,ua=.31,fa=.31,hpx=.13,th=.26,shn=.24,ank=.10,grip=.42,obr=(.17,1.22),eyes=(0,-.20,1.44),extra=[('cap1','head',(0,0,1.60)),('sc1','head',(0,-.18,1.30)),('sc2','sc1',(0,-.24,1.10)),('cp1','chest',(0,.22,1.08)),('cp2','cp1',(0,.28,.80)),('cp3','cp2',(0,.32,.54))])
    R=Rig('planetnik',D); P=Parts(); gr=srgb('#4a6a8a'); ja=srgb('#dfe9f2'); twarz(P,(0,-.01,1.40),(.175,.170,.175),'#d9ab84',1.43,0,0); eyes(P,D,.070,-.160,1.440,.025,'#dfe9f2',.050,.022,-.004); P.sdf(ell((0,-.195,1.385),(.038,.040,.034)),.0095,'#d9906a','head','leather')
    for k in range(30): q=(k%10/9-.5)*2.7; j=k//10; c=np.array((math.sin(q)*(.165-.02*j),-math.cos(q)*.150-.03-.02*j,1.315-.095*j-.03*(1-abs(q)*.5))); r_=.072-.008*abs(q)+.012*math.sin(k*2.1); P.sphere(c,(r_,r_*.9,r_),lambda v:mix(ja,srgb('#a9bfd4'),S(.02,-.05,v[:,2]-v[:,2].mean())),'head' if j==0 else 'sc1' if j==1 else 'sc2','fur',10)
    P.lathe([(.14,0),(.36,-.012),(.385,.012),(.360,.030),(.185,.045),(.165,.13),(.120,.19),(0,.20)],lambda v:np.where((abs(v[:,2]-1.585)<.022)[:,None],srgb('#e9b44c'),gr*.8),'head','felt',50,lambda p:p*np.array((1,.95,1))+np.array((0,0,1.515)))
    for k in range(16): q=k*2.4; r0=.10+.17*((k*7)%16)/16; c=np.array((math.cos(q)*r0,math.sin(q)*r0,1.66+.07*(1-r0/.27)+.02*math.sin(k))); r_=.082+.025*math.sin(k*1.7); P.sphere(c,(r_,r_,r_*.8),lambda v:mix(ja,srgb('#7f9ab8'),S(.03,-.05,v[:,2]-v[:,2].mean())),'cap1','fur',10)
    for k,(x,y) in enumerate(((.25,-.02),(-.26,.02),(.14,.22),(-.12,.24))): P.add([(x,y,1.60),(x+.035,y,1.50),(x+.008,y,1.505),(x+.03,y,1.40),(x-.03,y,1.515),(x-.002,y,1.512),(x-.025,y,1.60),(x,y-.012,1.55),(x,y+.012,1.55)],[(0,1,7),(1,2,7),(2,3,7),(3,4,7),(4,5,7),(5,6,7),(6,0,7),(1,0,8),(2,1,8),(3,2,8),(4,3,8),(5,4,8),(6,5,8),(0,6,8)],'#ffe98a','cap1','glow')
    P.sdf(union([ell((0,-.01,.80),(.265,.235,.23)),ell((0,0,1.04),(.255,.205,.20))],.07),.0175,lambda v:mix(gr,srgb('#2f4a6a'),(np.sin(v[:,0]*70+v[:,2]*24)>.55)*.8),torso_w(D),'velvet')
    for i in range(44): q=2*math.pi*i/44; spike(P,np.array((math.sin(q)*.235,-math.cos(q)*.195,1.185)),np.array((math.sin(q),-math.cos(q),-.35)),.11,.034,'chest','#a9bfd4','#ffffff')
    tube(P,[(math.sin(q)*.285,-math.cos(q)*.255-.01,.775) for q in np.linspace(0,2*math.pi,40)],.022,'#8a5a34','spine','leather',7); [P.lathe([(0,-.05),(.016,-.045),(.028,-.02),(.026,0),(.012,.03),(0,.055)],'#8fd0f0','hips','gloss',10,lambda p,x=x:p+np.array((x,-.285+.25*x*x,.70))) for x in(-.16,-.08,0,.08,.16)]
    spodnica(P,.74,.36,.255,.345,lambda t,q:ja if t>.90 else mix(gr,srgb('#2f4a6a'),np.array((math.sin(q*6.283*16+t*5)>.5)*1.)),'velvet',8,.02,prz=.22); peleryna(P,1.16,.28,.245,.42,lambda t,q:mix(srgb('#7f9ab8'),srgb('#2f3f5a'),np.array(t))*(1-.25*(math.sin(q*70+t*11)>.8)),'linen',1.45,.018,zab=.05)
    limbs(P,D,.066,lambda v:np.where((abs(v[:,0])>.80)[:,None],ja,gr),'#d9ab84',.078,'#3a4a5a',boot('#5a4634','#241a12',sz=(.080,.140,.058),up=.09),'velvet','leather','linen')
    O,yf=wframe(D); drzewce(P,yf,-.46,1.16,.021,'#8a6a44'); weapon_wrap(P,yf,.022,-.10,.10,'#4a6a8a',7,mat='linen'); obrecz(P,yf,1.08,.021,.05,'#c9d2d6','weapon','brushed'); P.lathe([(.022,1.14),(.030,1.20),(.014,1.36),(0,1.48)],'#d6dde1','weapon','brushed',10,yf); tube(P,curve([O+np.array((0,-1.14,.01)),O+np.array((0,-1.20,.13)),O+np.array((0,-1.10,.22)),O+np.array((0,-.96,.20)),O+np.array((0,-.92,.13))],18),np.linspace(.024,.004,18),'#d6dde1','weapon','brushed',8)
    for k in range(7): q=k*.9; P.sphere(O+np.array((.045*math.cos(q),-.98-.02*k,.045*math.sin(q)-.02)),(.050,.046,.050),lambda v:mix(ja,srgb('#a9bfd4'),S(.02,-.03,v[:,2]-v[:,2].mean())),'weapon','fur',8)
    return R,P,D

def zapiecek():   # domowy duch w ciele malego pieca kaflowego
    D=dict(hip=.36,spine=.46,chest=.66,neck=.84,sh=.74,shx=.215,ua=.24,fa=.23,hpx=.11,th=.15,shn=.14,ank=.07,grip=.2,obr=(.165,.86),eyes=(0,-.18,.985),extra=[('cap1','head',(0,0,1.12)),('sc1','head',(0,-.17,.90)),('tl1','hips',(0,.19,.42))])
    R=Rig('zapiecek',D); P=Parts(); kaf=srgb('#f0e6cf'); zi=srgb('#2f7a5a'); mi=srgb('#c98d3a'); twarz(P,(0,-.01,.955),(.160,.155,.150),'#d99a72',.98,0,0); eyes(P,D,.066,-.143,.985,.026,'#4a3a2e',.048,.022,.006); P.sdf(ell((0,-.180,.940),(.042,.042,.036)),.0095,'#d9705a','head','leather')
    for i in range(70): k=i%5; q=(i/69-.5)*5.2; o=np.array((math.sin(q)*.140,-math.cos(q)*.05+.045,1.06-.05*k*.3)); spike(P,o,np.array((math.sin(q)*1.,-.10*math.cos(q)+.3,.75-.25*k*.5+.3*math.sin(i*5))),.16+.05*math.sin(i*2.3),.022,'cap1' if k<2 else 'head','#6b4a34','#b98a5a')
    for i in range(36): q=(i/35-.5)*2.4; spike(P,np.array((math.sin(q)*.130,-math.cos(q)*.135-.02,.885)),np.array((math.sin(q)*.45,-.45,-1.)),.13+.07*math.cos(q),.026,'head' if i%3 else 'sc1','#6b4a34','#c99a6a')
    def kf(v):
        q=np.arctan2(v[:,0],-v[:,1]); u=(q*8/math.pi)%1; w=((v[:,2]-.36)/.088)%1; c=np.tile(kaf,(len(v),1)); d=np.hypot(u-.5,w-.5); a=np.arctan2(w-.5,u-.5); c[d<.34*(.6+.4*np.cos(4*a))]=zi; c[d<.09]=mi; c[(u<.07)|(u>.93)|(w<.08)|(w>.92)]=srgb('#8a7a62'); return c
    P.lathe([(0,.33),(.225,.33),(.245,.345),(.245,.365)]+[(.222,z) for z in np.linspace(.38,.74,46)]+[(.245,.755),(.250,.785),(.225,.80),(.17,.82),(0,.825)],lambda v:np.where(((v[:,2]<.378)|(v[:,2]>.745))[:,None],zi,kf(v)),torso_w(D),'gloss',112,lambda p:p*np.array((1,.92,1)))
    G=np.array([[(math.sin(q)*.236,-math.cos(q)*.217-.006,.44+.20*t) for q in np.linspace(-.42,.42,12)] for t in rows(10)]); sheet(P,G,np.broadcast_to(srgb('#3a3d42'),(10,12,3)).copy(),'spine','rust',.020)
    for z in(.475,.505,.535,.565): tube(P,[(math.sin(q)*.248,-math.cos(q)*.229-.007,z) for q in np.linspace(-.27,.27,9)],.0085,'#ff8a2a','spine','glow',6)
    tube(P,[(math.sin(.34)*.25,-math.cos(.34)*.235-.01,.60),(math.sin(.34)*.27,-math.cos(.34)*.262-.01,.585),(math.sin(.34)*.25,-math.cos(.34)*.235-.01,.57)],.008,'#c98d3a','spine','hammered',6); P.sdf(cone((0,.20,.42),(0,.30,.46),.030,.014),.010,'#3a3d42','tl1','rust'); tube(P,curve([(0,.17,.70),(0,.28,.74),(0,.29,.92)],9),.040,'#3a3d42','chest','rust',12); P.lathe([(.040,0),(.060,.01),(.060,.03),(.030,.05),(0,.055)],'#4c5156','chest','rust',16,lambda p:p+np.array((0,.29,.95)))
    limbs(P,D,.050,lambda v:np.where((np.sin(abs(v[:,0])*60)>.2)[:,None],srgb('#a0402a'),srgb('#f0e2c0')),'#d99a72',.060,'#5a4632',boot('#8a5a34','#3a2416','straw',sz=(.072,.120,.050)),'knit','leather','knit')
    O,yf=wframe(D); drzewce(P,yf,-.14,.20,.020,'#8a5a34'); weapon_wrap(P,yf,.021,-.08,.08,'#a0402a',6,mat='knit'); P.lathe([(.014,.18),(.013,.86)],'#4c5156','weapon','rust',10,yf); tube(P,curve([O+np.array((0,-.85,0)),O+np.array((0,-.98,0)),O+np.array((0,-1.02,.07)),O+np.array((0,-.95,.16))],14),np.r_[np.full(8,.015),np.linspace(.015,.005,6)],'#4c5156','weapon','rust',8); P.sphere(O+np.array((0,-1.00,.03)),(.026,.030,.030),'#ff8a2a','weapon','glow',8); obrecz(P,yf,.20,.018,.014); return R,P,D

def turon():   # kolednicza bestia: kozuch, drewniany leb z klapiaca szczeka, dzwon na drazku
    D=dict(hip=.56,spine=.72,chest=.98,neck=1.20,sh=1.08,shx=.27,ua=.30,fa=.30,hpx=.14,th=.24,shn=.22,ank=.10,grip=.2,obr=(.19,1.19),eyes=(0,-.25,1.46),extra=[('sc1','head',(0,-.14,1.33)),('tl1','hips',(0,.24,.60)),('tl2','tl1',(0,.32,.36)),('cap1','head',(0,0,1.58))])
    R=Rig('turon',D); P=Parts(); w1=srgb('#8a5a34'); w2=srgb('#5a3620'); dr=lambda v:mix(w1,w2,S(.1,.9,np.sin(v[:,1]*48+3*np.sin(v[:,0]*18+v[:,2]*9)))*.8)
    P.sdf(union([ell((0,-.02,1.46),(.170,.185,.150)),cone((0,-.14,1.45),(0,-.42,1.405),.125,.090)],.04),.0145,dr,'head','wood'); P.sdf(union([cone((0,-.12,1.325),(0,-.40,1.285),.090,.070)],.02),.0125,lambda v:np.where((v[:,2]>1.345)[:,None],srgb('#a01f1a'),dr(v)),'sc1','wood'); G=[(x,-.475+.18*abs(x)*6*.3,1.345) for x in np.linspace(-.070,.070,6)]
    for x,y,z in G: P.sdf(cone((x,y+.03,1.365),(x*1.05,y+.02,1.315),.017,.006),.008,'#f4ead0','head','gloss')
    P.sphere((.0,-.33,1.300),(.030,.10,.012),'#c8323a','sc1','felt',10)
    for sg in(1,-1):
        P.sphere((sg*.105,-.190,1.505),(.045,.036,.045),'#f4e7cb','head','gloss',13); P.sphere((sg*.113,-.218,1.505),(.026,.018,.028),'#a01f1a','eyes','gloss',10); P.sdf(cone((sg*.04,-.245,1.565),(sg*.165,-.155,1.580),.026,.016),.0115,'#3a2416','head','wood'); P.sphere((sg*.040,-.498,1.430),(.016,.012,.014),'#2a160c','head','gloss',7)
        tube(P,curve([(sg*.10,.0,1.56),(sg*.25,.02,1.66),(sg*.34,-.06,1.79),(sg*.26,-.16,1.88)],22),np.linspace(.055,.007,22)*(1+.08*np.cos(np.arange(22)*1.9)),'#e0cfa4','head','gloss',11); P.sdf(cone((sg*.16,.05,1.50),(sg*.29,.06,1.44),.040,.012),.0115,'#7a5238','head','fur')
        for k,cl in enumerate(('#c8322b','#e9b44c','#2f7a5a')): o=np.array((sg*.25,.02,1.655)); tube(P,curve([o,o+np.array((sg*.02*(k-1),-.02,-.13)),o+np.array((sg*.05*(k-1),-.03,-.30-.03*k))],8),[.011]*8,cl,'head','velvet',5)
    for i in range(26): q=i*2.4; P.sphere((.035*math.cos(q)*(i%5)*.6,.0+.035*math.sin(q)*(i%5)*.6,1.60+.006*(i%4)),(.022,.022,.022),['#c8322b','#f4e7cb','#e9b44c'][i%3],'cap1','velvet',6)
    P.sdf(union([ell((0,-.01,.78),(.275,.25,.24)),ell((0,0,1.04),(.265,.215,.20)),cone((0,0,1.12),(0,-.02,1.34),.16,.115)],.07),.020,'#5a4030',lambda v:{**{k:x*(1-S(1.20,1.32,v[:,2])) for k,x in torso_w(D)(v).items()},'head':S(1.20,1.32,v[:,2])},'fur')
    for d in fib(620):   # kozuch
        if d[2]>.93 or d[2]<-.90: continue
        z=.90+.33*d[2]; r_=.285-.06*max(0,d[2]); o=np.array((d[0]*r_,d[1]*r_*.88,z)); spike(P,o,d*np.array((1,1,.2))+np.array((0,0,-.75)),.135+.04*rng.random(),.034,'chest' if z>.98 else 'spine' if z>.72 else 'hips',['#4a3426','#6b4a34','#3a281e'][rng.integers(3)],['#a9835a','#c9a67a','#8a6a4a'][rng.integers(3)])
    tube(P,[(math.sin(q)*.290,-math.cos(q)*.262,.78) for q in np.linspace(0,2*math.pi,40)],.026,'#b0352a','spine','knit',7); [P.lathe([(0,.045),(.014,.045),(.022,.02),(.036,-.02),(.042,-.03),(0,-.03)],'#e9b44c','spine','hammered',14,lambda p,q=q:p+np.array((math.sin(q)*.322,-math.cos(q)*.294,.735))) for q in np.linspace(-1.2,1.2,6)]
    tube(P,curve([(0,.22,.62),(0,.33,.52),(0,.34,.30)],10),np.linspace(.024,.014,10),'#5a4030',lambda v:{'tl1':S(.38,.50,v[:,2]),'tl2':1-S(.38,.50,v[:,2])},'fur',7); [spike(P,np.array((0,.34,.32)),np.array((math.cos(q)*.4,math.sin(q)*.4,-1)),.16,.026,'tl2','#4a3426','#c9a67a') for q in np.linspace(0,6.28,9)[:-1]]
    def foot(P,x,k,bn): P.sdf(union([cone((x,0,k+.06),(x,-.03,k-.06),.072,.088),cone((x-.035,-.03,k-.05),(x-.040,-.085,k-.078),.050,.040),cone((x+.035,-.03,k-.05),(x+.040,-.085,k-.078),.050,.040)],.012),.014,dr,bn,'wood')
    limbs(P,D,.074,lambda v:mix(srgb('#5a4030'),srgb('#8a6a4a'),S(.3,.8,np.sin(v[:,0]*60)*np.sin(v[:,2]*50))),'#6b4a34',.088,'#4a3426',foot,'fur','leather','fur')
    O,yf=wframe(D); drzewce(P,yf,-.20,.66,.022,'#8a5a34'); weapon_wrap(P,yf,.023,-.10,.10,'#b0352a',8,mat='linen'); obrecz(P,yf,.60,.023,.03); c=.72; P.lathe([(0,c-.10),(.030,c-.10),(.055,c-.06),(.075,c),(.090,c+.10),(.125,c+.19),(.150,c+.22),(.150,c+.245),(.118,c+.235),(.07,c+.06),(0,c)],'#d9a032','weapon','hammered',34,yf); tube(P,[O+np.array((0,-(c+.05),0)),O+np.array((.02,-(c+.24),0))],.010,'#4c5156','weapon','rust',6); P.sphere(O+np.array((.02,-(c+.27),0)),(.034,.040,.034),'#4c5156','weapon','hammered',10)
    for k in range(4): o=O+np.array((0,-.58,0)); tube(P,curve([o,o+np.array((.03*(k-1.5),.02,-.10)),o+np.array((.05*(k-1.5),.05,-.24))],7),.009,['#c8322b','#e9b44c','#2f7a5a','#f4e7cb'][k],'weapon','velvet',5)
    return R,P,D

def miara():   # krawiecki manekin: lniany tulow na szwach, poduszeczka na szpilki zamiast glowy, centymetr zamiast bicza
    D=dict(hip=.66,spine=.80,chest=1.00,neck=1.22,sh=1.14,shx=.175,ua=.30,fa=.30,hpx=.09,th=.29,shn=.27,ank=.10,grip=.15,chain=(.16,1.05,7),kula=.05,obr=(.10,1.215),eyes=(0,-.165,1.43),extra=[('cap1','head',(0,0,1.54)),('cp1','chest',(0,.12,1.10)),('cp2','cp1',(0,.17,.84))])
    R=Rig('miara',D); P=Parts(); le=srgb('#d9c9a4'); nb=srgb('#2f4a7a'); P.sdf(ell((0,0,1.43),(.165,.160,.145)),.0135,lambda v:mix(nb,srgb('#1f2f54'),S(.55,1.,np.abs(np.cos(np.arctan2(v[:,1],v[:,0])*4)))*.9),'head','velvet'); P.lathe([(0,1.18),(.062,1.18),(.050,1.24),(.042,1.28),(.085,1.30),(.085,1.315),(0,1.32)],'#8a5a34','head','wood',24)
    for sg in(1,-1):   # oczy z guzikow
        disc(P,np.array((sg*.065,-.150,1.445)),.040,.010,'#f4ead0','head','gloss'); disc(P,np.array((sg*.065,-.162,1.445)),.026,.004,'#1a1210','eyes','gloss'); [P.sphere((sg*.065+dx,-.168,1.445+dz),(.005,.004,.005),'#f4ead0','eyes','gloss',5) for dx in(-.009,.009) for dz in(-.009,.009)]; tube(P,[(sg*.03,-.160,1.505),(sg*.105,-.130,1.500+.0)],.006,'#e9b44c','head','knit',5)
    stitch(P,[(-.05,-.148,1.365),(0,-.155,1.358),(.05,-.148,1.368)],'#c8323a','head',6,.014,.005)
    for i,d in enumerate(fib(40)):
        if d[2]<.28 or (d[1]<-.55): continue
        o=np.array((0,0,1.43))+d*np.array((.160,.155,.140)); e=o+d*(.10+.03*(i%3)); tube(P,[o,e],.0035,'#dfe6ea','cap1','brushed',4); P.sphere(e,(.013,.013,.013),['#c8323a','#e9b44c','#f4ead0','#3a9187'][i%4],'cap1','gloss',7)
    P.sdf(union([ell((0,0,1.06),(.165,.125,.145)),ell((0,0,.88),(.105,.095,.12)),ell((0,0,.74),(.150,.135,.11))],.05),.0125,'#d9c9a4',torso_w(D),'linen')
    for x in(-.075,0,.075): stitch(P,[(x*1.1,-.120+.3*x*x,1.17),(x*.6,-.100,.90),(x*1.2,-.140+.3*x*x,.72)],'#7a2f2c' if x else '#3a3a44','spine',13,.011,.004)
    for z,rr in((1.06,.168),(.875,.110)): tube(P,[(math.sin(q)*rr,-math.cos(q)*rr*.80-.002,z) for q in np.linspace(0,2*math.pi,34)],.005,'#3a3a44','chest' if z>1 else 'spine','knit',4)
    for k in range(6):   # krynolina: obrecze i zebra
        t=k/5; z=.70-.50*t; rr=.155+.235*t**.8; tube(P,[(math.cos(q)*rr,math.sin(q)*rr*.94,z) for q in np.linspace(0,2*math.pi,46)],.0095,'#8a5a34' if k%2 else '#c98d3a',lambda v:(lambda k_,l:{'hips':1-k_,'thighL':k_*l,'thighR':k_*(1-l)})(S(.66,.30,v[:,2])*.5,S(-.12,.12,v[:,0])),'wood',6)
    for i in range(12): q=2*math.pi*i/12; tube(P,[(math.cos(q)*(.155+.235*t**.8),math.sin(q)*(.155+.235*t**.8)*.94,.70-.50*t) for t in rows(9)],.0065,'#f4ead0',lambda v:(lambda k_,l:{'hips':1-k_,'thighL':k_*l,'thighR':k_*(1-l)})(S(.66,.30,v[:,2])*.5,S(-.12,.12,v[:,0])),'linen',4)
    G=np.array([[(math.sin(q)*(.160+.13*t),math.cos(q)*(.145+.13*t),.72-.34*t+.03*math.sin(q*9)*t) for q in np.linspace(-2.1,2.1,44)] for t in rows(14)]); c=np.tile(srgb('#7a2f4a'),(14,44,1)); c[12:]=srgb('#e9b44c'); sheet(P,G,c,'hips','velvet',.012)
    for sg,sd in((1,'L'),(-1,'R')): P.sphere((sg*.20,0,1.14),(.070,.064,.062),'#7a2f4a','uarm'+sd,'velvet',14); stitch(P,[(sg*.155,-.05,1.18),(sg*.165,-.06,1.10)],'#e9b44c','uarm'+sd,4,.014,.004)
    limbs(P,D,.038,lambda v:np.where((abs((abs(v[:,0])*12)%1-.5)<.07)[:,None],srgb('#8a7a5a'),le),'#8a5a34',.044,'#8a5a34',boot('#7a2f4a','#2a1018','velvet',sz=(.046,.115,.042)),'linen','wood','wood')
    O,yf=wframe(D); P.sphere(O+np.array((0,-.02,0)),(.050,.060,.050),'#c98d3a','weapon','hammered',14); drzewce(P,yf,-.10,.17,.016,'#7a2f4a',mat='leather'); h0,Lc,n=D['chain']
    for i in range(n):
        G=np.array([[(O[0]+(u-.5)*.058,-(h0+Lc/n*(i+t)),O[2]+.006*math.sin((i+t)*3)) for u in rows(4)] for t in np.linspace(-.02,1.02,13)]); c=np.tile(srgb('#f4d86a'),(13,4,1)); c[::2,0]=srgb('#1a1210'); c[6,:3]=srgb('#1a1210'); c[0]=srgb('#c8323a') if i%2 else c[0]; sheet(P,G,c,f'ch{i}','leather',.007)
    c=O+np.array((0,-(h0+Lc),0)); pudlo(P,c+np.array((0,-.025,0)),(.072,.060,.022),'#d9a441',f'ch{n-1}','hammered'); [spike(P,c+np.array((x,-.05,0)),np.array((x*3,-1,0)),.10,.012,f'ch{n-1}','#8e979c','#ffffff') for x in(-.02,.02)]; return R,P,D

def sadzyk():   # mistrz kominiarski: sadza, drabinka i wycior jak jez
    D=dict(hip=.66,spine=.81,chest=1.01,neck=1.24,sh=1.15,shx=.20,ua=.31,fa=.31,hpx=.10,th=.29,shn=.27,ank=.10,grip=.44,obr=(.13,1.225),eyes=(0,-.18,1.45),extra=[('cap1','head',(0,0,1.58)),('sc1','chest',(.06,-.14,1.16)),('sc2','sc1',(.09,-.18,.96)),('cp1','chest',(0,.16,1.08))])
    R=Rig('sadzyk',D); P=Parts(); cz=srgb('#2a2b33'); sz=srgb('#4a4c58'); twarz(P,(0,-.01,1.42),(.150,.150,.165),'#b98a68',1.44,0,0); P.sdf(union([cone((0,-.150,1.440),(0,-.215,1.395),.020,.030)],.02),.0095,'#a87858','head','leather'); eyes(P,D,.062,-.140,1.455,.024,'#14141a',.046,.016,.004)
    for c,r_ in(((.09,-.118,1.385),(.045,.020,.030)),((-.075,-.130,1.40),(.030,.016,.036)),((.0,-.140,1.535),(.07,.014,.020))): P.sphere(c,r_,'#1c1c22','head','felt',9)
    for sg in(1,-1): tube(P,curve([(sg*.005,-.180,1.365),(sg*.05,-.182,1.350),(sg*.105,-.155,1.372)],9),np.linspace(.016,.005,9),'#14141a','head','fur',7)
    P.sdf(union([ell((0,.01,1.555),(.168,.165,.055)),ell((0,.05,1.60),(.155,.140,.055))],.03),.0125,lambda v:mix(cz,sz,(np.sin(v[:,0]*60)*np.sin(v[:,1]*60)>.5)*.7),'head','felt'); G=np.array([[(math.sin(q)*(.155+.075*t),-math.cos(q)*(.150+.085*t),1.540-.03*t) for q in np.linspace(-.95,.95,20)] for t in rows(7)]); sheet(P,G,np.broadcast_to(cz,(7,20,3)).copy(),'head','leather',.016); P.sphere((0,.05,1.655),(.022,.022,.014),'#e9b44c','cap1','hammered',9)
    P.sdf(union([ell((0,0,1.06),(.190,.145,.17)),ell((0,0,.88),(.165,.140,.16)),ell((0,0,.74),(.16,.14,.11))],.06),.0145,lambda v:np.where(((abs(v[:,0])<.011)&(v[:,1]<0))[:,None],srgb('#101015'),mix(cz,sz,(np.sin(v[:,0]*33)*np.sin(v[:,2]*29)>.72)*.6)),torso_w(D),'leather')
    for z in(.86,.935,1.01,1.085): [P.sphere((sg*.055,-.146-.010*(z>1),z),(.016,.010,.016),'#e9b44c','chest' if z>.97 else 'spine','hammered',8) for sg in(1,-1)]
    tube(P,[(math.sin(q)*.178,-math.cos(q)*.158,.79) for q in np.linspace(0,2*math.pi,34)],.018,'#6b4a30','spine','leather',7); disc(P,np.array((0,-.176,.79)),.032,.010,'#e9b44c','spine','hammered')
    P.sdf(torus((0,-.01,1.235),.105,.034),.0125,'#c8482f','chest','knit'); G=np.array([[(.05+.05*t+(u-.5)*.085,-.145-.05*math.sin(t*2),1.22-.34*t) for u in rows(5)] for t in rows(13)]); sheet(P,G,np.stack([[srgb('#f4ead0') if i%4==3 else srgb('#c8482f') for _ in range(5)] for i in range(13)]),lambda v:{'sc1':S(1.0,1.10,v[:,2]),'sc2':1-S(1.0,1.10,v[:,2])},'knit',.016)
    for sg in(1,-1): tube(P,[(sg*.095,.185,.62),(sg*.095,.185,1.36)],.014,'#a9773f','cp1','wood',7)   # drabinka
    for k in range(7): tube(P,[(-.095,.185,.68+.105*k),(.095,.185,.68+.105*k)],.010,'#a9773f','cp1','wood',6)
    tube(P,[(-.05+.085*math.cos(q),.215,.95+.085*math.sin(q)) for q in np.linspace(0,12.56,44)],.012,'#c9b080','cp1','knit',5)
    spodnica(P,.76,.56,.150,.205,lambda t,q:cz,'leather',6,.008,prz=.30,ny=10); limbs(P,D,.048,lambda v:mix(cz,sz,(np.sin(v[:,0]*40)*np.sin(v[:,2]*44)>.6)*.6),'#8a6a54',.058,'#2f313a',boot('#1c1c22','#0c0c10',sz=(.064,.130,.052),up=.10),'leather','leather','linen')
    O,yf=wframe(D); drzewce(P,yf,-.50,1.02,.018,'#6b4a30'); weapon_wrap(P,yf,.019,-.10,.10,'#c8482f',7,mat='linen'); obrecz(P,yf,.96,.019,.025,'#c9d2d6','weapon','brushed'); c=O+np.array((0,-1.14,0)); P.sphere(c,(.050,.050,.050),'#4c5156','weapon','rust',10)
    for i,d in enumerate(fib(190)): tube(P,[c+d*.04,c+d*(.185+.02*(i%3))],[.0055,.003],['#1c1c22','#3a3c46'][i%2],'weapon','straw',4)
    return R,P,D

def nadawca():   # slimak listonosz: dom na plecach, czapka z trabka, stempel jak mlot
    D=dict(hip=.40,spine=.54,chest=.78,neck=.98,sh=.88,shx=.20,ua=.27,fa=.27,hpx=.10,th=.165,shn=.155,ank=.08,grip=.2,obr=(.135,.97),eyes=(0,-.13,1.36),extra=[('an1','head',(0,-.06,1.22)),('tl1','hips',(0,.20,.30)),('cp1','chest',(-.16,-.05,.66))])
    R=Rig('nadawca',D); P=Parts(); b1=srgb('#d9b98a'); b2=srgb('#a87f54'); sk=lambda v:mix(b1,b2,S(.2,.8,np.sin(v[:,0]*40)*np.sin(v[:,1]*36)*np.sin(v[:,2]*38)+.3)); P.sdf(union([ell((0,-.05,1.12),(.155,.170,.135)),cone((0,-.02,1.08),(0,.02,.84),.125,.165)],.06),.0145,sk,lambda v:{'head':S(.96,1.06,v[:,2]),'chest':1-S(.96,1.06,v[:,2])},'skin')
    for sg in(1,-1): tube(P,curve([(sg*.055,-.09,1.21),(sg*.075,-.11,1.29),(sg*.090,-.12,1.35)],9),[.026,.024,.022,.021,.020,.020,.020,.022,.024],'#d9b98a','an1','skin',9); P.sphere((sg*.092,-.125,1.375),(.046,.043,.046),'#f7f2e6','eyes','gloss',13); P.sphere((sg*.090,-.160,1.375),(.022,.014,.026),'#1a1210','eyes','gloss',9); P.sdf(cone((sg*.04,-.150,1.425),(sg*.145,-.130,1.435),.014,.010),.009,'#6b4a30','an1','fur'); tube(P,curve([(sg*.05,-.19,1.11),(sg*.07,-.24,1.10),(sg*.075,-.26,1.07)],6),np.linspace(.016,.010,6),'#c9a06a','head','skin',7)
    tube(P,curve([(-.085,-.188,1.085),(0,-.222,1.070),(.085,-.188,1.090)],11),.007,'#6b3a28','head','felt',5); [tube(P,curve([(sg*.005,-.215,1.105),(sg*.06,-.212,1.095),(sg*.12,-.175,1.115)],8),np.linspace(.015,.005,8),'#6b4a30','head','fur',6) for sg in(1,-1)]
    P.lathe([(.120,0),(.135,.005),(.135,.045),(.150,.09),(.140,.11),(0,.115)],lambda v:np.where((v[:,2]<1.268)[:,None],srgb('#c8322b'),srgb('#2f4a6a')),'head','felt',34,lambda p:p*np.array((1,1.05,1))+np.array((0,.03,1.215))); G=np.array([[(math.sin(q)*(.13+.055*t),-math.cos(q)*(.135+.07*t)+.03,1.225-.02*t) for q in np.linspace(-.8,.8,16)] for t in rows(6)]); sheet(P,G,np.broadcast_to(srgb('#1a2030'),(6,16,3)).copy(),'head','gloss',.012); disc(P,np.array((0,-.115,1.285)),.024,.010,'#e9b44c','head','hammered')
    # muszla: spirala na plecach
    for k,sg in enumerate((1,)):
        n=110; t=np.linspace(0,1,n); a=t*5.4*math.pi; rr=.265*(1-t)**.85+.018; pp=np.c_[np.zeros(n)+.075*t*np.sin(0),.27+np.cos(a+1.9)*rr,.76+np.sin(a+1.9)*rr]; rad=.155*(1-t)**.8+.022; pp[:,0]=0
        tube(P,pp,rad,lambda v:mix(mix(srgb('#c8683a'),srgb('#f0d09a'),S(-.2,.6,np.sin(np.hypot(v[:,1]-.27,v[:,2]-.76)*58))),srgb('#7a3a24'),S(.10,.16,abs(v[:,0]))*.5),lambda v:{'chest':S(.62,.80,v[:,2]),'spine':1-S(.62,.80,v[:,2])},'gloss',18)
    pudlo(P,(0,.50,.98),(.13,.05,.10),'#c8322b','chest','hammered'); pudlo(P,(0,.525,.99),(.09,.012,.014),'#1a1210','chest','gloss')
    P.sdf(union([ell((0,-.01,.60),(.195,.190,.18)),ell((0,0,.78),(.180,.155,.14))],.06),.0155,lambda v:np.where((v[:,2]>.50)[:,None],srgb('#2f4a6a'),sk(v)),torso_w(D),'felt'); [P.sphere((.0,-.185-.004*(z<.65),z),(.016,.010,.016),'#e9b44c','spine' if z<.7 else 'chest','hammered',8) for z in(.58,.66,.74)]
    for sg in(1,-1): G=np.array([[(sg*(.02+.09*u),-.150-.030*(1-u)-.012,.875-.10*t*(1-.6*u)) for u in rows(6)] for t in rows(5)]); sheet(P,G,np.broadcast_to(srgb('#c8322b'),(5,6,3)).copy(),'chest','felt',.010)
    spodnica(P,.50,.10,.185,.285,lambda t,q:mix(srgb('#d9b98a'),srgb('#a87f54'),np.array(.5+.5*math.sin(q*6.283*16))),'skin',16,.012,ny=16); P.sdf(cone((0,.20,.22),(0,.52,.09),.105,.018),.015,sk,'tl1','skin')
    pudlo(P,(-.235,-.06,.54),(.085,.20,.17),'#8a5a34','cp1','leather'); pudlo(P,(-.262,-.06,.585),(.050,.21,.09),'#6b4022','cp1','leather'); [pudlo(P,(-.225+.012*k,-.05+.03*k,.645+.012*k),(.006,.12,.08),['#fbf4e4','#f0dcc0','#dfe9f2'][k],'cp1','linen') for k in range(3)]; tube(P,curve([(-.20,-.13,.64),(-.05,-.20,.80),(.14,-.10,.93),(.12,.10,.90),(-.10,.19,.72),(-.22,.04,.64)],30),.013,'#6b4022','chest','leather',6)
    limbs(P,D,.046,lambda v:np.where((abs(abs(v[:,0])-.66)<.02)[:,None],srgb('#e9b44c'),srgb('#2f4a6a')),'#d9b98a',.060,'#d9b98a',boot('#3a2a20','#15100c',sz=(.066,.115,.048)),'felt','skin','skin')
    O,yf=wframe(D); drzewce(P,yf,-.16,.62,.021,'#a9773f'); weapon_wrap(P,yf,.022,-.09,.08,'#2f4a6a',7,mat='linen'); obrecz(P,yf,.54,.022,.02); c=O+np.array((0,-.70,0)); hx=lambda p:np.c_[p[:,0],p[:,1],p[:,2]]+c; P.lathe([(0,-.175),(.075,-.175),(.080,-.16),(.062,-.13),(.045,-.06),(.050,.05),(.085,.115),(.125,.135),(.125,.185),(0,.185)],lambda v:np.where((v[:,2]>c[2]+.125)[:,None],srgb('#c8322b'),srgb('#a9773f')),'weapon','wood',30,hx)
    P.lathe([(0,.186),(.118,.186),(.118,.200),(.100,.200),(.100,.190),(.060,.190),(.060,.200),(.040,.200),(.040,.190),(0,.190)],'#7a1f1a','weapon','leather',30,hx); return R,P,D

def szczypak():   # rak: dwa wielkie szczypce, pancerz i wachlarz ogona
    D=dict(hip=.50,spine=.64,chest=.86,neck=1.02,sh=.94,shx=.235,ua=.28,fa=.27,hpx=.13,th=.21,shn=.20,ank=.09,grip=.2,w2=1,obr=(.16,1.03),eyes=(0,-.17,1.26),extra=[('an1','head',(0,-.14,1.20)),('tl1','hips',(0,.20,.52)),('tl2','tl1',(0,.40,.38)),('tl3','tl2',(0,.56,.42))])
    R=Rig('szczypak',D); P=Parts(); p1=srgb('#b5482f'); p2=srgb('#6b241c'); br=srgb('#e9c39a'); pc=lambda v:mix(mix(p1,p2,S(-.05,.12,v[:,1])),p2,S(.55,.9,np.sin(v[:,0]*44)*np.sin(v[:,1]*40+v[:,2]*42))*.8)
    P.sdf(union([ell((0,-.02,1.13),(.170,.180,.125)),cone((0,-.12,1.18),(0,-.34,1.24),.060,.010),cone((0,0,1.10),(0,.02,.94),.13,.16)],.04),.0145,lambda v:mix(pc(v),br,S(1.09,1.04,v[:,2])*(v[:,1]<0)),lambda v:{'head':S(1.0,1.08,v[:,2]),'chest':1-S(1.0,1.08,v[:,2])},'scale')
    for sg in(1,-1):
        tube(P,[(sg*.075,-.11,1.20),(sg*.105,-.14,1.265)],[.022,.020],'#8a3020','head','scale',9); P.sphere((sg*.110,-.150,1.290),(.042,.040,.042),'#1a1210','head','gloss',12); P.sphere((sg*.113,-.182,1.300),(.016,.010,.018),'#f4d86a','eyes','gloss',8)
        for l,z,y in((.55,.20,-.34),(.34,.10,-.30)): tube(P,curve([(sg*.05,-.17,1.16),(sg*.14,y,1.16+z),(sg*(.18+.10*l),y-.02,1.18+l),(sg*(.28+.14*l),.06,1.14+l)],20),np.linspace(.010,.003,20),'#8a3020','an1','scale',5)
        for k in range(4): tube(P,curve([(sg*(.02+.022*k),-.185,1.075),(sg*(.03+.028*k),-.215,1.035),(sg*(.02+.030*k),-.21,.985)],7),np.linspace(.011,.005,7),'#d98a5a','head','scale',6)
    P.sdf(union([ell((0,-.01,.70),(.215,.195,.19)),ell((0,0,.89),(.225,.185,.15))],.07),.0165,lambda v:mix(pc(v),br,S(.16,.12,abs(v[:,0]))*(v[:,1]<-.02)),torso_w(D),'scale')
    for k in range(5): z=.62+.085*k; tube(P,[(math.sin(q)*(.222+.008*math.sin(k)),-math.cos(q)*(.198)-.002,z) for q in np.linspace(.75,2*math.pi-.75,30)],.016,'#6b241c','spine' if z<.80 else 'chest','scale',6); [spike(P,np.array((sg*.215,.02,z)),np.array((sg,.15,.35)),.075,.022,'spine' if z<.80 else 'chest','#6b241c','#e9c39a') for sg in(1,-1)]
    for k in range(6):   # odwlok
        t=k/5; y=.17+.40*t; z=.50-.13*math.sin(t*2.6); r_=.155-.055*t; P.sdf(ell((0,y,z),(r_,.062,r_*.66)),.0145,lambda v:mix(p1,p2,S(-.03,.05,v[:,2]-v[:,2].mean())),'tl1' if k<2 else 'tl2' if k<4 else 'tl3','scale')
    for a in(-1.0,-.5,0,.5,1.0): d=np.array((math.sin(a),math.cos(a)*.9,.28)); o=np.array((0,.58,.42)); s_=np.cross(d,(0,0,1)); G=np.array([[o+d*(.05+.20*t)+s_*(u-.5)*.115*math.sin(min(1,t*.85+.2)*math.pi)**.5 for u in rows(5)] for t in rows(8)]); sheet(P,G,mix(p1,br,np.broadcast_to(rows(8)[:,None]**4,(8,5))),'tl3','scale',.014)
    for sg,sd in((1,'L'),(-1,'R')): [tube(P,curve([(sg*.17,-.03,.62-.05*k),(sg*.30,-.06+.05*k,.56-.06*k),(sg*.32,-.09+.06*k,.42-.07*k)],8),np.linspace(.017,.005,8),'#8a3020','hips','scale',6) for k in range(2)]
    def foot(P,x,k,bn): P.sdf(union([cone((x,0,k+.04),(x,-.01,k-.05),.040,.050),cone((x,-.01,k-.055),(x,-.17,k-.078),.048,.016),cone((x-.02,0,k-.06),(x-.06,-.11,k-.080),.026,.010),cone((x+.02,0,k-.06),(x+.06,-.11,k-.080),.026,.010)],.03),.0125,pc,bn,'scale')
    limbs(P,D,.056,pc,'#8a3020',.064,pc,foot,'scale','scale','scale')
    for L,bn in((False,'weapon'),(True,'weaponL')):   # szczypce
        O,yf=wframe(D,L); P.sdf(union([ell(O+np.array((0,-.11,0)),(.085,.130,.105)),cone(O+np.array((0,-.18,.045)),O+np.array((0,-.40,.090)),.070,.030),cone(O+np.array((0,-.40,.090)),O+np.array((0,-.49,.035)),.030,.006)],.04),.0145,lambda v:mix(p1,p2,S(.05,-.10,v[:,2]-O[2])*.7),bn,'scale'); P.sdf(union([cone(O+np.array((0,-.20,-.065)),O+np.array((0,-.36,-.070)),.044,.026),cone(O+np.array((0,-.36,-.070)),O+np.array((0,-.46,-.005)),.026,.006)],.03),.012,'#8a3020',bn,'scale')
        for k in range(5): P.sphere(O+np.array((0,-.25-.040*k,.030+.006*k)),(.014,.014,.014),'#f4ead0',bn,'gloss',7); P.sphere(O+np.array((0,-.25-.036*k,-.034)),(.011,.011,.011),'#f4ead0',bn,'gloss',7)
        [spike(P,O+np.array((0,-.08-.07*k,.10)),np.array((0,-.3,1)),.055,.018,bn,'#6b241c','#e9c39a') for k in range(3)]
    return R,P,D

def merezka():   # pajeczyca koronczarka: cztery zapasowe rece, koronki i dwa szydelka
    D=dict(hip=.62,spine=.75,chest=.93,neck=1.13,sh=1.05,shx=.155,ua=.30,fa=.30,hpx=.09,th=.27,shn=.26,ank=.09,grip=.2,w2=1,obr=(.10,1.125),eyes=(0,-.155,1.33),extra=[('wgL','chest',(.07,.12,1.02)),('wgL2','wgL',(.40,.26,1.26)),('wgR','chest',(-.07,.12,1.02)),('wgR2','wgR',(-.40,.26,1.26)),('tl1','hips',(0,.20,.72)),('cap1','head',(0,.04,1.45))])
    R=Rig('merezka',D); P=Parts(); f1=srgb('#3a2f3f'); f2=srgb('#6b5a6b'); kr=srgb('#f4ecdc'); P.sdf(union([ell((0,-.01,1.30),(.145,.150,.145)),ell((0,-.07,1.22),(.085,.08,.06))],.04),.0125,lambda v:mix(srgb('#8a7a86'),f1,S(-.10,.04,v[:,1])),'head','fur')
    for x,z,r_ in((.052,1.325,.032),(.105,1.370,.020),(.040,1.395,.016)):
        for sg in(1,-1): y=-.150+.55*x*x*8+ (1.33-z)*-.10; P.sphere((sg*x,y+.006,z),(r_,r_*.7,r_),'#140d18','eyes','gloss',11); P.sphere((sg*x+r_*.25,y-r_*.50,z+r_*.35),r_*.28,'#ffffff','eyes','gloss',5)
    for sg in(1,-1): P.sdf(cone((sg*.028,-.140,1.215),(sg*.020,-.160,1.165),.014,.003),.007,'#f4ecdc','head','gloss')
    for i in range(3):   # koronkowy czepek
        rr=.130+.022*i; z=1.415-.035*i; tube(P,[(math.cos(q)*(rr+.008*math.cos(q*14)),math.sin(q)*(rr+.008*math.cos(q*14))+.035,z+.010*math.sin(q*14)) for q in np.linspace(0,2*math.pi,90)],.006,'#f4ecdc','cap1' if i==0 else 'head','knit',4)
    for k in range(14): q=2*math.pi*k/14; tube(P,[(math.cos(q)*.05,math.sin(q)*.05+.035,1.445),(math.cos(q)*.13,math.sin(q)*.13+.035,1.415),(math.cos(q)*.175,math.sin(q)*.175+.035,1.345)],.0045,'#f4ecdc','head','knit',4)
    P.sdf(union([ell((0,0,.98),(.140,.110,.14)),ell((0,0,.80),(.098,.088,.12)),ell((0,0,.70),(.120,.11,.08))],.05),.0125,lambda v:mix(srgb('#5a2f5a'),f1,(np.sin(np.arctan2(v[:,0],v[:,1])*12)>.3)*.5),torso_w(D),'velvet')
    for k in range(4):   # kolnierz z koronki
        rr=.10+.045*k; z=1.115-.022*k; tube(P,[(math.sin(q)*(rr+.012*math.cos(q*12)),-math.cos(q)*(rr*.90+.012*math.cos(q*12)),z) for q in np.linspace(0,2*math.pi,80)],.0055,'#f4ecdc','chest','knit',4)
    for k in range(18): q=2*math.pi*k/18; tube(P,[(math.sin(q)*.10,-math.cos(q)*.09,1.115),(math.sin(q)*.235,-math.cos(q)*.212,1.049)],.0045,'#f4ecdc','chest','knit',4)
    c=np.array((0,.34,.74)); P.sdf(union([ell(c,(.215,.245,.205)),cone((0,.08,.72),(0,.20,.73),.075,.11)],.05),.0165,lambda v:(lambda u,w:np.where(((abs(np.sin(u*3))<.16)|(abs(np.sin(w*16))<.20))[:,None]&(v[:,2]>.72)[:,None],kr,mix(f1,f2,S(.3,.8,np.sin(v[:,0]*40)*np.sin(v[:,1]*38)))))(np.arctan2(v[:,0],v[:,1]-c[1]),np.hypot(v[:,0],v[:,1]-c[1])),'tl1','fur'); P.sdf(cone((0,.55,.70),(0,.64,.66),.035,.008),.0115,'#3a2f3f','tl1','fur')
    for sg,L in((1,'L'),(-1,'R')):   # zapasowe rece
        wf=lambda v,L=L:{'wg'+L:1-S(.34,.46,abs(v[:,0])),'wg'+L+'2':S(.34,.46,abs(v[:,0]))}
        for pts in(((.07,.12,1.04),(.38,.24,1.44),(.62,.10,1.30),(.74,-.10,1.02)),((.06,.13,.96),(.40,.34,1.14),(.66,.30,.86),(.72,.18,.52))):
            q=curve(np.array(pts)*np.array((sg,1,1)),26); tube(P,q,np.interp(rows(26),[0,.3,.36,.66,.72,1],[.030,.022,.030,.018,.024,.006]),lambda v:mix(f1,srgb('#8a5a8a'),(np.sin(abs(v[:,0])*48)>.55)*.8),wf,'fur',8)
    spodnica(P,.76,.22,.105,.300,lambda t,q:kr if (t>.90 or (abs(((q*18)%1)-.5)<.07) or (abs(((t*6)%1)-.5)<.05)) else mix(srgb('#5a2f5a'),f1,np.array(t)),'velvet',9,.022,prz=.12)
    limbs(P,D,.036,lambda v:np.where((abs(v[:,0])>.60)[:,None],kr,srgb('#5a2f5a')),'#6b5a6b',.040,'#3a2f3f',boot('#2a1f2f','#120c14',sz=(.042,.110,.040)),'velvet','fur','fur')
    for L,bn in((False,'weapon'),(True,'weaponL')):
        O,yf=wframe(D,L); P.lathe([(0,-.14),(.014,-.13),(.020,-.06),(.016,.04),(.013,.12),(.012,.50),(.016,.56)],'#d9a441',bn,'hammered',12,yf); tube(P,curve([O+np.array((0,-.55,0)),O+np.array((0,-.66,0)),O+np.array((0,-.70,.035)),O+np.array((0,-.665,.065)),O+np.array((0,-.625,.050))],14),np.r_[np.linspace(.016,.014,8),np.linspace(.013,.004,6)],'#d9a441',bn,'hammered',8); weapon_wrap(P,yf,.019,-.08,.06,'#5a2f5a',6,bn,'velvet',.006)
        tube(P,curve([O+np.array((0,-.62,.03)),O+np.array((.03,-.50,-.06)),O+np.array((.0,-.30,-.09)),O+np.array((0,-.08,-.04))],16),.0045,'#f4ecdc',bn,'knit',4)
    return R,P,D

def nakret():   # blaszak na sprezyne: klucz w plecach, zarowka w glowie, klucz francuski w rece
    D=dict(hip=.54,spine=.69,chest=.93,neck=1.16,sh=1.04,shx=.245,ua=.29,fa=.29,hpx=.13,th=.23,shn=.21,ank=.10,grip=.2,obr=(.14,1.17),eyes=(0,-.17,1.36),extra=[('cap1','head',(0,0,1.50)),('cp1','chest',(0,.20,.92))])
    R=Rig('nakret',D); P=Parts(); bl=srgb('#c94a3a'); kr=srgb('#f0e2c0'); st=srgb('#a9b4ba'); pudlo(P,(0,-.01,1.345),(.320,.270,.235),'#3f8a8f','head','hammered'); pudlo(P,(0,-.150,1.345),(.270,.030,.175),'#f0e2c0','head','gloss')
    for sg in(1,-1): P.lathe([(.050,-.014),(.060,-.008),(.060,.008),(.046,.014)],'#a9b4ba','head','brushed',22,lambda p,sg=sg:np.c_[p[:,0],-p[:,2],p[:,1]]+np.array((sg*.068,-.170,1.375))); P.sphere((sg*.068,-.166,1.375),(.045,.016,.045),'#ffd27a','eyes','glow',13); P.sphere((sg*.068,-.184,1.375),(.014,.008,.022),'#1a1210','eyes','gloss',8); P.lathe([(.030,0),(.052,.005),(.052,.030),(.022,.045),(0,.048)],'#a9b4ba','head','brushed',16,lambda p,sg=sg:np.c_[sg*p[:,2],p[:,0],p[:,1]]+np.array((sg*.160,0,1.345))); tube(P,[(sg*.02,-.176,1.440),(sg*.115,-.176,1.432+.0)],.010,'#1a1210','head','rust',6)
    for k in range(7): pudlo(P,((k-3)*.027,-.168,1.283),(.018,.012,.034),'#5a666c','head','brushed')
    P.lathe([(.040,0),(.046,.01),(.040,.035)],'#a9b4ba','head','brushed',16,lambda p:p+np.array((0,0,1.462))); P.sphere((0,0,1.535),(.046,.046,.058),'#ffe08a','cap1','glow',14); tube(P,[(.052*math.cos(q),.052*math.sin(q),1.485+.075*t) for t,q in zip(rows(30),np.linspace(0,15,30))],.0045,'#a9b4ba','cap1','brushed',4)
    tube(P,[(.058*math.cos(q),.058*math.sin(q),1.10+.14*q/25.1) for q in np.linspace(0,25.1,90)],.011,'#8e979c','head','brushed',6)   # szyja ze sprezyny
    def kor(v): c=np.tile(bl,(len(v),1)); z=v[:,2]; c[(abs(z-1.045)<.012)|(abs(z-.655)<.012)]=kr; m=(v[:,1]<-.12)&(np.hypot(v[:,0],z-.86)<.105); c[m]=kr; return c
    P.lathe([(0,.60),(.17,.60),(.225,.62)]+[(.240,z) for z in np.linspace(.645,1.03,34)]+[(.225,1.06),(.150,1.10),(.080,1.115),(0,1.115)],kor,torso_w(D),'hammered',56,lambda p:p*np.array((1,.84,1)))
    for k in range(10): q=2*math.pi*k/10; tube(P,[(math.sin(q)*.082,-.212,.86+math.cos(q)*.082),(math.sin(q)*.097,-.210,.86+math.cos(q)*.097)],.0055,'#1a1210','spine','gloss',4)
    tube(P,[(0,-.214,.86),(.045,-.214,.915)],.008,'#c8322b','spine','gloss',5); P.sphere((0,-.212,.86),(.014,.010,.014),'#d9a441','spine','hammered',8)
    for z in(.64,1.035): [P.sphere((math.sin(q)*.242,-math.cos(q)*.204,z),(.012,.012,.012),'#d9a441','chest' if z>1 else 'hips','hammered',6) for q in np.linspace(0,6.28,19)[:-1]]
    tube(P,[(0,.18,.92),(0,.34,.92)],.020,'#d9a441','cp1','hammered',9); [tube(P,[(sg*(.068+.050*math.cos(q)),.35,.92+.062*math.sin(q)) for q in np.linspace(0,2*math.pi,22)],.017,'#d9a441','cp1','hammered',7) for sg in(1,-1)]
    limbs(P,D,.044,lambda v:np.where((np.sin(abs(v[:,0])*130)>0)[:,None],srgb('#8e979c'),srgb('#5a666c')),'#c94a3a',.056,lambda v:np.where((np.sin(v[:,2]*130)>0)[:,None],srgb('#8e979c'),srgb('#5a666c')),lambda P,x,k,bn:(pudlo(P,(x,-.045,k-.055),(.135,.220,.075),'#3f8a8f',bn,'hammered'),pudlo(P,(x,-.12,k-.030),(.110,.075,.045),'#f0e2c0',bn,'gloss')),'brushed','hammered','brushed')
    for sg,sd in((1,'L'),(-1,'R')): P.sphere((sg*.25,0,1.04),(.085,.080,.080),'#3f8a8f','uarm'+sd,'hammered',16)
    O,yf=wframe(D); P.lathe([(0,-.20),(.030,-.195),(.034,-.14),(.022,-.10),(.020,.50),(.030,.58)],'#8e979c','weapon','brushed',12,yf); weapon_wrap(P,yf,.022,-.09,.09,'#c94a3a',8); plyta(P,[(-.09,.0),(.07,.0),(.12,.06),(.14,.22),(.06,.25),(.045,.12),(-.045,.12),(-.06,.25),(-.14,.22),(-.13,.06)],.56,.022,'#a9b4ba','weapon','brushed',O); P.lathe([(.024,-.045),(.040,-.040),(.040,.040),(.024,.045)],'#d9a441','weapon','hammered',16,lambda p:p[:,[2,0,1]]+O+np.array((0,-.60,.02))); disc(P,O+np.array((0,.20,0)),.032,.014,'#d9a441','weapon','hammered'); return R,P,D

def ogarek():   # dopalajaca sie swieca: wosk, plomien na czubku, mosiezny gasik
    D=dict(hip=.50,spine=.64,chest=.86,neck=1.06,sh=.97,shx=.185,ua=.28,fa=.28,hpx=.09,th=.21,shn=.20,ank=.09,grip=.2,obr=(.155,1.05),eyes=(0,-.155,1.17),extra=[('cap1','head',(0,0,1.34)),('cap2','cap1',(0,0,1.44)),('sc1','chest',(.10,-.12,.90))])
    R=Rig('ogarek',D); P=Parts(); wo=srgb('#f4e6c4'); w2=srgb('#e0b878'); wk=lambda v:mix(wo,w2,S(.15,.8,np.sin(np.arctan2(v[:,0],v[:,1])*5+v[:,2]*6)*np.sin(v[:,2]*17))*.55)
    P.sdf(union([cone((0,0,.62),(0,0,1.24),.175,.150),torus((0,0,1.285),.110,.038),ell((.07,-.10,1.24),(.05,.05,.10)),ell((-.10,.05,1.22),(.05,.05,.13))],.05),.0155,wk,lambda v:{'hips':1-S(.55,.68,v[:,2]),'spine':S(.55,.68,v[:,2])*(1-S(.74,.88,v[:,2])),'chest':S(.74,.88,v[:,2])*(1-S(1.02,1.12,v[:,2])),'head':S(1.02,1.12,v[:,2])},'skin')
    for i in range(15):   # zacieki
        q=i*2.4; r0=.158
        if math.cos(q)>.45: continue
        z0=1.27-.02*(i%3); l=.16+.30*((i*5)%7)/7; pp=curve([(math.sin(q)*r0,-math.cos(q)*r0,z0),(math.sin(q)*(r0+.012),-math.cos(q)*(r0+.012),z0-l*.6),(math.sin(q)*(r0+.020),-math.cos(q)*(r0+.020),z0-l)],10); tube(P,pp,np.r_[np.linspace(.020,.014,7),[.018,.022,.012]],'#fbf2da',lambda v:{'head':S(1.02,1.12,v[:,2]),'chest':1-S(1.02,1.12,v[:,2])},'skin',7)
    for sg in(1,-1): P.sphere((sg*.060,-.140,1.170),(.030,.020,.038),'#3a2014','head','gloss',11); P.sphere((sg*.060,-.156,1.168),(.014,.010,.020),'#ffb040','eyes','glow',8); P.sdf(cone((sg*.022,-.160,1.228),(sg*.105,-.132,1.232),.014,.009),.0085,'#e0b878','head','skin')
    tube(P,curve([(-.05,-.150,1.090),(0,-.162,1.075),(.055,-.150,1.095)],9),.007,'#7a4a28','head','felt',5); P.sdf(ell((0,-.165,1.125),(.020,.026,.022)),.008,'#f0d8a8','head','skin'); tube(P,curve([(0,0,1.25),(.008,0,1.32),(-.006,0,1.375)],7),.011,'#2a1a12','head','knit',6)
    for c,r_,h,cl,bn in(((0,0),.075,.24,'#ff8a1c','cap1'),((.008,-.02),.050,.17,'#ffc84a','cap1'),((.0,-.035),.026,.10,'#fff4c8','cap1')): P.lathe([(0,0),(r_*.7,.10*h),(r_,.30*h),(r_*.80,.52*h),(r_*.42,.75*h),(r_*.14,.92*h),(0,h)],cl,lambda v:{'cap1':1-S(1.44,1.52,v[:,2]),'cap2':S(1.44,1.52,v[:,2])},'glow',18,lambda p,c=c:p+np.array((c[0],c[1],1.34)))
    P.lathe([(.15,.665),(.215,.665),(.330,.700),(.350,.735),(.342,.742),(.318,.715),(.205,.690),(.180,.720),(.172,.720)],'#d9a441','spine','hammered',56); tube(P,[(.345+.055*math.sin(q)+.0,0,.70+.060*math.cos(q)) for q in np.linspace(0,2*math.pi,20)],.014,'#d9a441','spine','hammered',7); P.lathe([(.178,.44),(.190,.46),(.182,.58),(.205,.66),(.17,.67)],'#c98d2a','hips','hammered',40)
    spodnica(P,.50,.33,.175,.225,lambda t,q:srgb('#d9a441') if t>.8 else srgb('#8a5a24'),'hammered',8,.006,prz=.2,ny=9); limbs(P,D,.042,lambda v:wk(v),'#f4e6c4',.052,wk,boot('#d9a441','#6b4a1c','hammered',sz=(.058,.110,.046)),'skin','skin','skin')
    O,yf=wframe(D); P.lathe([(0,-.16),(.018,-.155),(.022,-.10),(.016,-.04),(.015,.64)],'#d9a441','weapon','hammered',12,yf); weapon_wrap(P,yf,.018,-.09,.07,'#8a3a24',7); [obrecz(P,yf,y,.016,.010) for y in(.14,.34,.54)]; c=O+np.array((0,-.74,0)); P.lathe([(0,.150),(.016,.150),(.030,.12),(.060,.02),(.098,-.10),(.112,-.125),(.112,-.140),(.094,-.135),(.050,.01),(0,.09)],'#d9a441','weapon','hammered',30,lambda p:p[:,[0,1,2]]@np.array(M.Rotation(.5,3,'X')).T+c); tube(P,curve([O+np.array((0,-.62,0)),O+np.array((0,-.70,.07)),c+np.array((0,-.06,.12))],8),.012,'#d9a441','weapon','hammered',7); spike(P,c+np.array((0,-.02,-.02)),np.array((0,-1,-.25)),.22,.030,'weapon','#a9742a','#ffe9a8'); return R,P,D
NOWE2='poludnica,licho,planetnik,zapiecek,turon,miara,sadzyk,nadawca,szczypak,merezka,nakret,ogarek'.split(',')

# ---------------- Zlanocka: wspolna, grozna charakteryzacja ----------------
OCZY=dict(smok='#ffb01a',bazyliszek='#b8ff2a',klemens='#ff2a3a',firanka='#ff4a8a',szpulka='#ff6a1a',chochla='#d8ff3a',koszalek='#4ad8ff',twardowski='#ff3a2a',klepsydra='#ffd24a',rusalka='#7affc0',utopiec='#5affe0',grudzien='#6ad8ff',planetnik='#7ad8ff',liczyrzepa='#6affd8',skarbnik='#ff8a1a',ogarek='#ff7a1a',zapiecek='#ff7a1a',nakret='#ff2a1a',merezka='#c85aff',miara='#ff3a5a',poludnica='#ffe04a',licho='#ffcf1a',ambrozy='#a8ff4a',borowik='#c8ff3a',barnaba='#ff8a2a',lajkonik='#ffb02a',nadawca='#ffb03a')
ROGI=set('boruta,turon,smok,bazyliszek,liczyrzepa,klemens,firanka,skarbnik,klepsydra,rusalka,poludnica,merezka,nadawca,szczypak,ogarek,utopiec,strzyga,planetnik,lajkonik,borowik,barnaba'.split(','))
def obwod(P,bones,zs,nt=48):
    """promien tulowia w kazdym kierunku na danej wysokosci, z prawdziwej siatki (bez kolcow i dodatkow)"""
    V_=[]
    for v,f,c,W,mat in P.items:
        if len(v)<400: continue
        w=sum((np.broadcast_to(np.asarray(W[b],float),(len(v),)) for b in bones if b in W),np.zeros(len(v))); V_.append(v[w>.5])
    v=np.concatenate([x for x in V_ if len(x)]) if any(len(x) for x in V_) else np.zeros((1,3)); a=((np.arctan2(v[:,0],-v[:,1])/(2*math.pi))%1*nt).astype(int)%nt; r=np.hypot(v[:,0],v[:,1]); o=[]
    for z in zs:
        m=abs(v[:,2]-z)<.035; row=np.full(nt,np.nan)
        for j in range(nt):
            k=m&(a==j)
            if k.any(): row[j]=np.percentile(r[k],90)
        ok=np.where(~np.isnan(row))[0]
        if len(ok)<4: o.append(None); continue
        row=np.interp(np.arange(nt),np.r_[ok-nt,ok,ok+nt],np.tile(row[ok],3)); o.append((np.roll(row,1)+row+np.roll(row,-1))/3)
    return lambda i,q:(lambda t:(o[i][int(t)%nt]*(1-t%1)+o[i][(int(t)+1)%nt]*(t%1)))((q/(2*math.pi)%1)*nt) if o[i] is not None else None
def groza(Z,P,D,n):
    """Z: czesci zbroi; P: cialo. Plonace oczy, rogi, kly, kregoslup z kolcow, zarzace sie pekniecia, strzepy i lancuchy."""
    g=np.random.default_rng(sum(map(ord,n))); H=D['sh']/.95; zar=OCZY.get(n,'#ff4a1a'); ciem='#1c1518'
    # oczy: z prawdziwych oczu postaci, zeby zar siedzial dokladnie na nich
    pu=[]
    for v,f,c,W,mat in P.items:
        if 'eyes' in W and np.ptp(v[:,0])<.16*H+.06: pu.append((v.mean(0),np.ptp(v,0),v[:,1].min()))
    for sg in(1,-1):
        k=[q for q in pu if q[0][0]*sg>.012*H]
        if not k: continue
        b=max(k,key=lambda q:q[1][0]*q[1][2]); fr=min(q[2] for q in k); r=min(max(b[1][0]*.50,.018*H),.046*H); c=np.array((b[0][0],fr-.002*H,b[0][2]))
        Z.sphere(c,(r*.92,r*.30,r*.62),'#120a0c','eyes','gloss',12); Z.sphere(c-np.array((0,r*.20,0)),(r*.66,r*.22,r*.36),zar,'eyes','glow',12); Z.sphere(c-np.array((0,r*.36,0)),(r*.16,r*.12,r*.34),'#fff6e0','eyes','glow',7)
        tube(Z,curve([c+np.array((-sg*r*1.1,.004,r*.35)),c+np.array((0,-r*.45,r*.95)),c+np.array((sg*r*1.7,.012,r*1.75))],9),np.linspace(.013*H,.005*H,9),ciem,'head' if n!='barnaba' else 'chest','leather',6)   # gniewna powieka
        if n not in('nakret',): tube(Z,curve([c+np.array((sg*r*.2,-.001,-r*.8)),c+np.array((sg*r*.35,.002,-r*2.1)),c+np.array((sg*r*.15,.006,-r*3.2))],8),np.linspace(.0055*H,.0015*H,8),zar,'head' if n!='barnaba' else 'chest','glow',5)   # sciekajacy zar
    k=[q for q in pu if abs(q[0][0])<=.012*H]
    if k and not [q for q in pu if abs(q[0][0])>.012*H]: b=max(k,key=lambda q:q[1][0]); fr=min(q[2] for q in k); Z.sphere((0,fr-.004,b[0][2]),(.034*H,.012*H,.040*H),zar,'eyes','glow',13); Z.sphere((0,fr-.016,b[0][2]),(.007*H,.006*H,.034*H),'#1a0a06','eyes','gloss',8)
    # glowa: rogi z czarnego zelaza tam, gdzie ich jeszcze nie ma
    hv=[v for v,f,c,W,mat in P.items if 'head' in W and len(v)>1200 and np.mean(np.broadcast_to(np.asarray(W['head'],float),(len(v),)))>.5]
    if hv and n not in ROGI:
        v=hv[0]; top=np.percentile(v[:,2],97); wx=np.percentile(abs(v[:,0]),92); yc=np.median(v[:,1])
        for sg in(1,-1):
            p=curve([(sg*wx*.72,yc+.01,top-.055*H),(sg*wx*1.15,yc+.0,top+.045*H),(sg*wx*1.22,yc-.05*H,top+.15*H),(sg*wx*.92,yc-.10*H,top+.22*H)],18); tube(Z,p,np.linspace(.034*H,.004*H,18)*(1+.12*np.cos(np.arange(18)*2.2)),ciem,'head','gloss',9); tube(Z,p[4:12:3]+np.array((0,-.030*H,0)),.0045*H,zar,'head','glow',5)
    # tulow: promienie na osmiu wysokosciach
    zs=np.linspace(D['hip']+.02*H,D['chest']+.13*H,9); ob=obwod(P,('hips','spine','chest'),zs); kosc=lambda z:'chest' if z>(D['spine']+D['chest'])/2+.02 else 'spine' if z>D['hip']+.07*H else 'hips'
    def pkt(z,q,o=0.):
        t=np.clip((z-zs[0])/(zs[-1]-zs[0]),0,1)*(len(zs)-1); i=min(int(t),len(zs)-2); a,b=ob(i,q),ob(i+1,q); a=a if a is not None else b; b=b if b is not None else a
        if a is None: a=b=.18*H
        r=a*(1-(t-i))+b*(t-i)+o; return np.array((math.sin(q)*r,-math.cos(q)*r,z))
    skrz=any(e[0].startswith('wg') or e[0].startswith('cp') and e[1]=='chest' for e in D.get('extra',[])) or n in('naparstek','ambrozy','nadawca','smok','sadzyk')
    if not skrz:
        for i in range(6): z=zs[0]+(zs[-1]-zs[0])*(i+.6)/6; p=pkt(z,math.pi,-.01); spike(Z,p,np.array((0,1.,.55)),(.15+.05*math.sin(i*1.1+.6))*H,.030*H,kosc(z),ciem,'#8a8f94'); Z.items[-1]=Z.items[-1][:4]+('hammered',)
    for k in range(5):   # zarzace sie pekniecia na piersi i bokach
        q=[-.55,.45,1.25,-1.35,.05][k]; z=zs[3+k%3]+.02*H; pts=[]
        for j in range(6): pts.append(pkt(z,q,.004*H)); q+=g.uniform(-.16,.16); z-=g.uniform(.018,.040)*H
        tube(Z,pts,np.linspace(.0085*H,.002*H,6),zar,lambda v:torso_w(D)(v),'glow',5)
        for j in(1,3): e=pkt(pts[j][2]-.03*H,math.atan2(pts[j][0],-pts[j][1])+g.choice((-1,1))*.22,.004*H); tube(Z,[pts[j],e],[.0055*H,.0015*H],zar,lambda v:torso_w(D)(v),'glow',4)
    # zelazny lancuch na ukos przez piers
    N=34; pr=[]
    for i in range(N): q=2*math.pi*i/N; z=zs[5]+.105*H*math.sin(q+.5); pr.append(pkt(min(max(z,zs[0]),zs[-1]),q,.014*H))
    for i in range(N): a,b=pr[i],pr[(i+1)%N]; d=b-a; L=np.linalg.norm(d)+1e-6; F=np.array(frame(d,(0,0,1) if i%2 else (a[0]+.01,a[1],.1))); c=(a+b)/2; tube(Z,[c+F@np.array((.013*H*math.cos(t),L*.66*math.sin(t),0)) for t in np.linspace(0,2*math.pi,10)],.0042*H,'#5b5f63',kosc(c[2]),'rust',4)
    # strzepy calunu u pasa (bez przodu, zeby nie zaslaniac nog)
    zb=zs[1]
    for i in range(17):
        q=.95+(2*math.pi-1.9)*i/16; l=(.22+.13*g.random())*H; p=pkt(zb,q,.012*H); rad=np.hypot(p[0],p[1]); sz=.060*H*g.uniform(.7,1.2)
        G=np.array([[(math.sin(q)*(rad+.085*H*t)+(u-.5)*sz*math.cos(q)*(1-.65*t**2),-math.cos(q)*(rad+.085*H*t)+(u-.5)*sz*math.sin(q)*(1-.65*t**2),zb+.01-l*t) for u in rows(4)] for t in rows(8)]); c=mix(srgb('#2a1a20'),srgb('#4a1418' if i%3 else '#15181c'),np.broadcast_to(rows(8)[:,None],(8,4)))
        sheet(Z,G,c,lambda v:(lambda k_,m:{'hips':1-k_,'thighL':k_*m,'thighR':k_*(1-m)})(S(zb-.02,zb-.26*H,v[:,2])*.6,S(-.1,.1,v[:,0])),'linen',.007*H)
    # pazury z zelaza na wolnych dloniach
    for sd,sg in(('L',1),('R',-1)):
        if D.get('w2') or (sd=='R' and n!='x'): continue
        h=D['shx']+D['ua']+D['fa']; o=np.array((sg*(h+.045*H),0,D['sh']))
        for i in range(4): a=o+np.array((.01*H,(i-1.5)*.026*H-.01*H,.006*H)); tube(Z,curve([a,a+np.array((sg*.06*H,-.01*H,.018*H)),a+np.array((sg*.115*H,-.025*H,-.02*H))],7),np.linspace(.011*H,.0015*H,7),'#6f757a','hand'+sd,'brushed',6)
