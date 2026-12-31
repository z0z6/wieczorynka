from common import *
def limb_w(ax,c,a,b,w=.05):
    def f(v): t=smooth(c-w,c+w,ax(v)); return {a:1-t,b:t}
    return f
def limbs(P,D,arm_r,arm_col,hand_col,leg_r,leg_col,shoe,am='felt',hm='felt',lm='felt'):
    for sd,sg in (('L',1),('R',-1)):
        z=D['sh'];x0=D['shx'];e=x0+D['ua'];h=e+D['fa']
        P.sdf(union([cone((sg*x0,0,z),(sg*e,0,z),arm_r*1.1,arm_r*.95),cone((sg*e,0,z),(sg*(h-.03),0,z),arm_r*.95,arm_r*1.0)],.03),.022,arm_col,limb_w(lambda v:abs(v[:,0]),e,'uarm'+sd,'farm'+sd),am)
        P.sdf(union([ell((sg*(h+.02),0,z),(arm_r*1.35,arm_r*1.25,arm_r*1.2)),cone((sg*h,-.03,z+.02),(sg*(h+.03),-arm_r*1.6,z+.05),.03,.032)],.03),.018,hand_col,'hand'+sd,hm)
        x=sg*D['hpx'];k=D['hip']-D['th'];a=k-D['shn']
        P.sdf(union([cone((x,0,D['hip']),(x,0,k),leg_r*1.25,leg_r),cone((x,0,k),(x,0,a),leg_r,leg_r*.9)],.03),.024,leg_col,limb_w(lambda v:-v[:,2],-k,'thigh'+sd,'shin'+sd),lm)
        shoe(P,x,a,'foot'+sd)
def torso_w(D):
    def f(v):
        z=v[:,2]; a=smooth(D['hip']+.02,D['spine']+.08,z); b=smooth(D['spine']+.04,D['chest']+.1,z); return {'hips':1-a,'spine':a*(1-b),'chest':a*b}
    return f
def eyes(P,D,x,y,z,r,brow,bw,br,tilt):
    for sg in(1,-1):
        P.sphere((sg*x,y,z),(r,r*.7,r*1.15),'#15100e','eyes','gloss',12)
        P.sphere((sg*x+.3*r,y-r*.62,z+.45*r),r*.27,'#ffffff','eyes','gloss',8)
        P.sdf(cone((sg*(x-bw*.8),y-.015,z+r*1.55-tilt),(sg*(x+bw),y+.02,z+r*1.75+tilt),br*1.1,br*.7),.011,brow,'head')
def fib(n):
    i=np.arange(n)+.5; ph=np.arccos(1-2*i/n); th=math.pi*(1+5**.5)*i
    return np.c_[np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)]
def spike(P,o,d,l,r,bone,ca,cb):
    F=np.array(frame(d,(0,0,1))); a=srgb(ca);b=srgb(cb); n=6
    v=[];c=[]
    for t,k in((-.15,1),(.35,.85),(.78,.42)):
        for j in range(n): q=2*math.pi*j/n; v.append(o+F@np.array([math.cos(q)*r*k,l*t,math.sin(q)*r*k])); c.append(a*(1-t)+b*t if t>0 else a*.6)
    v.append(o+F@np.array([0,l,0])); c.append(b*1.05)
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in(0,1) for j in range(n)]+[(2*n+j,2*n+(j+1)%n,3*n) for j in range(n)]
    P.add(v,[x[::-1] for x in f],lambda _:np.array(c),bone)

def weapon_wrap(P,yf,r,y0,y1,col,turns,bone='weapon',mat='leather',th=.009):
    n=turns*12; t=np.linspace(0,1,n); a=t*turns*2*math.pi; v=[];f=[]; m=6
    for i in range(n):
        for j in range(m): b=2*math.pi*j/m; q=r+th*math.cos(b); v.append((q*math.cos(a[i]),q*math.sin(a[i]),y0+(y1-y0)*t[i]+(y1-y0)/turns*.42*math.sin(b)))
    for i in range(n-1):
        for j in range(m): k=i*m+j;l=i*m+(j+1)%m; f.append((k,l,l+m,k+m))
    P.add(yf(np.array(v)),f,col,bone,mat,orient=False)
def naparstek():
    D=dict(hip=.50,spine=.62,chest=.80,neck=1.00,sh=.95,shx=.17,ua=.25,fa=.25,hpx=.105,th=.22,shn=.21,ank=.07,grip=.2,eyes=(0,-.24,1.26),extra=[('sc1','chest',(.07,.20,.99)),('sc2','sc1',(.09,.37,.86)),('sc3','sc2',(.11,.46,.73))])
    R=Rig('naparstek',D); P=Parts()
    fur=srgb('#6a4530');cream=srgb('#f3dfb8');vest=srgb('#e59a1c');lin=srgb('#f6ecd6');dk=srgb('#3a2620')
    hc=np.array((0,-.01,1.2))
    hs=union([ell(hc,(.255,.245,.225)),ell((0,-.10,1.13),(.2,.17,.14)),cone((0,-.16,1.14),(0,-.41,1.175),.125,.045),ell((.21,-.05,1.36),(.075,.045,.08)),ell((-.21,-.05,1.36),(.075,.045,.08))],.05)
    def hcol(v):
        t=smooth(-.10,-.06,v[:,1]+.35*np.maximum(v[:,2]-1.27,0)*1.6-.05*np.cos(v[:,0]*14)); c=mix(cream,fur,t)
        ear=(np.hypot(abs(v[:,0])-.215,(v[:,2]-1.37))<.05)&(v[:,1]<-.07); c[ear]=srgb('#e58d78')
        ck=np.exp(-(((abs(v[:,0])-.155)/.05)**2+((v[:,2]-1.12)/.04)**2))*(v[:,1]<-.1); return mix(c,srgb('#ea8f73'),ck*.8)
    P.sdf(hs,.0155,hcol,'head','fur'); P.sphere((0,-.45,1.185),(.052,.045,.043),'#1a1110','head','gloss')
    eyes(P,D,.098,-.232,1.255,.036,'#3a2620',.055,.017,.014)
    # usmieszek
    for sg in(1,-1): P.sdf(cone((0,-.375,1.115),(sg*.065,-.30,1.095),.007,.006),.005,'#3a2620','head')
    for d in fib(330):
        if d[1]<.12 or d[2]<-.62: continue
        n=(d*np.array((1,1.02,1))); o=hc+d*np.array((.235,.225,.205)); dd=d+np.array((0,.55,-.12)); spike(P,o,dd,.21+.04*rng.random(),.030,'head','#3b2015','#f0c988')
    ts=union([ell((0,0,.62),(.2,.175,.17)),ell((0,.0,.82),(.185,.155,.2)),ell((0,.03,.7),(.21,.17,.2))],.06)
    def tcol(v):
        x=abs(v[:,0]); z=v[:,2]; fr=v[:,1]<0; op=np.clip((z-.66)*.55,0,.2)+.012
        c=np.tile(vest,(len(v),1)); c[fr&(x<op)]=lin; e=fr&(x>=op)&(x<op+.014); c[e]=srgb('#8a5512')
        c[z<.60]=srgb('#1f5a50'); c[(z>=.60)&(z<.625)]=srgb('#8a5512'); return c
    P.sdf(ts,.0165,tcol,torso_w(D),'knit')
    for z in(.66,.73,.80):
        y=-.172+.012*(z>.78); P.lathe([(0,-.008),(.022,-.008),(.026,0),(.022,.008),(0,.008)],'#f6ecd6','spine' if z<.75 else 'chest','gloss',14,lambda p,z=z,y=y:np.c_[p[:,0]+.035,p[:,2]+y,p[:,1]+z])
    for d in fib(230):
        if d[1]<.35 or abs(d[2])>.8: continue
        o=np.array((0,.03,.78))+d*np.array((.19,.15,.23)); spike(P,o,d+np.array((0,.3,-.35)),.2+.04*rng.random(),.030,'chest' if o[2]>.76 else 'spine','#3b2015','#f0c988')
    red='#c8322b'
    P.sdf(union([torus((0,-.01,1.0),.155,.05,(1,.95)),ell((.07,.14,.98),(.055,.05,.05))],.03),.016,red,'chest','knit')
    # ogon szalika
    n=14; v=[];f=[]
    for i in range(n+1):
        t=i/n; c=np.array((.07+.05*t,.20+.30*math.sin(t*1.5),.99-.40*t))
        for j,(dx,dy) in enumerate(((-.05,0),(0,-.016),(.05,0),(0,.016))): v.append(c+np.array((dx*(1+.35*t),dy,0)))
    for i in range(n):
        for j in range(4): a=i*4+j;b=i*4+(j+1)%4; f.append((a,b,b+4,a+4))
    f.append((n*4+3,n*4+2,n*4+1,n*4)); f.append((0,1,2,3))
    def sw(v): z=v[:,2]; a=smooth(.93,.83,z);b=smooth(.79,.69,z); return {'sc1':1-a,'sc2':a*(1-b),'sc3':a*b}
    def scol(v): c=np.tile(srgb(red),(len(v),1)); c[(v[:,2]<.67)&(v[:,2]>.62)]=lin; return c
    P.add(v,f,scol,sw,'knit')
    # naparstek (helm) z wglebieniami
    seg=60; prof=[(.176,0),(.184,.008),(.184,.022),(.170,.03)]+[(.168-.034*t,.03+.17*t) for t in np.linspace(.02,1,26)]+[(.134-.134*(1-math.cos(a)),.2+.022*math.sin(a)) for a in np.linspace(.2,math.pi/2,8)]
    def thx(p):
        p=p.copy(); a=np.arctan2(p[:,1],p[:,0]); r=np.hypot(p[:,0],p[:,1]); z=p[:,2]
        row=np.floor((z-.055)/.026); u=(a/(2*math.pi)*24+.5*(row%2))%1-.5; w=((z-.055)/.026)%1-.5; dim=(z>.055)&(z<.19)&(np.hypot(u*1.6,w*1.6)<.55); k=1-.055*dim; p[:,0]*=k;p[:,1]*=k
        c,s=math.cos(-.16),math.sin(-.16); y,zz=p[:,1].copy(),p[:,2].copy(); p[:,1]=c*y-s*zz; p[:,2]=s*y+c*zz; return p+np.array((0,-.0,1.355))
    P.lathe(prof,'#c9d2d6','head','metal',96,thx)
    def shoe(P,x,a,b): P.sdf(union([ell((x,-.05,a-.015),(.075,.125,.055)),cone((x,0,a+.05),(x,0,a),.07,.068)],.04),.017,lambda v,a=a:np.where((v[:,2]<a-.045)[:,None],srgb('#3a2018'),srgb('#a3372a')),b,'leather')
    limbs(P,D,.052,lambda v:mix(lin,cream*0+srgb('#f6ecd6'),np.zeros(len(v))),'#6a4530',.062,'#1f5a50',shoe,'linen','fur','linen')
    # igla: uchwyt z guzika
    hx=-(D['shx']+D['ua']+D['fa']); z=D['sh']; O=np.array((hx,0,z))
    yf=lambda p:np.c_[p[:,0],-p[:,2],p[:,1]]+O
    P.lathe([(0,-.17),(.02,-.165),(.026,-.12),(.024,.06),(.024,.09)],'#8c3b2c','weapon','wood',14,yf)
    P.lathe([(.024,.075),(.10,.07),(.115,.08),(.112,.095),(.09,.09),(.024,.10)],'#eeb04a','weapon','hammered',36,yf)
    weapon_wrap(P,yf,.026,-.155,.05,'#c8322b',11)
    for k in range(4): a=k*math.pi/2+.78; P.sphere(np.array((hx,0,z))+np.array((.055*math.cos(a),-.088,.055*math.sin(a))),(.016,.012,.016),'#2a1712','weapon','gloss',6)
    for y0 in (.14,.165,.19): P.lathe([(.020,y0-.007),(.027,y0),(.020,y0+.007)],'#eeb04a','weapon','brushed',14,yf)
    P.lathe([(.019,.09),(.021,.3),(.020,.95),(.013,1.22),(0,1.42)],'#dfe6ea','weapon','brushed',14,yf)
    # ucho igly + nitka
    P.sdf(torus((hx,.20,z),.034,.011),.007,'#dfe6ea','weapon','metal')
    return R,P,D

def piernat():
    D=dict(hip=.60,spine=.78,chest=1.02,neck=1.34,sh=1.24,shx=.30,ua=.33,fa=.33,hpx=.16,th=.25,shn=.25,ank=.10,grip=.42,eyes=(0,-.27,1.62),
      extra=[('cp1','chest',(0,.30,1.26)),('cp2','cp1',(0,.42,.95)),('cp3','cp2',(0,.47,.62)),('cap1','head',(0,.08,1.80)),('cap2','cap1',(0,.27,1.84)),('cap3','cap2',(0,.40,1.68))])
    R=Rig('piernat',D); P=Parts()
    blk=srgb('#26222a');wht=srgb('#f4ede0');gry=srgb('#777079')
    hs=union([ell((0,-.02,1.57),(.275,.265,.235)),ell((0,-.14,1.49),(.235,.2,.15)),cone((0,-.2,1.52),(0,-.47,1.49),.15,.075),ell((.25,.0,1.71),(.075,.05,.075)),ell((-.25,.0,1.71),(.075,.05,.075))],.05)
    def hcol(v):
        x=abs(v[:,0]);y=v[:,1];z=v[:,2]; c=np.tile(wht,(len(v),1))
        mid=.105+.18*np.clip(y+.33,0,.4); st=smooth(.052+.0*y,.036,abs(x-mid)-.012-.05*np.clip(y+.35,0,.3)); st=st*(z>1.47)*smooth(-.47,-.43,y); c=mix(c,blk,st)
        c=mix(c,gry,smooth(.06,.12,y)); ear=np.hypot(x-.25,(z-1.72)*1)<.09; c[ear&(y>-.045)&(z>1.7)]=blk; c[(z>1.76)&(x>.18)]=wht; return c
    P.sdf(hs,.0155,hcol,'head','fur'); P.sphere((0,-.535,1.51),(.07,.05,.052),'#141012','head','gloss')
    eyes(P,D,.115,-.272,1.615,.034,'#f4ede0',.07,.026,.02)
    for sg in(1,-1): P.sdf(union([cone((sg*.015,-.50,1.445),(sg*.10,-.42,1.41),.03,.034),cone((sg*.10,-.42,1.41),(sg*.20,-.33,1.42),.034,.010)],.02),.012,'#fffaf0','head')
    # szlafmyca
    stripe=[srgb('#d8503f'),srgb('#f8ecd2')]
    pts=[(0,-.03,1.66,.245),(0,.02,1.79,.21),(0,.10,1.86,.165),(0,.20,1.87,.13),(0,.30,1.82,.105),(0,.375,1.73,.08),(0,.41,1.63,.05)]
    # gesta rura wzdluz krzywej
    m=54; seg=36; t=np.linspace(0,len(pts)-1,m); A=np.array(pts); C=np.array([np.interp(t,range(len(pts)),A[:,k]) for k in range(4)]).T
    for _ in range(4): C[1:-1]=(C[:-2]+C[1:-1]*2+C[2:])/4
    v=[];cc=[];f=[];w1=[]
    for i in range(m):
        tg=C[min(i+1,m-1),:3]-C[max(i-1,0),:3]; tg/=np.linalg.norm(tg); u=smooth(0,16,np.array(i)); tg=np.array((0,0,1.))*(1-u)+tg*u; tg/=np.linalg.norm(tg); sx=np.array((1,0,0)); sy=np.cross(tg,sx)
        for j in range(seg): a=2*math.pi*j/seg; v.append(C[i,:3]+C[i,3]*(sx*math.cos(a)*1.06+sy*math.sin(a))); cc.append(stripe[int(i/m*9)%2])
    for i in range(m-1):
        for j in range(seg): a=i*seg+j;b=i*seg+(j+1)%seg; f.append((a,b,b+seg,a+seg))
    def capw(v):
        k=np.repeat(np.linspace(0,1,m),seg); a=smooth(.22,.4,k);b=smooth(.45,.62,k);c=smooth(.7,.85,k); return {'head':1-a,'cap1':a*(1-b),'cap2':b*(1-c),'cap3':c}
    P.add(v,[x[::-1] for x in f],lambda _:np.array(cc),capw,'knit')
    P.sdf(union([torus((0,-.035,1.70),.245,.042,(1.06,1.0))],.02),.017,'#f8ecd2','head'); P.sdf(ell((0,.42,1.58),(.075,.075,.075)),.016,'#f8ecd2','cap3')
    # koszula nocna
    ts=union([ell((0,-.02,.86),(.37,.34,.33)),ell((0,.02,1.13),(.315,.255,.25)),cone((0,-.01,.75),(0,-.01,.52),.35,.36)],.09)
    def cut(p): return np.maximum(ts(p),.40-p[...,2])
    cut.b=ts.b
    lin=srgb('#f0e4c8'); blu=srgb('#6d93a0')
    def tcol(v):
        a=np.arctan2(v[:,0],-v[:,1]); s=abs(((a*11/math.pi)%1)-.5); c=mix(lin,blu,smooth(.15,.07,s)); c[v[:,2]<.455]=blu; c[(abs(v[:,0])<.045)&(v[:,1]<0)&(v[:,2]>.86)]=lin*.93; return c
    def skirt(v):
        w=torso_w(D)(v); k=smooth(.82,.48,v[:,2])*.7; l=smooth(-.13,.13,v[:,0]); return {**{n:x*(1-k) for n,x in w.items()},'thighL':k*l,'thighR':k*(1-l)}
    P.sdf(cut,.02,tcol,skirt,'linen')
    for z in(.93,1.02,1.11): P.lathe([(0,-.009),(.024,-.009),(.029,0),(.024,.009),(0,.009)],'#d8503f','spine' if z<1 else 'chest','gloss',14,lambda p,z=z:np.c_[p[:,0],p[:,2]-.372+max(0,z-.9)*.42,p[:,1]+z])
    P.sdf(torus((0,-.0,1.36),.2,.05,(1.05,1.0)),.018,'#f8ecd2','chest','knit')
    # peleryna z kołdry: laty
    nu,nv=61,64; pal=['#c94a3b','#e9b44c','#f4e7cb','#2f6f64','#e58d78','#24493f']; v=[];cc=[]; TH=.035
    pick=lambda i,j:srgb(pal[(i*2+j*3+(i*j)%2)%6])
    for side in(0,1):
        for j in range(nv):
            t=j/(nv-1)
            for i in range(nu):
                s=i/(nu-1)*2-1; ang=s*(1.28-.12*t); rx=.36+.20*t; ry=.30+.20*t; z=1.30-.96*t-.05*(s*s)*(1-t)
                q=np.array((math.sin(ang)*rx,math.cos(ang)*ry,z)); no=np.array((math.sin(ang),math.cos(ang),.15)); no/=np.linalg.norm(no)
                a,b=(i/(nu-1)*6),(t*7); pu=(abs(math.sin(a*math.pi))*abs(math.sin(b*math.pi)))**.45; q=q+no*(.03*pu if side==0 else -.012)
                v.append(q); seam=pu<.32; c=pick(min(int(a),5),min(int(b),6)); cc.append(c*.62 if seam else c) if side==0 else cc.append(srgb('#8f2f28'))
    f=[];N=nu*nv
    for j in range(nv-1):
        for i in range(nu-1): a=j*nu+i; f.append((a,a+nu,a+nu+1,a+1)); f.append((N+a,N+a+1,N+a+nu+1,N+a+nu))
    for j in range(nv-1): a=j*nu; f.append((a,N+a,N+a+nu,a+nu)); a+=nu-1; f.append((a,a+nu,N+a+nu,N+a))
    for i in range(nu-1): a=(nv-1)*nu+i; f.append((a,N+a,N+a+1,a+1)); f.append((i,i+1,N+i+1,N+i))
    def cw(v): z=v[:,2]; a=smooth(1.24,1.08,z);b=smooth(1.0,.85,z);c=smooth(.70,.52,z); return {'chest':1-a,'cp1':a*(1-b),'cp2':b*(1-c),'cp3':c}
    P.add(v,[x[::-1] for x in f],lambda _:np.array(cc),cw,'linen')
    def shoe(P,x,a,b):
        P.sdf(union([ell((x,-.08,a-.03),(.115,.19,.07)),cone((x,.02,a+.02),(x,.02,a-.01),.10,.10)],.04),.02,lambda v,a=a:np.where((v[:,2]<a-.065)[:,None],srgb('#f4e7cb'),srgb('#2f6f64')),b); P.sdf(ell((x,-.21,a+.045),(.045,.045,.045)),.014,'#f8ecd2',b)
    limbs(P,D,.085,lambda v:mix(lin,blu,((abs(v[:,0])*13)%1<.17)*1.),'#26222a',.082,'#26222a',shoe,'linen','fur','fur')
    # szkandela
    hx=-(D['shx']+D['ua']+D['fa']); z=D['sh']; O=np.array((hx,0,z)); yf=lambda p:np.c_[p[:,0],-p[:,2],p[:,1]]+O
    P.lathe([(0,-.42),(.034,-.41),(.04,-.36),(.028,-.32),(.026,0),(.026,.5),(.03,.85),(.036,.9)],'#7a3f22','weapon','wood',16,yf)
    P.lathe([(.034,.82),(.046,.84),(.046,.92),(.034,.98),(.03,1.02)],'#ea9f3c','weapon','metal',20,yf)
    cy=1.26; px=lambda p:np.c_[p[:,0],-(p[:,1]+cy),p[:,2]]+O   # os misy wzdluz Z broni
    P.lathe([(0,-.125),(.12,-.122),(.21,-.10),(.262,-.05),(.275,-.005),(.29,0),(.29,.018),(.275,.024),(.26,.05),(.18,.085),(.08,.098),(.03,.10),(.028,.115),(0,.12)],'#ea9f3c','weapon','hammered',56,px)
    for i in range(18): a=2*math.pi*i/18; P.sphere((hx+.282*math.cos(a),-(cy+.282*math.sin(a)),z+.027),(.012,.012,.009),'#f4d08a','weapon','metal',6)
    for rr in (.10,.225): P.lathe([(rr-.007,0),(rr,.009),(rr+.007,0)],'#f4d08a','weapon','brushed',56,lambda p,rr=rr:px(p)+np.array((0,0,np.interp(rr,[.03,.08,.18,.26],[.1,.098,.082,.05]))))
    weapon_wrap(P,yf,.030,-.12,.16,'#4a2a1c',9); weapon_wrap(P,yf,.029,.36,.56,'#4a2a1c',7)
    for y0 in (-.30,.22,.66): P.lathe([(.027,y0-.012),(.038,y0-.008),(.038,y0+.008),(.027,y0+.012)],'#ea9f3c','weapon','brushed',18,yf)
    for r,n in((.07,6),(.13,10),(.19,14)):
        for i in range(n):
            a=2*math.pi*i/n; h=np.interp(r,[.03,.08,.18,.26],[.1,.098,.082,.05]); P.sphere((hx+r*math.cos(a),-(cy+r*math.sin(a)),z+h),(.013,.013,.006),'#ff7a26','weapon','glow',6)
    return R,P,D
