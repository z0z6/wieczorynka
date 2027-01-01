# Uzycie: python3 eksport.py [postacie|areny|nazwa,nazwa]
import sys,json,os; from prev import *; import chars5 as chars2,anims5 as anims2,arena,arenas2,arenas3,kolizje
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../app/'); SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'zrodla/'); PELNE=SRC+'glb/'; os.makedirs(PELNE,exist_ok=True)   # pelne modele; do gry trafiaja odchudzone (narzedzia/odchudz.mjs)
CH='naparstek,piernat,chochla,klemens,walenty,kolatek,szpulka,firanka,slomislaw,smok,babajaga,bazyliszek,twardowski,boruta,koszalek'.split(',')+chars2.NOWE+chars2.NOWE2; AR='tamborek,ogrod,kredens,kuznia,zegar,cmentarz'.split(',')+arenas3.NOWE_ARENY
a=sys.argv[1] if len(sys.argv)>1 else ''; do=CH if a=='postacie' else AR if a=='areny' else a.split(',') if a else CH+AR
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps=30; return mats()
def gole():   # gra sama naklada tekstury, wiec do GLB ida tylko barwy wierzcholkow
    for m in bpy.data.materials:
        if m.name in TEX and m.use_nodes:
            nt=m.node_tree; b=nt.nodes['Principled BSDF']; c=[x for x in nt.nodes if x.type=='VERTEX_COLOR'][0]
            for i in('Base Color','Normal'): [nt.links.remove(l) for l in list(b.inputs[i].links)]
            nt.links.new(c.outputs[0],b.inputs['Base Color'])
def zrodlo(n):
    try: bpy.ops.file.pack_all()
    except Exception as e: print(e)
    bpy.ops.wm.save_as_mainfile(filepath=SRC+n+'.blend',compress=True)
def glb(p,**k): bpy.ops.export_scene.gltf(filepath=p,export_format='GLB',export_yup=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_image_format='JPEG',**k)
for n in do:
    Mt=reset()
    if n in CH:
        R,P,D=getattr(chars2,n)(); P.build(n+'_cialo',Mt,R.ob); Z=chars2.mrok(R,D,n); chars2.groza(Z,P,D,n); Z.build(n+'_zbroja',Mt,R.ob); st,K,mv=getattr(anims2,n)(D); K=kolizje.popraw(R,[P,Z],K)
        for k,m in mv.items(): m['len']=K[k][1]
        L=anims2.anims.bake(R,K); ad=R.ob.animation_data; ad.action=bpy.data.actions['idle']; ad.action_slot=ad.action.slots[0]; bpy.context.scene.frame_end=48; zrodlo(n); ad.action=None; gole(); glb(PELNE+f'{n}.glb',export_animations=True,export_animation_mode='NLA_TRACKS',export_force_sampling=True,export_optimize_animation_size=True,export_skins=True)
        json.dump(dict(moves=mv,len=L,sh=D['sh'],neck=D['neck']),open(f'/tmp/ruch_{n}.json','w'))
        print(n,len(L),os.path.getsize(PELNE+f'{n}.glb')//1024,'KB')
    else:
        (arena.arena if n=='tamborek' else getattr(arenas3,n))(Mt); zrodlo(n); gole(); glb(PELNE+f'{n}.glb',export_animations=False); print(n,os.path.getsize(PELNE+f'{n}.glb')//1024,'KB')
if all(os.path.exists(f'/tmp/ruch_{n}.json') for n in CH): open(OUT+'ruchy.json','w').write('{\n'+',\n'.join(f'"{n}":'+json.dumps(json.load(open(f'/tmp/ruch_{n}.json')),separators=(',',':')) for n in CH)+'\n}\n')
import subprocess; N=os.path.join(os.path.dirname(os.path.abspath(__file__)),'narzedzia')
if not os.path.isdir(N+'/node_modules'): subprocess.check_call(['npm','install'],cwd=N)
subprocess.check_call(['node','odchudz.mjs',PELNE,OUT+'models'],cwd=N)
