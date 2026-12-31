from common import *
def tex_mat(name,img,rough=.9,bump=.15):
    m=material(name,rough,0,bump,60); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); return m
def simple(name,v,f,uv,mat):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v],[],f); u=me.uv_layers.new(name='UV')
    for l in me.loops: u.data[l.index].uv=uv[l.vertex_index]
    me.materials.append(mat); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); return o
PAL=['#c94a3b','#e9b44c','#f4e7cb','#2f6f64','#e58d78','#24493f']
def arena(Mt):
    P=Parts(); r=np.random.default_rng(11); Rr=5.2; BED=-4.2
    P.lathe([(Rr-.02,-.35),(Rr-.02,.05),(Rr+.03,.11),(Rr+.17,.11),(Rr+.21,.05),(Rr+.21,-.45),(Rr+.1,-.48),(Rr-.02,-.42)],lambda v:mix(srgb('#c98d4e'),srgb('#a5682f'),.5+.5*np.sin(np.arctan2(v[:,1],v[:,0])*3+v[:,2]*30)),'x','wood',160)
    P.lathe([(Rr+.23,-.40),(Rr+.23,-.02),(Rr+.28,.03),(Rr+.42,.03),(Rr+.46,-.02),(Rr+.46,-.42),(Rr+.4,-.46),(Rr+.23,-.42)],lambda v:mix(srgb('#b87539'),srgb('#8a4f24'),.5+.5*np.sin(np.arctan2(v[:,1],v[:,0])*5+v[:,2]*22)),'x','wood',160)
    P.lathe([(0,-.12),(Rr,-.12)],'#b9ab8c','x','felt',80)
    # sruba
    for s in(-1,1): P.sdf(union([ell((s*.32,-(Rr+.62),-.2),(.16,.26,.24))],.02),.05,'#ea9f3c','x','metal')
    P.lathe([(0,-1.0),(.09,-1.0),(.09,.72),(.24,.72),(.27,.78),(.27,.98),(.24,1.04),(0,1.04)],'#ea9f3c','x','metal',20,lambda p:np.c_[p[:,2],p[:,0]-(Rr+.66),p[:,1]-.2])
    # ksiazki pod tamborkiem
    z=BED+.5
    for i,(w,d,h,c,a) in enumerate(((7.4,5.6,.95,'#8f2f28',.2),(6.6,5.0,.8,'#e9b44c',-.35),(6.2,4.9,1.0,'#2f6f64',.55))):
        n=[(-1,-1),(1,-1),(1,1),(-1,1)]; ca,sa=math.cos(a),math.sin(a); rot=lambda x,y:(x*ca-y*sa,x*sa+y*ca)
        def box(w,d,z0,z1,c,off=0,m='felt'):
            v=[(*rot(x*w/2+off,y*d/2),q) for q in(z0,z1) for x,y in n]; P.add(v,[(3,2,1,0),(4,5,6,7)],c,'x',m)
            for k in range(4): j=(k+1)%4; P.add([v[k],v[j],v[j+4],v[k+4]],[(0,1,2,3)],c,'x',m)
        box(w,d,z,z+.1,c);box(w,d,z+h-.1,z+h,c);box(w-.3,d-.3,z+.1,z+h-.1,'#eadfc2',.0);box(.14,d,z+.05,z+h-.05,c,-w/2+.07); z+=h
    # koldra
    n=151; L=44; g=np.linspace(-L/2,L/2,n); gx,gy=np.meshgrid(g,g,indexing='ij'); q=2.2
    H=.9*np.sin(gx*.31+1)*np.cos(gy*.27)+.5*np.sin(gx*.7+gy*.5); H*=smooth(3,9,np.hypot(gx,gy)); pu=(abs(np.sin(gx/q*np.pi))*abs(np.sin(gy/q*np.pi)))**.4
    v=np.stack([gx,gy,BED+H+.5*pu],-1).reshape(-1,3); I=np.floor(gx/q+20).astype(int);J=np.floor(gy/q+20).astype(int); pc=np.array([srgb(c) for c in PAL]); k=(I*2+J*3+(I*J)%2)%6; cc=pc[k]*np.where(pu<.3,.6,1)[...,None]
    f=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)]; P.add(v,f,lambda _:cc.reshape(-1,3),'x')
    def pillow(c,s,rot,col,col2,tilt=0):
        m=30; t=np.linspace(-1,1,m); a,b=np.meshgrid(t,t,indexing='ij'); h=((1-a**4)*(1-b**4))**.5; px=a*(1-.10*(1-b*b)*0-.08*b*b*0)*(1-.12*(1-abs(b))**1*0); sq=1-.10*(1-a*a)*(b*b)-.0
        R=np.array(M.Rotation(rot,3,'Z')@M.Rotation(tilt,3,'X')); vs=[];
        for sg in(1,-1): vs.append(np.stack([a*(1-.09*(1-b*b)*a*a),b*(1-.09*(1-a*a)*b*b),sg*h*.34],-1).reshape(-1,3))
        w=np.concatenate(vs)*s; ff=[]
        for i in range(m-1):
            for j in range(m-1): e=i*m+j; ff.append((e,e+m,e+m+1,e+1)); e+=m*m; ff.append((e,e+1,e+m+1,e+m))
        st=(np.floor((np.concatenate([a.ravel(),a.ravel()])+1)*4.5)%2)[:,None]
        P.add(w@R.T+np.array(c),ff,lambda _:srgb(col)*(1-st)+srgb(col2)*st,'x')
    pillow((-12,9.5,BED+2.6),4.6,.4,'#f4e7cb','#f4e7cb',.5); pillow((4,14.5,BED+3),5,-.1,'#e58d78','#f4e7cb',.75); pillow((13.5,6,BED+2.2),4,1.2,'#2f6f64','#e9b44c',.35); pillow((-14,-7,BED+1.8),3.6,2.0,'#c94a3b','#f4e7cb',.2); pillow((9,-12.5,BED+1.6),3.8,.6,'#f4e7cb','#6d93a0',.15); pillow((-3,-14.5,BED+1.5),3.4,-.4,'#e9b44c','#e9b44c',.12)
    # szpulki
    def spool(c,s,col,rt=0,lay=0):
        R=np.array(M.Rotation(rt,3,'Z')@M.Rotation(lay,3,'X')); xf=lambda p:(p*s)@R.T+np.array(c)
        P.lathe([(0,0),(.95,0),(1,.05),(1,.2),(.55,.36),(.5,.4)],'#c98d4e','x','wood',40,xf); P.lathe([(.5,2.0),(.55,2.04),(1,2.2),(1,2.35),(.95,2.4),(.25,2.4),(.22,2.2),(0,2.2)],'#c98d4e','x','wood',40,xf)
        zz=np.linspace(.32,2.08,64); P.lathe([(.80+.028*math.cos(i*math.pi),z) for i,z in enumerate(zz)],col,'x','felt',40,xf)
    spool((-9.8,2.5,BED+.7),1.55,'#c8322b'); spool((-11.8,-1.2,BED+.7),1.2,'#e9b44c'); spool((10.6,-5.6,BED+1.6),1.4,'#2f6f64',.7,1.57); spool((9.2,10.2,BED+.8),1.7,'#e58d78')
    # poduszeczka na igly (pomidor)
    c=np.array((11.2,.6,BED+2.0)); 
    a=lambda v:np.arctan2(v[:,1]-c[1],v[:,0]-c[0]); P.sphere(c,(2.3,2.3,1.7),lambda v:srgb('#c8322b')*(.55+.45*np.clip(abs(np.sin(a(v)*4))*3,0,1))[:,None],'x','felt',30)
    P.lathe([((.95 if i%2 else .3),0) for i in range(2)],'#2f6f64','x','felt',5,lambda p:p*1.5+c+np.array((0,0,1.72)))
    for i in range(9):
        th=i*2.4; d=np.array((math.cos(th)*.7,math.sin(th)*.7,.9)); d/=np.linalg.norm(d); b=c+d*np.array((2.1,2.1,1.6)); e=b+d*1.5; P.sdf(cone(b,e,.055,.055),.045,'#dfe6ea','x','metal'); P.sphere(e,.17,['#f4e7cb','#e9b44c','#2f6f64'][i%3],'x','gloss',10)
    # guziki
    def button(c,s,col,tx,ty):
        R=np.array(M.Rotation(tx,3,'X')@M.Rotation(ty,3,'Y')); P.lathe([(0,-.12),(.9,-.12),(1,0),(1,.12),(.9,.18),(.8,.1),(0,.06)],col,'x','gloss',36,lambda p:(p*s)@R.T+np.array(c))
        for k in range(4): q=k*math.pi/2+.78; P.lathe([(0,0),(.12,0)],'#2a1712','x','felt',12,lambda p,q=q:((p+np.array((.27*math.cos(q),.27*math.sin(q),.075)))*s)@R.T+np.array(c))
    button((-7.4,-7.2,BED+1.5),1.5,'#e9b44c',.25,.2); button((6.8,-7.6,BED+1.6),1.2,'#f4e7cb',-.3,.2); button((6.2,7.6,BED+1.7),1.3,'#c94a3b',.2,-.3); button((-6.4,8.2,BED+1.8),1.1,'#6d93a0',.3,.3)
    # klocki
    def block(c,s,rot,col):
        R=np.array(M.Rotation(rot,3,'Z')); v,t=polish(lambda p:np.linalg.norm(np.maximum(abs(p)-.42,0),axis=-1)-.08,.05) if 0 else (None,None)
        f=lambda p:np.linalg.norm(np.maximum(abs(p)-.42,0),axis=-1)-.08
        f.b=(np.full(3,-.5),np.full(3,.5)); v,t=polish(f,.045); cc=np.where((np.sort(abs(v),1)[:,1]>.40)[:,None],srgb(col),srgb('#eadfc2')); P.add((v*s)@R.T+np.array(c),t,lambda _:cc,'x','wood')
    block((-10,-10.2,BED+1.8),2.4,.3,'#2f6f64'); block((-7.6,-11.6,BED+1.6),2.2,.9,'#c94a3b'); block((-9,-10.8,BED+4.0),2.0,.6,'#e9b44c')
    # karuzela nad lozkiem
    def felt_star(c,s,col,crescent=False):
        m=48; t=np.arange(m)*2*math.pi/m; ro=r.random()*6; R=np.array(M.Rotation(ro,3,'Z'))
        if crescent:
            A=np.linspace(-2.3,2.3,m//2); o=np.c_[-np.cos(A),np.sin(A)]; B=np.linspace(1.75,-1.75,m//2); i_=np.c_[.38-np.cos(B)*.82,np.sin(B)*.76]; pr=np.r_[o,i_]
        else: rr=.62+.38*np.cos(5*t); pr=np.c_[rr*np.sin(t),rr*np.cos(t)]
        cen=pr.mean(0) if not crescent else np.array((-.8,0)); vs=[];ff=[]
        for y,k in((-.17,.78),(-.10,1),(.10,1),(.17,.78)): vs+=[(cen[0]+(p[0]-cen[0])*k,y,cen[1]+(p[1]-cen[1])*k) for p in pr] if not crescent else [(p[0],y*(1 if k==1 else 1),p[1]) for p in pr]
        for i in range(3):
            for j in range(m): a=i*m+j;b=i*m+(j+1)%m; ff.append((a,a+m,b+m,b))
        if crescent:
            for b0,flip in((0,0),(3*m,1)):
                for j in range(m//2-1): q=(b0+j,b0+j+1,b0+m-2-j,b0+m-1-j); ff.append(q if not flip else q[::-1])
        else:
            vs+=[(cen[0],-.2,cen[1]),(cen[0],.2,cen[1])]
            for j in range(m): ff.append((j,(j+1)%m,4*m)); ff.append((3*m+(j+1)%m,3*m+j,4*m+1))
        P.add((np.array(vs)*s)@R.T+np.array(c),ff,col,'x'); top=np.array(c)+np.array((0,0,s*.95)); P.lathe([(.02,0),(.02,9)],'#eadfc2','x','felt',5,lambda p:p+top)
    for i in range(14):
        th=i*2.39996; R0=7.5+3.2*(i%3)/2; felt_star((R0*math.cos(th),R0*math.sin(th),3.6+2.8*r.random()),.55+.35*r.random(),['#e9b44c','#f4e7cb','#e58d78'][i%3],i%5==2)
    ob=P.build('arena',Mt,None,ao=False)
    # AO dla sceny (wieksza skala)
    me=ob.data; vv=np.array([x.co for x in me.vertices]); ao=bake_ao(me,vv,18,3.2,.30); col=me.color_attributes['Col']; buf=np.empty(len(vv)*4,'f'); col.data.foreach_get('color',buf); buf=buf.reshape(-1,4); buf[:,:3]*=ao[:,None]; col.data.foreach_set('color',buf.ravel())
    for g in list(ob.vertex_groups): ob.vertex_groups.remove(g)
    # tkanina
    m=96; rad=[0,.2,.4,.6,.8,.92,.97,1]; v=[(Rr*q*math.cos(2*math.pi*j/m),Rr*q*math.sin(2*math.pi*j/m),0) for q in rad for j in range(m)]; f=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(len(rad)-1) for j in range(m)]
    simple('tkanina',v,f,[(.5+p[0]/Rr/2*.985,.5+p[1]/Rr/2*.985) for p in v],tex_mat('tkanina','tamborek.jpg'))
    # sciany
    m=48; RW=21; v=[(RW*math.cos(2*math.pi*j/m),RW*math.sin(2*math.pi*j/m),z) for z in(BED-2,20) for j in range(m+1)]; f=[(j+1,j,m+1+j,m+2+j) for j in range(m)]
    simple('sciana',v,f,[(12*(i%(m+1))/m*1.0,(0 if i<=m else 2.2)) for i in range(len(v))],tex_mat('sciana','tapeta.jpg',.9,0))
    # okno i ksiezyc, lampa
    Q=Parts(); yw=-20.2; W0,W1,Z0,Z1=-5.5,5.5,1.5,14.5
    rr=lambda x0,x1,z0,z1,y0,y1,c,mt:[Q.add([(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],c,'x',mt)]
    # okno po stronie +Y
    for x in(W0,0,W1): rr(x-.28,x+.28,Z0,Z1,19.4,20,'#e9dcc0','wood')
    for z in(Z0,8.2,Z1): rr(W0-.28,W1+.28,z-.28,z+.28,19.35,20,'#e9dcc0','wood')
    Q.add([(W0,20,Z0),(W1,20,Z0),(W1,20,Z1),(W0,20,Z1)],[(0,1,2,3)],lambda v:np.array([srgb('#4f9d97')]*2+[srgb('#173f4d')]*2)*.8,'x','sky')
    Q.sphere((2.4,19.9,11),(2.0,.1,2.0),'#fff3cf','x','glow',24)
    for i in range(16): Q.sphere((W0+.6+r.random()*10,19.9,3+r.random()*11),.07+.06*r.random(),'#fff3cf','x','glow',6)
    for s in(-1,1): # zaslony
        n=40; zz=[1,15.2]; pts=[(s*(5.6+3.4*i/n),19.1+.35*math.sin(i*1.25)) for i in range(n+1)]; v=[(x,y,z) for z in zz for x,y in pts]; f=[(i,i+1,n+2+i,n+1+i) for i in range(n)]
        Q.add(v,f if s>0 else [q[::-1] for q in f],'#b63f33','x',orient=False)
    # lampa
    Q.lathe([(2.6,0),(1.5,2.6)],'#ffcf87','x','glow',40,lambda p:p+np.array((-15,-9,5.2))); Q.lathe([(2.66,-.12),(2.66,.12)],'#c94a3b','x','felt',40,lambda p:p+np.array((-15,-9,5.2))); Q.lathe([(1.5,0),(1.7,.3),(.3,1),(.25,4),(.6,5),(.25,6),(.2,11)],'#ea9f3c','x','metal',24,lambda p:p+np.array((-15,-9,-5)))
    o2=Q.build('tlo',Mt,None,ao=False)
    for g in list(o2.vertex_groups): o2.vertex_groups.remove(g)
    return ob
