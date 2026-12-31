import sys; from chars import *
def stage(w=900,h=700,s=24):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=s; sc.cycles.use_denoising=True; sc.render.resolution_x=w; sc.render.resolution_y=h; sc.view_settings.view_transform='AgX'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.25,.32,.3,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
    for loc,e,sz,c in(((-3,-4,5),420,2,(1,.85,.65)),((4,2,4),300,2,(.6,.9,1)),((3,-5,2),90,3,(1,1,1))):
        l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=sz; l.color=c; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(V((0,0,.8))-V(loc)).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); sc.camera=o; return o
def aim(o,loc,tgt,lens=60): o.location=loc; o.data.lens=lens; o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); Mt=mats(); obs=[]
    for fn,x in((naparstek,-.95),(piernat,.85)):
        R,P,D=fn(); m=P.build(R.name+'_mesh',Mt,R.ob); print(R.name,len(m.data.vertices),len(m.data.polygons)); R.ob.location.x=x
        for i,a in enumerate((25,-150)): pass
        obs.append(R)
    cam=stage(1200,700)
    aim(cam,(-1.5,-6,1.8),(0,0,.95),55); bpy.context.scene.render.filepath='/tmp/f.png'; bpy.ops.render.render(write_still=True)
    aim(cam,(2.5,5.5,2.2),(0,0,.95),55); bpy.context.scene.render.filepath='/tmp/b.png'; bpy.ops.render.render(write_still=True)
