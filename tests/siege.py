"""L'ennemi attaque la ville du joueur, qui défend au doigt. python3 tests/siege.py <dossier>"""
import sys; sys.argv = [sys.argv[0], sys.argv[1], '-']
src = open(__file__.replace('siege', 'e2e')).read().split('def joue')[0]; exec(src)
with sync_playwright() as p:
    for n in ('iphone', 'ipadl', 'iphonel'):
        w, h, d = F[n]; b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); g = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=d, has_touch=True, is_mobile=True, service_workers='block').new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e) + (e.stack or '')[:300])); g.goto('http://127.0.0.1:%d/' % srv.server_address[1]); g.wait_for_timeout(500); g.screenshot(path=f'{S}/{n}_t.jpg', type='jpeg')
        g.evaluate("localStorage.setItem('bannieres:v1:vu','1');localStorage.setItem('bannieres:v1:sansavis','1')"); g.locator('[data-t=neuve]').tap(); g.locator('[data-q="1"]').tap(); g.wait_for_timeout(500)
        g.evaluate("()=>{const J=App.J,v=J.V.find(v=>v.j===0),h=J.H.find(h=>h.j===1);v.bat.rempart=1;v.garn=[{k:'archer',n:30},{k:'homme',n:14},{k:'ange',n:1},null,null,null];h.x=v.x;h.y=v.y+3;h.pm=9999;h.armee=[{k:'squelette',n:190},{k:'vampire',n:22},{k:'liche',n:9},{k:'dragonos',n:2},null,null];J.J[1].vu=J.J[1].vu.map(l=>'1'.repeat(l.length))}")
        g.locator('[data-m=fin]').tap(); g.wait_for_selector('#voile .fort'); g.wait_for_timeout(300); g.screenshot(path=f'{S}/{n}_assaut.jpg', type='jpeg'); g.locator('#voile .fort').tap(); g.wait_for_timeout(300)
        for _ in range(200):
            g.wait_for_timeout(100)
            if g.evaluate("Bataille.enCours&&!Bataille.occupe&&(Combat.actif(Bataille.B)||{}).c===1"): break
        g.wait_for_timeout(300); g.screenshot(path=f'{S}/{n}_siege.jpg', type='jpeg'); g.locator('[data-c=auto]').tap(); g.wait_for_timeout(2500); g.screenshot(path=f'{S}/{n}_siege2.jpg', type='jpeg'); g.wait_for_selector('#voile .fort', timeout=90000); g.screenshot(path=f'{S}/{n}_bilan.jpg', type='jpeg')
        for _ in range(100):
            g.wait_for_timeout(150)
            if g.locator('#voile').is_visible(): g.locator('#voile .fort').first.tap()
            elif not g.evaluate('App.occupe'): break
        assert not er, er; print(n, 'siège terminé', g.evaluate('App.J&&App.J.jour'), flush=True); b.close()
