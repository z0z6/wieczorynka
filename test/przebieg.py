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
    p.click('#st-m'); ok('styl mroczny',E("__G.CFG.styl+document.body.dataset.styl")=='mrokmrok'); p.click('#b1p'); ok('areny mroczne',E("document.querySelectorAll('#areny button').length")==9)
    p.keyboard.press('Escape'); p.click('#b1p'); p.click('#kf-firanka'); p.click('#kf-slomislaw'); ok('wybor',E("__ui.pick.slice(0,2).join()")=='firanka,slomislaw'); p.click('#blista'); ok('lista',E("__G.screen")=='lista' and E("document.querySelectorAll('#lcombo li').length")==9); p.keyboard.press('Escape'); ok('lista wraca do wyboru',E("__G.screen")=='select'); p.click('#naarene'); ok('ekran aren',E("__G.screen")=='arena'); p.keyboard.press('Escape'); ok('z aren do wyboru',E("__G.screen")=='select'); p.click('#naarene'); p.click('#go'); W(); ok('zbroja w mroku',E("__G.f[0].zbroja.length>0&&__G.f[0].zbroja.every(o=>o.visible)"))
    p.keyboard.press('Escape'); ok('pauza',E("__G.screen+__G.paused")=='pausetrue'); p.click('#bpopc'); p.keyboard.press('Escape'); ok('opcje wracaja do pauzy',E("__G.screen")=='pause'); p.click('#bquit'); ok('menu z walki',E("__G.screen")=='menu')
    # kazdy specjal i super kazdej postaci trafia albo dziala, bez bledow
    p.click('#st-l'); ids=E("[...document.querySelectorAll('#siatka button')].map(b=>b.dataset.id).filter(x=>x!='?')")
    r=E("""async(ids)=>{const G=__G,o={};for(const id of ids)for(const st of ['lalki','mrok']){__ui.styl(st);await G.start(3,[id,'piernat'],'losowa');G.paused=true;const A=G.f[0],B=G.f[1];const krok=n=>{for(let i=0;i<n;i++){G.step(1/60);G.freeze=0;G.zoom=null;A.anim(1/60);B.anim(1/60)}};while(!G.live)krok(1);
      for(const [k,f,d] of [['s',0,1.4],['s',1,1.4],['u',0,1.4],['a',0,1.2],['b',-1,1.1],['k',1,1.4]]){A.reset(-d/2,Math.PI/2);B.reset(d/2,-Math.PI/2);__E.czysc();krok(2);A.meter=100;A.buf={b:k,t:.3,f,s:0,g:false};let traf=0,inne=0;for(let i=0;i<200;i++){krok(1);if(B.hp<B.max-.5)traf=1;if(A.stat.armor>0||B.stat.blind>0||B.stat.root>0||B.stat.kamien>0)inne=1;if(!isFinite(A.pos.x)||!isFinite(B.pos.x))o['NaN '+id]=1}const n=id+' '+st+' '+k+(f>0?'+':f<0?'-':'');if(!traf&&!inne)o[n]='pudlo';if(A.st==='atk')o[n]='zawieszony '+A.mvn;if(!A.root.visible)o[n]='niewidoczny'}}
      return o}""",ids); print(r); ok('specjale i ciosy',not r)
    # nazwane kombosy da sie wykonac w treningu
    r=E("""async(ids)=>{const G=__G,o={};let n=0;for(const id of ids){await G.start(3,[id,'piernat'],'losowa');G.paused=true;const A=G.f[0],B=G.f[1];while(!G.live)G.step(1/60);
      for(const s of A.c.combo){const k=s.split(':')[0].split(' ');A.reset(-.6,Math.PI/2);B.reset(.6,-Math.PI/2);G.step(1/60);let i=0;if(k[0]==='unik'){A.poUniku=.2;i=1}const naj=[];const cis=t=>{const f=t.startsWith('F+')?1:t.startsWith('B+')?-1:0;A.buf={b:t.slice(-1),t:.42,f,s:0,g:false}};cis(k[i++]);let ost=0;for(let q=0;q<700;q++){const u=A.uzyte.length;G.step(1/60);G.freeze=0;B.hp=B.max;B.seria=B.seriaObr=0;if(A.st==='atk'&&A.uzyte.length>naj.length){naj.length=0;naj.push(...A.uzyte)}if(A.st==='atk'&&i<k.length&&A.uzyte.length===naj.length&&A.uzyte.length===(k[0]==='unik'?i-1:i)&&!A.buf&&A.klatka()>A.mv.act[0])cis(k[i++]);if(A.st==='free'&&q>20)break}const chce=k.length-(k[0]==='unik'?1:0);if(naj.length!==chce)o[id+' '+s]=naj.join(' ');else n++}}
      return [n,o]}""",ids); print(r); ok(f'kombosy {r[0]}/{len(ids)*9}',r[0]==len(ids)*9)
    # tempo Zlejnocki: zdrowie rosnie razem z nim, a wybor sie zapisuje
    r=E("""async()=>{__ui.styl('mrok');const o=[];for(const t of ['szybkie','ostre','szalone']){__G.CFG.tempo=t;await __G.start(3,['piernat','naparstek'],'losowa');o.push([__G.T.czas,__G.f[0].max])}__G.CFG.tempo='ostre';__ui.styl('lalki');await __G.start(3,['piernat','naparstek'],'losowa');o.push([__G.T.czas,__G.f[0].max]);return o}"""); print(r); ok('tempo i zdrowie, takie same w obu stylach',r[0][1]<r[1][1]<r[2][1] and r[3]==r[1])
    # pad w walce
    E("()=>{__ui.menu()}"); p.click('#b2p'); p.click('#naarene'); p.click('#go'); W(); E("()=>{const G=__G;while(!G.live)G.step(1/60)}")
    def btn(n,k=0,t=300): E(f"__btn({n},true,{k})"); p.wait_for_timeout(t); E(f"__btn({n},false,{k})"); p.wait_for_timeout(120)
    btn(2,0); btn(3,1); ok('dwa pady',E("__G.padIn.owner.join()")=='0,1'); btn(9,1); ok('pauza padem',E("__G.screen")=='pause'); btn(1,1); ok('B wznawia',E("__G.screen")=='fight'); E("()=>{__G.f[0].set('free')}"); btn(5,0,250); ok('unik RB',E("__G.f[0].st")=='dodge' or E("__G.f[0].cd")>-3); E("__lose(1)"); p.wait_for_timeout(300); ok('odlaczenie pauzuje',E("__G.screen")=='pause'); p.click('#bquit')
    # obrona i zasady uczciwej walki
    r=E("""async()=>{const G=__G,o={};__ui.styl('lalki');await G.start(2,['naparstek','piernat'],'losowa');G.paused=true;const [A,B]=G.f,krok=n=>{for(let i=0;i<n;i++){G.step(1/60);G.freeze=0;G.over=false}},us=(d=1.2)=>{A.reset(-d/2,Math.PI/2);B.reset(d/2,-Math.PI/2);__E.czysc();krok(1)};const ri=()=>{};while(!G.live)krok(1);G.time=999;
      const bu=(f,b,g=false,ff=0,s=0)=>{f.buf={b,t:.5,f:ff,s,g}};
      us();B.meter=100;B.seria=4;B.set('hit',.5);bu(B,'d');krok(2);o.wyrwanie=B.st==='dodge'&&B.meter<60&&B.invul;
      us();const d0=B.pos.distanceTo(A.pos);bu(B,'k',true);krok(25);o.odepchniecie=B.pos.distanceTo(A.pos)>d0+.5&&A.hp===A.max;
      us(1.0);bu(B,'a');bu(A,'a',true);B.set('hit',.5);krok(14);o.zerwanie=B.hp===B.max;
      us();A.wyrzuc(B,{x:1,y:0,z:0,clone(){return this}},.1,2);krok(5);bu(B,'d',false,0,1);krok(40);o.przewrot=B.st!=='launch'&&B.st!=='down'&&B.st!=='getup';
      us();B.pos.x=5.0;B.set('launch');B.vy=3;B.vel.set(6,0,0);krok(60);o.krawedzZdrowy=!B.fell&&B.hp>0;
      us();B.pos.x=5.0;B.hp=B.max*.2;B.set('launch');B.vy=3;B.vel.set(6,0,0);krok(30);o.krawedzSlaby=B.fell;
      us();B.trzymaj(1);o.odpornosc=B.trzymaj(1)<.5;
      us();let mx=0,ser=0;for(let i=0;i<900&&B.hp>0;i++){if(A.free||A.did)bu(A,['a','b','k'][i/9%3|0]);B.inp.g=false;const q=B.hp;krok(1);if(B.ghost>.5&&B.st==='launch')ser++;mx=Math.max(mx,B.seriaObr/B.max)}o.limitSerii=mx<.62;
      return o}"""); print(r); [ok('zasada: '+k,v) for k,v in r.items()]
    # latwe sterowanie: samo ciecie wykonuje kombos dluzszy niz trzy ciosy
    r=E("""async(ids)=>{const G=__G,zle=[];for(const id of ids){await G.start(3,[id,'piernat'],'losowa');G.paused=true;const A=G.f[0],B=G.f[1];while(!G.live)G.step(1/60);A.reset(-.6,Math.PI/2);B.reset(.6,-Math.PI/2);G.step(1/60);let naj=0;A.press('a');for(let q=0;q<400;q++){A.latwe=true;if(q%9===0&&A.st==='atk')A.press('a');G.step(1/60);G.freeze=0;B.hp=B.max;B.seria=B.seriaObr=0;naj=Math.max(naj,A.uzyte.length);if(A.st==='free'&&q>30)break}if(naj<4)zle.push(id+' '+naj)}return zle}""",ids); print(r); ok('latwe sterowanie',not r)
    # duet: dwa pady, dwa komputery
    E("()=>{__ui.menu()}"); p.click('#b4p'); ok('wybor czworga',E("[...document.querySelectorAll('.slot')].filter(e=>!e.hidden).length")==4); p.click('#naarene'); p.click('#go'); W(); E("()=>{const G=__G;while(!G.live)G.step(1/60);G.ai.forEach(a=>{if(a)a.tick=()=>{}})}")
    ok('druzyny',E("__G.f.map(f=>f.druzyna).join()")=='0,0,1,1')
    def btn(n,k=0,t=300): E(f"__btn({n},true,{k})"); p.wait_for_timeout(t); E(f"__btn({n},false,{k})"); p.wait_for_timeout(120)
    btn(2,0); btn(2,1); ok('pady w duecie',E("__G.padIn.owner.join()")=='0,1'); c=E("__G.cel(__G.f[0]).idx"); btn(8,0); ok('zmiana celu',E("__G.cel(__G.f[0]).idx")!=c)
    E("()=>{__G.f[1].set('free');__G.f[1].cd=0;window.__un=0;const u=__G.f[1].unik;__G.f[1].unik=function(b){window.__un++;return u.call(this,b)}}"); E("__axes([0,0,1,0],1)"); p.wait_for_timeout(500); E("__axes([0,0,0,0],1)"); p.wait_for_timeout(300); ok('prawa galka to unik',E("window.__un")>=1)
    r=E("""()=>{const G=__G,F=G.f,o={};G.paused=true;const krok=n=>{for(let i=0;i<n;i++){G.step(1/60);G.freeze=0}};F[0].reset(-1,0);F[1].reset(-1,0,.8);F[2].reset(3,0,3);F[3].reset(3,0,-3);F[0].hp=0;F[0].set('sleep');G.ko(F[0]);o.trwa=!G.over;const t=F[1].tick;F[1].tick=function(d,x){this.inp.g=true;this.inp.f=this.inp.s=0;return t.call(this,d,x)};krok(150);o.obudzony=F[0].hp>0;F[1].tick=t;F[1].reset(0,Math.PI/2);F[0].reset(.9,0);const h=F[0].hp;F[2].reset(3,0,3);krok(1);F[1].buf={b:'b',t:.3,f:0,s:0,g:false};krok(50);o.bezRanieniaSwoich=F[0].hp===h;F[2].hp=0;F[2].set('sleep');G.ko(F[2]);o.trwaDalej=!G.over;F[3].hp=0;F[3].set('sleep');G.ko(F[3]);o.koniec=G.over&&F[0].wins===1&&F[1].wins===1&&F[2].wins===0;return o}"""); print(r); [ok('duet: '+k,v) for k,v in r.items()]
    E("()=>{__G.paused=false;__ui.menu();__G.padIn.owner=[null,null];__lose(0);__lose(1)}")
    # turniej: wygrana daje nastepna walke
    p.click('#btur'); p.click('#naarene'); W(); E("()=>{const G=__G;G.paused=true;G.f[0].wins=2;__ui.result(G.f[0])}"); ok('turniej dalej',E("!document.getElementById('dalej').hidden")); p.click('#dalej'); p.wait_for_function("__G.f&&__G.screen=='fight'",timeout=120000); ok('druga walka',E("__G.turniej.nr")==1)
    E("()=>{__G.paused=false;__ui.menu()}")
    # dwa pady na ekranie wyboru: osobne kursory, kazdy zatwierdza sam
    p.click('#b2p'); E("()=>{__ui.kur=['naparstek','piernat'];__ui.pick.splice(0,2,'naparstek','piernat')}"); btn(2,0); btn(2,1); ok('dwa kursory',E("__ui.kursory()")); btn(15,0); btn(13,1); k=E("__ui.kur.join()"); ok('kursory ruszaja sie osobno',k.split(',')[0]=='piernat' and k.split(',')[1] not in('piernat','naparstek')); btn(0,0); ok('jeden gotowy',E("__ui.gotowi")==1 and E("__G.screen")=='select'); btn(0,1); ok('obaj gotowi',E("__ui.gotowi")==3 and E("__ui.pick.slice(0,2).join()")==k); btn(9,0); ok('start na areny',E("__G.screen")=='arena'); btn(1,0); btn(1,0); btn(1,1); btn(1,0); E("()=>{__ui.menu();__G.padIn.owner=[null,null];__lose(0);__lose(1)}")
    # zielony: specjal przy czesci paska, super przy pelnym, z kierunkiem znow specjal
    r=E("""async()=>{const G=__G,o=[];await G.start(1,['naparstek','piernat'],'losowa');G.ai=[null,null];while(!G.live)G.step(1/60);G.paused=true;const A=G.f[0];for(const [m,k] of [[50,null],[100,null],[100,'KeyA']]){A.reset(-1,Math.PI/2);G.step(1/60);A.meter=m;G.paused=false;if(k)dispatchEvent(new KeyboardEvent('keydown',{code:k}));dispatchEvent(new KeyboardEvent('keydown',{code:'KeyO'}));G.paused=true;o.push(A.buf&&A.buf.b);if(k)dispatchEvent(new KeyboardEvent('keyup',{code:k}));dispatchEvent(new KeyboardEvent('keyup',{code:'KeyO'}))}return o.join()}"""); print(r); ok('zielony: specjal, super, specjal z kierunkiem',r=='s,u,s')
    # melodie: bez powtorki, poki nie zagraja wszystkie
    r=E("async()=>{const a=await import('./js/audio.js');a.setMode('fight');const t=[];for(let i=0;i<12;i++)t.push(a.nastepna());return new Set(t).size}"); ok('melodie na zmiane',r==6)
    ok('bez bledow w konsoli',not p.bledy); b.close()
    # dotyk na telefonie
    b,p=strona(pw,844,390,has_touch=True,is_mobile=True); E=p.evaluate; E("()=>{__G.CFG.sound=false}"); p.tap('#b1p'); p.wait_for_timeout(300)
    r=E("()=>{const q=document.querySelector('#siatka button').getBoundingClientRect();return [q.width,q.height]}"); ok('telefon: kafelek co najmniej 96 px',min(r)>=96)
    p.tap('#kf-naparstek'); p.tap('#kf-firanka'); p.tap('#naarene'); p.tap('#go'); p.wait_for_function("__G.f&&__G.screen=='fight'",timeout=120000); E("()=>{const G=__G;G.ai=[null,null];while(!G.live)G.step(1/60);G.f[0].reset(-1.5,Math.PI/2);G.paused=false}")
    c=p.context.new_cdp_session(p); T=lambda t,pts:c.send('Input.dispatchTouchEvent',dict(type=t,touchPoints=[dict(x=x,y=y,id=i) for i,x,y in pts])); poz=lambda a:E("a=>{const r=document.querySelector(`#tb [data-b=${a}]`).getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}",a)
    T('touchStart',[(1,120,250)]); T('touchMove',[(1,180,262)]); p.wait_for_timeout(500); ok('galka w dowolnym miejscu, prosto do przodu',E("__G.f[0].inp.f")>.9 and E("__G.f[0].inp.s")==0); T('touchEnd',[]); p.wait_for_timeout(300); ok('puszczona galka zatrzymuje',E("__G.f[0].inp.f")==0)
    E("()=>{window.__p=[];const f=__G.f[0],q=f.press;f.press=function(b,k){__p.push(b+(this.inp.g?'+g':''));return q.call(this,b,k)}}"); g,a=poz('g'),poz('a'); T('touchStart',[(1,*poz('k'))]); T('touchEnd',[]); T('touchStart',[(2,*g)]); p.wait_for_timeout(500); ok('oslona trzyma',E("__G.f[0].inp.g")); T('touchMove',[(2,*a)]); p.wait_for_timeout(400); T('touchEnd',[]); p.wait_for_timeout(300); r=E("__p.join()"); print(r); ok('przyciski i przesuniecie z oslony na chwyt',r=='k,a+g' and not E("__G.f[0].inp.g")); ok('telefon bez bledow',not p.bledy); b.close()
    # zabezpieczenie strony (Content-Security-Policy) bez obejscia: wczytanie, walka z poswiata, blokada cudzych adresow i eval
    b,p=strona(pw,640,360,bypass_csp=False); E=p.evaluate; E("()=>{__G.CFG.sound=false;__ui.styl('mrok')}"); E("()=>__G.start(1,['turon','licho'],'teatr')"); p.wait_for_timeout(3000); ok('CSP: walka dziala',E("__G.screen")=='fight' and not p.bledy)
    r=E("async()=>{const o=[];await new Promise(r=>setTimeout(()=>{try{(0,eval)('1');o.push('eval')}catch{}try{new Function('1')();o.push('Function')}catch{}r()},50));const z=[];addEventListener('securitypolicyviolation',e=>z.push(e.violatedDirective));const s=document.createElement('script');s.textContent='window.__wstrzyk=1';document.body.append(s);if(window.__wstrzyk)o.push('skrypt');await fetch('https://example.com/x').then(()=>o.push('fetch'),()=>{});await new Promise(r=>setTimeout(r,300));return [o.join(),z.length]}"); print(r); ok('CSP: eval, wstrzykniety skrypt i obcy adres zablokowane',r[0]=='' and r[1]>=2); b.close()
sys.exit(bool(zle))
