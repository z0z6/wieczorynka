# Czy broń nie wchodzi pod podłogę: prawdziwe wierzchołki, wszystkie klipy i przejścia między nimi. Użycie: python3 podloga.py [postacie] [próg w cm]
import sys; from wspolne import *
IDS=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else None; PROG=float(sys.argv[2]) if len(sys.argv)>2 else 3.5
with sync_playwright() as pw:
    b,p=strona(pw,160,120); p.set_default_timeout(900000)
    r=p.evaluate("""async(ids)=>{const G=__G,out={};__G.CFG.sound=false;ids=ids||(await import('/js/dane.js')).KOLEJNOSC;for(const id of ids)for(const st of ['lalki','mrok']){__ui.styl(st);await G.start(3,[id,'piernat'],'losowa');G.paused=true;const A=G.f[0],V3=A.pos.constructor;A.root.visible=true;
      const pk=[];A.root.traverse(o=>{if(!o.isSkinnedMesh||/zbroja/.test(o.name))return;const J=o.geometry.attributes.skinIndex,W=o.geometry.attributes.skinWeight,P=o.geometry.attributes.position;for(let i=0;i<P.count;i+=3){let k=0;for(let j=1;j<4;j++)if(W.getComponent(i,j)>W.getComponent(i,k))k=j;const q=J.getComponent(i,k),n=o.skeleton.bones[q].name;if(/^(weapon|ch\\d)/.test(n))pk.push({b:o.skeleton.bones[q],v:new V3().fromBufferAttribute(P,i).applyMatrix4(o.bindMatrix).applyMatrix4(o.skeleton.boneInverses[q])})}});
      const t=new V3(),min=()=>{A.root.updateMatrixWorld(true);let m=9;for(const q of pk){t.copy(q.v).applyMatrix4(q.b.matrixWorld);if(t.y<m)m=t.y}return m},zle={};
      const klipy=Object.keys(A.acts).filter(n=>!n.endsWith('_m'));for(const n of klipy)for(const z of ['idle',null]){A.reset(0,0);A.pos.set(0,0,0);if(z){A.play('idle',0);for(let i=0;i<12;i++)A.anim(1/60)}const m=A.c.moves[n];A.set(['launch','sleep'].includes(n)?'sleep':m?'atk':'x');A.mv=m||null;A.mvn=n;A.play(n,z?.1:0,1,false);const N=A.c.len[A.kl(n)]*2;for(let i=0;i<N;i++){A.t+=1/60;A.anim(1/60);const y=min();if(y<(zle[n]||0))zle[n]=y}if(z){A.set('free');A.play('idle',.14);for(let i=0;i<14;i++){A.anim(1/60);const y=min();if(y<(zle[n]||0))zle[n]=y}}}
      out[id+' '+st]=Object.entries(zle).map(([n,y])=>[n,Math.round(-y*1000)/10]).sort((a,b)=>b[1]-a[1])}return out}""",IDS)
    zle=0
    for k,l in r.items():
        q=[x for x in l if x[1]>PROG]; zle+=len(q); print(k,'najgłębiej',l[0] if l else 0,'| ponad próg:',len(q),q[:6])
    print('pod podłogą (klipów):',zle); b.close(); sys.exit(bool(zle))
