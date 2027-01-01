# Wspolne dla widokow aren i kadrow z pojedynkow: arena z Blendera i swiatla wziete z ustawien gry (ARENY w dane.js).
import sys,json,subprocess,os; from prev import *; import arena,arenas2,arenas3
TU=os.path.dirname(os.path.abspath(__file__))
def areny(): return json.loads(subprocess.check_output(['node','--input-type=module','-e',"import('file://%s/../app/js/dane.js').then(m=>console.log(JSON.stringify(m.ARENY)))"%TU]))
def lin(h): return tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(((h>>s)&255)/255) for s in(16,8,0))
def poz(p): return V((p[0],-p[2],p[1]))          # uklad gry (x, y w gore, z do widza) -> Blender
def lampa(k,d,roz,moc):      # kopula nieba i sciany zaslaniaja slonce, wiec swiatlo stoi wewnatrz, w tym samym kierunku co w grze
    l=bpy.data.lights.new('s','AREA'); l.energy=k[1]*moc*math.pi*d*d; l.size=roz; l.color=lin(k[0]); o=bpy.data.objects.new('s',l); bpy.context.collection.objects.link(o); p=poz(k[2]).normalized()*d; o.location=p; o.rotation_euler=(V((0,0,.8))-p).to_track_quat('-Z','Y').to_euler()
def wypelnienie(kol,moc,kier):   # bez cieni: odpowiednik swiatla polkulistego z gry
    l=bpy.data.lights.new('w','SUN'); l.energy=moc; l.color=kol; l.angle=3.1; l.use_shadow=False; l.specular_factor=.15; o=bpy.data.objects.new('w',l); bpy.context.collection.objects.link(o); o.rotation_euler=V(kier).to_track_quat('-Z','Y').to_euler()
def scena(n,a,w,h,probki):
    bpy.ops.wm.read_factory_settings(use_empty=True); Mt=mats()
    (arena.arena if n=='tamborek' else getattr(arenas2,n) if hasattr(arenas2,n) else getattr(arenas3,n))(Mt); cam=stage(w,h,probki); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type=='LIGHT']
    M=a['styl']=='mrok'; lampa(a['key'],9.5,1.6,1.25 if M else 1.0); lampa(a['rim'],9,1.4,.9); g,d,si=a['hemi']; wypelnienie(lin(g),si*(1.0 if M else .8),(.35,.8,-.9)); wypelnienie(lin(d),si*.5,(0,.5,.9))
    for c,m,p in a.get('pkt',[]):
        l=bpy.data.lights.new('p','POINT'); l.energy=m*9; l.color=lin(c); l.shadow_soft_size=.6; o=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(o); o.location=poz(p)
    bg=bpy.context.scene.world.node_tree.nodes['Background']; g,d,s=a['hemi']; bg.inputs[0].default_value=(*[(x*.7+y*.3) for x,y in zip(lin(g),lin(d))],1); bg.inputs[1].default_value=s*.55; return Mt
def zapisz(fn,a,q=86,jasniej=0):
    sc=bpy.context.scene; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35+jasniej+(.25 if a['styl']=='mrok' else 0); sc.cycles.max_bounces=5; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=q; sc.render.filepath=os.path.abspath(fn); bpy.ops.render.render(write_still=True)
