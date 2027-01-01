# Render kadrow z pojedynkow zapisanych przez test/kadry.py: python3 pojedynki.py [nazwa,nazwa] -> ../docs/pojedynki/<nazwa>.jpg
import sys,json,os,glob; from obrazy_wspolne import *
OUT=os.path.join(TU,'../docs/pojedynki/'); os.makedirs(OUT,exist_ok=True); A=areny(); W,H,S=[int(x) for x in os.environ.get('ROZMIAR','1600,900,48').split(',')]
def spoczynek(m):      # kafelek materialu trzyma sie pozycji spoczynkowej, jak w grze
    nt=m.node_tree; a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='spocz'
    for l in list(nt.links):
        if l.from_node.type=='TEX_COORD': nt.links.new(a.outputs['Vector'],l.to_socket)
def smuga():
    m=bpy.data.materials.new('smuga'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); t=nt.nodes.new('ShaderNodeBsdfTransparent'); e=nt.nodes.new('ShaderNodeEmission'); c=nt.nodes.new('ShaderNodeVertexColor'); c.layer_name='Col'; e.inputs[1].default_value=1.5
    nt.links.new(c.outputs[0],e.inputs[0]); nt.links.new(c.outputs[1],mx.inputs[0]); nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); return m
os_=lambda a:np.c_[a[:,0],-a[:,2],a[:,1]]
for fn in sorted(glob.glob('/tmp/kadr_*.npz')):
    n=os.path.basename(fn)[5:-4]
    if len(sys.argv)>1 and n not in sys.argv[1].split(','): continue
    d=np.load(fn); o=json.loads(str(d['opis'])); ar=A[o['arena']]; scena(o['arena'],ar,W,H,S); Mt=mats(); [spoczynek(m) for m in Mt.values()]; Mt['smuga']=smuga(); mrok=o['styl']=='mrok'
    cialo=[]
    for i,mt in enumerate(o['mat']):
        P=os_(d[f'P{i}'].reshape(-1,3)); R=os_(d[f'R{i}'].reshape(-1,3)); C=d[f'C{i}'].reshape(-1,4).copy(); F=d[f'I{i}'].reshape(-1,3)
        if mt!='smuga' and len(P)>150 and not (mt in('felt','glow') and i>=len(o['mat'])-2): cialo.append(P)
        if mrok and mt not in('glow','smuga'): C[:,:3]=(C[:,:3]*.72+C[:,:3].mean(1,keepdims=True)*.28)*.78
        me=bpy.data.meshes.new(f'm{i}'); me.from_pydata(P.tolist(),[],F.tolist()); me.materials.append(Mt.get(mt,Mt['felt'])); me.polygons.foreach_set('use_smooth',[mt!='glow' or len(P)>2000]*len(F))
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',C.astype('f').ravel()); q=me.attributes.new('spocz','FLOAT_VECTOR','POINT'); q.data.foreach_set('vector',R.astype('f').ravel())
        ob=bpy.data.objects.new(f'm{i}',me); bpy.context.collection.objects.link(ob)
        if mt=='smuga': ob.visible_shadow=False
    z=o['poz']; a,b=V(poz(z['a'])),V(poz(z['b'])); wsz=[V(poz(x)) for x in z['wsz']]; m=(a+b)/2; roz=max((x-m).length for x in wsz) if len(wsz)>2 else (a-b).length; l=(b-a); l.z=0; l.normalize(); bok=V((l.y,-l.x,0)); bok=bok if bok.y<0 else -bok
    def odstep(k):      # najmniejszy odstep sylwetek na ekranie, z lekka preferencja strony, od ktorej patrzy gra
        pr=V((-k.y,k.x,0)).normalized(); x=sorted(w.dot(pr) for w in wsz); return min(x[i+1]-x[i] for i in range(len(x)-1))*(1.12 if k.y<0 else 1)
    kat=max([(s1*bok+s2*l).normalized() for s1 in(1,-1) for s2 in((.42,-.42) if len(wsz)<3 else (-1.2,-.7,-.3,0,.3,.7,1.2))],key=lambda k:odstep(k)+(.2 if len(wsz)<3 and (sum(map(ord,n))%2==0)==(k.dot(l)>0) else 0)); bok=V((0,0,0)); cam=bpy.context.scene.camera; kd=(bok+kat).normalized()*6; T=np.concatenate(cialo); lo,hi=T.min(0),T.max(0); cel=V(((lo+hi)/2).tolist()); aim(cam,cel+V((kd.x,kd.y,.35 if mrok else 1.0)),cel,40)
    bpy.context.view_layer.update(); sr=(lo+hi)/2; pk=(T[::37]-sr)*np.array([1.13,1.13,1.16])+sr; cam.location=cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(),pk.ravel().tolist())[0]; cam.location.z=max(cam.location.z,.30); dal=(cel-cam.location).length; kd=V((cam.location.x-cel.x,cam.location.y-cel.y,0))
    cam.data.dof.use_dof=True; cam.data.dof.focus_distance=dal; cam.data.dof.aperture_fstop=2.6
    k=bpy.data.lights.new('k','AREA'); k.energy=170 if mrok else 120; k.size=1.6; k.color=(1,.88,.74); q=bpy.data.objects.new('k',k); bpy.context.collection.objects.link(q); q.location=cam.location+V((0,0,2.2))-kd*.2; q.rotation_euler=(cel-q.location).to_track_quat('-Z','Y').to_euler()
    r=bpy.data.lights.new('r','AREA'); r.energy=420 if mrok else 240; r.size=1.2; r.color=lin(ar['rim'][0]); q=bpy.data.objects.new('r',r); bpy.context.collection.objects.link(q); q.location=m-kd*.9+V((0,0,3.0)); q.rotation_euler=(cel-q.location).to_track_quat('-Z','Y').to_euler()
    zapisz(OUT+n+'.jpg',ar,90,.3 if mrok else 0); print('GOTOWE',n,flush=True)
