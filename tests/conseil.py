"""Le conseiller et le cap, au doigt. python3 tests/conseil.py <dossier de captures> [formats]"""
import http.server, os, sys, threading
from playwright.sync_api import sync_playwright
RAC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = sys.argv[1]; os.makedirs(S, exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=RAC, **k)
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
F = {'iphone': (390, 797, 3), 'iphonel': (797, 390, 3), 'iphonese': (375, 647, 2), 'ipad': (834, 1170, 2), 'ipadl': (1194, 810, 2)}
def joue(p, n):
    w, h, d = F[n]; b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=d, has_touch=True, is_mobile=True, service_workers='block'); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e) + (e.stack or '')[:300])); g.set_default_timeout(15000)
    g.goto('http://127.0.0.1:%d/' % srv.server_address[1]); ev = g.evaluate; tap = lambda s: g.locator(s).first.tap(); k = [0]
    def shot(x): g.wait_for_timeout(150); g.screenshot(path=f'{S}/{n}_{x}.jpg', type='jpeg', quality=88); o = ev("document.documentElement.scrollWidth>innerWidth+1"); assert not o, 'déborde ' + x
    def case(x, y):
        q = ev("([x,y])=>{const r=Dessin.cv.getBoundingClientRect(),D=Dessin.dpr(),V=Dessin.V;return [r.left+((x*24+12-V.x)*V.s+Dessin.W/2)/D,r.top+((y*24+12-V.y)*V.s+Dessin.H/2)/D]}", [x, y]); g.touchscreen.tap(*q); g.wait_for_timeout(60)
    g.wait_for_timeout(700); shot('titre'); tap('[data-t=neuve]'); g.wait_for_timeout(300); shot('neuve'); tap('[data-k="camp:%d"]' % (0 if n in ('iphone', 'ipad') else 1)); tap('[data-q="1"]'); g.wait_for_timeout(300); shot('aide'); tap('#voile .fort'); g.wait_for_timeout(700); shot('carte')
    tap('[data-m=quoi]'); g.wait_for_timeout(300); shot('quoi1'); tap('#voile .fort'); g.wait_for_timeout(500); shot('cap'); assert g.locator('.capv li').count() > 0
    tap('[data-cap]'); g.wait_for_timeout(300); shot('caps'); g.locator('#voile button', has_text='nges' if n in ('iphone', 'ipad') else 'ragon').first.tap(); g.wait_for_timeout(300); shot('cap2'); assert ev("App.J.V[0].cap") in ('d5', 'd6'), ev("App.J.V[0].cap"); tap('.capv ~ * [data-b]:not([disabled])') if g.locator('.capv ~ * [data-b]:not([disabled])').count() else tap('[data-b]:not([disabled])'); g.wait_for_timeout(200); tap('[data-x]'); g.wait_for_timeout(300)
    ev("(()=>{const J=App.J;let n=0;for(const k in J.O){const o=J.O[k];if(o.t==='mine'&&(o.r==='bois'||o.r==='pierre'))o.j=0}})()"); tap('#bas [data-v]'); g.wait_for_timeout(300); tap('[data-x]'); g.wait_for_timeout(500); shot('etape'); assert ev("!!App.J.et.mines"); tap('#voile .fort'); g.wait_for_timeout(300)
    tap('[data-m=quoi]'); g.wait_for_timeout(300); shot('quoi2'); tap('#voile .fort'); g.wait_for_timeout(700); shot('montre'); assert not er, er; print(n, 'terminé', flush=True); b.close()
with sync_playwright() as p:
    for n in (sys.argv[2:] or F): joue(p, n)
