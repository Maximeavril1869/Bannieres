"""Peint les cartes, l'atlas, les scènes de ville et les champs de bataille. python3 outils/peint.py"""
import json, os, re, sys, zlib
from lieux import *
RAC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); T = 24
BIO = [dict(h=['#3a6a34', '#4e823c', '#639646', '#7bac52', '#98c264'], ch=['#a08050', '#ba9664', '#ceac78', '#deC090', '#ecd4a8']),      # prairie
       dict(h=['#8a9cc4', '#a8b8d6', '#c6d2e6', '#dfe7f1', '#f4f7fb'], ch=['#7a7488', '#948e9e', '#aea8b2', '#c6c0c6', '#dcd8da']),      # neige
       dict(h=['#3a3444', '#4c4450', '#5e545a', '#726664', '#8c7c72'], ch=['#6e5a54', '#88706a', '#a0867a', '#b69c8c', '#ccb4a0']),      # lande
       dict(h=['#6a5a2a', '#847034', '#9c863e', '#b49c4a', '#ccb65e'], ch=['#8a6444', '#a47c56', '#bc946a', '#d0aa7e', '#e2c298'])]      # automne
FEU = [[['#1e3a30', '#30563a', '#467244', '#64924c', '#8cb25c', '#b8d07c'], ['#263a26', '#3c5a30', '#567a3a', '#78994a', '#a0b85e', '#cad484']], [['#24405a', '#3a5a72', '#5a7a90', '#94aec4', '#cad8e8', '#ffffff']] * 2, [['#241c2c', '#382a38', '#503c44', '#6a5250', '#866a5c', '#a4866e']] * 2, [['#4a1e24', '#74302a', '#9c4a2c', '#c06a30', '#dc9440', '#f4c060'], ['#4a3420', '#6e5026', '#98742e', '#be9a3a', '#dcbe50', '#f4e080']]]
MT = [['#2e2a3c', '#46404e', '#625a62', '#80766f', '#a09684', '#c4b8a0'], ['#3a4468', '#566488', '#7a8aac', '#a4b4cc', '#d0dcea', '#ffffff'], ['#1e1826', '#322838', '#4a3c4a', '#66545c', '#84706e', '#a68e84'], ['#38283a', '#543e48', '#745a56', '#947666', '#b49678', '#d4b892']]
def chene(b, s, h=34):
    I = Img(34, 38); F = FEU[b][s % 2]; I.tube([(17, 37, 2.8), (17, 26, 2)], R('#6a4a34')); feuillage(I, [(9, 21, 7, 5.6), (25, 21, 7, 5.6), (17, 14, 10, 8), (17, 23, 8, 5)], F, s, .7); return ourlet(I, .45)
def sapin(b, s):
    I = Img(28, 42); F = pal([['#14302e', '#1f4a3a', '#2f6646', '#468250', '#689e5c', '#98be72'], ['#1c3a4a', '#2f5464', '#4a7484', '#8aa8bc', '#d0deea', '#ffffff'], FEU[2][0], ['#28382a', '#3c5430', '#5a7236', '#7e8e40', '#a4aa50', '#ccc874']][b]); r = np.random.RandomState(s); I.tube([(14, 41, 2.4), (14, 32, 2)], R('#6a4634'))
    for y, w in ((34, 12), (26, 10), (18, 7.6), (11, 5)):
        I.poly([(14 - w * .8, y), (14, y - 12), (14 + w * .8, y), (14, y + 2)], [tuple(F[0]), tuple(F[0]), tuple(F[1])], 0, biseau=0, sep=False); L = []
        for _ in range(int(w * 9)): u = r.uniform(-1, 1); q = r.rand(); L.append((q, .46 - .3 * u + (.5 - q) * (.5 if b != 1 else .8) + r.normal() * .13, u))
        for q, l, u in sorted(L, key=lambda z: -z[0] + z[1] * .4):
            i = int(np.clip(l * 6, 0, 5))
            for j in range(r.randint(2, 5)): a, c = int(14 + u * w * (.2 + .7 * q) + u * j), int(y - 11 + q * 11 + j * .7); (0 <= a < 28 and 0 <= c < 42) and I.px([(a, c)], tuple(F[max(0, i - (j > 2))]))
    return ourlet(I, .45)
def mortbois(s):
    I = Img(30, 36); r = np.random.RandomState(s); C = R('#6a5450', '#1a1228', '#e0c8b0'); I.tube([(15, 35, 3), (14 + r.randint(0, 3), 22, 2), (15, 12, 1.4), (13 + r.randint(0, 5), 3, .7)], C)
    for y, d in ((22, -1), (19, 1), (13, -1), (11, 1)): x = 15 + d * r.randint(7, 13); I.tube([(15, y, 1.5), ((15 + x) / 2, y - 3, 1.1), (x, y - r.randint(5, 10), .6)], C)
    return ourlet(I, .45)
def mont(b, s, w=46, h=38):
    I = Img(w, h); P = MT[b]; r = np.random.RandomState(s); n1 = nuage(h, w, 5, 3, s); n2 = nuage(h, w, 3, 3, s + 1); L = sorted([(w * .28 + r.randint(-3, 4), h * r.uniform(.5, .72), w * .3, h * .93), (w * .74 + r.randint(-3, 4), h * r.uniform(.45, .7), w * .28, h * .95), (w * .5 + r.randint(-5, 6), h * r.uniform(.86, .97), w * .4, h)], key=lambda z: -z[1])
    for cx, ht, ra, ba in L:
        t = 1 - np.abs(I.X - cx) / ra; m = (I.Y > ba - ht * np.clip(t, 0, 1) ** .9 + n1 * 5) & (t > 0) & (I.Y < ba - 1 + n2 * 2); ar = cx + (I.Y - (ba - ht)) * .16 + 4 * np.sin(I.Y * .5 + s) * .6; k = (I.Y - (ba - ht)) / ht; v = np.where(I.X < ar, .74, .32) - .2 * k + n1 * .5 + n2 * .35 - .25 * (np.abs(I.X - ar) < .8); peint(I, m, P, v); ng = m & (k < (.42 if b == 1 else .16) + n1 * .5) & (b in (0, 1)); peint(I, ng, ['#8a9cc4', '#c6d2e6', '#ffffff', '#ffffff'], np.where(I.X < ar, .8, .2) + n2 * .3)
    return ourlet(I, .4)
def douce(m, s, e=2.6, br=.5):      # contour irrégulier d'une zone de cases, agrandie au pixel
    h, w = m.shape; G = cv2.resize(m.astype(np.float32), (w * T, h * T), interpolation=cv2.INTER_NEAREST); G = cv2.GaussianBlur(G, (0, 0), 6); return G + nuage(h * T, w * T, 9, 9, s) * br * .5 + nuage(h * T, w * T, 4, 4, s + 1) * br * .3 > .5
def carte(c):
    h, w = c['h'], c['w']; H, W = h * T, w * T; s = zlib.crc32(c['id'].encode()) % 9999; G = np.array([list(l) for l in c['sol']]); B = np.array([[int(z) for z in l] for l in c['bio']]); F = np.zeros((H, W, 3), np.uint8); t = np.ones((H, W), bool)
    fond = np.zeros((H, W), int); best = np.full((H, W), -1.)
    for b in range(4):
        if not (B == b).any(): continue
        q = cv2.GaussianBlur(cv2.resize((B == b).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST), (0, 0), 9) + nuage(H, W, 11, 11, s + b) * .34 + nuage(H, W, 3, 3, s + 9 + b) * .16; a = q > best; best[a] = q[a]; fond[a] = b
    for b in range(4):
        m = fond == b
        if m.any(): A = np.zeros_like(F); herbe(A, t, BIO[b]['h'], s + b * 7); F[m] = A[m]
    M = np.isin(G, ['^']); T_ = G == 'T'; dur = douce(M, s + 20, br=.8)       # sol de roche et de sous-bois
    for b in range(4): m = dur & (fond == b); m.any() and pose(F, m, MT[b][1:5], np.clip(.45 + nuage(H, W, 6, 6, s) * .7 + nuage(H, W, 3, 3, s + 1) * .3, .01, .99))
    so = douce(T_, s + 22, br=.8) & ~dur; F[so] = (F[so] * np.array([.62, .64, .72])).astype(np.uint8)
    ea = douce(G == '~', s + 24, br=.5)
    if ea.any():
        ri = cv2.dilate(ea.astype(np.uint8), np.ones((5, 5))) > 0; F[ri & ~ea] = (F[ri & ~ea] * .62 + np.array(hx('#8a7050')) * .3).astype(np.uint8); d = cv2.distanceTransform(ea.astype(np.uint8), cv2.DIST_L2, 5); pose(F, ea, ['#1e4a86', '#28589a', '#3468aa', '#447cba', '#5c98cc', '#7eb8dc'], np.clip(.8 - d / 26 + nuage(H, W, 3, 14, s) * .5, .01, .99)); F[ea & (d < 1.6)] = hx('#c8e8f0')
    rm = np.zeros((H, W), np.uint8)       # les routes relient les centres de cases, en biais aussi
    for y in range(h):
        for x in range(w):
            if G[y, x] != ':': continue
            cv2.circle(rm, (x * T + 12, y * T + 12), 8, 1, -1)
            for a, e in ((1, 0), (0, 1), (1, 1), (-1, 1)):
                if 0 <= x + a < w and y + e < h and (G[y + e, x + a] == ':' or any(v['x'] == x + a and v['y'] == y + e for v in c['villes'])): cv2.line(rm, (x * T + 12, y * T + 12), ((x + a) * T + 12, (y + e) * T + 12), 1, 15)
            for v in c['villes']:
                if abs(v['x'] - x) < 2 and abs(v['y'] - y) < 2: cv2.line(rm, (x * T + 12, y * T + 12), (v['x'] * T + 12, v['y'] * T + 12), 1, 15)
    ro = cv2.GaussianBlur(rm.astype(np.float32), (0, 0), 3) + nuage(H, W, 7, 7, s + 26) * .5 + nuage(H, W, 3, 3, s + 27) * .25 > .5
    for b in range(4):
        m = ro & (fond == b) & ~ea
        if m.any(): terre(F, m, BIO[b]['ch'], s + 30); frange(F, m, BIO[b]['h'], s + 31, .7, (2, 4))
    im = Image.fromarray(F).convert('RGBA'); cache = {}; r = np.random.RandomState(s); L = []
    lib = lambda x, y: 0 <= x < w and 0 <= y < h and G[y, x] in '.:~#'
    for y in range(h):
        for x in range(w):
            b = B[y, x]; k = r.randint(5)
            if G[y, x] == '^':
                g, d = x > 0 and G[y, x - 1] == '^', x < w - 1 and G[y, x + 1] == '^'; bas = lib(x, y - 1); wq, hq = (46 if g or d else 34), (30 if bas else 40); key = ('m', b, k, wq, hq); cache.setdefault(key, None) or cache.__setitem__(key, mont(b, k * 7 + 1, wq, hq).image()); q = cache[key]; dx = 0 if (g and d) or not (g or d) else (6 if d else -6); L.append((y * T + T + 1 + r.randint(-1, 2), x * T + 12 + dx + r.randint(-2, 3), q, 0))
            if G[y, x] == 'T':
                for u in range(1 if r.rand() < .5 else 2):
                    ty = ('b' if b == 2 and k < 3 else 's' if (b == 1 or k < 2 or b == 2) else 'c'); key = (ty, b, k); cache.setdefault(key, None) or cache.__setitem__(key, (mortbois(k) if ty == 'b' else sapin(b, k) if ty == 's' else chene(b, k)).image()); q = cache[key]; ech = r.uniform(.72, .82) if lib(x, y - 1) else r.uniform(.82, 1.); L.append((y * T + (23 if u == 0 else 14) + r.randint(-3, 2), x * T + (12 if u == 0 else r.randint(5, 20)) + r.randint(-3, 4), q.resize((int(q.width * ech), int(q.height * ech)), 0) if ech < .95 else q, 1))
    ob = {(o['x'], o['y']) for o in c['objets']}
    for _ in range(h * w // 9):      # petits riens : fleurs, cailloux, souches
        x, y = r.randint(1, w - 1), r.randint(1, h - 1)
        if G[y, x] != '.' or (x, y) in ob: continue
        X, Y = x * T + r.randint(3, 20), y * T + r.randint(6, 22); A = im.load(); b = B[y, x]
        if r.rand() < .6: [(A.__setitem__((min(W - 1, X + a), min(H - 1, Y + e)), hx(['#f0607a', '#f4f0ff', '#ffd050', '#9a8af0'][k % 4]) + (255,))) for a, e in ((0, 0), (4, 2), (2, 5))]
        else: [(A.__setitem__((min(W - 1, X + a), min(H - 1, Y + e)), hx(MT[b][4 - e * 2]) + (255,))) for a in range(4) for e in range(2)]
    from PIL import ImageDraw
    om = np.zeros((H, W), np.float32)
    for y, x, q, a in L: cv2.ellipse(om, (int(x + 4), int(y - 2)), (max(4, q.width // 2 - 2), 5 if a else 6), 0, 0, 360, 1., -1)
    A = np.array(im); by = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]; m = (om > 0) & (by < .8); A[m, :3] = (A[m, :3] * np.array([.62, .64, .74])).astype(np.uint8); im = Image.fromarray(A)
    for y, x, q, _ in sorted(L, key=lambda z: z[0]): im.alpha_composite(q, (max(0, min(W - q.width, x - q.width // 2)), max(0, y - q.height))) if y - q.height >= -20 and q.width < W else None
    im.convert('RGB').quantize(256, method=0, dither=0).save(f'{RAC}/img/carte_{c["id"]}.png', optimize=True); return im
# ------------------------------------------------------------ champ de bataille : 11 x 9 hexagones de 34 x 26
HW, HH = 34, 26; CW, CH = 11 * HW + HW // 2 + 8, 9 * HH + 86
def bataille(n, b):
    W, H = CW + 120, CH + 30; F = np.zeros((H, W, 3), np.uint8); Y, X = np.mgrid[0:H, 0:W].astype(float); hz = 58; t = np.ones((H, W), bool)
    ciel = [['#3f7cc0', '#5c98d0', '#80b4dc', '#a8d0e6', '#d4e6e4'], ['#6a7ab0', '#8a9ac4', '#aab8d6', '#cad4e6', '#eceef4'], ['#241830', '#3c2840', '#5c3c50', '#885a58', '#c08a62'], ['#8a6a9a', '#b0849a', '#d2a294', '#ecc498', '#f8e4b4']][b]
    pose(F, t, ciel, np.clip(Y / hz, .01, .99)); monts(W, H, Y, X, F, hz, MT[b][1:5], b + 3, 34, 1.2)
    r = np.random.RandomState(b); s = b * 11 + 5; A = np.zeros_like(F); herbe(A, t, BIO[b]['h'], s); m = Y > hz - 6 + nuage(H, W, 30, 40, s) * 6; F[m] = A[m]
    d = ((X - W / 2) / (W * .5)) ** 2 + ((Y - 185) / 112) ** 2 + nuage(H, W, 9, 16, s) * .4; ar = d < .72; terre(F, ar, BIO[b]['ch'], s + 3); q = nuage(H, W, 22, 26, s + 5) > .1; m = ar & q; F[m] = A[m]; frange(F, ar & ~q, BIO[b]['h'], s + 6, .8); im = Image.fromarray(F).convert('RGBA')
    x = -8; li = nuage(1, W + 60, 1, 60, b + 2)[0]
    while x < W:
        if li[max(0, x)] > -.22: k = r.randint(5); u = r.rand(); q = (mortbois(k) if b == 2 and u < .5 else sapin(b, k) if (b in (1, 2) or u < .4) else chene(b, k)).image(); q = q.resize((int(q.width * .8), int(q.height * .8)), 0) if u > .7 else q; im.alpha_composite(q, (min(W - q.width, max(0, x)), max(0, hz - q.height + 2 + r.randint(0, 9))))
        x += r.randint(7, 17)
    im.convert('RGB').quantize(200, method=0, dither=0).save(f'{RAC}/img/bat_{n}.png', optimize=True); return im
def obst(b, k): return [lambda: rocher(b), lambda: souche(b), lambda: ruine(b)][k]()
def rocher(b): I = Img(36, 28); n = nuage(28, 36, 4, 3, b); I.poly([(3, 25), (6, 12), (14, 4), (23, 6), (32, 15), (33, 25), (18, 27)], [tuple(c) for c in pal(MT[b])], .1, (-.5, -.2), motif=lambda X, Y: n * 1.4); return ourlet(I, .4)
def souche(b): I = Img(38, 24); C = R('#7a5640'); I.tube([(8, 16, 6), (31, 17, 5.4)], C, motif=lambda T_, Q: .3 * np.sin(Q * 9)); I.ell(33, 17, 3.4, 5, R('#c89a6a')); I.tube([(16, 12, 2), (20, 4, 1)], C); return ourlet(I, .4)
def ruine(b): I = Img(34, 36); K = CAMP['royaume']; m = (I.X > 5) & (I.X < 28) & (I.Y < 34) & (I.Y > 14 + nuage(36, 34, 40, 5, 3) * 26); pierre(I, m, K['mur'], 5, 23, 3); return ourlet(I, .4)
def mur(k):      # segment de rempart : intact, fendu, ruine
    I = Img(36, 62); K = CAMP['royaume']; top = [26, 34, 50][k]; cr = nuage(62, 36, 60, 5, 4 + k) * (0, 12, 9)[k]; m = (I.X >= 4) & (I.X < 32) & (I.Y < 60) & (I.Y > top + cr); pierre(I, m, K['mur'], 4, 28, 5 + k, cyl=False); k == 0 and [I.rect(4 + q * 10, 21, 6, 6, K['mur'][4]) for q in range(3)]; I.rect(4, 58, 28, 2, K['mur'][0]); return ourlet(I, .4)
def porte_(k):
    if k == 2: return mur(2)
    I = Img(44, 74); K = CAMP['royaume']; m = (I.X >= 2) & (I.X < 42) & (I.Y < 72) & (I.Y > 12); pierre(I, m, K['mur'], 2, 40, 9, cyl=False); [I.rect(2 + q * 11, 6, 7, 7, K['mur'][4]) for q in range(4)]; I.rect(9, 30, 26, 42, K['mur'][0]); I.rect(11, 32, 22, 40, '#2a1820'); [I.rect(12 + q * 4, 33, 3, 39, BOIS[3 + q % 2]) for q in range(5)]; [I.rect(11, y, 22, 2, '#7a7a88') for y in (40, 58)]; return ourlet(I, .4)
def reduit(im, e): q = im.resize((round(im.width * e), round(im.height * e)), 1); A = np.array(q); A[..., 3] = (A[..., 3] > 120) * 255; return Image.fromarray(A)
def range_(L, larg=1024):
    L = sorted(L, key=lambda z: -z[1].height); x = y = hh = 0; P = {}
    for n, i in L:
        if x + i.width + 1 > larg: x = 0; y += hh + 1; hh = 0
        P[n] = (x, y, i.width, i.height); x += i.width + 1; hh = max(hh, i.height)
    A = Image.new('RGBA', (larg, y + hh)); [A.paste(i, P[n][:2]) for n, i in L]; return A, P
if __name__ == '__main__':
    J = open(f'{RAC}/js/cartes.js').read(); C = json.loads(J[J.index('const L = ') + 10:J.index('; if (typeof module')]); quoi = sys.argv[1:]
    for c in C: (not quoi or c['id'] in quoi) and carte(c)
    if not quoi or 'atlas' in quoi:
        L = [('c_' + n, reduit(f().image(), .84) if 'dragon' in n else f().image()) for n, f in TOUT.items()]; L += [('p_' + n, reduit(i, min(1, 34 / i.height) if 'dragon' not in n else 46 / i.height)) for n, i in [(n[2:], i) for n, i in L]]
        L += [(f'v_{c}{n}', ville(c, n).image()) for c in CAMP for n in (0, 1)] + [('h_' + c, reduit(cavalcade(c).image(), .62)) for c in CAMP] + [('mine_' + r, mine(r).image()) for r in ('or', 'bois', 'pierre', 'cristal')] + [('dem_' + k, demeure(k).image()) for k in ('loup', 'gobelin', 'elfe', 'ogre', 'golem')] + [('sanct_' + q, sanct(q).image()) for q in 'adps'] + [('fontaine', fontaine().image()), ('tour', tourv().image()), ('ecole', ecole().image()), ('moulin', moulin().image()), ('coffre', coffre().image())] + [('res_' + r, res(r).image()) for r in ('or', 'bois', 'pierre', 'cristal')]
        L += [(f'port{i}', portrait(i).image()) for i in range(14)] + [('a_' + a, arte(a).image()) for a in ('epee', 'hache', 'lame', 'bouclier', 'cuirasse', 'ecaille', 'baton', 'orbe', 'couronne', 'livre', 'bottes', 'bourse', 'coeur')] + [('s_' + s, sort(s).image()) for s in ('fleche', 'hate', 'benit', 'ecu', 'lent', 'soin', 'eclair', 'faible', 'retour', 'boule', 'releve', 'foudre')]
        L += [(f'o{b}{k}', obst(b, k).image()) for b in range(4) for k in range(3)] + [(f'mur{k}', mur(k).image()) for k in range(3)] + [(f'porte{k}', porte_(k).image()) for k in (0, 2)]; BA = {}
        for c in CAMP:
            scene(c).quantize(220, method=0, dither=0).save(f'{RAC}/img/ville_{c}.png', optimize=True)
            for n, (I, x, y) in bats(c).items(): L.append((f'b_{c}_{n}', I.image())); BA[f'{c}_{n}'] = (x, y)
        A, P = range_(L); A.quantize(256, method=2, dither=0).save(f'{RAC}/img/atlas.png', optimize=True); open(f'{RAC}/js/atlas.js', 'w').write('/* Fait par outils/peint.py */\nwindow.Atlas = ' + json.dumps(dict(P=P, B=BA, HW=HW, HH=HH, CW=CW, CH=CH), separators=(',', ':')) + ';\n'); print('atlas', A.size)
        for b, n in enumerate(('prairie', 'neige', 'lande', 'automne')): bataille(n, b)
    os.system('ls -la %s/img | awk \'{print $5,$9}\'' % RAC)
