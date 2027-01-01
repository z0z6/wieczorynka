# Gra przez internet: dwie przeglądarki, prawdziwe połączenie WebRTC i lokalny serwer pokojów (npx peer). Sprawdza pokój, zgodność walki
# przy opóźnieniu i gubieniu pakietów, naprawę rozjazdu, pauzę, rewanż, duet i zerwanie. Użycie: python3 test/siec.py
import sys,subprocess,socket,time,os; from wspolne import *
PORT=9123; zle=[]
def ok(n,w):
    print('OK ' if w else 'ZLE',n,flush=True)
    if not w: zle.append(n)
srv=subprocess.Popen(os.environ.get('PEER','npx -y peer@1').split()+['--port',str(PORT),'--path','/','--host','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for _ in range(240): # pierwsze uruchomienie npx pobiera serwer
    try: socket.create_connection(('127.0.0.1',PORT),1).close(); break
    except OSError: time.sleep(.5)
LACZE="""([ms,roz,strata])=>{const s=__siec,o=s.__o||=s.odbierz.bind(s);s.odbierz=d=>{const r=typeof d==='string'&&d.startsWith('["r"');if(r&&Math.random()<strata)return;setTimeout(()=>o(d),ms+(r?Math.random()*roz:0))}}"""
KTO="()=>__G.f.map(f=>[f.hp,f.pos.x,f.pos.z,f.st,f.wins])"
# gracz-małpa: naciska prawdziwe klawisze w losowej kolejności
MALPA="""()=>{const K=['KeyF','KeyG','KeyH','KeyT','KeyY','KeyQ','KeyJ','KeyK'],R=['KeyD','KeyA','KeyW','KeyS','KeyR'],e=(t,c)=>dispatchEvent(new KeyboardEvent(t,{code:c,key:'x'}));clearInterval(window.__m);window.__m=setInterval(()=>{if(__G.screen!=='fight')return;const k=K[Math.random()*K.length|0];e('keydown',k);setTimeout(()=>e('keyup',k),30);const r=R[Math.random()*R.length|0];e('keydown',r);setTimeout(()=>e('keyup',r),200+Math.random()*400)},130)}"""
try:
  with sync_playwright() as pw:
    wsp=dict(w=400,h=225,bypass_csp=True,permissions=['local-network-access'],init=f"window.__siecSerwer={{host:'127.0.0.1',port:{PORT},path:'/',secure:false}}")
    b,a=strona(pw,**wsp); c=druga(b,**wsp); S=(a,c)
    for p in S: p.evaluate("()=>{__G.CFG.sound=false;__G.CFG.bloom=false;__gfx.renderer.render=()=>{}}")   # bez rysowania: liczy się tylko walka
    # zły kod, potem prawdziwy pokój
    c.click('#bsiec'); c.fill('#skodpole','zzzzz'); c.click('#sdolacz'); c.wait_for_function("__siec.stan==='brak'&&__siec.blad",timeout=30000); ok('zly kod ma komunikat','Nie ma pokoju' in c.inner_text('#sblad'))
    a.click('#bsiec'); a.click('#szaloz'); a.wait_for_function("__siec.stan==='czekam'",timeout=30000); kod=a.inner_text('#skod'); link=a.evaluate("__siec.link"); print(kod,link); ok('kod pokoju',len(kod)==5 and kod in link)
    c.evaluate("h=>{location.hash=h}",link.split('#')[1]); c.evaluate("()=>{__siec.blad='';__ui.siec(__siec.czytajKod(location.hash))}"); ok('kod z linku',c.input_value('#skodpole')==kod); c.click('#sdolacz')
    for p in S: p.wait_for_function("__siec.on&&__G.screen==='select'",timeout=30000)
    ok('polaczeni',True)
    d=druga(b,**wsp); d.click('#bsiec'); d.fill('#skodpole',kod); d.click('#sdolacz'); d.wait_for_function("__siec.stan==='brak'&&__siec.blad",timeout=30000); ok('trzecia osoba nie wchodzi','dwie osoby' in d.inner_text('#sblad') and a.evaluate("__siec.on")); d.context.close()
    # wybór postaci i ustawienia gospodarza
    a.click('#kf-firanka'); c.click('#kf-skarbnik'); a.click('#pstyl [data-v=mrok]'); c.wait_for_function("document.body.dataset.styl==='mrok'&&__ui.pick[0]==='firanka'"); a.wait_for_function("__ui.pick[1]==='skarbnik'")
    ok('gosc nie zmienia ustawien',c.is_disabled('#pstyl [data-v=lalki]') and c.is_disabled('#slot0')); ok('styl goscia nie zostal zapisany',c.evaluate("__G.CFG.styl")=='lalki')
    a.click('#naarene'); ok('czeka na drugiego',a.evaluate("__G.screen")=='select')
    # złośliwa druga strona: nazwy, które ma każdy obiekt, puste dane, śmieci. Gra ma je odrzucić i działać dalej
    r=a.evaluate("""()=>{const s=__siec,p0=s.on_.pick,w=[];for(const m of [['ja','constructor',false],['ja','__proto__',false],['ja','<img src=x onerror=alert(1)>',false],['ja',{a:1},false],['ust',null],['?','x'.repeat(50000)],['!',{}],['h',1,2,'x'.repeat(5000)],['z',1,2,{}],['w',1,2,'length',5],[null],[],{},'x',['mam',-1]])s.odbierz(JSON.stringify(m));s.odbierz('{nie json');s.odbierz(new ArrayBuffer(8));const q=s.sprawdz({styl:'mrok',tempo:'constructor',level:'toString',arena:'valueOf',kom:['__proto__','constructor']});return [s.on,s.on_.pick===p0,q.tempo,q.level,q.arena,q.kom.every(k=>k!=='__proto__'&&k!=='constructor'),s.sprawdz(null).styl]}"""); print(r); ok('zlosliwe wiadomosci w pokoju',r==[True,True,'ostre','normalny','losowa',True,'lalki'])
    for p in S: p.evaluate(LACZE,[35,25,.06])
    a.wait_for_timeout(1500)
    c.click('#naarene')
    def walka():
        for p in S: p.wait_for_function("__siec.gra&&__siec.gra.trwa&&__G.screen==='fight'",timeout=180000)
    def krok(p): return p.evaluate("__siec.krok")
    walka(); ok('te same postacie',a.evaluate("__G.ids.join()+__G.arena")==c.evaluate("__G.ids.join()+__G.arena"))
    for p in S: p.evaluate("()=>{const s=__siec,z=s.sprawdzSkrot;window.__por=0;s.sprawdzSkrot=function(k){if(this.skroty.get(k)&&this.ichSkroty.get(k))window.__por++;return z.call(this,k)}}"); p.evaluate(MALPA)
    t=time.time(); k0=krok(a); a.wait_for_timeout(20000); k1=krok(a); print('kroki/s',round((k1-k0)/(time.time()-t),1),'opoznienie',a.evaluate("[__siec.d,__siec.ping,__siec.opoznien]"),c.evaluate("[__siec.d,__siec.ping,__siec.opoznien]"))
    print('porownan',a.evaluate("__por"),'napraw',a.evaluate("__siec.napraw"),a.evaluate(KTO)); ok('walka zgodna przy opoznieniu i stratach',a.evaluate("__por")>5 and a.evaluate("__siec.napraw")==0)
    if a.evaluate("__G.screen")=='fight':
        # pauza z jednej strony zatrzymuje obie, wznowić może druga
        c.evaluate("()=>__ui.pause()"); a.wait_for_function("__G.screen==='pause'",timeout=5000); q=krok(a); a.wait_for_timeout(600); ok('pauza u obu',krok(a)==q); a.click('#bres'); c.wait_for_function("__G.screen==='fight'",timeout=5000); a.wait_for_timeout(1500); ok('wznowienie u obu',krok(a)>q and krok(c)>q)
        # zalew śmieci w trakcie walki nie zapełnia pamięci i nie zrywa gry
        r=a.evaluate("()=>{const s=__siec;for(let i=0;i<5000;i++)s.odbierz(JSON.stringify(['h',s.gra.nr,s.era,1e6+i,'zzz']));return [s.on,s.ichSkroty.size<=200]}"); ok('zalew wiadomosci w walce',r==[True,True]); a.wait_for_timeout(1500)
        # celowy rozjazd: gospodarz naprawia stan gościa
        c.evaluate("()=>{__G.f[0].hp-=7;__G.f[1].pos.x+=.4}"); c.wait_for_function("__siec.napraw===1||__G.screen==='result'",timeout=30000); n=a.evaluate("__siec.napraw"); a.wait_for_timeout(3000); ok('rozjazd naprawiony raz',n==1 and a.evaluate("__siec.napraw")==1)
    for p in S: p.wait_for_function("__G.screen==='result'",timeout=400000)
    w=[p.evaluate("[__G.winner&&__G.winner.idx,...__G.f.map(f=>f.wins)].join()") for p in S]; print(w,a.inner_text('#rs'),'|',c.inner_text('#rs')); ok('ten sam wynik',w[0]==w[1])
    # rewanż, tym razem w duecie, potem zerwanie
    a.click('#again'); c.wait_for_function("__siec.on_.gotowy"); c.click('#again'); walka(); ok('rewanz',a.evaluate("__siec.gra.nr")==2 and c.evaluate("__siec.gra.nr")==2)
    a.evaluate("()=>__ui.pause()"); a.click('#bquit')
    for p in S: p.wait_for_function("__G.screen==='select'",timeout=10000)
    a.click('#ptryb [data-v="5"]'); c.wait_for_function("__ui.mode===5"); a.click('#slot1'); a.click('#kf-licho'); c.wait_for_function("__ui.pick[2]==='licho'"); a.click('#naarene'); c.click('#naarene'); walka()
    a.evaluate("()=>{const s=__siec,z=s.sprawdzSkrot;window.__por=0;s.sprawdzSkrot=function(k){if(this.skroty.get(k)&&this.ichSkroty.get(k))window.__por++;return z.call(this,k)}}"); a.wait_for_timeout(20000); print('duet',a.evaluate("__por"),a.evaluate("__siec.napraw"),a.evaluate(KTO)); ok('duet zgodny (komputery licza to samo)',a.evaluate("__por")>5 and a.evaluate("__siec.napraw")==0)
    c.evaluate("()=>__siec.zamknij()"); a.wait_for_function("__siec.stan==='czekam'&&__G.screen==='siec'",timeout=10000); ok('zerwanie wraca do pokoju','rozłączyła' in a.inner_text('#sblad'))
    c.evaluate("()=>__ui.siec()"); c.fill('#skodpole',kod); c.click('#sdolacz')
    for p in S: p.wait_for_function("__siec.on&&__G.screen==='select'",timeout=30000)
    ok('powrot tym samym kodem',True); a.evaluate("()=>__ui.menu()"); c.wait_for_function("__siec.stan==='brak'",timeout=10000); ok('wyjscie gospodarza',c.evaluate("__G.screen")=='siec' and a.evaluate("__G.screen")=='menu'); ok('styl goscia wrocil',c.evaluate("document.body.dataset.styl")=='lalki')
    ok('bez bledow w konsoli',not [x for p in S for x in p.bledy]); b.close()
finally: srv.kill()
sys.exit(bool(zle))
