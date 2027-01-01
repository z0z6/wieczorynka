# Widoki aren do ekranow wyboru: python3 widoki.py [nazwa,nazwa]   -> app/img/areny/<nazwa>.jpg
import sys,json,subprocess,os; from obrazy_wspolne import *
OUT='../app/img/areny/'; os.makedirs(OUT,exist_ok=True); A=areny(); do=sys.argv[1].split(',') if len(sys.argv)>1 else list(A)
KAM=dict(zegar=((1.5,-12.5,4.2),(0,0,.9),30),chmura=((1.5,-12.5,4.0),(0,0,.6),28))
for n in do:
    scena(n,A[n],1280,720,int(os.environ.get('PROBKI','36'))); k=KAM.get(n,((1.2,-12.2,3.5),(0,0,.9),29)); aim(bpy.context.scene.camera,*k); zapisz(OUT+n+'.jpg',A[n]); print('GOTOWE',n,flush=True)
