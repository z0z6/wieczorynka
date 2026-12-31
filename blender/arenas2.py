# Nowe areny. Spokojne: ogrod, kredens. Zlowieszcze: kuznia, zegar, cmentarz.
from chars2 import *
RR=5.2; FL=-4.0
class A:
    def __init__(s,seed): s.P=Parts(); s.r=np.random.default_rng(seed); s.rot=[]
    def lathe(s,prof,col,mat,c=(0,0,0),seg=40,R=None,sc=1.):
        R_=np.array(R) if R is not None else np.eye(3); s.P.lathe(prof,col,'x',mat,seg,lambda p:(p*sc)@R_.T+np.array(c))
    def box(s,c,sz,col,mat,yaw=0,tilt=0,roll=0,bev=.06,n=0):
        R=np.array((M.Rotation(yaw,3,'Z')@M.Rotation(tilt,3,'X')@M.Rotation(roll,3,'Y'))); h=np.array(sz)/2; b=min(bev,h.min()*.45); v=[];f=[]
        g=[-1,1]; pts=[]
        for ax in range(3):   # sciany z fazowaniem
            for sg in g:
                q=[]; o=[i for i in range(3) if i!=ax]
                for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1)): p=np.zeros(3); p[ax]=sg*h[ax]; p[o[0]]=a*(h[o[0]]-b); p[o[1]]=b_*(h[o[1]]-b); q.append(p)
                i=len(v); v+=q; f.append((i,i+1,i+2,i+3) if (sg>0)==(ax!=1) else (i+3,i+2,i+1,i))
        idx={}; 
        def fi(ax,sg,a,b_): return (ax*2+(sg>0))*4+[(-1,-1),(1,-1),(1,1),(-1,1)].index((a,b_))
        for e in range(3):    # krawedzie
            o=[i for i in range(3) if i!=e]
            for s0 in g:
                for s1 in g:
                    def id_(ax,sg,other,so,se): a=[0,0,0]; a[other]=so; a[e]=se; q=[a[i] for i in range(3) if i!=ax]; return fi(ax,sg,q[0],q[1])
                    A0=id_(o[0],s0,o[1],s1,-1);A1=id_(o[0],s0,o[1],s1,1);B0=id_(o[1],s1,o[0],s0,-1);B1=id_(o[1],s1,o[0],s0,1); q=(A0,A1,B1,B0); n_=np.cross(v[q[1]]-v[q[0]],v[q[2]]-v[q[0]]); d=np.zeros(3); d[o[0]]=s0;d[o[1]]=s1; f.append(q if n_@d>0 else q[::-1])
        for a in g:
            for b_ in g:
                for c_ in g: q=(fi(0,a,b_,c_),fi(1,b_,a,c_),fi(2,c_,a,b_)); n_=np.cross(v[q[1]]-v[q[0]],v[q[2]]-v[q[0]]); f.append(q if n_@np.array((a,b_,c_))>0 else q[::-1])
        s.P.add(np.array(v)@R.T+np.array(c),f,col,'x',mat,orient=False)
    def ground(s,fn,col,mat,L=46,n=131,hole=0):
        g=np.linspace(-L/2,L/2,n); X,Y=np.meshgrid(g,g,indexing='ij'); Z=fn(X,Y); v=np.stack([X,Y,Z],-1).reshape(-1,3); f=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)]; c=col(X,Y,Z).reshape(-1,3); s.P.add(v,f,lambda _:c,'x',mat,orient=False)
    def dome(s,col,R=24,z0=-9):
        P=[];n,m=22,48
        for i in range(n): e=-.35+i/(n-1)*1.92; P+=[(R*math.cos(e)*math.cos(2*math.pi*j/m),R*math.cos(e)*math.sin(2*math.pi*j/m),R*math.sin(e)) for j in range(m)]
        v=np.array(P); f=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m)]; s.P.add(v,f,col,'x','sky',orient=False)
    def rim(s,c1,c2,mat='wood',z=0,studs=None):
        s.P.lathe([(RR-.02,-.45),(RR-.02,.03),(RR+.04,.09),(RR+.40,.09),(RR+.46,.03),(RR+.46,-.45),(RR+.3,-.62),(RR-.02,-.60)],lambda v:mix(srgb(c1),srgb(c2),.5+.5*np.sin(np.arctan2(v[:,1],v[:,0])*7+v[:,2]*20)),'x',mat,160)
        if studs:
            for i in range(32): a=2*math.pi*i/32; s.P.sphere((math.cos(a)*(RR+.22),math.sin(a)*(RR+.22),.09),(.075,.075,.045),studs,'x','hammered',7)
    def floor(s,col,mat,**k):
        """posadzka: wzor policzony na piksele (ostry), plaska tarcza z UV"""
        from PIL import Image; N=1536; g=(np.arange(N)+.5)/N*2-1; X,Y=np.meshgrid(g*RR*1.015,-g*RR*1.015); c=np.zeros((N*N,3)); v=np.c_[X.ravel(),Y.ravel(),np.zeros(N*N)]
        for i in range(0,N*N,N*64): c[i:i+N*64]=col(v[i:i+N*64])
        c=np.clip(c,0,1); c=np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055); fn=f'/tmp/posadzka_{id(s)}.jpg'; Image.fromarray((c.reshape(N,N,3)*255).astype('uint8')).resize((1536,1536)).save(fn,quality=90); s.fl=(fn,mat)
    def ringpos(s,n,r0,r1,off=0): return [(math.cos(a)*r,math.sin(a)*r,a) for a,r in ((off+2*math.pi*i/n,s.r.uniform(r0,r1)) for i in range(n))]
    def build(s,Mt,ao=True):
        ob=s.P.build('arena',Mt,None,ao=False)
        from arena import tex_mat,simple
        m=128; rad=[0,.25,.5,.75,.9,1.]; v=[(RR*q*math.cos(2*math.pi*j/m),RR*q*math.sin(2*math.pi*j/m),0) for q in rad for j in range(m)]; f=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(len(rad)-1) for j in range(m)]
        simple('plansza_'+s.fl[1],v,f,[(.5+p[0]/RR/2/1.015,.5+p[1]/RR/2/1.015) for p in v],tex_mat('plansza_'+s.fl[1],s.fl[0],{'gloss':.2,'hammered':.4}.get(s.fl[1],.85),.05))
        if ao: ambient(ob)
        for g in list(ob.vertex_groups): ob.vertex_groups.remove(g)
        for n,(P,pos,ax,sp) in enumerate(s.rot): o=P.build(f'obrot_{n}_{ax}_{sp}',Mt,None,ao=False); ambient(o,1.2); o.location=pos; [o.vertex_groups.remove(g) for g in list(o.vertex_groups)]
        return ob
def ambient(ob,dist=3.2,n=16,fl=.28):
    me=ob.data; v=np.array([x.co for x in me.vertices]); a=bake_ao(me,v,n,dist,fl); c=me.color_attributes['Col']; b=np.empty(len(v)*4,'f'); c.data.foreach_get('color',b); b=b.reshape(-1,4); skip=np.zeros(len(v),bool)
    for p in me.polygons:
        if me.materials[p.material_index].name.startswith(('sky','glow')): skip[list(p.vertices)]=True
    b[~skip,:3]*=a[~skip,None]; c.data.foreach_set('color',b.ravel())
pol=lambda v:(np.hypot(v[:,0],v[:,1]),np.arctan2(v[:,1],v[:,0]))

def ogrod(Mt):
    s=A(21); P=s.P; r=s.r
    def fl(v): q,a=pol(v); w=q*(1+.035*np.sin(a*3+1)+.02*np.sin(a*7)); g=.5+.5*np.sin(w*8.2+.5*np.sin(a*5)); c=mix(srgb('#d9a566'),srgb('#a86d38'),g**2.2); cr=np.minimum(*[abs(((a-o+math.pi)%(2*math.pi))-math.pi)*q for o in(.7,3.6)]); c=mix(c,srgb('#5b3418'),S(.05,.0,cr)*(q>1.2)*.8); m=S(4.5,5.1,q+.25*np.sin(a*9)); return mix(c,srgb('#6f8f3a'),m*.8)
    s.floor(fl,'wood')
    s.P.lathe([(RR-.02,-.1),(RR,.05),(RR+.10,.10),(RR+.36,.06),(RR+.50,-.10),(RR+.42,-1.2),(RR+.75,-2.9),(RR+1.5,-4.4)],lambda v:mix(srgb('#6b4326'),srgb('#3e2615'),.5+.5*np.sin(np.arctan2(v[:,1],v[:,0])*40+np.sin(v[:,2]*3))),'x','wood',200,lambda p:p*np.array((1,1,1))+np.c_[np.cos(np.arctan2(p[:,1],p[:,0]))*.05*np.sin(np.arctan2(p[:,1],p[:,0])*26),np.sin(np.arctan2(p[:,1],p[:,0]))*.05*np.sin(np.arctan2(p[:,1],p[:,0])*26),p[:,2]*0])
    h=lambda X,Y:FL+.5*np.sin(X*.33)*np.cos(Y*.29)*S(5,9,np.hypot(X,Y))+1.5*S(11,20,np.hypot(X,Y))*(1+.5*np.sin(X*.4+Y*.2)); s.ground(h,lambda X,Y,Z:mix(srgb('#557a35'),srgb('#2f5a34'),.5+.5*np.sin(X*1.1)*np.cos(Y*.9)),'felt')
    H=lambda x,y:float(h(np.array(x),np.array(y)))
    for x,y,a in s.ringpos(170,6.6,19):  # zdzbla
        b=np.array((x,y,H(x,y)-.1)); l=r.uniform(1.2,3.0); d=r.normal(size=2)*.5; tube(P,curve([b,b+np.array((d[0]*.4,d[1]*.4,l*.6)),b+np.array((d[0]*1.6,d[1]*1.6,l))],8),np.linspace(.11,.012,8),['#5f8a3a','#7aa04a','#3f6f3c'][r.integers(3)],'x','felt',5)
    def shroom(x,y,k,cap,dots): z=H(x,y); s.lathe([(.5,-.2),(.42,.4),(.34,1.4),(.38,2.0)],'#f1e4c6','felt',(x,y,z),24,sc=k); s.lathe([(.36,1.92),(1.25,1.80),(1.42,1.92),(1.30,2.30),(.9,2.78),(.4,3.0),(0,3.05)],cap,'velvet',(x,y,z),36,sc=k); [P.sphere(np.array((x,y,z))+k*np.array((math.cos(i*2.4)*q,math.sin(i*2.4)*q,2.98-.62*q*q)),(.17*k,.17*k,.09*k),dots,'x','felt',7) for i,q in enumerate((.2,.62,.95,.8,1.12,.55,1.05,.9))]
    shroom(-9.2,4.2,1.35,'#c8402f','#fbf1da'); shroom(-11.4,1.4,.9,'#c8402f','#fbf1da'); shroom(8.8,-7.6,1.1,'#d9892f','#fbf1da'); shroom(12.5,7.5,1.7,'#a83a4a','#fbf1da'); shroom(3.2,12.6,1.0,'#d9892f','#fbf1da')
    def flower(x,y,l,cl,c2,n=12):
        z=H(x,y); t=np.array((x*1.02,y*1.02,z+l)); tube(P,curve([(x,y,z),(x*1.03,y*.98,z+l*.6),t],12),.09,'#4a7a3a','x','felt',7); d=np.array((-x,-y,6.)); d/=np.linalg.norm(d); F=np.array(frame(d,(0,0,1)))
        for i in range(n): a=2*math.pi*i/n; G=np.array([[t+F@np.array((math.cos(a)*q-math.sin(a)*(u-.5)*.62*math.sin(min(1,(q-.2)/1.0+.15)*math.pi)**.6,.12*q*q*(.5)+.05,math.sin(a)*q+math.cos(a)*(u-.5)*.62*math.sin(min(1,(q-.2)/1.0+.15)*math.pi)**.6)) for u in rows(5)] for q in np.linspace(.2,1.15,8)]); sheet(P,G,np.broadcast_to(srgb(cl),(8,5,3)).copy(),'x','felt',.05)
        P.sphere(t+d*.12,(.38,.38,.30),c2,'x','knit',12)
    flower(-7.4,-9.6,5.2,'#f7efdc','#e9b44c'); flower(10.6,1.6,5.6,'#e58d78','#8f2f28',9); flower(-13,8.8,6.6,'#f7efdc','#e9b44c'); flower(6.2,10.2,5.0,'#7ea6b8','#e9b44c',10); flower(1.5,-12.8,4.6,'#e9b44c','#6b4326',14); flower(-4.6,11.6,6.2,'#e58d78','#8f2f28',9)
    # lampion na galezi
    tube(P,curve([(15,-7,-3),(12.5,-6,2.5),(9.5,-4.8,5.2),(7.0,-3.6,5.6)],20),np.linspace(.5,.09,20),'#5b3a22','x','wood',9); tube(P,[(7.4,-3.8,5.55),(7.4,-3.8,4.6)],.02,'#eadfc2','x','felt',5); s.lathe([(.12,.75),(.34,.70),(.36,.62),(.12,.60)],'#c94a3b','velvet',(7.4,-3.8,3.8),24); s.lathe([(.30,-.62),(.52,-.3),(.58,.0),(.52,.3),(.30,.62)],'#ffcf87','glow',(7.4,-3.8,3.8),24); s.lathe([(0,-.75),(.32,-.72),(.32,-.60)],'#c94a3b','velvet',(7.4,-3.8,3.8),24)
    for i in range(46): a=r.random()*6.283; q=r.uniform(6,15); P.sphere((q*math.cos(a),q*math.sin(a),r.uniform(-1.5,5)),.045,'#ffe9a0','x','glow',5)
    def sky(v): z=v[:,2]/24; return mix(mix(srgb('#f0a27a'),srgb('#4b8f8d'),S(-.05,.28,z)),srgb('#17394a'),S(.22,.75,z))
    s.dome(sky); P.sphere((-9,20,9.5),(2.3,2.3,2.3),'#fff3cf','x','glow',22)
    for i in range(70): e=r.uniform(.25,1.35);a=r.random()*6.283; P.sphere((23*math.cos(e)*math.cos(a),23*math.cos(e)*math.sin(a),23*math.sin(e)),r.uniform(.04,.10),'#fff3cf','x','glow',4)
    return s.build(Mt)

def kredens(Mt):
    s=A(31); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); c=np.tile(srgb('#f7f0e0'),(len(v),1)); b=srgb('#2f6f8a')
        def put(m,h=b): c[m]=h
        put(abs(q-5.02)<.05); put((abs(q-4.62-.12*np.cos(a*24))<.05)); s_=((a*12/math.pi)%1-.5)*math.pi/12*q; put((np.hypot(s_,(q-4.05)*.7)<.22)&(np.hypot(s_,(q-4.05)*.7)>.11)); put(np.hypot(s_,q-4.05)<.06,srgb('#c94a3b')); put(abs(q-3.45)<.03)
        t=q/2.0; pet=abs(np.cos(a*4))**.7*2.15; put((abs(q-pet)<.06)&(q>.3)); put((q<pet*.62)&(q>pet*.55)&(q>.3),srgb('#c94a3b')); put(q<.26); put(q<.14,srgb('#e9b44c')); return c
    s.floor(fl,'gloss',rings=90,seg=260); s.P.lathe([(RR-.02,-.10),(RR,.03),(RR+.22,.15),(RR+.46,.18),(RR+.54,.12),(RR+.40,-.02),(RR-1.0,-.95),(RR-1.6,-1.25),(RR-1.7,-1.6),(RR-1.9,-1.6)],lambda v:np.where((v[:,2]>.10)[:,None],srgb('#e9b44c'),srgb('#f7f0e0')),'x','gloss',160)
    s.lathe([(3.0,-1.6),(1.2,-2.0),(.9,-2.8),(1.6,-3.6),(3.4,-4.1)],'#f7f0e0','gloss',seg=60)
    h=lambda X,Y:FL+0*X; 
    def cloth(X,Y,Z): a=(np.floor(X/1.1)%2)+(np.floor(Y/1.1)%2); return np.where((a==2)[...,None],srgb('#b9302a'),np.where((a==1)[...,None],srgb('#e08a78'),srgb('#f7ecd8')))
    s.ground(lambda X,Y:FL+.10*np.sin(X*.8+np.sin(Y*.5))*S(5,9,np.hypot(X,Y)),cloth,'linen',n=161)
    def cup(x,y,k,c1,rot): 
        s.lathe([(0,.05),(2.0,.05),(2.35,.32),(2.30,.40),(1.7,.20),(0,.2)],'#f7f0e0','gloss',(x,y,FL),48,sc=k); s.lathe([(.7,.2),(.75,.35),(1.25,.9),(1.45,1.7),(1.5,2.1),(1.42,2.1),(1.3,1.5),(1.0,1.3)],lambda v:np.where((abs(((v[:,2]-FL)/k)-1.62)<.12)[:,None],srgb(c1),srgb('#f7f0e0')),'gloss',(x,y,FL),48,sc=k); s.lathe([(0,1.75),(1.44,1.75)],'#8a4a1e','gloss',(x,y,FL),40,sc=k)
        tube(P,[(x+k*(math.cos(rot)*(1.35+.75*math.sin(t))),y+k*(math.sin(rot)*(1.35+.75*math.sin(t))),FL+k*(1.25-.6*math.cos(t))) for t in np.linspace(0,math.pi,18)],.16*k,'#f7f0e0','x','gloss',10)
    cup(-10.4,4.4,1.15,'#c94a3b',2.2); cup(9.0,-8.8,1.0,'#2f6f8a',-.4)
    # imbryk
    c=np.array((10.5,5.5,FL)); s.lathe([(1.4,0),(1.5,.2),(2.5,1.2),(2.8,2.4),(2.4,3.6),(1.4,4.2),(1.2,4.3)],lambda v:np.where((abs(v[:,2]-FL-2.4)<.28)[:,None],srgb('#e9b44c'),srgb('#3a8a80')),'gloss',c,60); s.lathe([(1.45,4.2),(1.4,4.45),(.8,4.8),(.25,4.95),(.2,5.1),(.38,5.35),(.25,5.6),(0,5.65)],'#2f6f64','gloss',c,48)
    tube(P,curve([c+np.array((-2.3,-.9,1.7)),c+np.array((-3.4,-1.35,2.3)),c+np.array((-3.9,-1.55,3.5)),c+np.array((-4.6,-1.8,4.0))],18),np.linspace(.62,.27,18),'#3a8a80','x','gloss',16); tube(P,curve([c+np.array((2.4,.95,3.2)),c+np.array((4.0,1.6,3.6)),c+np.array((4.2,1.65,2.0)),c+np.array((2.6,1.0,1.2))],20),.26,'#3a8a80','x','gloss',12)
    # pierniki, cukierki, kostki cukru, cukiernica
    for i,(x,y,z,t) in enumerate(((-7.8,-8.4,.35,0),(-8.6,-8.0,.95,.2),(-7.6,-9.2,1.5,-.1))): s.lathe([(0,0),(1.7,0),(1.85,.2),(1.8,.42),(1.5,.52),(0,.55)],'#9a5a2a','felt',(x,y,FL+z-.3),40,np.array(M.Rotation(t,3,'X'))); tube(P,[(x+1.35*math.cos(a)*(1+.07*math.cos(9*a)),y+1.35*math.sin(a)*(1+.07*math.cos(9*a)),FL+z+.25+(y+1.35*math.sin(a)-y)*math.sin(t)) for a in np.linspace(0,2*math.pi,60)],.06,'#fbf6ea','x','gloss',6)
    for i in range(9): x,y=-3.5+r.uniform(-1.6,1.6)+i*.2,10.5+r.uniform(-1.2,1.2); s.box((x,y,FL+.4+.75*(i%2)),(.75,.75,.75),'#fbf8f0','stone',r.random()*3,bev=.08)
    for i,(x,y,cl) in enumerate(((3.6,9.4,'#c94a3b'),(4.9,10.4,'#e9b44c'),(-11.6,-2.2,'#2f8a7a'),(6.0,-10.2,'#c94a3b'),(-2.4,-10.8,'#e58d78'))): a=r.random()*3; d=np.array((math.cos(a),math.sin(a),0)); o=np.array((x,y,FL+.55)); P.sphere(o,(.62,.62,.55),lambda v,o=o,cl=cl:np.where((np.sin(np.arctan2(v[:,1]-o[1],v[:,0]-o[0])*4+(v[:,2]-o[2])*4)>0)[:,None],srgb(cl),srgb('#fbf6ea')),'x','gloss',18); [P.lathe([(.05,.5),(.30,.85),(.42,1.05)],cl,'x','velvet',14,lambda p,g=g,o=o,d=d:np.outer(p[:,2]*g,d)+np.outer(p[:,0],np.cross(d,(0,0,1)))+np.outer(p[:,1],(0,0,1.))+o) for g in(1,-1)]
    # swieca
    c=np.array((-8.8,9.6,FL)); s.lathe([(0,0),(1.7,0),(1.9,.3),(1.6,.4),(.7,.4),(.7,.9)],'#d9a441','hammered',c,40); s.lathe([(.62,.6),(.6,4.6),(.45,4.75),(.1,4.6),(0,4.6)],'#fbf0d8','gloss',c,30); s.lathe([(0,4.75),(.20,5.0),(.24,5.35),(.12,5.8),(0,6.15)],'#ffc766','glow',c,16)
    # sciana z kafli, polka, okno
    m=60; W=20.5; f=[];v=[];cc=[]
    for j in range(m):
        a0,a1=2*math.pi*j/m,2*math.pi*(j+.94)/m
        for i in range(12): z0=FL+i*2.05;z1=z0+1.93; k=len(v); v+=[(W*math.cos(a0),W*math.sin(a0),z0),(W*math.cos(a1),W*math.sin(a1),z0),(W*math.cos(a1),W*math.sin(a1),z1),(W*math.cos(a0),W*math.sin(a0),z1)]; f.append((k+1,k,k+3,k+2)); q=srgb('#dfeae0') if (i+j)%7 else srgb('#8fb8b0'); q=srgb('#c9785f') if i==3 else q; cc+=[q]*4
    P.add(v,f,lambda _:np.array(cc),'x','gloss',orient=False); s.lathe([(W+.12,FL-1),(W+.12,FL+25)],'#8b9a90','felt',seg=60); P.items[-1]=(P.items[-1][0],[x[::-1] for x in P.items[-1][1]])+P.items[-1][2:]
    for i,x in enumerate(np.linspace(-9,9,7)): s.lathe([(.8,0),(1.0,.2),(1.05,1.6),(.75,1.9),(.8,2.1),(0,2.15)],['#c94a3b','#e9b44c','#2f6f64','#e58d78','#f4e7cb','#2f6f8a','#a86d38'][i],'gloss' if i%2 else 'hammered',(x,17.2,6.1),30)
    s.box((0,17.2,5.9),(22,2.6,.4),'#a86d38','wood',bev=.1); [s.box((x,18.2,5.0),(.4,1.0,1.6),'#8a4f24','wood') for x in(-9,0,9)]
    return s.build(Mt)

def gear(P,R,n,w,col,mat,hole=.25,bone='x'):
    G=[]; m=n*8
    pr=[]
    for j in range(m): q=(j%8)/8; k=1.0 if q<.5 else .86; pr.append((R*k,2*math.pi*j/m))
    v=[];f=[]
    for z,s_ in((-w,.985),(-w*.8,1),(w*.8,1),(w,.985)): v+=[(q*s_*math.cos(a),q*s_*math.sin(a),z) for q,a in pr]
    for i in range(3):
        for j in range(m): f.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j))
    b=len(v)
    for z in(-w,w): v+=[(R*.66*math.cos(a),R*.66*math.sin(a),z) for _,a in pr]
    for j in range(m): j2=(j+1)%m; f.append((j,b+j,b+j2,j2)); f.append((3*m+j,3*m+j2,b+m+j2,b+m+j)); f.append((b+j,b+m+j,b+m+j2,b+j2))
    P.add(v,f,col,bone,mat,orient=False); P.lathe([(R*hole*.5,-w*1.3),(R*hole,-w*1.3),(R*hole,w*1.3),(R*hole*.5,w*1.3)],col,bone,mat,28)
    for k in range(6): a=2*math.pi*k/6; tube(P,[(R*hole*.9*math.cos(a),R*hole*.9*math.sin(a),0),(R*.70*math.cos(a),R*.70*math.sin(a),0)],R*.055,col,bone,mat,8)
def chain_line(P,a,b,sag,n,col='#5b5f63',k=.16):
    p=curve([a,(np.array(a)+np.array(b))/2-np.array((0,0,sag)),b],n+1)
    for i in range(n): d=p[i+1]-p[i]; L=np.linalg.norm(d); F=np.array(frame(d,(0,0,1) if i%2 else (1,.2,0))); c=(p[i]+p[i+1])/2; tube(P,[c+F@np.array((k*.55*math.cos(t),L*.72*math.sin(t),0)) for t in np.linspace(0,2*math.pi,14)],k*.17,col,'x','rust',6)

def kuznia(Mt):
    s=A(41); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); c=np.tile(srgb('#5a5f64'),(len(v),1)); pl=((a*8/math.pi)%1); seam=(np.minimum(pl,1-pl)*math.pi/8*q<.035)&(q>1.3); c[seam]=srgb('#17181a'); c[abs(q-3.3)<.04]=srgb('#17181a'); c[abs(q-1.3)<.05]=srgb('#17181a'); alt=(np.floor(a*8/math.pi).astype(int)%2==0)&(q>1.3); c[alt&~seam]*=.8; st=np.abs(np.cos(a*5)); m=(abs(q-(.35+.72*st**3))<.05); c[m]=srgb('#c23a1a'); s_=((a*16/math.pi)%1-.5)*math.pi/16*q; c[(np.hypot(s_,q-4.7)<.09)]=srgb('#a9b0b4'); return c
    s.floor(fl,'hammered',rings=90,seg=260); s.rim('#4a4d51','#2a2c2f','rust',studs='#8a9196')
    for i in range(16): a=2*math.pi*i/16; spike(P,np.array((math.cos(a)*(RR+.42),math.sin(a)*(RR+.42),-.12)),np.array((math.cos(a),math.sin(a),.28)),.75,.10,'x','#33363a','#aeb6ba')
    s.lathe([(4.9,-.5),(3.4,-1.4),(2.6,-2.6),(3.4,-4.4)],'#2e2b2b','stone',seg=60)
    # zar
    em=lambda X,Y:.5+.5*np.sin(X*1.3+2*np.sin(Y*.6))*np.cos(Y*1.1+1.6*np.sin(X*.5))
    s.ground(lambda X,Y:FL-.1+.5*em(X,Y)**2,lambda X,Y,Z:mix(srgb('#ff7a1c')*1.1,srgb('#1a0d0b'),S(.10,.42,em(X,Y))),'glow',n=150)
    for x,y,a in s.ringpos(110,6.3,18): k=r.uniform(.25,1.0); P.sphere((x,y,FL+.1*k),(k,k*r.uniform(.7,1.2),k*.6),mix(srgb('#1c1614'),srgb('#4a1c10'),np.array(r.random())).reshape(3)[None].repeat(1,0) if 0 else '#221a18','x','stone',6)
    # sprezyny z materaca, listwy lozka
    for x,y,a in s.ringpos(9,9.5,14,.2): R0=r.uniform(.6,1.0); h=r.uniform(6,10); tube(P,[(x+R0*math.cos(t),y+R0*math.sin(t),FL+t/50.3*h) for t in np.linspace(0,50.3,170)],.09,'#7d6a5e','x','rust',7)
    for i in range(9): s.box((-13.5+i*3.4,0,11.2),(1.5,40,.35),'#2b1c14','planks',bev=.08,roll=r.normal()*.03)
    for i in range(7): x,y,a=s.ringpos(7,6.5,9.5,.4)[i]; chain_line(P,(x,y,11),(x+r.normal()*.4,y+r.normal()*.4,r.uniform(2.6,5.2)),0,int(26)); P.sdf(torus((x,y,2.5),.3,.07),.05,'#5b5f63','x','rust') if i%2 else None
    for i in range(4): a=.5+i*1.571; chain_line(P,(math.cos(a)*(RR+.3),math.sin(a)*(RR+.3),0),(math.cos(a)*14.5,math.sin(a)*14.5,7.5),1.8,40,k=.26)
    # nogi lozka i paleniska
    for x,y in((-15,15),(15,15),(-15,-15),(15,-15)): s.lathe([(1.6,0),(1.6,.5),(1.0,1.0),(1.3,2.2),(1.0,3.4),(1.2,7),(1.7,8),(1.7,16)],'#2e1a10','wood',(x,y,FL),30)
    for i,a in enumerate((.0,1.57,3.14,4.71)):
        c=np.array((math.cos(a)*17.5,math.sin(a)*17.5,0)); t=a+math.pi/2; s.box(c+np.array((0,0,1.5)),(9,2.4,11),'#3a2c28','stone',t,bev=.3); s.box(c*.935+np.array((0,0,-.4)),(5,.5,4.4),'#ff6a18','glow',t); [s.box(c*.915+np.array((-math.sin(a)*q,math.cos(a)*q,-.4)),(.22,.22,4.6),'#1c1a1a','rust',t) for q in np.linspace(-2.2,2.2,6)]; s.box(c*.93+np.array((0,0,2.4)),(6.4,1.0,1.0),'#4a3a34','stone',t,bev=.2)
    s.dome(lambda v:mix(srgb('#3a0f08'),srgb('#060404'),S(-.15,.35,v[:,2]/24)))
    return s.build(Mt)

def zegar(Mt):
    s=A(51); P=s.P; r=s.r
    NUM=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']
    def fl(v):
        q,a=pol(v); c=mix(srgb('#c9b896'),srgb('#8a7450'),np.clip(.5+.5*np.sin(v[:,0]*3)*np.cos(v[:,1]*2.3)*1.2+.15*np.sin(v[:,0]*13+v[:,1]*9),0,1)); k=srgb('#1a1512')
        c[(abs(q-5.05)<.05)|(abs(q-4.72)<.03)|(abs(q-3.35)<.03)]=k; mi=((a*30/math.pi)%1-.5)*math.pi/30*q; c[(abs(mi)<.03)&(q>4.72)&(q<5.05)]=k; h5=((a*6/math.pi)%1-.5)*math.pi/6*q; c[(abs(h5)<.06)&(q>4.6)&(q<5.05)]=k
        for i,n in enumerate(NUM):   # cyfry rzymskie z kresek
            t=math.pi/2-(i+1)*math.pi/6; ex=np.array((math.sin(t),-math.cos(t))); ey=np.array((math.cos(t),math.sin(t))); X=v[:,0]*ex[0]+v[:,1]*ex[1]; Y=v[:,0]*ey[0]+v[:,1]*ey[1]-4.02; w={'I':.22,'V':.46,'X':.46}; tot=sum(w[ch] for ch in n); x0=-tot/2; ok=abs(Y)<.42
            for ch in n:
                m=X-x0-w[ch]/2; 
                if ch=='I': hit=abs(m)<.055
                elif ch=='V': hit=(abs(m+.17*(Y+.42)/.84)<.055)|(abs(m-.17*(Y+.42)/.84)<.035)
                else: hit=(abs(m-.17*Y/.42)<.055)|(abs(m+.17*Y/.42)<.035)
                c[ok&hit]=k; x0+=w[ch]
            c[(abs(abs(Y)-.44)<.03)&(abs(X)<tot/2)]=k
        ang=lambda t,l,w0:(lambda X,Y:(X>-.6)&(X<l)&(abs(Y)<w0*(1-X/l*.75)+.10*np.exp(-((X-l*.62)/.22)**2)))(v[:,0]*math.cos(t)+v[:,1]*math.sin(t),-v[:,0]*math.sin(t)+v[:,1]*math.cos(t))
        c[ang(math.pi/2+.02,3.2,.13)|ang(math.pi/2+.30,2.2,.19)]=srgb('#5a1612'); c[q<.34]=k; c[q<.2]=srgb('#b98a3a')
        ck=abs(np.sin(a*2.3+np.sin(q*2.1)*.7+q*.45)); c[(ck<.012)&(q>.9)&(q<4.6)]=srgb('#4a3a28'); return c
    s.floor(fl,'stone',rings=130,seg=420); s.rim('#7a5a2a','#3e2c16','hammered',studs='#b98a3a'); s.lathe([(5.2,-.6),(4.4,-1.2),(3.6,-1.5),(3.4,-9)],'#4a443e','stone',seg=48)
    for i in range(24): a=2*math.pi*i/24; s.box((4.55*math.cos(a),4.55*math.sin(a),-1.1),(.5,1.0,.7),'#5a534b','stone',a,bev=.08)
    for R,n,pos,ax,sp,cl,mt in((3.6,18,(-11.5,8.5,1.5),'t',1,'#8a6428','hammered'),(2.2,12,(-8.2,11.6,-1.2),'t',-2,'#5b5f63','rust'),(4.6,22,(11.8,9.4,-1),'t',-1,'#6a5a4a','rust'),(2.6,14,(12.6,3.0,3.6),'t',2,'#8a6428','hammered'),(3.0,16,(-12.4,-5,-1.5),'t',2,'#5b5f63','rust'),(3.8,20,(9.5,-11.0,-2.6),'t',1,'#8a6428','hammered'),(5.6,26,(0,0,-3.9),'z',1,'#6a5a4a','rust'),(2.4,14,(-4.5,-12.8,.5),'t',-2,'#8a6428','hammered')):
        g=Parts(); gear(g,R,n,R*.09,cl,mt); 
        if ax=='t': a=math.atan2(pos[1],pos[0]); Rm=np.array(M.Rotation(a+math.pi/2,3,'Z')@M.Rotation(math.pi/2,3,'X')); g.items=[(i[0]@Rm.T,)+tuple(i[1:]) for i in g.items]; ax=f'{round(math.degrees(a))}'
        s.rot.append((g,pos,ax,sp))
    # filary i ostrołuki
    for i in range(8):
        a=2*math.pi*(i+.5)/8; R=16.5; c=np.array((math.cos(a)*R,math.sin(a)*R,0)); s.lathe([(1.7,-9),(1.7,-3.8),(1.3,-3.2),(1.05,-2.6),(1.05,7.2),(1.5,7.9),(1.7,8.5),(1.7,9.2)],'#5a5a60','stone',c,10); [tube(P,[c+np.array((1.05*math.cos(q),1.05*math.sin(q),-3)),c+np.array((1.05*math.cos(q),1.05*math.sin(q),7.4))],.2,'#4a4a50','x','stone',7) for q in np.linspace(0,2*math.pi,7)[:-1]]
        b=2*math.pi*(i+1.5)/8; d=np.array((math.cos(b)*R,math.sin(b)*R,0)); mid=(c+d)/2*1.04; tube(P,curve([c+np.array((0,0,8.8)),c*.72+d*.28+np.array((0,0,12.0)),mid+np.array((0,0,14.4))],14),.62,'#5a5a60','x','stone',8); tube(P,curve([d+np.array((0,0,8.8)),d*.72+c*.28+np.array((0,0,12.0)),mid+np.array((0,0,14.4))],14),.62,'#5a5a60','x','stone',8)
    # dzwony i lancuchy
    for x,y,k in((-6.8,3.2,1.),(7.6,-2.4,.8),(1.0,8.4,1.2)): s.lathe([(1.15,0),(1.05,.15),(.75,.8),(.62,1.5),(.40,1.85),(0,1.95)],'#8a6428','hammered',(x,y,6.2),36,sc=k); P.sphere((x,y,6.15),.2*k,'#3a2c16','x','rust',8); chain_line(P,(x,y,6.2+1.9*k),(x,y,15),0,16)
    s.P.add([(24*math.cos(2*math.pi*j/40),24*math.sin(2*math.pi*j/40),-7.8) for j in range(40)],[tuple(range(40))],'#0a0c14','x','sky',orient=False); s.lathe([(RR+.5,-7.4),(9,-7.6),(20,-7.7)],'#2a3038','sky')
    s.dome(lambda v:mix(mix(srgb('#5b6b78'),srgb('#232a38'),S(-.1,.25,v[:,2]/24)),srgb('#0a0c14'),S(.2,.9,v[:,2]/24))*(.72+.4*np.clip(np.sin(v[:,0]*.32+1.6*np.sin(v[:,2]*.42))*np.cos(v[:,1]*.27+v[:,2]*.6),-.5,1))[:,None]); P.sphere((-8,19.5,9),2.1,'#cfe0ea','x','glow',22)
    return s.build(Mt)

def cmentarz(Mt):
    s=A(61); P=s.P; r=s.r
    def fl(v):
        q,a=pol(v); c=mix(srgb('#8a8d88'),srgb('#5d625f'),np.clip(.5+.5*np.sin(v[:,0]*2.1+np.sin(v[:,1]*1.7)*2),0,1)); k=srgb('#26292a')
        for R in(1.6,3.2,4.3): c[abs(q-R)<.035]=k
        for lo,hi,n in((1.6,3.2,8),(3.2,4.3,14),(4.3,5.3,20)): t=((a*n/(2*math.pi)+.13*n)%1); c[(np.minimum(t,1-t)*2*math.pi/n*q<.035)&(q>lo)&(q<hi)]=k
        red=srgb('#7a1f1c'); s_=((a*10/math.pi)%1-.5)*math.pi/10*q; c[((abs(s_-(q-3.75)*.8)<.05)|(abs(s_+(q-3.75)*.8)<.05))&(abs(q-3.75)<.30)]=red; b=np.hypot(v[:,0],v[:,1]); c[(abs(b-1.12)<.06)]=red
        for x,y in((.36,.36),(-.36,.36),(.36,-.36),(-.36,-.36)): c[np.hypot(v[:,0]-x,v[:,1]-y)<.17]=red
        m=S(.55,.95,np.sin(v[:,0]*1.3+2)*np.sin(v[:,1]*1.1+q)); return mix(c,srgb('#3f4f35'),m*.6)
    s.floor(fl,'stone',rings=100,seg=320); s.P.lathe([(RR-.02,-.4),(RR,.02),(RR+.42,.05),(RR+.50,-.06),(RR+.46,-.8),(RR+.9,-.9),(RR+.95,-1.7),(RR+.9,-1.9),(RR+1.3,-4.4)],'#686c69','x','stone',72)
    h=lambda X,Y:FL+.55*np.sin(X*.45+1)*np.cos(Y*.38)*S(5.5,8,np.hypot(X,Y))+2.2*S(13,22,np.hypot(X,Y)); s.ground(h,lambda X,Y,Z:mix(srgb('#3c3a30'),srgb('#2a3428'),.5+.5*np.sin(X*.9)*np.cos(Y*1.2)),'fur'); H=lambda x,y:float(h(np.array(x),np.array(y)))
    for i,(x,y,a) in enumerate(s.ringpos(22,7.6,15.5,.1)):
        z=H(x,y); k=r.uniform(.9,1.6); t=r.normal()*.12; yw=a+math.pi/2+r.normal()*.25
        if i%3==0:   # plyta z guzikiem
            G=np.array([(math.cos(q)*.8,math.sin(q)*.9+1.4) for q in np.linspace(0,math.pi,14)]+[(-.8,-.4),(.8,-.4)]); R=np.array(M.Rotation(yw,3,'Z')@M.Rotation(t,3,'X')); n=len(G); v=[(p[0]*k,d*k,p[1]*k) for d in(-.17,.17) for p in G]; f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]; P.add(np.array(v)@R.T+np.array((x,y,z)),f,'#74787a','x','stone'); c=R@np.array((0,.2*k,1.55*k))+np.array((x,y,z)); [s.lathe([(0,-.06),(.40,-.06),(.44,0),(.40,.06),(.30,.02),(0,.02)],'#8f2f28','gloss',c,22,np.array(M.Rotation(yw,3,'Z')@M.Rotation(t-math.pi/2,3,'X'))*1.,sc=k)]
        elif i%3==1: s.box((x,y,z+1.1*k),(.34*k,.28*k,3.0*k),'#5b4a3a','planks',yw,t); s.box((x,y,z+1.75*k),(1.7*k,.28*k,.34*k),'#5b4a3a','planks',yw,t); tube(P,[(x+math.cos(q)*.27*k*abs(math.cos(yw))+0,y+math.cos(q)*.27*k*math.sin(yw),z+1.75*k+math.sin(q)*.27*k) for q in np.linspace(0,2*math.pi,14)],.05*k,'#c9b48a','x','linen',5)
        else:   # zlamane klocki i szpulki
            for j in range(3): s.box((x+r.normal()*.7,y+r.normal()*.7,z+.35+.5*j),(1.0*k,1.0*k,1.0*k),['#7a3a30','#3f5b52','#8a6a34'][j],'planks',r.random()*3,r.normal()*.4,r.normal()*.4,bev=.10)
    def tree(x,y,k):
        def br(p,d,l,w,dep):
            q=[np.array(p)]; e=np.array(d,float)
            for _ in range(5): e=e+r.normal(size=3)*.24; e/=np.linalg.norm(e); q.append(q[-1]+e*l/5)
            tube(P,curve(q,9),np.linspace(w,w*.45,9),'#2a221e','x','wood',7 if dep<2 else 5)
            if dep<4:
                for _ in range(3 if dep<2 else 2): e2=e+r.normal(size=3)*.75+np.array((0,0,.15)); br(q[r.integers(3,6)],e2/np.linalg.norm(e2),l*.66,w*.48,dep+1)
        br((x,y,H(x,y)-.3),(-.05*x/10,-.05*y/10,1),5.2*k,.62*k,0)
    tree(-10.5,7.5,1.15); tree(11.5,8.6,1.3); tree(12.8,-5.5,1.0); tree(-7.6,-11.8,1.05); tree(3,14.5,1.2)
    # plot, swiece, dynie-lampiony
    for i in range(44): a=2*math.pi*i/44; x,y=17.5*math.cos(a),17.5*math.sin(a); z=H(x,y); tube(P,[(x,y,z),(x,y,z+4.4)],.09,'#1f2224','x','rust',6); spike(P,np.array((x,y,z+4.3)),(0,0,1),.7,.16,'x','#1f2224','#5b5f63')
    for q in(1.1,3.7): P.lathe([(17.4,q-.06),(17.6,q-.06),(17.6,q+.06),(17.4,q+.06)],'#1f2224','x','rust',88,lambda p:p+np.array((0,0,FL+1.7)))
    for i in range(20):
        a=2*math.pi*i/20+.08; x,y=(RR+.68)*math.cos(a),(RR+.68)*math.sin(a); k=r.uniform(.45,1.0); s.lathe([(.13,-.95),(.125,-.9+k),(.08,-.86+k),(0,-.88+k)],'#d8cbb0','gloss',(x,y,0),12); s.lathe([(0,-.84+k),(.05,-.76+k),(.05,-.68+k),(0,-.50+k)],'#ffb04a','glow',(x,y,0),8)
    for x,y,k in((-8.2,-3.8,1.1),(7.9,4.6,.9),(6.2,-8.4,1.3)):
        c=np.array((x,y,H(x,y)+.8*k)); P.sphere(c,(1.2*k,1.2*k,.95*k),lambda v,c=c:srgb('#b8561e')*(.6+.4*abs(np.sin(np.arctan2(v[:,1]-c[1],v[:,0]-c[0])*5)))[:,None],'x','skin',26); tube(P,curve([c+np.array((0,0,.85*k)),c+np.array((.1,0,1.2*k)),c+np.array((.35*k,.1,1.35*k))],8),[.16*k]*7+[.10*k],'#3f4f2a','x','wood',7); d=-c.copy(); d[2]=0; d/=np.linalg.norm(d); e=np.array((-d[1],d[0],0))
        for sg in(1,-1): P.add([c+d*1.13*k+e*sg*.18*k+np.array((0,0,.22*k)),c+d*1.02*k+e*sg*.62*k+np.array((0,0,.50*k)),c+d*1.10*k+e*sg*.50*k+np.array((0,0,.12*k))],[(0,1,2),(2,1,0)],'#ffb04a','x','glow',orient=False)
        z=[c+d*(1.18-.25*abs(u))*k+e*u*.7*k+np.array((0,0,(-.25-.12*(j%2)+.18*abs(u))*k)) for j,u in enumerate(np.linspace(-1,1,11))]; tube(P,z,.055*k,'#ffb04a','x','glow',5)
    s.dome(lambda v:mix(mix(srgb('#6a2a26'),srgb('#2a1a24'),S(-.08,.22,v[:,2]/24)),srgb('#0b0a10'),S(.2,.85,v[:,2]/24))*(.75+.35*np.sin(v[:,0]*.25+np.sin(v[:,2]*.5)*2))[:,None]); P.sphere((6,20,8.2),(3.0,3.0,3.0),'#e0593a','x','glow',26)
    return s.build(Mt)
