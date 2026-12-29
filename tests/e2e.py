"""Joue dans un vrai navigateur, au doigt. python3 tests/e2e.py <dossier de captures> [formats]"""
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
    # ville : bâtir, recruter, armée
    tap('#bas [data-v]'); g.wait_for_timeout(500); shot('ville'); tap('[data-b]:not([disabled])'); g.wait_for_timeout(300); assert ev("App.J.V[0].fait") == 1; tap('[data-o=recruter]'); g.wait_for_timeout(200); shot('recruter'); tap('[data-r]:not([disabled])'); g.wait_for_timeout(200); shot('combien'); tap('#ok'); tap('[data-tout]'); tap('[data-o=armee]'); g.wait_for_timeout(200); shot('armee'); tap('[data-o=taverne]'); g.wait_for_timeout(150); shot('taverne'); tap('[data-x]')
    # avancer d'un trésor à l'autre, au doigt
    def but():
        return ev("""()=>{const J=App.J,h=App.sel;if(!h)return null;const C=Regles.chemins(J,h),M=Regles.carte(J);let b=null,w=1e9;for(const k in J.O){const o=J.O[k];if(!['res','coffre','mine','moulin'].includes(o.t)||o.j===0||o.sem!==undefined)continue;const [x,y]=k.split(',').map(Number),c=C.get(y*M.w+x);if(!c||c.g)continue;if(c.d<w){w=c.d;b=[x,y]}}return b&&[...b,w<=h.pm]}""")
    vu = 0
    for i in range(9):
        q = but()
        if not q or not q[2]: break
        ev("([x,y])=>Dessin.centre(App.J,x,y)", q[:2]); g.wait_for_timeout(60); case(*q[:2]); (i == 0) and shot('chemin'); case(*q[:2])
        for _ in range(60):
            g.wait_for_timeout(120)
            if g.locator('#voile .fort').count() and g.locator('#voile').is_visible(): (vu == 0) and shot('coffre'); vu = 1; tap('#voile .fort')
            elif not ev('App.occupe'): break
    assert i > 0; shot('carte2')
    # combat contre une garde faible
    ev("()=>{const J=App.J,h=App.sel;h.pm=9999;const C=Regles.chemins(J,h,{tout:1}),M=Regles.carte(J);let b=null,w=9;for(const k in J.O){if(J.O[k].t!=='monstre')continue;const [x,y]=k.split(',').map(Number),r=Regles.danger(J,h,{contre:'monstre',x,y});if(r<w&&C.get(y*M.w+x)){w=r;b=[x,y]}}window.garde={contre:'monstre',x:b[0],y:b[1]};h.sorts.push('eclair','boule');h.mana=60;App.combat(h,window.garde)}"); g.wait_for_timeout(400); shot('avant'); tap('#voile .fort'); g.wait_for_timeout(1500); shot('combat')
    def hexa(x, y): q = ev("([x,y])=>{const r=Dessin.cv.getBoundingClientRect(),D=Dessin.dpr(),W=Dessin.W,H=Dessin.H;let S=Math.min(W/396,H/296);if(Math.abs(S-Math.round(S))<.08)S=Math.round(S);const OX=Math.round(W/2-259*S);let OY=Math.round(Math.max(-24*S,Math.min((H-350*S)/2,H*.5-190*S)));if(H>380*S)OY=Math.round((H-350*S)*.4);return [r.left+((81+x*34+(y&1)*17)*S+OX)/D,r.top+((98+y*26)*S+OY)/D]}", [x, y]); g.touchscreen.tap(*q); g.wait_for_timeout(50)
    # un sort, puis des coups choisis comme l'ordinateur mais joués au doigt
    att = lambda: [g.wait_for_timeout(80) for _ in range(150) if ev("Bataille.enCours&&(Bataille.occupe||(Combat.actif(Bataille.B)||{c:0}).c!==0)")]
    att(); tap('[data-c=sorts]'); g.wait_for_timeout(200); shot('sorts'); tap('[data-v=eclair]'); q = ev("(()=>{const t=Combat.vivants(Bataille.B,1)[0];return [t.x,t.y]})()"); hexa(*q); shot('vise'); hexa(*q); g.wait_for_timeout(200); assert ev("!Bataille.enCours||Bataille.B.sort[0]===1"), 'sort'
    for i in range(40):
        att()
        if not ev('Bataille.enCours&&!Bataille.B.fin'): break
        a = ev("(()=>{const B=Bataille.B,A=Combat.pense(B);if(A.v!==undefined){const t=B.T[A.v];return [A.t,t.x,t.y]}return [A.t,A.x,A.y]})()")
        if a[0] in ('coup', 'tir', 'va'): hexa(a[1], a[2]); (i in (1, 2)) and shot('coup%d' % i); hexa(a[1], a[2])
        elif g.locator('[data-c=attend]').is_enabled(): tap('[data-c=attend]')
        else: tap('[data-c=garde]')
        g.wait_for_timeout(60)
        if i == 6 and ev('Bataille.enCours&&!Bataille.B.fin'): att(); ev('Bataille.enCours&&!Bataille.B.fin') and tap('[data-c=auto]')
    g.wait_for_selector('#voile .fort', timeout=60000); shot('issue')
    for _ in range(12):
        g.wait_for_timeout(200)
        if g.locator('#voile').is_visible(): tap('#voile .fort')
        else: break
    tap('#bas .choisi'); g.wait_for_timeout(200); shot('heros'); tap('[data-x]')
    # plusieurs jours
    ev("localStorage.setItem('bannieres:v1:sansavis','1')")
    for j in range(9):
        tap('[data-m=fin]')
        for _ in range(400):
            g.wait_for_timeout(60)
            if g.locator('#voile').is_visible(): tap('#voile .fort')
            elif not ev('App.occupe'): break
        if not ev('!!App.J'): break
    assert ev('App.J.jour') == 10, ev('App.J&&App.J.jour'); shot('jour10'); g.reload(); g.wait_for_timeout(500); tap('[data-t=reprend]'); g.wait_for_timeout(300); assert ev('App.J.jour') == 10; tap('[data-m=menu]'); g.wait_for_timeout(150); shot('menu'); assert not er, er; print(n, 'terminé', flush=True); b.close()
with sync_playwright() as p:
    for n in (sys.argv[2:] or F): joue(p, n)
