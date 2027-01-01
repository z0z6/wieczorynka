import sys; from prev import *; import anims4 as anims2,chars4 as chars2,kolizje
from PIL import Image,ImageDraw
who=sys.argv[1].split(','); names=sys.argv[2].split(','); nf=int(sys.argv[3]) if len(sys.argv)>3 else 6; S=170
W=Image.new('RGB',(S*nf*len(who),S*len(names)))
for w,n0 in enumerate(who):
    bpy.ops.wm.read_factory_settings(use_empty=True); Mt=mats(); R,P,D=getattr(chars2,n0)(); P.build(n0,Mt,R.ob,ao=False)
    if 'mrok' in sys.argv: chars2.mrok(R,D,n0).build(n0+'_z',Mt,R.ob,ao=False)
    st,K,mv=getattr(anims2,n0)(D); cam=stage(S,S,4); k=D['sh']/.95; aim(cam,(-6.4*k,-2.8*k,1.6*k),(0,-.3*k,.85*k),50); sc=bpy.context.scene
    for y,n in enumerate(names):
        at,N=K[n]; R.sim=None; R.fresh=True
        for f in range(N+1):
            R.apply(at(f)); R.fresh=False
            for x in range(nf):
                if round(N*x/(nf-1))==f: sc.render.filepath='/tmp/s1.png'; bpy.ops.render.render(write_still=True); im=Image.open('/tmp/s1.png').convert('RGB'); ImageDraw.Draw(im).text((3,3),f'{n} {f}',fill='white'); W.paste(im,((w*nf+x)*S,y*S))
W.save('/tmp/sh2.png')
