# Portrety i plakaty do menu. Uzycie: python3 obrazy.py portrety|plakat_lalki|plakat_mrok
import sys; from prev import *; import chars5 as chars2,anims5 as anims2,kolizje,arena,arenas2
OUT='../app/img/'; CH='naparstek,piernat,chochla,klemens,walenty,kolatek,szpulka,firanka,slomislaw,smok,babajaga,bazyliszek,twardowski,boruta,koszalek'.split(',')+chars2.NOWE+chars2.NOWE2
def light(loc,t,e,sz,c):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(t)-V(loc)).to_track_quat('-Z','Y').to_euler(); return o
def clear(): [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type=='LIGHT']
def brud():   # wersja mroczna: ciemniejsze, zuzyte barwy
    for m in bpy.data.materials:
        if m.name.split('.')[0] in TEX and m.use_nodes:
            nt=m.node_tree; b=nt.nodes['Principled BSDF']; l=b.inputs['Base Color'].links
            if l: h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=.72; h.inputs['Value'].default_value=.62; s=l[0].from_socket; nt.links.new(s,h.inputs['Color']); nt.links.new(h.outputs[0],b.inputs['Base Color'])
def put(n,clip,f,loc,yaw,mrok=False,ex=None,Mt=None):
    R,P,D=getattr(chars2,n)(); P.build(n,Mt,R.ob); st,K,mv=getattr(anims2,n)(D); Z=chars2.mrok(R,D,n); chars2.groza(Z,P,D,n); K=kolizje.popraw(R,[P,Z],{clip:K[clip]},cicho=True)
    if mrok: Z.build(n+'z',Mt,R.ob)
    R.sim=None; R.fresh=True; at,N=K[clip]
    for q in range(-20,f+1): p=dict(at(max(q,0))); p['ex']=ex or {}; R.apply(p); R.fresh=False
    R.ob.location=loc; R.ob.rotation_euler[2]=math.radians(yaw); return R,D
def out(fn,w,h,s,exp=0,look='AgX - Medium High Contrast'):
    sc=bpy.context.scene; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.cycles.samples=s; sc.view_settings.look=look; sc.view_settings.exposure=exp; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=88; sc.render.filepath=OUT+fn; bpy.ops.render.render(write_still=True)
W=sys.argv[1]
if len(sys.argv)>2: CH=sys.argv[2].split(',')
if W=='portrety':
    bgs=dict(naparstek=(.55,.13,.08),piernat=(.03,.16,.14),chochla=(.50,.30,.06),klemens=(.16,.07,.17),walenty=(.03,.14,.20),kolatek=(.30,.13,.05),szpulka=(.05,.20,.20),firanka=(.36,.09,.14),slomislaw=(.12,.15,.05),smok=(.08,.20,.10),babajaga=(.24,.16,.05),bazyliszek=(.34,.26,.04),twardowski=(.07,.10,.26),boruta=(.33,.10,.04),koszalek=(.30,.24,.10),skarbnik=(.34,.20,.08),utopiec=(.06,.16,.26),strzyga=(.30,.08,.16),lajkonik=(.07,.24,.30),liczyrzepa=(.16,.22,.30),rusalka=(.10,.22,.12),lupina=(.36,.16,.08),klepsydra=(.10,.14,.30),ambrozy=(.10,.18,.24),serafina=(.26,.12,.24),grudzien=(.10,.24,.36),borowik=(.14,.20,.07),barnaba=(.36,.20,.10),poludnica=(.40,.26,.06),licho=(.20,.12,.22),planetnik=(.08,.18,.32),zapiecek=(.36,.12,.06),turon=(.10,.20,.12),miara=(.32,.10,.16),sadzyk=(.34,.18,.08),nadawca=(.08,.20,.28),szczypak=(.06,.24,.26),merezka=(.24,.14,.30),nakret=(.34,.24,.08),ogarek=(.10,.10,.22))
    for n in CH:
        for mr in(False,True):
            bpy.ops.wm.read_factory_settings(use_empty=True); Mt=mats(); 
            if mr: brud()
            R,D=put(n,'idle_m' if mr else 'idle',0,(0,0,0),0,mr,None,Mt); cam=stage(400,400,40); sc=bpy.context.scene; bg=sc.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.045,.02,.022,1) if mr else (*bgs[n],1); bg.inputs[1].default_value=1.
            z=D['neck']+.18; k=D['sh']/.95
            if mr: clear(); light((-2.5,1.8,3),(0,0,z),620,1,(1,.25,.12)); light((2.8,1.2,2.2),(0,0,z),420,1,(.45,.7,1)); light((-.8,-3.2,z+1.4),(0,0,z),260,.8,(1,.85,.7))
            s=-1 if n in('ambrozy','piernat','naparstek','firanka','klemens','szpulka') else 1
            aim(cam,(s*1.45*k,-3.5*k,z-(.35 if mr else -.10)),(dict(klemens=.10,walenty=-.04,firanka=.08).get(n,0)*k,-.05,z+dict(boruta=.10,smok=.06,twardowski=.05,koszalek=.10,slomislaw=.10,klemens=.12,naparstek=.06,walenty=.06,lajkonik=.16,liczyrzepa=.14,lupina=.14,borowik=.10,barnaba=-.20,strzyga=.10,klepsydra=.10,grudzien=.10,skarbnik=.06,ambrozy=.16,poludnica=.12,planetnik=.12,zapiecek=.10,turon=.12,miara=.08,nadawca=.18,szczypak=.12,nakret=.14,ogarek=.14,sadzyk=.08,merezka=.06).get(n,.02)),128 if n not in('klemens','firanka','walenty','lajkonik','liczyrzepa','borowik','barnaba','lupina','poludnica','turon','szczypak','merezka','ogarek','planetnik') else 104 if n in('lajkonik','borowik','barnaba') else 112); out(f'{n}{"_m" if mr else ""}.jpg',400,400,40,.4 if mr else .25)
elif W=='ikona':
    bpy.ops.wm.read_factory_settings(use_empty=True); Mt=mats(); R,D=put('naparstek','idle',0,(0,0,0),0,False,None,Mt); cam=stage(1024,1024,64); bg=bpy.context.scene.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.03,.16,.14,1); bg.inputs[1].default_value=1.; OUT='/tmp/'; aim(cam,(-1.45,-3.5,1.28),(.02,-.05,1.20),190); out('ikona.jpg',1024,1024,64,.3)
elif W=='plakat_lalki':
    bpy.ops.wm.read_factory_settings(use_empty=True); Mt=mats(); arenas2.ogrod(Mt); cam=stage(1600,900,40); clear()
    put('chochla','a3',5,(.0,-.4,.0),62,False,None,Mt); put('piernat','b1',12,(2.3,.5,0),-70,False,dict(cp1=-22,cp2=-18,cp3=-14),Mt); put('szpulka','a1',8,(-1.0,1.5,0),80,False,None,Mt); put('klemens','fb',9,(1.0,2.6,.5),-80,False,None,Mt); put('naparstek','a3',9,(3.9,-1.2,0),100,False,dict(sc1=-25,sc2=-20),Mt); put('firanka','idle',0,(4.6,2.2,.25),-60,False,None,Mt)
    light((-8,-8,7),(1,0,.8),1900,2.5,(1,.74,.46)); light((-6,16,11),(0,0,0),5200,5,(.55,.9,.95)); light((8,-5,4),(2,0,1),500,3,(1,.7,.6)); bg=bpy.context.scene.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.30,.34,.32,1); bg.inputs[1].default_value=.6
    aim(cam,(1.2,-7.2,.9),(-.1,.6,1.65),30); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=7.; cam.data.dof.aperture_fstop=1.6; out('plakat_lalki.jpg',1600,900,40,.25)
else:
    bpy.ops.wm.read_factory_settings(use_empty=True); Mt=mats(); brud(); arenas2.cmentarz(Mt); cam=stage(1600,900,40); clear()
    put('slomislaw','a3',9,(.2,-.2,0),80,True,None,Mt); put('kolatek','fb',8,(3.2,.2,.0),-75,True,None,Mt); put('firanka','a1',8,(1.6,2.4,.35),-30,True,dict(wgL=(0,0,-10),wgR=(0,0,10)),Mt); put('walenty','b1',9,(4.9,1.8,0),-60,True,None,Mt); put('klemens','leap',14,(-1.4,2.8,.6),40,True,None,Mt)
    light((-7,-5,3.0),(1,0,1),700,1.2,(1,.42,.16)); light((6,17,9),(0,0,1),6500,4,(1,.28,.18)); light((9,-3,6),(2,0,1),900,1.5,(.42,.62,1)); light((1.5,-6,5),(1.5,0,1.1),190,2,(1,.85,.75)); bg=bpy.context.scene.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.10,.06,.09,1); bg.inputs[1].default_value=.5
    aim(cam,(1.2,-6.6,.42),(-.1,.6,1.75),30); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=6.6; cam.data.dof.aperture_fstop=2.; out('plakat_mrok.jpg',1600,900,40,.5)
