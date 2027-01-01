# Wspólne dla testów: serwuje app/ i uruchamia przeglądarkę. Playwright + Chrome.
import os
from playwright.sync_api import sync_playwright
APP=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../app/')
TYPY=dict(js='text/javascript',html='text/html',jpg='image/jpeg',json='application/json',woff2='font/woff2')
def route(r):
    u=r.request.url.split('?')[0].split('#')[0]
    if not u.startswith('http://localhost:9/'): return r.abort()
    p=APP+(u[len('http://localhost:9/'):] or 'index.html')
    if not os.path.exists(p): print('BRAK',u); return r.fulfill(status=404)
    r.fulfill(path=p,content_type=TYPY.get(p.split('.')[-1],'application/octet-stream'))
ARG=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-sandbox']
def strona(pw,w=1280,h=720,pad=False,**k):
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=ARG); return b,druga(b,w,h,pad,**k)
def druga(b,w=1280,h=720,pad=False,init=None,**k):
    """Nowa, osobna strona z grą w tej samej przeglądarce."""
    k.setdefault('bypass_csp',True); p=b.new_context(viewport=dict(width=w,height=h),**k).new_page(); p.route('**/*',route); p.bledy=[]
    p.on('console',lambda m:(print('LOG',m.text[:400]),p.bledy.append(m.text)) if m.type=='error' else None); p.on('pageerror',lambda e:(print('ERR',str(e)[:900]),p.bledy.append(str(e))))
    if pad: p.add_init_script(path=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fake-pad.js'))
    if init: p.add_init_script(init)
    p.goto('http://localhost:9/'); p.wait_for_function('window.__ready',timeout=120000); return p
