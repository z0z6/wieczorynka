# Tla ekranow wyboru: python3 tla.py  -> app/img/tlo_lalki.jpg, tlo_mrok.jpg (sceny z aren, niska kamera, rozmyty brzeg)
from obrazy_wspolne import *
A=areny()
for fn,n,loc,cel,ogn,ost in(('tlo_lalki','tamborek',(3.4,-8.6,2.2),(-1.2,5,2.5),24,15),('tlo_mrok','polana',(-2.6,-8.4,1.5),(1.2,5,2.6),22,13)):
    scena(n,A[n],1600,900,int(os.environ.get('PROBKI','40'))); c=bpy.context.scene.camera; aim(c,loc,cel,ogn); c.data.dof.use_dof=True; c.data.dof.focus_distance=ost; c.data.dof.aperture_fstop=1.4; zapisz('../app/img/'+fn+'.jpg',A[n],84,.15); print('GOTOWE',fn,flush=True)
