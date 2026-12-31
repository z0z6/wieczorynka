import sys; from wspolne import *
from PIL import Image
ST="""async([ids,ar,st])=>{__ui.styl(st);__G.CFG.sound=false;await __G.start(2,ids,ar);__G.paused=true;document.getElementById('hint').classList.add('gone');}"""
ADV="""(n)=>{const G=__G;for(let i=0;i<n;i++){G.step(1/60);if(G.freeze>0)G.freeze=0;G.slow=1;G.slowT=0;G.f.forEach(f=>f.anim(1/60));G.camera(1/60);G.fx(1/60)}const s=G.step;G.step=()=>{};G.update(.0167);G.step=s}"""
def go(p,ids,ar,st): p.evaluate(ST,[ids,ar,st]); p.evaluate(ADV,170); p.evaluate("()=>{document.getElementById('big').classList.remove('in');__G.f[0].pos.set(-.95,0,0);__G.f[1].pos.set(.95,0,0)}"); p.evaluate(ADV,12)
def pr(p,i,b,f=0,s=0,g=False): p.evaluate("([i,b,f,s,g])=>{const x=__G.f[i];x.buf={b,t:.3,f,s,g}}",[i,b,f,s,g])
if __name__=='__main__':
    with sync_playwright() as pw:
        b,p=strona(pw,960,540); n=0; im=[]
        def shot():
            p.wait_for_timeout(250); p.screenshot(path=f'/tmp/z{len(im)}.png'); im.append(f'/tmp/z{len(im)}.png')
        for ids,ar,st,akc in ((['naparstek','piernat'],'ogrod','lalki',[('a',14)]),(['chochla','klemens'],'kredens','lalki',[('s',24)]),(['szpulka','kolatek'],'tamborek','lalki',[('s',18)]),(['firanka','slomislaw'],'cmentarz','mrok',[('a',18)]),(['walenty','kolatek'],'zegar','mrok',[('s',32)]),(['slomislaw','klemens'],'kuznia','mrok',[('s',45)]),(['piernat','firanka'],'kuznia','mrok',[('b',32)]),(['kolatek','walenty'],'cmentarz','mrok',[('s',34)]),(['klemens','szpulka'],'zegar','mrok',[('u',20)])):
            go(p,ids,ar,st); p.evaluate("()=>{__G.f.forEach(f=>f.meter=100)}")
            for k,t in akc: pr(p,0,k); p.evaluate(ADV,t)
            shot()
        W=Image.new('RGB',(1920,1080)); [W.paste(Image.open(f).resize((640,360)),(i%3*640,i//3*360)) for i,f in enumerate(im)]; W.save('/tmp/a2.png'); b.close()
