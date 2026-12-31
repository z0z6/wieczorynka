# Przejście przez grę: ekrany, klawiatura, pad, trening, turniej, wszystkie specjale. Kończy się błędem, gdy coś nie działa.
import sys; from wspolne import *
zle=[]
def ok(n,w):
    print('OK ' if w else 'ZLE',n); 
    if not w: zle.append(n)
KROK="(n)=>{const G=__G;for(let i=0;i<n;i++){G.step(1/60);G.freeze=0;if(!G.f)break}}"
with sync_playwright() as pw:
    b,p=strona(pw,480,270,pad=True); E=p.evaluate; p.wait_for_timeout(700); W=lambda:p.wait_for_function("__G.f&&__G.screen=='fight'",timeout=120000); E("()=>{__G.CFG.sound=false}")
    ok('menu',E("__G.screen")=='menu')
    for x,s in (('btur','select'),('btre','select'),('bopc','opcje')): p.click('#'+x); ok(x,E("__G.screen")==s); p.keyboard.press('Escape'); ok(x+' wstecz',E("__G.screen")=='menu')
    p.click('#bopc'); p.click('#bhelp'); ok('pomoc',E("__G.screen")=='help'); p.keyboard.press('Escape'); ok('z pomocy do opcji',E("__G.screen")=='opcje'); p.click('#bpads'); ok('pady',E("__G.screen")=='pads'); p.keyboard.press('Escape'); p.keyboard.press('Escape'); ok('z opcji do menu',E("__G.screen")=='menu')
    p.click('#st-m'); ok('styl mroczny',E("__G.CFG.styl+document.body.dataset.styl")=='mrokmrok'); p.click('#b1p'); ok('areny mroczne',E("document.querySelectorAll('#areny button').length")==4)
    p.click('#kf-firanka'); p.click('#kf-slomislaw'); ok('wybor',E("__ui.pick.join()")=='firanka,slomislaw'); p.click('#blista'); ok('lista',E("__G.screen")=='lista' and E("document.querySelectorAll('#lcombo li').length")==9); p.keyboard.press('Escape'); ok('lista wraca do wyboru',E("__G.screen")=='select'); p.click('#go'); W(); ok('zbroja w mroku',E("__G.f[0].zbroja.length>0&&__G.f[0].zbroja.every(o=>o.visible)"))
    p.keyboard.press('Escape'); ok('pauza',E("__G.screen+__G.paused")=='pausetrue'); p.click('#bpopc'); p.keyboard.press('Escape'); ok('opcje wracaja do pauzy',E("__G.screen")=='pause'); p.click('#bquit'); ok('menu z walki',E("__G.screen")=='menu')
    # kazdy specjal i super kazdej postaci trafia albo dziala, bez bledow
    p.click('#st-l'); ids=E("[...document.querySelectorAll('#siatka button')].map(b=>b.dataset.id).filter(x=>x!='?')")
    r=E("""async(ids)=>{const G=__G,o={};for(const id of ids)for(const st of ['lalki','mrok']){__ui.styl(st);await G.start(3,[id,'piernat'],'losowa');G.paused=true;const A=G.f[0],B=G.f[1];const krok=n=>{for(let i=0;i<n;i++){G.step(1/60);G.freeze=0;G.zoom=null;A.anim(1/60);B.anim(1/60)}};while(!G.live)krok(1);
      for(const [k,f,d] of [['s',0,1.4],['s',1,1.4],['u',0,1.4],['a',0,1.2],['b',-1,1.1],['k',1,1.4]]){A.reset(-d/2,Math.PI/2);B.reset(d/2,-Math.PI/2);__E.czysc();krok(2);A.meter=100;A.buf={b:k,t:.3,f,s:0,g:false};let traf=0,inne=0;for(let i=0;i<200;i++){krok(1);if(B.hp<B.max-.5)traf=1;if(A.stat.armor>0||B.stat.blind>0||B.stat.root>0||B.stat.kamien>0)inne=1;if(!isFinite(A.pos.x)||!isFinite(B.pos.x))o['NaN '+id]=1}const n=id+' '+st+' '+k+(f>0?'+':f<0?'-':'');if(!traf&&!inne)o[n]='pudlo';if(A.st==='atk')o[n]='zawieszony '+A.mvn;if(!A.root.visible)o[n]='niewidoczny'}}
      return o}""",ids); print(r); ok('specjale i ciosy',not r)
    # nazwane kombosy da sie wykonac w treningu
    r=E("""async(ids)=>{const G=__G,o={};let n=0;for(const id of ids){await G.start(3,[id,'piernat'],'losowa');G.paused=true;const A=G.f[0],B=G.f[1];while(!G.live)G.step(1/60);
      for(const s of A.c.combo){const k=s.split(':')[0].split(' ');A.reset(-.6,Math.PI/2);B.reset(.6,-Math.PI/2);G.step(1/60);let i=0;if(k[0]==='unik'){A.poUniku=.2;i=1}const naj=[];const cis=t=>{const f=t.startsWith('F+')?1:t.startsWith('B+')?-1:0;A.buf={b:t.slice(-1),t:.42,f,s:0,g:false}};cis(k[i++]);let ost=0;for(let q=0;q<700;q++){const u=A.uzyte.length;G.step(1/60);G.freeze=0;B.hp=B.c.hp;if(A.st==='atk'&&A.uzyte.length>naj.length){naj.length=0;naj.push(...A.uzyte)}if(A.st==='atk'&&i<k.length&&A.uzyte.length===naj.length&&A.uzyte.length===(k[0]==='unik'?i-1:i)&&!A.buf&&A.klatka()>A.mv.act[0])cis(k[i++]);if(A.st==='free'&&q>20)break}const chce=k.length-(k[0]==='unik'?1:0);if(naj.length!==chce)o[id+' '+s]=naj.join(' ');else n++}}
      return [n,o]}""",ids); print(r); ok(f'kombosy {r[0]}/{len(ids)*9}',r[0]==len(ids)*9)
    # tempo mordobicia: zdrowie rosnie razem z nim, a wybor sie zapisuje
    r=E("""async()=>{__ui.styl('mrok');const o=[];for(const t of ['szybkie','ostre','szalone']){__G.CFG.tempo=t;await __G.start(3,['piernat','naparstek'],'losowa');o.push([__G.T.czas,__G.f[0].max])}__G.CFG.tempo='ostre';__ui.styl('lalki');await __G.start(3,['piernat','naparstek'],'losowa');o.push([__G.T.czas,__G.f[0].max]);return o}"""); print(r); ok('tempo i zdrowie',r[0][1]<r[1][1]<r[2][1] and r[3][0]==1 and r[3][1]==E("__G.f[0].c.hp"))
    # pad w walce
    E("()=>{__ui.menu()}"); p.click('#b2p'); p.click('#go'); W(); E("()=>{const G=__G;while(!G.live)G.step(1/60)}")
    def btn(n,k=0,t=300): E(f"__btn({n},true,{k})"); p.wait_for_timeout(t); E(f"__btn({n},false,{k})"); p.wait_for_timeout(120)
    btn(2,0); btn(3,1); ok('dwa pady',E("__G.padIn.owner.join()")=='0,1'); btn(9,1); ok('pauza padem',E("__G.screen")=='pause'); btn(1,1); ok('B wznawia',E("__G.screen")=='fight'); E("()=>{__G.f[0].set('free')}"); btn(4,0,250); ok('unik LB',E("__G.f[0].st")=='dodge' or E("__G.f[0].cd")>-3); E("__lose(1)"); p.wait_for_timeout(300); ok('odlaczenie pauzuje',E("__G.screen")=='pause'); p.click('#bquit')
    # turniej: wygrana daje nastepna walke
    p.click('#btur'); p.click('#go'); W(); E("()=>{const G=__G;G.paused=true;G.f[0].wins=2;__ui.result(G.f[0])}"); ok('turniej dalej',E("!document.getElementById('dalej').hidden")); p.click('#dalej'); p.wait_for_function("__G.f&&__G.screen=='fight'",timeout=120000); ok('druga walka',E("__G.turniej.nr")==1)
    ok('bez bledow w konsoli',not p.bledy); b.close()
sys.exit(bool(zle))
