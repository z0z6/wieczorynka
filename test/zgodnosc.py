# Czy dwa komputery policzą tę samą walkę? Każda postać walczy dwa razy z tym samym ziarnem: raz zwykle, raz z losowo psutym ostatnim bitem
# funkcji matematycznych (tak różnią się przeglądarki i procesory). Skrót stanu musi się zgadzać przez całą walkę. Użycie: python3 test/zgodnosc.py [ziarno]
import sys; from wspolne import *
with sync_playwright() as pw:
    b,p=strona(pw,320,180); p.set_default_timeout(1800000); p.evaluate("()=>{__G.CFG.sound=false;__G.CFG.bloom=false;__gfx.renderer.render=()=>{}}")
    r=p.evaluate("""async(Z)=>{const G=__G,T=__siec._test,ids=(await import('/js/dane.js')).KOLEJNOSC,M={};let psuj=false,zepsute=0;
      for(const k of ['sin','cos','atan2','exp','hypot','pow']){const f=M[k]=Math[k];Math[k]=(...a)=>{const v=f(...a);if(!psuj||v===0||!isFinite(v)||Number.isInteger(v)||Math.random()<.5)return v;zepsute++;return v*(1+(Math.random()<.5?1:-1)*2.3e-16)}}
      const o={walk:0,krokow:0,rozjazdy:[],trafien:0};
      for(const st of ['lalki','mrok'])for(let i=0;i<ids.length;i++){const a=ids[i],c=ids[(i*7+3)%ids.length],duet=i%4===0,sk=ids[(i*3+11)%ids.length],sl=[];__ui.styl(st);
        for(const z of [false,true]){psuj=false;await G.start(duet?5:2,duet?[a,c,sk,ids[(i+20)%ids.length]]:[a,c],st==='mrok'?'cmentarz':'tamborek');G.paused=true;G.ai=G.f.map(()=>new __AI('trudny'));T.kostka.s=Z+i;G.kosc=T.rzut;psuj=z;const h=[];G.traf=0;
          for(let k=0;k<5000&&G.screen==='fight';k++){G.przesun(1/60);T.zaokraglij();if(k%30===0)h.push(T.skrot())}psuj=false;sl.push(h);o.krokow+=h.length*30;o.trafien+=G.traf;G.kosc=Math.random}
        o.walk++;const n=sl[0].findIndex((x,j)=>x!==sl[1][j]);if(n>=0||sl[0].length!==sl[1].length)o.rozjazdy.push([st,a,c,n*30])}
      o.zepsute=zepsute;return o}""",int(sys.argv[1]) if len(sys.argv)>1 else 1234); print(r); b.close(); zle=bool(r['rozjazdy']) or bool(p.bledy); print('ZLE' if zle else 'OK  walka powtarzalna'); sys.exit(zle)
