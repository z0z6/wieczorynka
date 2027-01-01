import bpy, math, numpy as np
from mathutils import Vector as V, Matrix as M, Quaternion as Q, Euler
from skimage.measure import marching_cubes
rng=np.random.default_rng(7)
def srgb(h):
    h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
    return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
# ---------- SDF ----------
def ell(c,r):
    c=np.array(c,float); r=np.array(r,float)
    def f(p):
        q=(p-c); k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/(r*r),axis=-1)
        return k0*(k0-1)/np.maximum(k1,1e-6)
    f.b=(c-r,c+r); return f
def cone(a,b,ra,rb):
    a=np.array(a,float); b=np.array(b,float); ab=b-a; L=ab@ab
    def f(p):
        t=np.clip(((p-a)@ab)/L,0,1); return np.linalg.norm(p-a-t[...,None]*ab,axis=-1)-(ra+(rb-ra)*t)
    f.b=(np.minimum(a-ra,b-rb),np.maximum(a+ra,b+rb)); return f
def torus(c,R,r,sq=(1,1)):
    c=np.array(c,float)
    def f(p):
        q=p-c; return np.hypot(np.hypot(q[...,0]/sq[0],q[...,1]/sq[1])-R,q[...,2])-r
    e=np.array([(R+r)*sq[0],(R+r)*sq[1],r]); f.b=(c-e,c+e); return f
def union(fs,k=.05):
    def f(p):
        d=fs[0](p)
        for g in fs[1:]:
            e=g(p); h=np.clip(.5+.5*(e-d)/k,0,1); d=e*(1-h)+d*h-k*h*(1-h)
        return d
    f.b=(np.min([g.b[0] for g in fs],0),np.max([g.b[1] for g in fs],0)); return f
def polish(f,vox):
    lo,hi=f.b; lo=lo-vox*4; hi=hi+vox*4
    n=np.ceil((hi-lo)/vox).astype(int)+1
    g=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*vox for i in range(3)],indexing='ij'),-1)
    d=f(g); v,t,_,_=marching_cubes(d,0,spacing=(vox,)*3)
    return v+lo,t[:,::-1]
# ---------- czesci ----------
class Parts:
    def __init__(s): s.items=[]
    def add(s,v,faces,col,w,mat='felt',orient=True):
        """col: hex albo f(v)->Nx3 ; w: nazwa kosci albo f(v)->{kosc:Nwag}"""
        v=np.asarray(v,float); n=len(v)
        c=np.tile(srgb(col),(n,1)) if isinstance(col,str) else np.asarray(col(v))
        W={w:np.ones(n)} if isinstance(w,str) else w(v)
        F=[tuple(int(i) for i in f) for f in faces]
        T=np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]); q=v-v.mean(0); vol=np.einsum('ij,ij->i',q[T[:,0]],np.cross(q[T[:,1]],q[T[:,2]])).sum()/6
        if orient and vol<-.02*max(np.prod(np.ptp(v,0)),1e-9): F=[f[::-1] for f in F]; s.fl=getattr(s,'fl',0)+1
        s.items.append((v,F,c,W,mat))
    def sdf(s,f,vox,col,w,mat='felt'): v,t=polish(f,vox); s.add(v,t,col,w,mat)
    def sphere(s,c,r,col,w,mat='felt',n=14):
        r=np.array(r if np.ndim(r) else (r,)*3,float); s.lathe([(math.sin(a),-math.cos(a)) for a in np.linspace(0,math.pi,n)],col,w,mat,n*2,lambda p:p*r+np.array(c))
    def lathe(s,prof,col,w,mat='felt',seg=24,xf=lambda p:p):
        vs=[];fs=[];m=len(prof)
        for r,z in prof:
            for j in range(seg):
                a=2*math.pi*j/seg; vs.append((r*math.cos(a),r*math.sin(a),z))
        for i in range(m-1):
            for j in range(seg):
                a=i*seg+j;b=i*seg+(j+1)%seg; fs.append((a,b,b+seg,a+seg))
        s.add(xf(np.array(vs)),fs,col,w,mat)
    def build(s,name,mats,arm=None,ao=True):
        vs=[];fs=[];cs=[];mi=[];W={};o=0; used={i[4] for i in s.items}; order=[m for m in mats if m in used]
        for v,f,c,w,mat in s.items:
            vs.append(v); cs.append(c); fs+= [tuple(i+o for i in t) for t in f]; mi+=[order.index(mat)]*len(f)
            for b,x in w.items(): W.setdefault(b,[]).append((o,x))
            o+=len(v)
        v=np.concatenate(vs); c=np.concatenate(cs)
        me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],fs); me.update()
        for m in order: me.materials.append(mats[m])
        me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',[True]*len(fs))
        me.validate(clean_customdata=False)
        if ao: c=c*bake_ao(me,v)[:,None]
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype('f').ravel())
        me.color_attributes.active_color=a
        ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob)
        for b,l in W.items():
            g=ob.vertex_groups.new(name=b)
            for o,x in l:
                for i,q in enumerate(x):
                    if q>.004: g.add([o+i],float(q),'REPLACE')
        if arm: ob.parent=arm; md=ob.modifiers.new('Armature','ARMATURE'); md.object=arm
        return ob
def bake_ao(me,v,n=20,dist=.5,floor=.42):
    from mathutils.bvhtree import BVHTree
    t=BVHTree.FromPolygons([tuple(x) for x in v],[tuple(p.vertices) for p in me.polygons])
    d=rng.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; out=np.ones(len(v))
    for i,x in enumerate(me.vertices):
        no=x.normal; o=x.co+no*.006; h=0
        for q in d:
            r=(V(q)+no*1.02).normalized(); hit=t.ray_cast(o,r,dist)
            if hit[0] is not None: h+=1-hit[3]/dist
        out[i]=1-h/n
    return floor+(1-floor)*np.clip(out*1.15,0,1)
def material(name,rough,metal,bump=0,scale=90,sheen=0,emit=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; nt.links.new(a.outputs[0],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    if emit: nt.links.new(a.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    if bump:
        tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=6; n.inputs['Distortion'].default_value=1.5
        u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.02
        nt.links.new(tc.outputs['Object'],n.inputs[0]); nt.links.new(n.outputs[0],u.inputs['Height']); nt.links.new(u.outputs[0],b.inputs['Normal'])
    return m
import os
TEXDIR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../app/tex/')
# nazwa materialu -> (kafelek, powtorzen na metr, szorstkosc, metal, sila)
TEX=dict(felt=('felt',2.6,.95,0,.5),knit=('knit',4.2,.95,0,.8),linen=('linen',4.6,.9,0,.6),fur=('fur',3.0,.95,0,.8),leather=('leather',3.2,.55,0,.6),wood=('wood',2.2,.5,0,.4),hammered=('hammered',3.6,.3,1,.55),brushed=('brushed',2.4,.26,1,.4),rust=('rust',3.4,.62,.85,.7),straw=('straw',2.6,.85,0,.9),velvet=('velvet',3.6,.75,0,.6),feather=('feather',2.6,.8,0,.7),skin=('skin',3.6,.38,0,.45),stone=('stone',.55,.95,0,.9),planks=('planks',.5,.75,0,.8),scale=('scale',3.0,.6,0,.7))
def texmat(name):
    t,k,ro,me,bu=TEX[name]; m=material(name,ro,me); nt=m.node_tree; n=nt.nodes; L=nt.links; b=n['Principled BSDF']; tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(k,k,k)
    im=n.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(TEXDIR+t+'.jpg',check_existing=True); im.image.colorspace_settings.name='Non-Color'; im.projection='BOX'; im.projection_blend=.3; sp=n.new('ShaderNodeSeparateColor'); L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],im.inputs[0]); L.new(im.outputs[0],sp.inputs[0])
    u=n.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bu; u.inputs['Distance'].default_value=.012/k*3; L.new(sp.outputs[2],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal'])
    r=n.new('ShaderNodeMapRange'); r.inputs[3].default_value=.62; r.inputs[4].default_value=1.12; L.new(sp.outputs[2],r.inputs[0]); mu=n.new('ShaderNodeVectorMath'); mu.operation='SCALE'; c=[x for x in n if x.type=='VERTEX_COLOR'][0]; L.new(c.outputs[0],mu.inputs[0]); L.new(r.outputs[0],mu.inputs['Scale']); L.new(mu.outputs[0],b.inputs['Base Color'])
    if not me and ro>.7: b.inputs['Sheen Weight'].default_value=.3
    return m
def mats(): return dict({k:texmat(k) for k in TEX},metal=material('metal',.28,1),gloss=material('gloss',.12,0),glow=material('glow',.6,0,emit=4),sky=material('sky',.9,0,emit=.55))
def _mats_old(): return dict(felt=material('felt',.95,0,.55,70,.4),metal=material('metal',.28,1),gloss=material('gloss',.12,0),wood=material('wood',.55,0,.15,25),glow=material('glow',.6,0,emit=4),sky=material('sky',.9,0,emit=.55))
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mix(a,b,t): t=np.asarray(t)[...,None]; return a*(1-t)+b*t
# ---------- szkielet ----------
def frame(d,ref):
    y=V(d).normalized(); z=V(ref)-y*V(ref).dot(y)
    if z.length<1e-4: z=V((0,0,1))-y*y.z
    if z.length<1e-4: z=V((0,-1,0))-y*V((0,-1,0)).dot(y)
    z.normalize(); x=y.cross(z); return M((x,y,z)).transposed()
UP=V((0,0,1)); FR=V((0,-1,0))
class Rig:
    """D: slownik wymiarow. Uklad bojowy (f,r,u) -> blender (-r,-f,u)."""
    def __init__(s,name,D):
        s.D=D; s.name=name; arm=bpy.data.armatures.new(name+'_rig'); s.ob=bpy.data.objects.new(name,arm); bpy.context.collection.objects.link(s.ob)
        bpy.context.view_layer.objects.active=s.ob; bpy.ops.object.mode_set(mode='EDIT')
        s.par={}; s.rest={}; d=D
        def b(n,p,head,rot,l=.1):
            e=arm.edit_bones.new(n); m=rot.to_4x4(); m.translation=V(head); e.head=(0,0,0); e.tail=(0,l,0); e.matrix=m; e.length=l
            if p: e.parent=arm.edit_bones[p]
            s.par[n]=p; s.rest[n]=m
        up=frame(UP,FR)
        b('root',None,(0,0,0),up); b('hips','root',(0,0,d['hip']),up); b('spine','hips',(0,0,d['spine']),up); b('chest','spine',(0,0,d['chest']),up)
        b('head','chest',(0,0,d['neck']),up,.2); b('eyes','head',d['eyes'],up,.05)
        for sd,sg in (('L',1),('R',-1)):
            sx=d['shx']*sg; b('uarm'+sd,'chest',(sx,0,d['sh']),frame((sg,0,0),FR),d['ua']); b('farm'+sd,'uarm'+sd,(sx+sg*d['ua'],0,d['sh']),frame((sg,0,0),FR),d['fa'])
            b('hand'+sd,'farm'+sd,(sx+sg*(d['ua']+d['fa']),0,d['sh']),frame((sg,0,0),FR),.08)
            hx=d['hpx']*sg; b('thigh'+sd,'hips',(hx,0,d['hip']),frame((0,0,-1),FR),d['th']); b('shin'+sd,'thigh'+sd,(hx,0,d['hip']-d['th']),frame((0,0,-1),FR),d['shn'])
            b('foot'+sd,'shin'+sd,(hx,0,d['hip']-d['th']-d['shn']),frame(FR,UP),.12)
        b('weapon','handR',(-(d['shx']+d['ua']+d['fa']),0,d['sh']),frame(FR,UP),.4)
        if d.get('w2'): b('weaponL','handL',((d['shx']+d['ua']+d['fa']),0,d['sh']),frame(FR,UP),.3)
        if d.get('chain'):
            hx,z=-(d['shx']+d['ua']+d['fa']),d['sh']; h0,L,n=d['chain']; pr='weapon'
            for i in range(n): b(f'ch{i}',pr,(hx,-(h0+L/n*i),z),frame(FR,UP),L/n); pr=f'ch{i}'
        for n,p,h in d.get('extra',[]): b(n,p,h,up,.15)
        bpy.ops.object.mode_set(mode='OBJECT')
        for pb in s.ob.pose.bones: pb.rotation_mode='QUATERNION'
    def pozy(s,P):
        d=s.D; W={}
        c=lambda a:V((-a[1],-a[0],a[2]))
        def rot(a): return (M.Rotation(math.radians(a[0]),3,'Z')@M.Rotation(math.radians(a[1]),3,'X')@M.Rotation(math.radians(a[2]),3,'Y'))
        R0=s.rest['hips'].to_3x3(); root=rot(P['root']); rp=c(P['rpos'])
        W['root']=M.Translation(rp)@(root@R0).to_4x4()
        A=M.Translation(rp)@root.to_4x4()        # postac po obrocie calosci (upadki)
        hp=V((0,0,d['hip']))+c(P['hip']); hr=rot(P['hrot']); tr=rot(P['tors'])
        a3=lambda t:hr.to_quaternion().slerp(tr.to_quaternion(),t).to_matrix()
        sR,cR=a3(.5),tr; q=P['sq']
        S=lambda r,k: r.to_4x4()@M.Diagonal((1/math.sqrt(k),1/math.sqrt(k),k,1))
        W['hips']=A@M.Translation(hp)@(hr@R0).to_4x4()
        sp=hp+hr@V((0,0,(d['spine']-d['hip'])*q)); W['spine']=A@M.Translation(sp)@(sR@R0).to_4x4()
        ch=sp+sR@V((0,0,(d['chest']-d['spine'])*q)); W['chest']=A@M.Translation(ch)@(cR@R0).to_4x4()
        nk=ch+cR@V((0,0,d['neck']-d['chest'])); hd=rot(P['head']); W['head']=A@M.Translation(nk)@(hd@R0).to_4x4()
        W['eyes']=W['head']@s.rest['head'].inverted()@s.rest['eyes']@M.Diagonal((1,P['eye'],1,1))
        wd=c(P['wd']).normalized(); hR=c(P['hr']); shp={}
        for sd,sg in (('R',-1),('L',1)):
            sh=ch+cR@V((d['shx']*sg,0,d['sh']-d['chest'])); shp[sd]=sh
            if sd=='R': t=hR
            else:
                g=P['grip']; free=c(P['hl']); on=s.hRreal+wd*d['grip']; t=free.lerp(on,g)
            pole=cR@V((sg*.7,.45,-.8)); a,b=d['ua'],d['fa']; v=t-sh; L=min(max(v.length,abs(a-b)+.02),(a+b)*.995); u=v.normalized()
            x=(a*a-b*b+L*L)/(2*L); h=math.sqrt(max(a*a-x*x,0)); pp=(pole-u*pole.dot(u)).normalized(); sw=P.get('lok'+sd,0.); pp=Q(u,sw)@pp if sw else pp; el=sh+u*x+pp*h; hn=sh+u*L
            ref=-pp
            W['uarm'+sd]=A@M.Translation(sh)@frame(el-sh,ref).to_4x4(); W['farm'+sd]=A@M.Translation(el)@frame(hn-el,ref).to_4x4(); W['hand'+sd]=A@M.Translation(hn)@frame(hn-el,ref).to_4x4()
            if sd=='R': s.hRreal=hn; W['weapon']=A@M.Translation(hn+wd*P.get('sl',0.))@frame(wd,c(P['wu'])).to_4x4()   # sl: chwyt przesuwa sie po drzewcu
        if d.get('w2'): W['weaponL']=W['handL'].copy(); W['weaponL']=M.Translation(W['handL'].translation)@(A.to_3x3()@frame(c(P['wd2']),c(P['wu2']))).to_4x4()
        for sd,sg,k in (('R',-1,'fr'),('L',1,'fl')):
            hj=hp+hr@V((d['hpx']*sg,0,0)); F=P[k]; ank=c(F[:3])+V((0,0,d['ank'])); yaw=F[3] if len(F)>3 else 0; toe=F[4] if len(F)>4 else 0
            fR=rot((yaw,toe,0)); a,b=d['th'],d['shn']; v=ank-hj; L=min(max(v.length,.08),(a+b)*.998); u=v.normalized(); an=hj+u*L
            pole=(fR@FR+hr@FR+V((sg*.25,0,0))); x=(a*a-b*b+L*L)/(2*L); h=math.sqrt(max(a*a-x*x,0)); pp=(pole-u*pole.dot(u)).normalized(); kn=hj+u*x+pp*h
            W['thigh'+sd]=A@M.Translation(hj)@frame(kn-hj,pp).to_4x4(); W['shin'+sd]=A@M.Translation(kn)@frame(an-kn,pp).to_4x4(); W['foot'+sd]=A@M.Translation(an)@(fR@s.rest['foot'+sd].to_3x3()).to_4x4()
        if d.get('chain'):
            h0,Lc,n=d['chain']; sl=Lc/n; w3=A.to_3x3()@wd; tip=W['weapon'].translation+w3*h0; stf=P['stf']; ref=A.to_3x3()@c(P['wu'])
            if s.sim is None or s.fresh: s.sim=[tip+(w3*stf+V((0,0,-1))*(1-stf)).normalized()*sl*(i+1) for i in range(n)]; s.old=[x.copy() for x in s.sim]
            zk=d.get('kula',.10); fwd=A.to_3x3()@V((0,-1,0)); bok=V((tip.x-A.translation.x,tip.y-A.translation.y,0)); bok=(bok if bok.length>.05 else V((fwd.x,fwd.y,0))).normalized()
            def ogniwo(q,t,i):   # ogniwo stalej dlugosci; gdy siega podlogi, kladzie sie na niej w bok, zamiast odbijac w gore
                dd=t-q; dd=dd.normalized()*sl if dd.length>1e-6 else V((0,0,-sl)); z=zk if i>=n-2 else .03; r=q+dd
                if r.z>=z: return r
                h=V((dd.x,dd.y,0)); h=h.normalized() if h.length>.15*sl else (h/sl+bok*.3).normalized(); dz=min(max(z-q.z,-sl),sl*.9); return q+h*math.sqrt(max(sl*sl-dz*dz,0))+V((0,0,dz))
            for _ in range(4):   # lancuch: calkowanie Verleta, 4 podkroki na klatke
                for i in range(n):
                    x=s.sim[i]; v=(x-s.old[i])*.965; s.old[i]=x.copy(); x=x+v+V((0,0,-9.8))*(1/120)**2; s.sim[i]=x.lerp(tip+w3*sl*(i+1),stf*.45)
                for _ in range(6):
                    q=tip
                    for i in range(n): s.sim[i]=ogniwo(q,s.sim[i],i); q=s.sim[i]
                for i in range(n):
                    if s.cialo: s.sim[i]=s.cialo(W,s.sim[i],.06 if i<n-1 else .17)
            q=tip
            for i in range(n): r=ogniwo(q,s.sim[i],i); W[f'ch{i}']=M.Translation(q)@frame(r-q,ref).to_4x4(); q=r
        for n,p,h in d.get('extra',[]):
            W[n]=W[p]@s.rest[p].inverted()@s.rest[n]
            e=P.get('ex',{}).get(n)
            if e is not None: e=e if isinstance(e,tuple) else (e,0,0); W[n]=W[n]@Euler([math.radians(x) for x in e]).to_matrix().to_4x4()
        s.A=A; return W
    def solve(s,P):
        W=s.pozy(P)
        out={}
        for n,p in s.par.items():
            base=(W[p]@s.rest[p].inverted()@s.rest[n]) if p else s.rest[n]
            out[n]=base.inverted()@W[n]
        return out
    def apply(s,P,fr=None):
        for n,m in s.solve(P).items():
            pb=s.ob.pose.bones[n]; l,q,sc=m.decompose()
            if fr is not None and n in s.last: 
                if s.last[n].dot(q)<0: q.negate()
            s.last[n]=q.copy(); pb.location=l; pb.rotation_quaternion=q; pb.scale=sc
            if fr is not None:
                pb.keyframe_insert('rotation_quaternion',frame=fr)
                if n in('root','hips','spine','chest','head') or n.startswith(('hand','farm','foot','shin','weapon')): pb.keyframe_insert('location',frame=fr)
                if n in('eyes',): pb.keyframe_insert('scale',frame=fr)
    last={}; sim=None; fresh=True; cialo=None
