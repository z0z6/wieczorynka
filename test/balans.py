# Turniej komputer kontra komputer, bez rysowania. Użycie: python3 balans.py [rund na parę] [poziom] [lalki|mrok] [szybkie|ostre|szalone]
import sys; from wspolne import *
N=int(sys.argv[1]) if len(sys.argv)>1 else 3; L=sys.argv[2] if len(sys.argv)>2 else 'normalny'; ST=sys.argv[3] if len(sys.argv)>3 else 'lalki'; TE=sys.argv[4] if len(sys.argv)>4 else 'ostre'; AR='tamborek' if ST=='lalki' else 'cmentarz'
with sync_playwright() as pw:
    b,p=strona(pw,320,180); p.evaluate("(s)=>{__ui.styl(s);__G.CFG.sound=false}",ST); p.evaluate("(t)=>{__G.CFG.tempo=t}",TE); p.set_default_timeout(900000)
    p.evaluate("async()=>{await __gfx.wczytaj(['tamborek','cmentarz','naparstek','piernat','chochla','klemens','walenty','kolatek','szpulka','firanka','slomislaw'])}")
    r=p.evaluate("""async([N,L,AR])=>{const G=__G,ids=['naparstek','piernat','chochla','klemens','walenty','kolatek','szpulka','firanka','slomislaw'],w={},o={ring:0,czas:0,n:0,t:0,st:{},cios:{},combo:0,zle:0,remis:0,maxC:0,sp:{}};ids.forEach(i=>w[i]={g:0,w:0,vs:{}});
      for(const a of ids)for(const c of ids){if(a===c)continue;await G.start(1,[a,c],AR);G.paused=true;const mk=()=>new __AI(L);G.ai=[mk(),mk()];const orig=G.f.map(f=>f.tryHit.bind(f));
        for(let n=0;n<N;n++){if(n){G.f.forEach(f=>f.wins=0);G.next()}let k=0;while(G.phase!=='end'&&k<6000){G.step(1/60);G.freeze=0;G.zoom=null;G.slowT=0;k++;for(const f of G.f){if(!isFinite(f.pos.x)||!isFinite(f.yaw)||!isFinite(f.hp))o.zle++;o.st[f.st]=(o.st[f.st]||0)+1;if(f.combo>o.maxC)o.maxC=f.combo;if(f.st==='atk'&&f.t<.02){const q=f.sp?f.mv.n:f.mvn;o.cios[q]=(o.cios[q]||0)+1}}}
          o.n++;o.t+=k/60/G.T.czas;o.trafien=(o.trafien||0)+(G.traf||0);G.traf=0;if(G.f.some(f=>f.fell))o.ring++;else if(G.time<=0)o.czas++;w[a].g++;w[c].g++;if(G.winner){const id=G.ids[G.winner.idx],l=G.ids[1-G.winner.idx];w[id].w++;w[id].vs[l]=(w[id].vs[l]||0)+1}else o.remis++;}}
      G.clear();const S=Object.values(o.st).reduce((a,b)=>a+b);for(const k in o.st)o.st[k]=+(o.st[k]/S*100).toFixed(1);o.t/=o.n;o.trafNaSek=+(o.trafien/o.n/o.t).toFixed(2);o.superNaRunde=+((o.cios.super||0)/o.n).toFixed(2);delete o.cios;return JSON.stringify([Object.entries(w).map(([i,x])=>[i,Math.round(x.w/x.g*100)]).sort((a,b)=>b[1]-a[1]),o])}""",[N,L,AR])
    print(r); b.close()
