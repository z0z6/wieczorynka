# Kadry z prawdziwych, symulowanych pojedynkow: komputer kontra komputer. Zapisuje pozy, smugi i iskry z najlepszej chwili walki do /tmp/kadr_<n>.npz,
# a blender/pojedynki.py renderuje je w Cycles. Uzycie: python3 kadry.py
import base64,json,numpy as np; from wspolne import *
KADRY=[('igla',['naparstek','chochla'],'ogrod','lalki',1),('szpulka',['szpulka','smok'],'tamborek','lalki',1),('dachy',['lajkonik','barnaba'],'chmura','lalki',1),('zima',['grudzien','lupina'],'zima','lalki',1),
 ('krypta',['turon','firanka'],'krypta','mrok',1),('kuznia',['skarbnik','strzyga'],'kuznia','mrok',1),('polana',['klemens','licho'],'polana','mrok',1),('duet',['slomislaw','walenty','boruta','poludnica'],'teatr','mrok',5)]
JS="""async([ids,ar,st,tryb,ile])=>{const G=__G,T=__gfx.THREE;__ui.styl(st);G.CFG.sound=false;G.CFG.level='trudny';await G.start(tryb===5?5:2,ids,ar);G.paused=true;G.ai=ids.map(()=>new __AI('trudny'));
 const v=new T.Vector3(),b64=a=>{const B=new Uint8Array(a.buffer,a.byteOffset,a.byteLength);let s='';for(let j=0;j<B.length;j+=8192)s+=String.fromCharCode(...B.subarray(j,j+8192));return btoa(s)};
 const zbierz=()=>{const out=[];const dodaj=(o,mat,kol)=>{const g=o.geometry,p=g.attributes.position,n=p.count,P=new Float32Array(n*3),R=new Float32Array(n*3),C=new Float32Array(n*4).fill(1),c=g.attributes.color;o.updateWorldMatrix(true,false);for(let i=0;i<n;i++){if(o.isSkinnedMesh)o.getVertexPosition(i,v);else v.fromBufferAttribute(p,i);v.applyMatrix4(o.matrixWorld);P.set([v.x,v.y,v.z],i*3);R.set([p.getX(i),p.getY(i),p.getZ(i)],i*3);const k=kol||{r:1,g:1,b:1};C[i*4]=k.r*(c?c.getX(i):1);C[i*4+1]=k.g*(c?c.getY(i):1);C[i*4+2]=k.b*(c?c.getZ(i):1);C[i*4+3]=c&&c.itemSize===4&&mat==='smuga'?c.getW(i):1}const ix=g.index?Uint32Array.from(g.index.array.slice(g.drawRange.start,Math.min(g.index.count,g.drawRange.start+g.drawRange.count))):Uint32Array.from({length:n},(_,i)=>i);out.push({mat,P:b64(P),R:b64(R),C:b64(C),I:b64(ix)})};
  for(const f of G.f){if(!f.root.visible)continue;f.root.updateMatrixWorld(true);f.root.traverse(o=>{if(!o.isMesh)return;let w=o;while(w){if(!w.visible)return;w=w.parent}o.skeleton?.update();dodaj(o,o.userData.mat||'felt')});for(const t of [f.trail,f.trail2])if(t&&t.m.visible)dodaj(t.m,'smuga')}
  for(const e of __E.lista){e.m.updateMatrixWorld(true);e.m.traverse(o=>{if(!o.isMesh||!o.visible||o.material.map)return;const m=o.material;dodaj(o,o.userData.mat||(m.isMeshBasicMaterial?'glow':m.metalness>.5?'metal':m.roughness<.3?'gloss':'felt'),m.color)})}
  const M=new T.Matrix4(),K=new T.Color();for(const o of __gfx.scene.children)if(o.isInstancedMesh){const g=o.geometry,p=g.attributes.position,P=[],C=[];for(let i=0;i<o.count;i++){o.getMatrixAt(i,M);if(Math.abs(M.determinant())<1e-12)continue;o.getColorAt(i,K);for(let j=0;j<p.count;j++){v.fromBufferAttribute(p,j).applyMatrix4(M);P.push(v.x,v.y,v.z);C.push(K.r,K.g,K.b,1)}}if(P.length){const A=Float32Array.from(P);out.push({mat:o.material.isMeshBasicMaterial?'glow':'felt',P:b64(A),R:b64(A),C:b64(Float32Array.from(C)),I:b64(Uint32Array.from({length:P.length/3},(_,i)=>i))})}}
  return out};
 let naj=-1,kadr=null,poz=null,od=99;for(let i=0;i<ile&&G.f;i++){G.step(1/60*G.T.czas);G.freeze=0;G.slow=1;G.slowT=0;G.zoom=null;for(const f of G.f)f.anim(1/60*G.T.czas);G.fx(1/60);if(!G.live){if(G.phase==='wait'||G.screen!=='fight')break;if(G.over)break;continue}
  od++;for(const f of G.f){if(f.hp<(f._h??f.max)-2)od=0;f._h=f.hp}
  if(od>=2&&od<=5){for(const a of G.f){if(a.st!=='atk')continue;const b=G.cel(a),d=Math.hypot(a.pos.x-b.pos.x,a.pos.z-b.pos.z);if(!['hit','launch'].includes(b.st)||d>2.1||d<.9||a.pos.length()>3||b.pos.length()>3.6)continue;const w=d*.3+(b.pos.y>.05&&b.pos.y<.55?.9:b.pos.y>.8?-1.5:0)+(b.st==='hit'?.5:0)+(a.sp?1:0)+(a.mvn==='super'?1:0)+Math.min(1.2,a.trail.pts.length*.09)+(a.pos.y>.15?.4:0)+Math.random()*.25;if(w>naj){naj=w;kadr=zbierz();poz={a:a.pos.toArray(),b:b.pos.toArray(),h:Math.max(a.c.h,b.c.h),ruch:a.mvn,t:G.time,kto:[a.id,b.id],wsz:G.f.map(f=>f.pos.toArray())}}}}}
 return [naj,poz,kadr]}"""
if __name__=='__main__':
    import sys; ch=sys.argv[1].split(',') if len(sys.argv)>1 else None
    with sync_playwright() as pw:
        b,p=strona(pw,480,270)
        for n,ids,ar,st,tryb in KADRY:
            if ch and n not in ch: continue
            w,poz,k=p.evaluate(JS,[ids,ar,st,tryb,3600]); print(n,w and round(w,2),poz and (poz['ruch'],poz['kto'],[round(x,2) for x in poz['a']+poz['b']]),k and len(k)); d={'opis':json.dumps(dict(poz=poz,arena=ar,styl=st,mat=[x['mat'] for x in k]))}
            for i,x in enumerate(k):
                for q,t in (('P','f4'),('R','f4'),('C','f4'),('I','u4')): d[f'{q}{i}']=np.frombuffer(base64.b64decode(x[q]),t)
            np.savez(f'/tmp/kadr_{n}.npz',**d)
        b.close()
