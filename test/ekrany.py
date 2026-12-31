from ujecia import *
with sync_playwright() as pw:
    im=[]
    def s(p,n): p.wait_for_timeout(400); p.screenshot(path=f'/tmp/e_{n}.png')
    b,p=strona(pw,1280,720); p.click('#st-m'); s(p,1); p.click('#b1p'); s(p,2); p.click('#blista'); s(p,3); p.keyboard.press('Escape'); p.keyboard.press('Escape'); p.click('#bopc'); p.click('#bhelp'); s(p,4)
    go(p,['slomislaw','firanka'],'cmentarz','mrok'); p.evaluate("()=>{__G.f[0].meter=100}"); pr(p,0,'s'); p.evaluate(ADV,34); s(p,5)
    p.evaluate("async()=>{__ui.styl('lalki');await __G.start(3,['kolatek','chochla'],'kredens');__G.paused=true}"); p.evaluate(ADV,120); p.evaluate("()=>{__G.f[0].pos.set(-.6,0,0);__G.f[1].pos.set(.6,0,0)}"); pr(p,0,'b',-1); p.evaluate(ADV,30); s(p,6)
    p.evaluate("()=>{__ui.styl('mrok');__viewer.open('walenty')}"); p.wait_for_function("__G.screen=='view'",timeout=60000); p.wait_for_timeout(2500); s(p,7); b.close()
    ph=dict(has_touch=True,is_mobile=True); b,p=strona(pw,390,800,**ph); s(p,8); p.tap('#b1p'); s(p,9); p.evaluate("__ui.menu()"); go(p,['szpulka','piernat'],'ogrod','lalki'); s(p,10); b.close()
    b,p=strona(pw,844,390,**ph); s(p,11); p.tap('#b1p'); s(p,12); go(p,['klemens','kolatek'],'zegar','mrok'); s(p,13); b.close()
W=Image.new('RGB',(1920,1080+620))
for i in range(7): W.paste(Image.open(f'/tmp/e_{i+1}.png').resize((640,360)),(i%3*640,i//3*360))
for i,n in enumerate((8,9,10)): W.paste(Image.open(f'/tmp/e_{n}.png').resize((302,620)),(i*310,1080))
for i,n in enumerate((11,12,13)): W.paste(Image.open(f'/tmp/e_{n}.png').resize((640,296)),((640 if i==0 else 1280),720) if i<2 else (940,1080))
W.save('/tmp/ek.png')
