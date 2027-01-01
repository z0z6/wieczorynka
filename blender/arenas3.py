# Dziesiec aren. Dobranocka: pozytywka, zima, balia, strych, chmura. Zlanocka: studnia, teatr, polana, krypta, mlyn.
from arenas2 import *
def obrot(Q,a): return np.array(M.Rotation(a,3,'Z'))
def gwiazda(X,Y,x,y,R,n=5,k=.38,f=0.): d=np.hypot(X-x,Y-y); t=np.arctan2(Y-y,X-x)+f; return d<R*(1-k+k*np.cos(n*t))
def prost(P,pts,col,mat='felt'): P.add([tuple(p) for p in pts],[(0,1,2,3),(3,2,1,0)],col,'x',mat,orient=False)
def oczy(s,c,k,col,ku=(0,0,1.)):
    """para swiecacych oczu patrzacych na srodek areny"""
    c=np.array(c,float); d=np.array(ku)-c; d/=np.linalg.norm(d); w=np.cross(d,(0,0,1)); w/=np.linalg.norm(w)
    for sg in(1,-1): q=c+w*sg*.30*k; s.P.sphere(q,(.15*k,.15*k,.10*k),col,'x','glow',9); s.P.sphere(q+d*.13*k,(.035*k,.035*k,.085*k),'#0a0406','x','gloss',6)
def swieca(s,c,h,r=.28,col='#efe2c0',pl='#ffb347'):
    c=np.array(c,float); s.lathe([(r*1.25,0),(r*1.05,.08),(r,.12),(r*.96,h*.9),(r*.80,h),(r*.3,h-.06),(0,h-.06)],col,'skin',c,16); [tube(s.P,[c+np.array((math.cos(q)*r,math.sin(q)*r,h*.96)),c+np.array((math.cos(q)*r*1.10,math.sin(q)*r*1.10,h*(.55+.25*math.sin(q*3))))],[r*.10,r*.17],col,'x','skin',5) for q in(.5,2.2,4.1)]; s.lathe([(0,0),(.10,.10),(.13,.24),(.07,.44),(0,.62)],pl,'glow',c+np.array((0,0,h)),10)
def posada(s,prof,col,mat): s.P.lathe(prof,col,'x',mat,110)

def pozytywka(Mt):
    s=A(71); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; c=mix(srgb('#7a2436'),srgb('#5a1626'),np.clip(.5+.5*np.sin(q*2.6),0,1)); zl=srgb('#e3b04b'); kr=srgb('#f6ead0')
        for R,w in((5.02,.07),(4.55,.03),(3.05,.05),(2.85,.02),(1.20,.04)): c[abs(q-R)<w]=zl
        s_=((a*9/math.pi)%1-.5)*math.pi/9*q; z=q-3.80; c[((s_/.30)**2+(z/.52)**2<1)&((s_/.21)**2+(z/.42)**2>1)]=zl; d=np.hypot(s_,z); t=np.arctan2(z,s_); c[d<.22*(.62+.38*np.cos(5*t))]=kr; c[d<.06]=srgb('#e58d78')
        f=abs(((a*18/math.pi)%1)-.5)*2; c[(abs(q-4.78-.10*np.cos(a*36))<.035)]=kr
        for k in range(8): x,y=2.0*math.cos(k*math.pi/4),2.0*math.sin(k*math.pi/4); c[gwiazda(X,Y,x,y,.34,5,.36,k)]=zl
        c[(np.hypot(X,Y)<.92)&(np.hypot(X-.30,Y-.15)>.74)]=zl; return c
    s.floor(fl,'gloss'); s.rim('#e3b04b','#b57f2a','hammered',studs='#f6ead0')
    posada(s,[(RR+.40,-.5),(RR+.55,-.8),(RR+.55,-2.6),(RR+.85,-2.8),(RR+.85,-3.2),(RR+.5,-3.3)],lambda v:np.where((np.sin(np.arctan2(v[:,1],v[:,0])*30)>.86)[:,None]|(v[:,2]<-2.75)[:,None],srgb('#e3b04b'),srgb('#2f6f64')),'velvet'); s.ground(lambda X,Y:FL+.7+0*X,lambda X,Y,Z:mix(srgb('#a86d3a'),srgb('#7a4a24'),.5+.5*np.sin(Y*3.1+.5*np.sin(X*.7))),'wood',n=91)
    z=FL+.7; i=0
    for a0 in np.linspace(.2,6.1,46):   # ksiazki stoja dookola polki
        if 4.2<a0<5.2: continue
        R=15.5+.5*math.sin(i*2.3); h=r.uniform(5.5,9.5); w=r.uniform(.9,1.9); cl=['#8f2f28','#2f6f64','#d9a441','#2f4a7a','#c9785f','#6b4a7a','#e9dcc0'][i%7]; x,y=R*math.cos(a0),R*math.sin(a0); tl=r.normal()*.03; s.box((x,y,z+h/2),(3.2,w,h),cl,'leather',a0,0,tl,bev=.16)
        ca,sa=math.cos(a0),math.sin(a0); [s.box((x-ca*1.62,y-sa*1.62,z+h*q),(.06,w*.80,.16),'#e9c36a','hammered',a0,0,tl,bev=.02) for q in(.2,.26,.78)]; i+=1
    # cylinder z kolcami i grzebien
    g=Parts(); g.lathe([(0,-3.2),(1.5,-3.2),(1.6,-3.1),(1.6,3.1),(1.5,3.2),(0,3.2)],'#d9a441','x','hammered',50); [g.sphere((1.62*math.cos(k*2.4),1.62*math.sin(k*2.4),-2.9+5.8*((k*17)%89)/89),(.09,.09,.09),'#f4e7cb','x','brushed',5) for k in range(150)]; Rm=np.array(M.Rotation(.55,3,'Z')@M.Rotation(math.pi/2,3,'X')); g.items=[(q[0]@Rm.T,)+tuple(q[1:]) for q in g.items]; s.rot.append((g,(-9.8,4.6,z+2.0),round(math.degrees(.55-math.pi/2)),4))
    for k in range(18): b=np.array((-8.6+.30*k*math.cos(.55-math.pi/2)*1.1+2.2,4.6+.30*(k-9)*math.sin(.55-math.pi/2)*1.1+.9,z+1.7)); s.box(b,(1.5+.05*k,.20,.12),'#c9d2d6','brushed',.55,bev=.02)
    # klucz do nakrecania, lampka, kalamarz, okulary
    g=Parts(); tube(g,[(0,0,0),(0,0,2.4)],.28,'#e3b04b','x','hammered',12); [tube(g,[(sg*(.95+.75*math.cos(q)),.85*math.sin(q),2.6) for q in np.linspace(0,2*math.pi,24)],.20,'#e3b04b','x','hammered',9) for sg in(1,-1)]; a=-.5; Rm=np.array(M.Rotation(a+math.pi/2,3,'Z')@M.Rotation(math.pi/2,3,'X')); g.items=[(q[0]@Rm.T,)+tuple(q[1:]) for q in g.items]; s.rot.append((g,(math.cos(a)*(RR+.6),math.sin(a)*(RR+.6),-1.7),round(math.degrees(a)),5))
    c=(9.2,8.2,z); s.lathe([(0,0),(1.6,0),(1.7,.2),(.5,.5),(.24,1.0),(.22,5.2)],'#d9a441','hammered',c,40); s.lathe([(2.7,4.4),(1.4,6.9)],'#ffd08a','glow',c,44); s.lathe([(2.74,4.3),(2.78,4.5),(2.70,4.56)],'#c94a3b','velvet',c,44); c=(8.8,-7.8,z); s.lathe([(0,0),(1.5,0),(1.6,.3),(1.6,1.6),(1.1,2.0),(.7,2.1),(.7,2.7),(.85,2.8),(.85,2.95),(.6,2.95)],'#2f4a7a','gloss',c,40); tube(P,curve([(8.8,-7.8,z+1.5),(9.6,-7.2,z+5),(10.6,-6.9,z+8.0)],10),np.linspace(.07,.05,10),'#f4ead0','x','gloss',6)
    for k in range(9): q=k*.33; G=np.array([[np.array((8.8+.8*t*2.0,-7.8+.45*t*2,z+3.6+4.6*t))+np.array((-.6,.8,0))*(u-.5)*1.5*math.sin(min(1,t*.9+.1)*math.pi)**.6 for u in rows(5)] for t in rows(12)]) if k==0 else None; (sheet(P,G,mix(srgb('#fbf6ea'),srgb('#8fb0c0'),np.broadcast_to(rows(12)[:,None],(12,5))),'x','feather',.04) if k==0 else None)
    for k in range(20): a=r.random()*6.283; q=r.uniform(7,13); b=np.array((q*math.cos(a),q*math.sin(a),r.uniform(1.5,7))); P.sphere(b,(.22,.22,.16),'#e3b04b','x','hammered',9); tube(P,[b+(.18,0,0),b+(.18,0,.95),b+(.55,0,.75)],.05,'#e3b04b','x','hammered',5)
    s.dome(lambda v:mix(mix(srgb('#7a4a3a'),srgb('#3a2434'),S(-.05,.4,v[:,2]/24)),srgb('#1a1420'),S(.4,.95,v[:,2]/24))*(.9+.1*np.sin(np.arctan2(v[:,1],v[:,0])*40))[:,None]); return s.build(Mt)

def zima(Mt):
    s=A(72); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; c=mix(srgb('#cfe6f2'),srgb('#8fbcd6'),np.clip(.5+.5*np.sin(X*1.2+np.sin(Y*.9)*1.5),0,1)); bi=srgb('#f8fcff')
        for x0,y0,R in((.6,.4,2.4),(-1.2,.8,3.1),(.9,-1.6,2.0),(-.5,-.6,1.2),(1.8,1.6,3.4)): c[abs(np.hypot(X-x0,Y-y0)-R)<.022]=bi
        for k in range(12): t=k*math.pi/6; u=X*math.cos(t)+Y*math.sin(t); w=-X*math.sin(t)+Y*math.cos(t); c[(u>0)&(u<1.55)&(abs(w)<.05)]=bi; [c.__setitem__((abs(w-sg*(u-u0))<.035)&(u>u0)&(u<u0+.34),bi) for u0 in(.6,1.0) for sg in(1,-1)]
        ck=abs(np.sin(a*2.1+np.sin(q*1.7)*.8)); c[(ck<.010)&(q>2.2)&(q<4.7)]=srgb('#eaf6fc'); return mix(c,bi,S(4.35,4.95,q+.16*np.sin(a*11)+.08*np.sin(a*23)))
    s.floor(fl,'gloss'); posada(s,[(RR-.05,-.05),(RR+.05,.10),(RR+.45,.20),(RR+.9,.05),(RR+1.5,-.9),(RR+2.6,-2.6),(RR+4,-3.9)],lambda v:mix(srgb('#f6fbff'),srgb('#b9d4e6'),S(-.5,-3.5,v[:,2])),'felt')
    h=lambda X,Y:FL+.6*np.sin(X*.35)*np.cos(Y*.31)*S(6,10,np.hypot(X,Y))+2.6*S(11,21,np.hypot(X,Y))*(1+.35*np.sin(X*.3+Y*.25)); s.ground(h,lambda X,Y,Z:mix(srgb('#f4faff'),srgb('#a9c8de'),.5+.5*np.sin(X*.8)*np.cos(Y*.7)),'felt'); H=lambda x,y:float(h(np.array(x),np.array(y)))
    for x,y,a in s.ringpos(24,10.5,19):   # swierki
        k=r.uniform(.8,1.7); z=H(x,y); s.lathe([(.28,-.3),(.25,1.0)],'#5a3a24','wood',(x,y,z),9,sc=k)
        for j in range(4): s.lathe([(1.75-.38*j,.7+.95*j),(1.60-.38*j,.78+.95*j),(.30,2.0+.95*j),(0,2.1+.95*j)],lambda v,j=j,z=z,k=k:mix(srgb('#2f6a58'),srgb('#f4faff'),S(.95+.95*j,1.5+.95*j,(v[:,2]-z)/k+.25*np.sin(v[:,0]*6)*np.cos(v[:,1]*6))),'felt',(x,y,z),14,sc=k)
    for i,(x,y,k,cl) in enumerate(((-10.4,6.2,1.15,'#c9584a'),(9.8,8.0,1.3,'#d9a441'),(-7.0,-11.2,1.0,'#3f8a8a'),(12.0,-5.0,1.2,'#8a5a7a'),(1.5,13.2,1.25,'#c9785f'))):   # domki
        z=H(x,y)-.2; a=math.atan2(y,x); ca,sa=math.cos(a),math.sin(a); s.box((x,y,z+1.3*k),(2.6*k,3.2*k,2.6*k),cl,'planks',a,bev=.10)
        for sg in(1,-1): w=np.array((-sa,ca,0)); G=np.array([[np.array((x,y,z+2.45*k+1.55*k*(1-t)))+w*sg*2.05*k*t+np.array((ca,sa,0))*(u-.5)*3.4*k for u in rows(6)] for t in rows(6)]); sheet(P,G,'#f8fcff','x','felt',.34*k)
        for dy in(-.8,.8): q=np.array((x-ca*1.33*k-sa*dy*k,y-sa*1.33*k+ca*dy*k,z+1.45*k)); s.box(q,(.10,.75*k,.85*k),'#ffcf7a','glow',a,bev=.02); s.box(q-np.array((ca,sa,0))*.05,(.10,.08,.95*k),'#f4ead0','wood',a,bev=.02); s.box(q-np.array((ca,sa,0))*.05,(.10,.85*k,.08),'#f4ead0','wood',a,bev=.02)
        s.box((x+ca*.5-sa*.7*k,y+sa*.5+ca*.7*k,z+4.2*k),(.55*k,.55*k,1.3*k),'#8a4a3a','stone',a,bev=.06); [P.sphere((x+ca*.5-sa*.7*k+.14*j,y+sa*.5+ca*.7*k,z+5.2*k+.55*j),(.26+.08*j,)*3,'#dfeaf2','x','fur',8) for j in range(4)]
    for x,y in((-7.6,-2.8),(7.8,2.2),(3.4,-8.4),(-3.2,8.6)): z=H(x,y); s.lathe([(.34,0),(.16,.3),(.11,.5),(.10,4.4),(.34,4.6)],'#2f3f4a','hammered',(x,y,z),12); s.lathe([(.30,4.65),(.40,5.4)],'#ffd488','glow',(x,y,z),8); s.lathe([(.52,5.4),(.2,5.85),(0,5.95)],'#f4faff','felt',(x,y,z),12)
    def sky(v): z=v[:,2]/24; return mix(mix(srgb('#7fa8c8'),srgb('#2f5a8a'),S(-.02,.35,z)),srgb('#142a4a'),S(.3,.9,z))
    s.dome(sky); P.sphere((-7,20,11.5),(1.9,1.9,1.9),'#fff8e0','x','glow',22)
    for i in range(90): e=r.uniform(.25,1.4);a=r.random()*6.283; P.sphere((23*math.cos(e)*math.cos(a),23*math.cos(e)*math.sin(a),23*math.sin(e)),r.uniform(.04,.10),'#f4faff','x','glow',4)
    for k in range(3): a=.8+k*2.0; tube(P,[(22.5*math.cos(a)*math.cos(e),22.5*math.sin(a)*math.cos(e),22.5*math.sin(e)) for e in np.linspace(.35,1.25,22)],np.sin(rows(22)*math.pi)*.16+.01,'#b9d8ea','x','sky',5)   # odblask szkla
    return s.build(Mt)

def balia(Mt):
    s=A(73); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; i=np.floor((X+6)/1.18); u=((X+6)/1.18)%1; g=.5+.5*np.sin(Y*2.1+i*1.7+1.6*np.sin(X*3+i)); c=mix(mix(srgb('#e0b47a'),srgb('#b98248'),g),srgb('#c99a5f'),((i%3)==1)*.5); c[np.minimum(u,1-u)<.022]=srgb('#5a3820')
        for R,w,cl in((4.95,.10,'#2f8a94'),(4.70,.03,'#f6f0e0')): c[abs(q-R)<w]=srgb(cl)
        for k in range(3): z=Y-.55+.55*k; c[(abs(z-.16*np.sin(X*3.2+k))<.055)&(abs(X)<1.9-.25*k)]=srgb('#2f8a94')
        c[(np.hypot(X,Y)<2.55)&(np.hypot(X,Y)>2.45)]=srgb('#f6f0e0'); return c
    s.floor(fl,'wood'); s.rim('#c98d4e','#8a5a2e','wood',studs='#d9dfe2'); W=-2.2
    wa=lambda X,Y:W+.10*np.sin(X*1.1+Y*.4)+.08*np.sin(Y*1.4-X*.5)+.10*np.sin(np.hypot(X,Y)*2.4)*np.exp(-np.maximum(np.hypot(X,Y)-5,0)*.16); s.ground(wa,lambda X,Y,Z:mix(mix(srgb('#5fc0c4'),srgb('#2f8a9c'),.5+.5*np.sin(X*.9)*np.cos(Y*.8)),srgb('#e0f6f6'),np.clip(S(.06,.16,Z-W),0,1)*.6),'gloss',L=40,n=161)
    n=44   # klepki balii
    for i in range(n): a=2*math.pi*i/n; s.box((18.2*math.cos(a),18.2*math.sin(a),2.6),(.7,2.52,12.5),['#c9935a','#b57f48','#d9a56a'][i%3],'planks',a,bev=.14)
    for z in(-.4,5.6): s.lathe([(17.9,z-.35),(17.72,z-.3),(17.72,z+.3),(17.9,z+.35)],'#b8c2c6','hammered',seg=88); P.items[-1]=(P.items[-1][0],[x[::-1] for x in P.items[-1][1]])+P.items[-1][2:]
    # mydlo, gabka, lodki, piana, szczotka
    for x,y,a,cl in((-9.5,4.5,.5,'#f0a8a0'),(10.6,-6.0,-.6,'#a8d8b8')): s.box((x,y,W+.5),(4.2,2.7,1.5),cl,'skin',a,.06,.05,bev=.55); s.box((x,y,W+1.30),(2.6,1.3,.10),'#ffffff','skin',a,.06,.05,bev=.05)
    f=lambda p:np.maximum(np.linalg.norm(np.maximum(abs(p-np.array((9.6,6.4,W+.7)))-np.array((1.9,1.3,.55)),0),axis=-1)-.35,0)-.02-.10*np.maximum(np.sin(p[...,0]*5)*np.sin(p[...,1]*5.4)*np.sin(p[...,2]*5.2+1),.45)+.045; f.b=(np.array((7.2,4.6,W-.4)),np.array((12.,8.2,W+1.8))); P.sdf(f,.10,'#f0c040','x','knit')
    for x,y,a,cl in((-6.8,-8.4,.9,'#f8f4ea'),(4.2,9.6,2.4,'#f0d8c8'),(-11.8,-3.2,-.4,'#dfeaf2')):   # papierowe lodki
        ca,sa=math.cos(a),math.sin(a); T=lambda p:np.array((x+ca*p[0]-sa*p[1],y+sa*p[0]+ca*p[1],W+p[2])); q=[T(p) for p in((-2.2,0,1.5),(2.2,0,1.5),(1.1,.8,0),(-1.1,.8,0),(1.1,-.8,0),(-1.1,-.8,0),(0,0,2.5),(1.05,0,.3),(-1.05,0,.3),(0,.85,1.1),(0,-.85,1.1))]
        P.add(q,[(0,3,2,1),(1,2,3,0),(0,1,4,5),(5,4,1,0),(6,8,7),(7,8,6),(2,3,5,4)],cl,'x','linen',orient=False)
        if cl=='#f0d8c8': tube(P,[T((0,0,2.5)),T((0,0,3.3))],.03,'#8a5a34','x','wood',5); prost(P,[T((0,0,3.3)),T((.8,0,3.1)),T((.8,0,2.75)),T((0,0,2.8))],'#c8482f')
    for i in range(150):   # piana i banki
        a=r.random()*6.283; q=r.uniform(6.4,17) if i<105 else r.uniform(6,15); k=r.uniform(.2,.75); z=W+k*.3 if i<105 else r.uniform(-.5,8.5); k=k if i<105 else k*.75; P.sphere((q*math.cos(a),q*math.sin(a),z),(k,k,k*.9),lambda v,i=i:mix(srgb('#ffffff'),srgb(['#bfe8f0','#f4c8dc','#cfeecb'][i%3]),.5+.5*np.sin(v[:,2]*7+v[:,0]*5)),'x','gloss',12)
    c=(2.0,-12.6,W); s.box((c[0],c[1],W+.7),(5.2,1.7,.55),'#c98d4e','wood',.25,bev=.2); [tube(P,[(c[0]+(i%13-6)*.37+(i//13-2)*-.08,c[1]+(i//13-2)*.32+(i%13-6)*.09,W+.95),(c[0]+(i%13-6)*.39+(i//13-2)*-.08,c[1]+(i//13-2)*.35+(i%13-6)*.09,W+1.75)],.07,'#f4ead0','x','straw',4) for i in range(65)]
    def kaf(v): a=np.arctan2(v[:,1],v[:,0]); u=(a*26/math.pi)%1; w=(v[:,2]/1.5)%1; c=np.tile(srgb('#e6f0ec'),(len(v),1)); c[(np.floor(v[:,2]/1.5)==7)]=srgb('#5fb0b0'); c[(u<.05)|(w<.05)]=srgb('#a9c0bc'); return c*(.55+.45*S(3,16,v[:,2]))[:,None]
    s.dome(lambda v:mix(srgb('#bfe0dc'),srgb('#f6ead0'),S(.3,1,v[:,2]/24))); P.sphere((6,19,13),(2.2,2.2,2.2),'#fff0c8','x','glow',20); return s.build(Mt)

def strych(Mt):
    s=A(74); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; c=mix(srgb('#f2e4c4'),srgb('#d9bf90'),np.clip(.35+.35*np.sin(X*.9+1.4*np.sin(Y*.7))+.3*S(2.5,5,q),0,1)); cz=srgb('#b9382c'); ni=srgb('#2f5a7a')
        c[abs(q-4.90)<.11]=cz; c[abs(q-4.62)<.03]=ni; s_=((a*8/math.pi)%1-.5)*math.pi/8*q; c[(abs(s_)+abs(q-3.95)*.75<.34)&(abs(s_)+abs(q-3.95)*.75>.24)]=ni; c[(abs(s_)+abs(q-3.95)*.75<.13)]=cz
        for k in range(8): t=k*math.pi/4; u=X*math.cos(t)+Y*math.sin(t); w=-X*math.sin(t)+Y*math.cos(t); m=(u>0)&(u<2.1)&(abs(w)<.42*(1-u/2.1)*np.minimum(1,u*2.2)); c[m&(w>0)]=cz; c[m&(w<=0)]=srgb('#e9b44c')
        c[abs(q-2.45)<.03]=ni; return c
    s.floor(fl,'leather'); s.rim('#b9382c','#8a241c','wood',studs='#e9b44c')
    posada(s,[(RR+.25,-.5),(RR+.20,-3.7),(RR+.55,-3.75),(RR+.55,-4.1)],lambda v:np.where((v[:,2]<-3.6)[:,None],srgb('#b9382c'),srgb('#2f5a7a')),'wood')
    for i in range(20): a=2*math.pi*i/20; b=a+math.pi/20; R=RR+.36; tube(P,[(R*math.cos(a),R*math.sin(a),-.5),(R*math.cos(b),R*math.sin(b),-3.7)],.07,'#f4ead0','x','knit',6); tube(P,[(R*math.cos(b),R*math.sin(b),-3.7),(R*math.cos(a+math.pi/10),R*math.sin(a+math.pi/10),-.5)],.07,'#f4ead0','x','knit',6); s.box((R*math.cos(b),R*math.sin(b),-2.9),(.12,.45,.6),'#8a5a34','leather',b,bev=.04)
    s.ground(lambda X,Y:FL-.05+0*X,lambda X,Y,Z:mix(srgb('#8a6238'),srgb('#5f4024'),.5+.5*np.sin(X*.8+.6*np.sin(np.floor(Y/1.4)*3)))*np.where((abs((Y/1.4)%1-.5)>.46)[...,None],.45,1),'planks',n=221)
    def kufer(x,y,a,k,cl,otw=0): s.box((x,y,FL+1.1*k),(2.6*k,4.2*k,2.2*k),cl,'leather',a,bev=.14); s.box((x,y,FL+2.55*k),(2.7*k,4.3*k,.75*k),cl,'leather',a,bev=.3); [s.box((x-math.sin(a)*q*k,y+math.cos(a)*q*k,FL+1.5*k),(2.76*k,.30*k,2.95*k),'#c98d3a','hammered',a,bev=.05) for q in(-1.4,0,1.4)]
    kufer(-9.8,5.6,2.6,1.25,'#6b3a24'); kufer(10.5,4.4,.4,1.05,'#2f5a5a'); kufer(9.9,4.1,.55,.7,'#8a2f28'); P.items[-1:]=P.items[-1:]
    for i,(x,y,z_,sz,cl,a) in enumerate(((7.6,-9.4,.6,(4.6,3.2,1.2),'#b57f48',.3),(7.8,-9.2,1.75,(4.0,2.8,1.1),'#2f6f64',.1),(7.5,-9.5,2.75,(3.2,2.3,.9),'#c94a3b',.5),(-8.4,-9.0,1.1,(3.0,3.0,2.2),'#d9c49a',.8),(-6.0,-10.4,.8,(2.2,2.2,1.6),'#d9b98a',.2))): s.box((x,y,FL+z_),sz,cl,'leather' if i<3 else 'linen',a,bev=.16); s.box((x,y,FL+z_),(sz[0]*1.01,sz[1]*.10,sz[2]*1.01),'#8a5a34','leather',a,bev=.02)
    c=np.array((-3.2,11.2,FL+4.0)); P.sphere(c,(1.9,1.9,1.9),lambda v:np.where(((np.sin(v[:,0]*2.1+1)*np.cos(v[:,1]*1.8)*np.sin(v[:,2]*1.9+.6))>.10)[:,None],srgb('#8fae5a'),srgb('#3f8a9c')),'x','gloss',30); tube(P,[c+np.array((2.15*math.sin(q)*.9,2.15*math.sin(q)*-.3,2.15*math.cos(q))) for q in np.linspace(-.2,3.4,26)],.10,'#d9a441','x','hammered',7); s.lathe([(1.5,0),(1.3,.3),(.3,.6),(.2,1.9)],'#8a5a34','wood',c-np.array((0,0,4.0)),30)
    for i in range(4):   # pilki i klocki
        x,y=[(4.4,10.2),(-11.8,-2.2),(12.4,-2.6),(1.2,-10.8)][i]; k=[1.3,.95,1.15,.8][i]; P.sphere((x,y,FL+k),(k,k,k),lambda v,x=x,y=y,i=i:np.where((np.floor(np.arctan2(v[:,1]-y,v[:,0]-x)*3/math.pi)%2==0)[:,None],srgb(['#c8482f','#2f6f8a','#e9b44c','#8a5a8a'][i]),srgb('#f4ead0')),'x','gloss',24)
    for i,x in enumerate((-14,-7,0,7,14)):   # krokwie
        for sg in(1,-1): tube(P,[(x,sg*19,1.5),(x,sg*1.0,15.5)],.55,'#5f4228','x','wood',7)
        s.box((x,0,11.0),(.8,16,.8),'#6b4a2c','wood',bev=.1)
    for sg in(1,-1):
        for k in range(15): t=k/14; G=np.array([[(-20+40*u,sg*(20-19.5*t),1.0+15.2*t+.35) for u in rows(24)] for t in(t,t+.066)]); sheet(P,G,np.broadcast_to(srgb(['#6b4a2c','#7a5634','#5f4026'][k%3])*.8,(2,24,3)).copy(),'x','planks',.12)
    def sz(v): return mix(srgb('#7a5a3a'),srgb('#3f2c1c'),S(-4,8,v[:,2]))
    s.dome(sz,R=21.5); P.lathe([(0,0),(2.7,0)],'#ffe6b0','x','glow',40,lambda p:np.c_[p[:,2]*0+20.0,p[:,0],p[:,1]+4.6]); tube(P,[(19.9,2.85*math.cos(q),4.6+2.85*math.sin(q)) for q in np.linspace(0,2*math.pi,44)],.28,'#8a5a34','x','wood',8); [tube(P,[(19.85,a,b),(19.85,c_,d)],.14,'#8a5a34','x','wood',6) for a,b,c_,d in((-2.7,4.6,2.7,4.6),(0,1.9,0,7.3))]
    for i in range(3): x,y=[(-5.6,7.4),(6.8,6.6),(-7.6,-4.2)][i]; tube(P,[(x,y,12),(x,y,6.6-.4*i)],.03,'#f4ead0','x','felt',4); P.sphere((x,y,6.0-.4*i),(.55,.55,.55),'#e9b44c','x','gloss',14); [tube(P,[(x,y,6.0-.4*i),(x+math.cos(q)*1.6,y+math.sin(q)*1.6,6.0-.4*i+.3*math.sin(q*2))],.03,'#8e979c','x','brushed',4) for q in(0,2.1,4.2)]; [P.sphere((x+math.cos(q)*1.6,y+math.sin(q)*1.6,6.0-.4*i+.3*math.sin(q*2)),(.24,.24,.24),['#c8482f','#5fb0b0','#d9a56a'][j],'x','gloss',10) for j,q in enumerate((0,2.1,4.2))]
    return s.build(Mt)

def chmura(Mt):
    s=A(75); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; c=mix(srgb('#f8f0ea'),srgb('#e0c8dc'),np.clip(.5+.5*np.sin(X*.8+np.sin(Y*.9)*1.4),0,1)); u=(X+Y)*.62; w=(X-Y)*.62; c=c*(1-.20*np.exp(-np.minimum(abs(u%1-.5),abs(w%1-.5))[:,None]**2*900*0)*((np.minimum(u%1,1-u%1)<.03)|(np.minimum(w%1,1-w%1)<.03))[:,None]); zl=srgb('#e9b85a')
        for i in range(-4,5):
            for j in range(-4,5):
                x=(i+j)*.806;y=(i-j)*.806
                if 1.9<math.hypot(x,y)<4.6: c[gwiazda(X,Y,x,y,.16,5,.34)]=zl
        c[(np.hypot(X,Y)<1.45)&(np.hypot(X-.46,Y-.20)>1.18)]=zl; c[gwiazda(X,Y,.66,.24,.36,5,.36)]=zl; c[abs(q-1.72)<.03]=zl; return mix(c,srgb('#ffffff'),S(4.4,5.0,q+.12*np.sin(a*13)))
    s.floor(fl,'felt')
    for i in range(54): a=2*math.pi*i/54+r.normal()*.03; k=r.uniform(.45,.80); P.sphere((math.cos(a)*(RR+.42),math.sin(a)*(RR+.42),-.28),(k,k,k*.78),lambda v:mix(srgb('#ffffff'),srgb('#c8b0d0'),S(.1,-.9,v[:,2])),'x','fur',13)
    for i in range(70): a=r.random()*6.283; q=r.uniform(1,5.4); k=r.uniform(.9,1.9); P.sphere((math.cos(a)*q,math.sin(a)*q,-1.5-.9*r.random()-(5.4-q)*.12),(k,k,k*.7),lambda v:mix(srgb('#e6d4e4'),srgb('#9a86b4'),S(-.6,-2.8,v[:,2])),'x','fur',13)
    for x,y,z,k in((-11,7,-1.5,1.7),(11.5,8.5,1.0,1.4),(13,-5,-2.4,1.6),(-12.5,-6,.6,1.3),(3,14,3.4,1.2),(-4,-14,-2.6,1.8),(6.5,-12.5,2.2,1.0)):
        for j in range(11): q=j*2.4; P.sphere((x+math.cos(q)*k*(.35*j**.5),y+math.sin(q)*k*(.35*j**.5),z+.25*math.sin(j*1.7)*k),(k*(1.05-.05*j),k*(1.05-.05*j),k*(.72-.03*j)),lambda v,z=z,k=k:mix(srgb('#fbeef0'),srgb('#a894c0'),S(z+.3*k,z-.8*k,v[:,2])),'x','fur',12)
    for i in range(150):   # miasteczko daleko w dole
        a=r.random()*6.283; q=r.uniform(4,20); x,y=q*math.cos(a),q*math.sin(a); w=r.uniform(.7,1.3); h=r.uniform(.8,2.2); b=r.random()*3; z=-10.5; cl=['#c9785f','#d9b98a','#8fa8b8','#b98aa0'][i%4]; s.box((x,y,z+h/2),(w,w*1.1,h),cl,'stone',b,bev=.05); s.lathe([(w*.86,0),(0,w*.9)],['#8a3a34','#5a3a4a','#a05a3a'][i%3],'velvet',(x,y,z+h),4,obrot(None,b+.785))
        if i%2: s.box((x+math.cos(b)*w*.5,y+math.sin(b)*w*.5,z+h*.6),(.06,.3,.35),'#ffd488','glow',b,bev=.01)
    s.ground(lambda X,Y:-10.6+0*X,lambda X,Y,Z:mix(srgb('#4a6a5a'),srgb('#2f4a5a'),.5+.5*np.sin(X*.5)*np.cos(Y*.6)),'felt',n=61)
    for x,y,z,k,c1,c2 in((-9.2,9.4,4.2,1.0,'#c8584a','#f4ead0'),(10.6,3.4,5.2,.85,'#3f8a94','#f0c860'),(-10.8,-3.6,6.0,.7,'#8a5a8a','#f4ead0')):   # balony
        s.lathe([(.35,-2.3),(.9,-1.5),(1.75,-.3),(2.0,.7),(1.75,1.7),(1.0,2.4),(0,2.65)],lambda v,x=x,y=y:np.where((np.floor(np.arctan2(v[:,1]-y,v[:,0]-x)*6/math.pi)%2==0)[:,None],srgb(c1),srgb(c2)),'velvet',(x,y,z),48,sc=k); s.box((x,y,z-3.6*k),(.9*k,.9*k,.7*k),'#a9773f','straw',bev=.08); [tube(P,[(x+.42*k*a,y+.42*k*b,z-3.3*k),(x+.32*k*a*1.0,y+.32*k*b,z-2.25*k)],.03,'#f4ead0','x','felt',4) for a in(1,-1) for b in(1,-1)]
    def sky(v): z=v[:,2]/24; return mix(mix(mix(srgb('#3f5a7a'),srgb('#e8a090'),S(-.34,-.05,z)),srgb('#7a6aa8'),S(.02,.32,z)),srgb('#2a2a5a'),S(.3,.85,z))
    s.dome(sky); P.sphere((8,19,10.5),(2.6,2.6,2.6),'#fff4d4','x','glow',24)
    for i in range(110): e=r.uniform(.15,1.4);a=r.random()*6.283; P.sphere((23*math.cos(e)*math.cos(a),23*math.cos(e)*math.sin(a),23*math.sin(e)),r.uniform(.04,.11),'#fff4d4','x','glow',4)
    for i in range(12): a=i*2.4; R=7.4+2.6*(i%3); z=4.2+2.5*r.random(); x,y=R*math.cos(a),R*math.sin(a); tube(P,[(x,y,z),(x,y,16)],.02,'#f4ead0','x','felt',4); n=10; pr=[((.62 if j%2==0 else .27)*math.sin(j*math.pi/5),(.62 if j%2==0 else .27)*math.cos(j*math.pi/5)) for j in range(n)]; ca,sa=math.cos(a+math.pi/2),math.sin(a+math.pi/2); v=[(x+ca*p-sa*d,y+sa*p+ca*d,z+q) for d in(-.08,.08) for p,q in pr]+[(x+sa*.2,y-ca*.2,z),(x-sa*.2,y+ca*.2,z)]; P.add(v,[((j+1)%n,j,2*n) for j in range(n)]+[(n+j,n+(j+1)%n,2*n+1) for j in range(n)]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],'#f0c860','x','hammered')
    return s.build(Mt)

def studnia(Mt):
    s=A(81); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; c=mix(srgb('#4f5a5a'),srgb('#2c3436'),np.clip(.5+.5*np.sin(X*1.9+2*np.sin(Y*1.5)),0,1)); k=srgb('#0c1012')
        for j,(lo,hi,n) in enumerate(((.9,2.0,7),(2.0,3.1,12),(3.1,4.2,17),(4.2,5.4,22))): t=(a*n/(2*math.pi)+.37*j)%1; c[(np.minimum(t,1-t)*2*math.pi/n*q<.045)&(q>lo)&(q<hi)]=k; c[abs(q-lo)<.045]=k; c[(q>lo)&(q<hi)]*=(.8+.2*np.sin(np.floor(a*n/(2*math.pi)+.37*j)*5.3+j))[(q>lo)&(q<hi)][:,None]
        sp=(q-.35*((a/(2*math.pi))%1)*2)%.70; c[(abs(sp-.35)<.05)&(q<4.0)&(q>.5)]=srgb('#3fae9a')*.55; m=S(.35,.9,np.sin(X*1.2+1)*np.sin(Y*1.4+q)); c=mix(c,srgb('#2f4f30'),m*.75); w=S(.6,.95,np.sin(X*.9+3)*np.cos(Y*1.1)); return mix(c,srgb('#16282c'),w*.7)
    s.floor(fl,'stone'); s.rim('#3a4244','#20272a','stone')
    for i in range(34): a=2*math.pi*i/34; s.box((math.cos(a)*(RR+.45),math.sin(a)*(RR+.45),.02+.10*r.random()),(.95,.98,.85),['#48524f','#39423f','#56605a'][i%3],'stone',a+r.normal()*.06,r.normal()*.05,bev=.14)
    s.lathe([(4.9,-.5),(4.2,-1.6),(4.6,-4.3)],'#20272a','stone',seg=60); wa=lambda X,Y:FL+.9+.06*np.sin(np.hypot(X,Y)*2.2)+.05*np.sin(X*1.5)*np.cos(Y*1.3); s.ground(wa,lambda X,Y,Z:mix(srgb('#1c4a48'),srgb('#081416'),.5+.5*np.sin(np.hypot(X,Y)*1.1+np.sin(X))),'gloss',L=40,n=121)
    for j in range(17):   # cembrowina
        n=36; z=-4.2+1.42*j; R=17.0+.5*math.sin(j*.9)
        for i in range(n): a=2*math.pi*(i+.5*(j%2))/n; s.box((math.cos(a)*(R+r.uniform(-.25,.35)),math.sin(a)*(R+r.uniform(-.25,.35)),z),(1.5,2*math.pi*R/n*.95,1.34),mix(srgb('#4a5552'),srgb('#1c2422'),np.array(min(1,j/15+r.uniform(0,.3)))).reshape(3) if 0 else ['#47524f','#39433f','#2f3835','#414c42'][r.integers(4)],'stone',a+r.normal()*.02,r.normal()*.02,bev=.18)
    s.lathe([(19.0,-6),(19.0,24)],'#080b0c','stone',seg=50); P.items[-1]=(P.items[-1][0],[x[::-1] for x in P.items[-1][1]])+P.items[-1][2:]
    for i in range(22):   # korzenie
        a=r.random()*6.283; z=r.uniform(6,19); R=16.4; b=np.array((R*math.cos(a),R*math.sin(a),z)); q=[b]; 
        for k in range(5): q.append(q[-1]+np.array((-math.cos(a)*r.uniform(.2,1.1)+r.normal()*.5,-math.sin(a)*r.uniform(.2,1.1)+r.normal()*.5,-r.uniform(1.0,2.6))))
        tube(P,curve(q,26),np.linspace(.38,.03,26),'#3a2c20','x','wood',7)
    for i in range(15): a=i*2.4+.3; R=15.6; oczy(s,(R*math.cos(a),R*math.sin(a),-1.5+9*((i*7)%15)/15),r.uniform(1.,2.2),['#d8ff5a','#ff5a2a','#5affd0'][i%3])
    for x,y,z in((-7.4,3.6,4.6),(8.0,-4.4,5.6),(1.5,9.0,3.4)): chain_line(P,(x,y,22),(x,y,z+1.5),0,30)
    s.lathe([(0,-1.1),(.80,-1.1),(.95,.9),(1.02,.9),(.86,-1.0),(0,-.98)],'#5a4630','wood',(-7.4,3.6,4.6),22); [s.lathe([(r_-.02,z_-.1),(r_+.06,z_-.08),(r_+.06,z_+.08),(r_-.02,z_+.1)],'#4c5156','rust',(-7.4,3.6,4.6),22) for r_,z_ in((.84,-.7),(.95,.5))]; tube(P,[(-7.4+1.0*math.cos(q),3.6,5.4+1.0*math.sin(q)) for q in np.linspace(0,math.pi,14)],.06,'#4c5156','x','rust',6)
    for c in((8.0,-4.4,5.3),(1.5,9.0,3.1)): tube(P,curve([np.array(c)+np.array((0,0,1.6)),np.array(c)+np.array((0,0,.2)),np.array(c)+np.array((.7,0,-.6)),np.array(c)+np.array((1.1,0,.3))],16),np.linspace(.13,.03,16),'#6f757a','x','rust',8)
    for i in range(16): a=r.random()*6.283; q=r.uniform(6.6,12); z=FL+.95; b=(q*math.cos(a),q*math.sin(a),z); k=r.uniform(.5,1.1); s.lathe([(.10,0),(.07,.7)],'#9ae8d0','skin',b,7,sc=k); s.lathe([(.46,.62),(.36,.88),(.16,1.04),(0,1.06)],'#4affc8','glow',b,14,sc=k)
    P.lathe([(0,22.5),(6.2,22.5)],'#bfe0e8','x','glow',48); P.items[-1]=(P.items[-1][0],[x[::-1] for x in P.items[-1][1]])+P.items[-1][2:]; s.lathe([(6.2,22.45),(19,22.45)],'#050708','sky',seg=48); P.items[-1]=(P.items[-1][0],[x[::-1] for x in P.items[-1][1]])+P.items[-1][2:]; return s.build(Mt)

def teatr(Mt):
    s=A(82); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; i=np.floor((Y+6)/.72); u=((Y+6)/.72)%1; e=((X+3*np.sin(i*7.1))/3.4)%1; g=.5+.5*np.sin(X*2.0+i*2.3+1.4*np.sin(Y*4)); c=mix(srgb('#6b4630'),srgb('#3a2418'),np.clip(g,0,1)); c[(np.minimum(u,1-u)<.03)|(np.minimum(e,1-e)<.006)]=srgb('#0f0906')
        st=gwiazda(X,Y,0,0,3.6,5,.40,.32); wn=gwiazda(X,Y,0,0,3.25,5,.40,.32); c[st&~wn]=srgb('#b0251c'); c[abs(q-4.0)<.06]=srgb('#b0251c'); s_=((a*12/math.pi)%1-.5)*math.pi/12*q; c[np.hypot(s_,q-4.5)<.10]=srgb('#c9973a'); b=S(.15,.85,np.sin(X*.9+2)*np.cos(Y*1.0+1)+.3*np.sin(X*3+Y*2)); return mix(c,srgb('#0c0706'),b*.85)
    s.floor(fl,'planks'); s.rim('#5a1a16','#2a0c0a','velvet',studs='#b9862f'); posada(s,[(RR+.35,-.55),(RR+.25,-3.9)],lambda v:np.where((np.sin(np.arctan2(v[:,1],v[:,0])*36)>.2)[:,None],srgb('#5a1a16'),srgb('#3a100e')),'velvet')
    for i in range(18): a=2*math.pi*i/18; c=np.array((math.cos(a)*(RR+.85),math.sin(a)*(RR+.85),-.35)); s.lathe([(0,0),(.26,0),(.30,.14),(.10,.18)],'#8a6428','hammered',c,14); s.lathe([(0,.14),(.10,.24),(.12,.36),(.05,.52),(0,.60)],'#ff8a3a','glow',c,9)
    s.ground(lambda X,Y:FL+.0*X+.5*S(8,19,np.hypot(X,Y)),lambda X,Y,Z:mix(srgb('#2f1416'),srgb('#160a0c'),.5+.5*np.sin(np.hypot(X,Y)*2.2)),'velvet',n=81)
    for ro,R in enumerate((9.6,12.0,14.4)):   # widownia
        n=int(R*2.3)
        for i in range(n):
            a=2*math.pi*(i+.5*(ro%2))/n; z=FL+.35*ro+.2
            if abs(((a-math.pi/2+math.pi)%(2*math.pi))-math.pi)<.62 or r.random()<.10: continue
            x,y=R*math.cos(a),R*math.sin(a); cl=['#7a1f22','#5a1518','#641a30'][i%3]; tl=r.normal()*.05; s.box((x,y,z+.55),(1.0,1.05,.32),cl,'velvet',a,bev=.12); s.box((x+math.cos(a)*.52,y+math.sin(a)*.52,z+1.35),(.28,1.10,1.7),cl,'velvet',a,0,tl,bev=.13); [s.box((x-math.sin(a)*.60*g,y+math.cos(a)*.60*g,z+.85),(.9,.14,.14),'#3a2418','wood',a,bev=.04) for g in(1,-1)]
            if (i*5+ro*3)%7==0: P.sdf(union([ell((x,y,z+1.25),(.36,.36,.52)),ell((x,y,z+1.98),(.25,.25,.29))],.08),.085,'#0c080a','x','fur'); oczy(s,(x-math.cos(a)*.24,y-math.sin(a)*.24,z+2.02),.62,['#ff3a1a','#ffd24a'][i%2])
    for k in range(9):   # podarte kurtyny
        a=math.pi/2+(k-4)*.155; 
        if k==4: continue
        R=15.8; w=2.6; z1=14.5; z0=[-2.5,.5,-3.2,2.4,0,1.6,-3.0,-.5,-2.2][k]; t_=np.array((-math.sin(a),math.cos(a),0)); G=np.array([[np.array((R*math.cos(a),R*math.sin(a),0))+t_*(u-.5)*w*(1-.25*t)+np.array((math.cos(a),math.sin(a),0))*.30*math.sin(u*25+k)+np.array((0,0,z1+(z0-z1)*t-(2.0*abs(math.sin(u*11+k))*(t>.97)))) for u in rows(30)] for t in rows(20)]); sheet(P,G,mix(srgb('#8a1a1c'),srgb('#2a0808'),np.broadcast_to(.5+.5*np.sin(rows(30)*25+k+1)[None,:],(20,30))),'x','velvet',.06)
    G=np.array([[(R_*math.cos(a),R_*math.sin(a),15.2-1.6*t-1.1*abs(math.sin((a-math.pi/2)*9))*t) for a in np.linspace(math.pi/2-.85,math.pi/2+.85,90)] for t in rows(7) for R_ in(15.2,)]); sheet(P,G,'#6b1416','x','velvet',.10); tube(P,[tuple(G[-1,j]) for j in range(90)],.10,'#b9862f','x','hammered',5)
    # sznury i to, co zostalo z marionetek
    for i in range(9):
        a=i*2.4; R=7.2+1.0*(i%3); x,y=R*math.cos(a),R*math.sin(a); z=3.0+2.2*((i*5)%9)/9; s.box((x,y,z+2.6),(1.6,.16,.16),'#5a3a24','wood',a,bev=.04); s.box((x,y,z+2.6),(.16,1.2,.16),'#5a3a24','wood',a,bev=.04); tube(P,[(x,y,16),(x,y,z+2.6)],.025,'#8a7a5a','x','felt',4); [tube(P,[(x+dx*math.cos(a),y+dx*math.sin(a),z+2.6),(x+dx*.5*math.cos(a),y+dx*.5*math.sin(a),z+1.0-abs(dx)*.5)],.018,'#a9977a','x','felt',4) for dx in(-.7,0,.7)]
        if i%3==0: P.sphere((x,y,z+.9),(.36,.34,.42),'#c9a070','x','wood',14); oczy(s,(x-math.cos(a)*.30,y-math.sin(a)*.30,z+.95),.52,'#120806'); tube(P,[(x-.02,y,z+.48),(x,y,z+.1)],.06,'#a9773f','x','wood',6)
        elif i%3==1: tube(P,[(x,y,z+1.0),(x+.05,y,z+.35),(x+.18,y+.05,z-.3)],[.12,.10,.08],'#c9a070','x','wood',8); [tube(P,[(x+.18,y+.05,z-.3),(x+.18+.09*(j-1.5),y+.05,z-.62)],.032,'#c9a070','x','wood',5) for j in range(4)]
        else: tube(P,[(x,y,z+1.0),(x,y,z+.1)],[.14,.10],'#c9a070','x','wood',8); P.sphere((x,y,z+.02),(.13,.13,.13),'#8a5a34','x','wood',8); tube(P,[(x,y,z),(x+.06,y,z-.9)],[.11,.08],'#c9a070','x','wood',8); s.box((x-.08,y,z-.98),(.52,.20,.18),'#1a1210','gloss',a,bev=.06)
    s.dome(lambda v:mix(srgb('#2a0e10'),srgb('#080406'),S(-.1,.6,v[:,2]/24))); s.lathe([(0,0),(2.1,0),(2.2,.2),(1.7,.5),(.3,.9),(.1,5)],'#8a6428','rust',(0,0,10.5),36); [swieca(s,(1.95*math.cos(q),1.95*math.sin(q),10.6),.55,.12,'#c9b890','#ff9a3a') for q in np.linspace(0,6.283,11)[:-1]]; return s.build(Mt)

def drzewo(s,x,y,z,k,col,seed):
    g=np.random.default_rng(seed); P=s.P
    def gal(b,d,l,w,g_):
        q=[b]; 
        for i in range(5): d=d+g.normal(size=3)*.34+np.array((0,0,.07)); d/=np.linalg.norm(d); q.append(q[-1]+d*l/5)
        n=18 if g_>1 else 10; p=curve(q,n); tube(P,p,np.linspace(w,w*.45 if g_ else w*.08,n)*(1+.12*np.sin(np.arange(n)*1.9)),col,'x','wood',9 if g_>1 else 6 if g_ else 4)
        if g_:
            for j in range(3 if g_>1 else 2): c=p[int(n*(.5+.22*j))] if j<2 else p[-1]; e=g.normal(size=3); e[2]=abs(e[2])*.7+.2; e/=np.linalg.norm(e); gal(c,e,l*g.uniform(.45,.68),w*.45,g_-1)
    a=math.atan2(y,x); gal(np.array((x,y,z)),np.array((g.normal()*.12,g.normal()*.12,1.)),6.5*k,.95*k,2); [tube(P,curve([(x+math.cos(q)*.5*k,y+math.sin(q)*.5*k,z+1.0*k),(x+math.cos(q)*1.3*k,y+math.sin(q)*1.3*k,z+.25*k),(x+math.cos(q)*2.5*k,y+math.sin(q)*2.5*k,z-.3*k)],8),np.linspace(.42*k,.05*k,8),col,'x','wood',6) for q in np.linspace(0,6.283,7)[:-1]+seed]
def polana(Mt):
    s=A(83); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; w=q*(1+.05*np.sin(a*3+1)+.03*np.sin(a*8)); g=.5+.5*np.sin(w*7.5+.6*np.sin(a*6)); c=mix(srgb('#5a4636'),srgb('#2c2018'),g**1.6); cr=np.minimum.reduce([abs(((a-o+math.pi)%(2*math.pi))-math.pi)*q+.05*np.sin(q*6+o) for o in(.4,1.9,3.1,4.6,5.5)]); c=mix(c,srgb('#0a0605'),S(.075,.0,abs(cr))*(q>1.9)*.95)
        e=(X/3.0)**2+(Y/(1.45*(1-(X/3.3)**2).clip(.05)))**2; c[(e<1)&(e>.84)]=srgb('#8a1a12'); i=np.hypot(X,Y); c[(i<1.12)&(i>.98)]=srgb('#8a1a12'); c[(abs(X)<.20*(1-(Y/.95)**2).clip(0))&(abs(Y)<.95)]=srgb('#8a1a12')
        for k in range(9): t=(k-4)*.30; u=X-3.0*math.sin(t)*1.0; yy=1.45+.25-abs(k-4)*.13; c[(abs(u-.25*math.sin(t)*(abs(Y)-yy))<.05)&(abs(Y)>yy)&(abs(Y)<yy+.65)&(abs(Y)<4)]=srgb('#8a1a12')
        return mix(c,srgb('#33421f'),S(4.3,5.1,q+.30*np.sin(a*7)+.1*np.sin(a*19))*.9)
    s.floor(fl,'wood'); posada(s,[(RR-.02,-.1),(RR+.05,.06),(RR+.32,.02),(RR+.55,-.3),(RR+.50,-1.6),(RR+1.2,-3.2),(RR+2.4,-4.6)],lambda v:mix(srgb('#3a2a1e'),srgb('#1a110c'),.5+.5*np.sin(np.arctan2(v[:,1],v[:,0])*44+np.sin(v[:,2]*3))),'wood')
    h=lambda X,Y:FL+.4*np.sin(X*.5)*np.cos(Y*.45)*S(6,10,np.hypot(X,Y))+1.8*S(12,21,np.hypot(X,Y)); s.ground(h,lambda X,Y,Z:mix(srgb('#2c3420'),srgb('#14140e'),.5+.5*np.sin(X*.9+np.sin(Y))*np.cos(Y*.8)),'fur'); H=lambda x,y:float(h(np.array(x),np.array(y)))
    for i,(x,y,a) in enumerate(s.ringpos(15,11.0,15.5,.2)): drzewo(s,x,y,H(x,y)-.3,r.uniform(.95,1.6),['#241a16','#2f241c','#1c1614'][i%3],100+i); oczy(s,(x-math.cos(a)*1.15,y-math.sin(a)*1.15,H(x,y)+r.uniform(2.2,4.8)),r.uniform(1.0,1.9),['#ff4a1a','#ffc82a','#ff2a3a'][i%3])
    for i in range(34): a=r.random()*6.283; R=r.uniform(13,19); oczy(s,(R*math.cos(a),R*math.sin(a),r.uniform(-2.6,5)),r.uniform(.6,1.3),['#ffb02a','#ff4a1a','#d8ff4a'][i%3])
    for i in range(26): a=r.random()*6.283; R=r.uniform(6.8,12); x,y=R*math.cos(a),R*math.sin(a); k=r.uniform(.6,1.5); b=(x,y,H(x,y)-.05); s.lathe([(.16,0),(.11,.8),(.13,1.1)],'#a89a8a','skin',b,9,sc=k); s.lathe([(.12,1.0),(.62,.92),(.58,1.16),(.30,1.48),(0,1.56)],'#7a1216','skin',b,18,sc=k); s.lathe([(.14,1.00),(.55,.93)],'#ff5a3a','glow',b,18,sc=k)
    for i in range(70): a=r.random()*6.283; R=r.uniform(6.6,16); x,y=R*math.cos(a),R*math.sin(a); b=np.array((x,y,H(x,y)-.1)); l=r.uniform(.8,2.4); d=r.normal(size=2)*.6; tube(P,curve([b,b+np.array((d[0]*.5,d[1]*.5,l*.7)),b+np.array((d[0]*1.8,d[1]*1.8,l*.9))],8),np.linspace(.07,.006,8),'#3a3a24','x','straw',4)
    for x,y,k in((-8.2,-6.4,1.),(9.4,5.0,1.2),(3.0,-9.4,.8)):   # kregi z kosci
        z=H(x,y); P.sdf(union([ell((x,y,z+.55*k),(.46*k,.52*k,.44*k)),ell((x-.1*k*math.copysign(1,x),y-.30*k*math.copysign(1,y),z+.26*k),(.28*k,.30*k,.22*k))],.12*k),.07*k,'#c9bfa4','x','stone'); oczy(s,(x-.42*k*x/math.hypot(x,y),y-.42*k*y/math.hypot(x,y),z+.58*k),.72*k,'#140a08')
    def sky(v): z=v[:,2]/24; n=.5+.5*np.sin(v[:,0]*.4+1.5*np.sin(v[:,2]*.5))*np.cos(v[:,1]*.35); return mix(mix(srgb('#6a1f1a'),srgb('#2a1014'),S(-.06,.26,z)),srgb('#0a0608'),S(.2,.8,z))*(.75+.4*n)[:,None]
    s.dome(sky); P.sphere((-6,20.5,8.5),(3.0,3.0,3.0),'#ff6a42','x','glow',26); return s.build(Mt)

def krypta(Mt):
    s=A(84); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; i,j=np.floor((X+8)/1.3),np.floor((Y+8)/1.3); u,w=((X+8)/1.3)%1,((Y+8)/1.3)%1; c=np.where((((i+j)%2)==0)[:,None],srgb('#4a4a50'),srgb('#2a2a30'))*(.85+.25*np.sin(i*3.1+j*5.7))[:,None]; k=srgb('#0c0c10'); c[(np.minimum(u,1-u)<.03)|(np.minimum(w,1-w)<.03)]=k; m=srgb('#3fae6a')
        o=q<2.75; c[o]=mix(srgb('#55565c'),srgb('#35363c'),np.clip(.5+.5*np.sin(X*2+Y*1.3),0,1))[o]; c[abs(q-2.75)<.06]=k; c[abs(q-2.45)<.045]=m; c[abs(q-1.05)<.035]=m
        for t in range(8): b=t*math.pi/4; U=X*math.cos(b)+Y*math.sin(b); W=-X*math.sin(b)+Y*math.cos(b); c[(abs(W)<.16*(1-abs(U-1.72)/.62).clip(0))&(U>0)]=m
        z=(np.hypot(X,Y-.10)<.52)&~((np.hypot(X-.20,Y-.14)<.135)|(np.hypot(X+.20,Y-.14)<.135)|((abs(X)<.05)&(abs(Y+.08)<.09))); cz=(abs(X)<.25)&(Y>-.66)&(Y<-.36)&(((X*9)%1)>.18); c[z|cz]=m; cr=abs(np.sin(a*2.3+np.sin(q*2.4)*.8)); c[(cr<.012)&(q>2.8)]=k; return c
    s.floor(fl,'stone'); s.rim('#4a4a52','#26262c','stone'); posada(s,[(RR+.4,-.6),(RR+.9,-.7),(RR+.9,-1.5),(RR+1.6,-1.6),(RR+1.6,-2.6),(RR+2.4,-2.7),(RR+2.4,-4.2)],lambda v:mix(srgb('#3f4048'),srgb('#1f2026'),.5+.5*np.sin(np.arctan2(v[:,1],v[:,0])*28)),'stone')
    s.ground(lambda X,Y:FL+0*X,lambda X,Y,Z:np.where(((np.floor(X/1.6)+np.floor(Y/1.6))%2==0)[...,None],srgb('#2c2c33'),srgb('#1a1a20')),'stone',n=141)
    for i in range(10):   # filary i ostroluki
        a=2*math.pi*(i+.5)/10; R=14.2; c=np.array((math.cos(a)*R,math.sin(a)*R,0)); s.lathe([(1.5,FL),(1.5,FL+.7),(1.1,FL+1.1),(.86,FL+1.5),(.86,6.0),(1.2,6.6),(1.45,7.0),(1.45,7.5)],'#3a3b44','stone',c,10); b=2*math.pi*(i+1.5)/10; d=np.array((math.cos(b)*R,math.sin(b)*R,0)); m=(c+d)/2*1.02; [tube(P,curve([p+np.array((0,0,7.3)),p*.74+q*.26+np.array((0,0,9.8)),m+np.array((0,0,11.6))],12),.46,'#3a3b44','x','stone',8) for p,q in((c,d),(d,c))]
        tube(P,curve([c+np.array((0,0,7.4)),c*.62+np.array((0,0,12.0)),np.array((0,0,14.6))],16),.40,'#30313a','x','stone',8)
        if i%2==0:   # sarkofagi
            x,y=10.4*math.cos(a+.31),10.4*math.sin(a+.31); b_=a+.31; s.box((x,y,FL+.9),(2.2,4.4,1.8),'#4a4b55','stone',b_,bev=.12); s.box((x+.3*math.sin(b_)*(i%4),y-.3*math.cos(b_)*(i%4),FL+1.98),(2.5,4.7,.42),'#5a5b66','stone',b_+.10*(i%4),bev=.14); s.box((x,y,FL+1.76),(2.25,4.3,.10),'#4affa0','glow',b_,bev=.02)
        else:
            x,y=10.0*math.cos(a+.31),10.0*math.sin(a+.31); [swieca(s,(x+r.normal()*.9,y+r.normal()*.9,FL),r.uniform(.9,2.9),r.uniform(.16,.30),'#d9d2b8','#7affa0') for _ in range(8)]
        P.sdf(union([ell(c*.925+np.array((0,0,3.4)),(.42,.42,.46)),ell(c*.905+np.array((0,0,3.02)),(.24,.24,.22))],.10),.07,'#b9b29c','x','stone'); oczy(s,c*.893+np.array((0,0,3.46)),.66,'#5affa0')
    for i in range(120): a=r.random()*6.283; R=r.uniform(8.2,13.2); x,y=R*math.cos(a),R*math.sin(a); d=r.normal(size=3); d[2]*=.25; d/=np.linalg.norm(d); l=r.uniform(.3,.75); b=np.array((x,y,FL+.12)); tube(P,[b-d*l/2,b-d*l*.36,b+d*l*.36,b+d*l/2],[.11,.055,.055,.11],'#b9b29c','x','stone',6)
    for i in range(9): a=i*2.4+.4; R=8.2; swieca(s,(R*math.cos(a),R*math.sin(a),-2.7 if R<7.6 else FL),r.uniform(1.4,2.8),.24,'#d9d2b8','#7affa0')
    for i in range(6): a=i*1.05+.2; R=8.8; chain_line(P,(R*math.cos(a),R*math.sin(a),13),(R*math.cos(a),R*math.sin(a),5.2+.7*(i%3)),0,18); c=np.array((R*math.cos(a),R*math.sin(a),4.6+.7*(i%3))); s.lathe([(.0,-.5),(.42,-.45),(.46,-.35)],'#4c5156','rust',c,8); s.lathe([(.30,-.35),(.36,.0),(.30,.35)],'#6affb0','glow',c,8); s.lathe([(.48,.35),(.2,.6),(0,.65)],'#4c5156','rust',c,8)
    s.lathe([(17.2,FL-1),(17.2,15)],'#24252c','stone',seg=60); P.items[-1]=(P.items[-1][0],[x[::-1] for x in P.items[-1][1]])+P.items[-1][2:]; s.dome(lambda v:mix(srgb('#1a2a24'),srgb('#050708'),S(-.1,.6,v[:,2]/24))); return s.build(Mt)

def mlyn(Mt):
    s=A(85); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); X,Y=v[:,0],v[:,1]; c=mix(srgb('#7a7468'),srgb('#4f4a42'),np.clip(.5+.5*np.sin(X*1.6+1.7*np.sin(Y*1.3)),0,1)); k=srgb('#1a1714'); n=10; t=(a*n/(2*math.pi))%1; i=np.floor(a*n/(2*math.pi)); b=(i+.0)*2*math.pi/n; W=-X*np.sin(b)+Y*np.cos(b)
        g=((W+.02)%.52); c[(g<.085)&(q>1.0)&(q<4.75)]=k; c[(np.minimum(t,1-t)*2*math.pi/n*q<.05)&(q>1.0)&(q<4.75)]=k; c[abs(q-4.85)<.05]=k; c[q<.95]=srgb('#2c2824'); c[q<.55]=srgb('#0c0a08'); c[abs(q-.95)<.06]=srgb('#6f757a')
        pl=S(.45,.95,np.sin(X*1.1+1.5)*np.sin(Y*.9+2.2)+.25*np.sin(X*4)*np.sin(Y*4)); return mix(c,srgb('#3a100c'),pl*.85)
    s.floor(fl,'stone'); s.rim('#5f5a50','#35312b','stone'); posada(s,[(RR+.42,-.5),(RR+.30,-2.2),(RR+.9,-2.4),(RR+1.1,-4.3)],lambda v:mix(srgb('#4a453c'),srgb('#2a2621'),.5+.5*np.sin(np.arctan2(v[:,1],v[:,0])*50)*np.sin(v[:,2]*6)),'stone')
    h=lambda X,Y:FL+.35*np.sin(X*.45)*np.cos(Y*.5)*S(6,10,np.hypot(X,Y))+1.2*S(12,21,np.hypot(X,Y)); s.ground(h,lambda X,Y,Z:mix(srgb('#4a4026'),srgb('#211c12'),.5+.5*np.sin(X*1.2+np.sin(Y*.8))*np.cos(Y)),'straw'); H=lambda x,y:float(h(np.array(x),np.array(y)))
    for i in range(420):   # martwe zboze
        a=r.random()*6.283; R=7.2+11*r.random()**.8; x,y=R*math.cos(a),R*math.sin(a); b=np.array((x,y,H(x,y)-.1)); l=r.uniform(1.3,2.6); d=np.array((.9,.35))+r.normal(size=2)*.25; e=b+np.array((d[0]*l*.45,d[1]*l*.45,l)); tube(P,[b,b+np.array((d[0]*l*.12,d[1]*l*.12,l*.6)),e],[.035,.028,.018],'#6b5a34','x','straw',4); tube(P,[e,e+np.array((d[0]*.28,d[1]*.28,.10))],[.075,.015],'#8a7440','x','straw',4)
    for (x,y,k,sp) in((-9.8,13.4,1.5,2),(13.6,6.6,1.05,-2)):   # wiatraki z podartymi skrzydlami
        a=math.atan2(y,x); z=H(x,y)-.2; u=np.array((-math.cos(a),-math.sin(a),0)); s.lathe([(2.5,0),(2.3,1),(1.55,6.8),(1.7,6.9)],lambda v:mix(srgb('#4a3828'),srgb('#1f1610'),.5+.5*np.sin(np.arctan2(v[:,1]-y,v[:,0]-x)*22)),'planks',(x,y,z),8,sc=k); s.lathe([(2.0,6.8),(1.1,8.4),(0,8.9)],'#2a1c16','planks',(x,y,z),8,sc=k); c=np.array((x,y,z+6.6*k))+u*2.0*k; oczy(s,c-u*.15*k+np.array((0,0,-1.9*k)),2.0*k,'#ff6a1a'); tube(P,[c-u*1.4*k,c+u*.3*k],.28*k,'#3a2c20','x','wood',9)
        g=Parts(); w=np.cross(u,(0,0,1))
        for j in range(4):
            q=j*math.pi/2+.35; d=w*math.cos(q)+np.array((0,0,1))*math.sin(q); e=w*-math.sin(q)+np.array((0,0,1))*math.cos(q); tube(g,[d*.1,d*6.2*k],[.15*k,.08*k],'#4a3828','x','wood',6); [tube(g,[d*(1.3+.62*m_)*k,d*(1.3+.62*m_)*k+e*1.35*k],.045*k,'#4a3828','x','wood',4) for m_ in range(8)]; tube(g,[d*1.3*k+e*1.35*k,d*5.7*k+e*1.35*k],.05*k,'#4a3828','x','wood',4)
            for m_ in range(7):
                if (m_*3+j)%4==0: continue
                G=np.array([[d*(1.3+.62*(m_+t*(.8 if (m_+j)%3 else .55)))*k+e*(.06+1.25*v_)*k+u*.06*k*math.sin(v_*6+m_) for v_ in rows(5)] for t in rows(4)]); sheet(g,G,'#8a7f6a' if (m_+j)%2 else '#6b6252','x','linen',.03)
        s.rot.append((g,tuple(c+u*.3*k),round(math.degrees(a)),sp*3))
    for i,(x,y,a) in enumerate(s.ringpos(10,7.6,10.5,.25)):   # krzywe slupy i kruki
        z=H(x,y)-.2; t=r.normal(size=2)*.35; h_=r.uniform(4.2,6.2); e=np.array((x+t[0],y+t[1],z+h_)); tube(P,[(x,y,z),e],[.20,.14],'#3a2c20','x','wood',7)
        if i%2==0: w=np.array((-math.sin(a),math.cos(a),0)); tube(P,[e-w*1.2+np.array((0,0,-.7)),e+w*1.2+np.array((0,0,-.5))],.10,'#3a2c20','x','wood',6); [tube(P,[e+w*q+np.array((0,0,-.6)),e+w*q*1.05+np.array((0,0,-.6-l))],.025,'#a9977a','x','felt',4) for q,l in((-1.0,1.3),(.9,1.9))]; P.lathe([(.16,-.20),(.20,-.05),(.16,.12),(.04,.20)],'#6b5a34','x','straw',10,lambda p,e=e,w=w:p*1.5+e+w*.95+np.array((0,0,-2.7)))
        b=e+np.array((0,0,.26)); u=-np.array((math.cos(a),math.sin(a),0)); P.sdf(union([ell(b,(.24,.24,.26)),ell(b+u*.16+np.array((0,0,.34)),(.15,.15,.15)),cone(b+u*.24+np.array((0,0,.33)),b+u*.52+np.array((0,0,.26)),.055,.008),cone(b-u*.1,b-u*.62-np.array((0,0,.20)),.12,.04)],.06),.045,'#0c0a10','x','feather'); oczy(s,b+u*.27+np.array((0,0,.40)),.30,'#ff3a1a')
    for k in range(5): a=.9+k*1.25; R=9.0+k%2; x,y=R*math.cos(a),R*math.sin(a); s.box((x,y,H(x,y)+.55),(1.9,1.2,1.1),'#9a8a68','linen',a+r.random(),r.normal()*.2,bev=.42); s.box((x+.2,y+.3,H(x,y)+1.3),(1.5,1.0,.8),'#8a7a5a','linen',a+r.random()*2,.25,bev=.36)
    def sky(v): z=v[:,2]/24; n=np.clip(np.sin(v[:,0]*.35+1.8*np.sin(v[:,2]*.55+v[:,1]*.1))*np.cos(v[:,1]*.30+v[:,2]*.5),-1,1); return mix(mix(srgb('#8a7a4a'),srgb('#3a3a40'),S(-.04,.20,z)),srgb('#0e1016'),S(.18,.85,z))*(.72+.38*n)[:,None]
    s.dome(sky); P.sphere((12,18,7.0),(1.8,1.8,1.8),'#e8e0b0','x','glow',20); return s.build(Mt)
NOWE_ARENY='pozytywka,zima,balia,strych,chmura,studnia,teatr,polana,krypta,mlyn'.split(',')
