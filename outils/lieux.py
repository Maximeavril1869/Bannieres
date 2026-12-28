"""Objets de la carte, villes, cavaliers, portraits, icônes, bâtiments des villes."""
from creatures import *
CAMP = {'royaume': dict(mur=['#6a6478', '#8f889a', '#b0a9b0', '#ccc5c2', '#e2dcd2', '#f4f0e4'], toit=R('#3f63a8', '#12143a', '#b8dcff'), bois=BOIS, verre='#ffd878', dr='#d84a3a', sol='#7a9a5a'), 'necropole': dict(mur=['#2a2440', '#3c3654', '#524a68', '#6a607c', '#847a92', '#a096a8'], toit=R('#4a3a66', '#0e0820', '#a890d8'), bois=R('#4a3a42', '#120a1c', '#a08a90'), verre='#7affa8', dr='#8a5ae0', sol='#4a5a4a')}
def peint(I, m, P, v): I.c[m] = pal(P)[trame(np.clip(v, .01, .99), len(P))][m]; I.a |= m; I.id[m] = 0
def pierre(I, m, P, x0, w, s=1, hr=5, lr=9, cyl=True):      # appareil de pierre, tour ronde ou mur plat
    Y, X = I.Y, I.X; L = (Y // hr).astype(int); o = (L % 2) * (lr // 2); jt = (Y % hr < 1) | ((X + o) % lr < 1); u = (X - x0) / max(1, w); T = np.random.RandomState(s).normal(0, 1, (90, 60))[np.clip(L, 0, 89), np.clip(((X + o) // lr).astype(int), 0, 59)]
    v = (.86 - 1.5 * (u - .3) ** 2 - .12 * u if cyl else .72 - .18 * u) + T * .06 + nuage(I.h, I.w, 3, 3, s) * .22 + nuage(I.h, I.w, 14, 10, s + 1) * .2; peint(I, m & I_(I), P, np.where(jt, v - .3, v))
def I_(I): return np.ones((I.h, I.w), bool)
def fen(I, x, y, c, h=4, w=2): I.rect(x - 1, y - 1, w + 2, h + 2, '#1a1428'); I.rect(x, y, w, h, c); I.rect(x, y, w, 1, '#ffffff')
def drapeau(I, x, y, c, l=9): I.rect(x, y, 1, 12, '#4a3a40'); I.poly([(x + 1, y), (x + 1 + l, y + 2), (x + 1 + l * .6, y + 3.5), (x + 1 + l, y + 6), (x + 1, y + 6)], R(c), .1)
def tour(I, x, y, w, h, K, toit=0, s=1, cren=True, nf=2, dr=0):
    """tour ronde posée en y (bas) ; toit : hauteur du cône"""
    m = (I.X >= x) & (I.X < x + w) & (I.Y >= y - h) & (I.Y < y); pierre(I, m, K['mur'], x, w, s)
    for k in range(nf): fen(I, x + w // 2 - 1, int(y - h + 9 + k * (h - 12) / max(1, nf)), K['verre'])
    m = (I.X >= x - 2) & (I.X < x + w + 2) & (I.Y >= y - h - 3) & (I.Y < y - h + 2); pierre(I, m, K['mur'], x - 2, w + 4, s + 1, 5, 5)
    if toit: C = K['toit']; I.poly([(x - 4, y - h - 1), (x + w / 2, y - h - toit), (x + w + 4, y - h - 1), (x + w / 2, y - h + 2)], C, .1, (-.55, .1), biseau=0, motif=lambda X, Y: -.4 * ((Y % 4) < 1) + .15 * np.sin(X * 2)); I.rect(x + w // 2, y - h - toit - 3, 1, 4, '#e8c060')
    elif cren: [I.rect(x - 2 + k * 4, y - h - 6, 2, 3, K['mur'][4 - (k * 4 > w * .6)]) for k in range((w + 5) // 4)]
    if dr: drapeau(I, x + w // 2, y - h - toit - 13, K['dr'])
def courtine(I, x, y, w, h, K, s=1, porte=True):
    m = (I.X >= x) & (I.X < x + w) & (I.Y >= y - h) & (I.Y < y); pierre(I, m, K['mur'], x, w * 1.6, s, cyl=False); [I.rect(x + k * 5, y - h - 3, 3, 4, K['mur'][4]) for k in range(w // 5 + 1) if x + k * 5 + 3 <= x + w]; I.rect(x, y - h + 1, w, 1, K['mur'][1])
    if porte: c = x + w // 2; I.ell(c, y - 9, 6, 6, [K['mur'][1]] * 3, sep=False); I.rect(c - 6, y - 9, 12, 9, K['mur'][1]); I.ell(c, y - 8, 4.4, 5, ['#140e20'] * 3, sep=False); I.rect(c - 4, y - 8, 9, 8, '#140e20'); [I.rect(c - 3 + k * 3, y - 11, 1, 10, K['bois'][3]) for k in range(3)]; [I.rect(c - 4, y - 9 + k * 3, 9, 1, K['bois'][2]) for k in range(3)]
def batisse(I, x, y, w, h, K, th=12, s=1, chem=True, gothique=False, po=True, ov=3):
    m = (I.X >= x) & (I.X < x + w) & (I.Y >= y - h) & (I.Y < y); pierre(I, m, K['mur'], x, w * 1.5, s, 4, 8, False)
    for a in (0, w - 2, w // 2): I.rect(x + a, y - h, 2, h, K['bois'][2])
    I.rect(x, y - h // 2 - 1, w, 2, K['bois'][3]); C = K['toit']
    I.poly([(x - ov, y - h + 2), (x + (w * .2 if not gothique else w * .42), y - h - th), (x + w - (w * .2 if not gothique else w * .42), y - h - th), (x + w + ov, y - h + 2)], C, .08, (-.35, .12), biseau=.25, motif=lambda X, Y: -.42 * ((Y % 4) < 1) - .3 * (((X + (Y // 4 % 2) * 2) % 5) < 1) + nuage(I.h, I.w, 4, 5, s) * .6)
    if chem: I.rect(x + w * .68, y - h - th - 3, 5, 8, K['mur'][3]); I.rect(x + w * .68, y - h - th - 4, 6, 2, K['mur'][5]); I.rect(x + w * .68 + 3, y - h - th - 2, 2, 7, K['mur'][1])
    n = max(1, w // 13); [fen(I, int(x + 4 + k * (w - 8) / max(1, n - .4)), y - h + 4, K['verre'], 3, 3) for k in range(n)]
    if po: I.rect(x + w // 2 - 3, y - 10, 7, 10, '#1a1020'); I.rect(x + w // 2 - 2, y - 9, 5, 9, K['bois'][3]); I.rect(x + w // 2, y - 9, 1, 9, K['bois'][1])
def ville(camp, niv):
    K = CAMP[camp]; I = Img(84, 98)
    if camp == 'royaume': tour(I, 34, 64, 16, 26 + niv * 4, K, 14, 1, dr=1); tour(I, 18, 68, 10, 20, K, 10, 2, nf=1); tour(I, 56, 68, 10, 22, K, 10, 3, nf=1); batisse(I, 26, 76, 16, 11, K, 8, 4, False); batisse(I, 44, 77, 16, 10, K, 8, 5)
    else: tour(I, 35, 64, 14, 30 + niv * 4, K, 20, 1, dr=1); tour(I, 20, 70, 9, 24, K, 16, 2, nf=1); tour(I, 55, 70, 9, 20, K, 14, 3, nf=1); batisse(I, 26, 77, 15, 12, K, 12, 4, False, True); batisse(I, 45, 77, 15, 11, K, 11, 5, False, True)
    if niv: courtine(I, 14, 92, 56, 14, K, 7); tour(I, 6, 94, 12, 21, K, 0, 8, nf=1); tour(I, 66, 94, 12, 21, K, 0, 9, nf=1)
    else: batisse(I, 10, 90, 18, 11, K, 9, 6, True, camp != 'royaume'); batisse(I, 56, 91, 18, 11, K, 9, 7, True, camp != 'royaume'); [I.rect(30 + k * 4, 87, 2, 6, K['bois'][3 + k % 2]) for k in range(7) if k not in (2, 3, 4)]
    return I.contour(.4)
def cavalcade(camp):
    I = Img(72, 72); x, y = 30, 69; n = camp == 'necropole'; cheval(I, x, y, R('#4a4454', '#0e0a1c', '#b0a8c8') if n else R('#a86a42', '#2c1430', '#ffd8a0'), R('#201a2c') if n else R('#4a2c24'), None, n); I.poly([(x - 10, y - 34), (x + 8, y - 35), (x + 8, y - 27), (x - 10, y - 26)], R('#5a3a8a') if n else ROUGE)
    C = R('#4a3a6a', '#0e0820', '#b8a0f0') if n else BLEU; I.poly([(x - 5, y - 52), (x + 1, y - 53), (x - 4, y - 36), (x - 19, y - 27), (x - 16, y - 40)], C, 0, (-.2, -.2)); I.tube([(x, y - 50, 5.6), (x, y - 36, 5.4)], NOIR if n else FER); I.tube([(x + 1, y - 35, 3.6), (x + 7, y - 27, 3), (x + 5, y - 19, 2.4)], NOIR if n else FER); I.ell(x + 7, y - 17, 3.6, 2, CUIR)
    if n: I.ell(x, y - 58, 6.6, 7, C); crane(I, x + 2, y - 57, 4.6, OS, '#7affa8')
    else: visage(I, x + 1, y - 57, PEAU, 5); I.ell(x, y - 60, 6, 4, R('#8a5a34')); I.rect(x - 5, y - 61, 11, 2, OR[5])
    bras(I, [(x + 2, y - 49), (x + 7, y - 42), (x + 13, y - 43)], C, NOIR if n else PEAU, 2.8); lame(I, x + 12, y - 41, x + 24, y - 60, FER, 1.4); return fin(I, .6)
# ---------------------------------------------------------------- objets de la carte
def res(r):
    I = Img(26, 22); q = np.random.RandomState(4)
    if r == 'or': [I.ell(5 + (k * 7) % 17, 19 - (k // 5) * 3 - (k % 3), 3.2, 2, OR) for k in range(14)]; I.ell(13, 9, 3.2, 2, OR); I.px([(12, 8), (7, 13), (18, 12)], '#ffffff')
    if r == 'bois': [(I.cap(3 + b, 18 - a * 5, 20 + b, 16 - a * 5, 3, 3, BOIS, motif=lambda T, Q: .3 * np.sin(Q * 9)), I.ell(21 + b, 16 - a * 5, 2.4, 2.8, R('#d8b070'))) for a, b in ((0, 0), (0.1, 3), (1, 1), (2, 0))]
    if r == 'pierre': [I.poly([(x, y), (x + 3, y - 6), (x + 9, y - 6), (x + 11, y - 1), (x + 8, y + 2), (x + 1, y + 2)], R('#9a96a0', '#2a2440'), .1, (-.4, -.2)) for x, y in ((1, 18), (13, 18), (7, 12))]
    if r == 'cristal': [I.poly([(x, 20), (x - 3, 20 - h * .6), (x + d, 20 - h), (x + 4, 20 - h * .55), (x + 4, 20)], R(c, '#1a1450', '#ffffff', .7, .8), .1, (-.6, -.2)) for x, h, d, c in ((6, 12, -2, '#c05ad8'), (18, 13, 3, '#5a9ae8'), (12, 19, 0, '#d86ad0'))]
    return I.contour(.4)
def coffre():
    I = Img(26, 22); I.poly([(2, 9), (22, 9), (22, 20), (2, 20)], BOIS, .05, (-.3, -.1), motif=lambda X, Y: -.3 * ((X % 5) < 1)); I.tube([(5, 9, 5), (20, 9, 5)], BOIS, motif=lambda T, Q: -.3 * ((T % 5) < 1)); [I.rect(x, 4, 2, 16, OR[4]) for x in (4, 19)]; I.rect(2, 10, 21, 2, OR[3]); I.rect(10, 9, 5, 6, OR[6]); I.rect(12, 11, 1, 2, '#2a1428'); return I.contour(.4)
def arte(a):
    I = Img(24, 24)
    if a in ('epee', 'lame'): lame(I, 7, 17, 20, 3, FER if a == 'epee' else R('#8a5ae0', '#1a1040', '#ffffff'), 2); I.cap(4, 13, 11, 20, 1.3, 1.3, OR); I.cap(6, 18, 3, 21, 1.4, 1.4, CUIR)
    if a == 'hache': I.cap(5, 21, 17, 4, 1.3, 1.3, BOIS); I.poly([(11, 3), (20, 2), (22, 11), (15, 11)], FER, .1, (-.4, -.2))
    if a == 'bouclier': I.ell(12, 12, 9.6, 10, BOIS, bruit=.1); I.ell(12, 12, 3, 3, FER); [I.px([(int(12 + 8 * np.cos(t)), int(12 + 8 * np.sin(t)))], FER[6]) for t in np.arange(0, 6.2, .8)]
    if a == 'cuirasse': I.tube([(12, 7, 7), (12, 17, 6)], FER); I.ell(4, 7, 3.6, 3.4, FER); I.ell(20, 7, 3.6, 3.4, FER); I.rect(11, 5, 2, 14, OR[4])
    if a == 'ecaille': I.poly([(5, 3), (19, 3), (22, 21), (12, 18), (2, 21)], VERT, .1, (-.4, 0), motif=lambda X, Y: .4 * np.sin(X * 1.7) * np.sin(Y * 1.7))
    if a == 'baton': I.cap(5, 22, 16, 6, 1.4, 1.4, BOIS); I.ell(18, 4, 3.4, 3.4, R('#5ae0a0', '#0a3a4a', '#fff'))
    if a == 'orbe': I.ell(12, 11, 8, 8, R('#3a7ae0', '#0e1450', '#ffffff', .7, .9)); I.poly([(6, 18), (18, 18), (20, 22), (4, 22)], OR, .1)
    if a == 'couronne': I.poly([(3, 8), (7, 13), (12, 4), (17, 13), (21, 8), (19, 19), (5, 19)], OR, .1, (-.4, 0)); [I.px([(x, 16), (x + 1, 16)], c) for x, c in ((7, '#e04050'), (12, '#5ab0ff'), (16, '#e04050'))]
    if a == 'livre': I.poly([(4, 4), (18, 3), (20, 19), (6, 21)], R('#7a3a5a'), .1, (-.3, -.1)); I.poly([(6, 21), (20, 19), (20, 21), (7, 23)], BLANC, .2); I.ell(12, 11, 3, 3, OR)
    if a == 'bottes': [I.tube([(x, 4, 3), (x, 15, 2.8), (x + 5, 19, 2.6)], CUIR) for x in (6, 14)]; [I.rect(x - 3, 5, 6, 2, OR[5]) for x in (6, 14)]
    if a == 'bourse': I.ell(12, 14, 8, 7.4, R('#a06a3a')); I.tube([(9, 6, 2), (12, 7, 2), (15, 5, 2)], R('#a06a3a')); I.rect(8, 7, 8, 2, ROUGE[4]); I.ell(12, 14, 3, 3, OR)
    if a == 'coeur': C = R('#d83a4a', '#3a0a2a', '#ffd0a0'); I.ell(8, 9, 5.6, 5.6, C); I.ell(16, 9, 5.6, 5.6, C); I.poly([(3, 11), (21, 11), (12, 22)], C, .05, (-.3, -.1), biseau=0, sep=False)
    return I.contour(.4)
ROC = R('#8c8478', '#241c38', '#f0e4c8')
def grotte(I, x, y, w, h, C=ROC):
    n = nuage(I.h, I.w, 4, 4, w); I.poly([(x, y), (x + w * .08, y - h * .5), (x + w * .3, y - h * .92), (x + w * .5, y - h), (x + w * .75, y - h * .8), (x + w * .93, y - h * .42), (x + w, y)], C, .1, (-.5, -.15), motif=lambda X, Y: n * 1.6); c = x + w * .5; I.ell(c, y - h * .18, w * .2, h * .36, ['#140e1e'] * 3, clip=lambda X, Y: Y < y); return c
def mine(r):
    I = Img(52, 46)
    if r in ('or', 'cristal', 'pierre'):
        c = grotte(I, 3, 43, 44, 36, ROC if r != 'cristal' else R('#6a5a8a', '#160e30', '#e8d0ff')); [I.cap(c + s * 9, 43, c + s * 8, 26, 1.8, 1.6, BOIS) for s in (-1, 1)]; I.cap(c - 11, 26, c + 11, 25, 2, 2, BOIS)
        if r == 'or': I.poly([(33, 36), (48, 36), (46, 43), (35, 43)], BOIS, .1); [I.ell(36 + k * 3, 35 - k % 2, 2, 1.7, OR) for k in range(4)]; [I.px([(a, b), (a + 1, b)], '#ffd860') for a, b in ((12, 22), (20, 13), (33, 18), (38, 28), (9, 34))]
        if r == 'cristal': [I.poly([(x, y), (x - 2, y - 6), (x + 1, y - 11), (x + 4, y - 5), (x + 3, y)], R(q, '#1a1450', '#fff', .7, .8), .1, (-.6, 0)) for x, y, q in ((8, 28, '#c05ad8'), (36, 24, '#5a9ae8'), (42, 43, '#d86ad0'), (3, 43, '#5a9ae8'))]
        if r == 'pierre': [I.poly([(x, y), (x + 1, y - 6), (x + 8, y - 7), (x + 10, y)], R('#aaa6ac', '#2a2440'), .2, (-.4, 0)) for x, y in ((34, 44), (41, 40), (2, 44))]
    else:
        K = dict(CAMP['royaume'], toit=R('#8a4a34')); batisse(I, 6, 42, 26, 14, K, 11, 3); I.ell(40, 33, 7, 7, FER); I.ell(40, 33, 2, 2, CUIR); [I.px([(int(40 + 7.4 * np.cos(t)), int(33 + 7.4 * np.sin(t)))], '#fff') for t in np.arange(0, 6.3, .5)]; [I.cap(32, 43 - k * 4, 49, 42 - k * 4, 2.2, 2.2, BOIS) for k in range(2)]
    return I.contour(.4)
def demeure(k):
    I = Img(52, 50)
    if k == 'loup': grotte(I, 4, 47, 42, 30); [I.cap(x, 47, x + 5, 46, 1, 1, OS) for x in (8, 36)]; [I.rect(23 + d, 41, 2, 1, '#ffd040') for d in (0, 5)]
    if k == 'gobelin': [(I.poly([(x, 46), (x + w / 2, 46 - h), (x + w, 46)], R(c, '#2a1428'), .1, (-.5, 0), motif=lambda X, Y: -.3 * ((X % 6) < 1)), I.poly([(x + w * .38, 46), (x + w / 2, 46 - h * .55), (x + w * .62, 46)], ['#1a1020'] * 3, biseau=0)) for x, w, h, c in ((2, 24, 24, '#a05a3a'), (24, 26, 30, '#8a7a3a'))]; I.cap(37, 18, 37, 8, 1, 1, BOIS); crane(I, 37, 9, 3.4)
    if k == 'elfe':
        I.tube([(26, 48, 7), (26, 34, 5.4), (24, 22, 4)], BOIS, motif=lambda T, Q: .3 * np.sin(Q * 8)); feuillage(I, [(14, 20, 11, 8), (38, 20, 11, 8), (26, 12, 14, 9)], ['#1f3a34', '#2f5a42', '#47784a', '#6a9a54', '#98bc68', '#c8dc90'], 4); I.rect(23, 38, 6, 10, '#2a1420'); I.rect(24, 39, 4, 9, '#ffd878'); [I.px([(x, y), (x + 1, y)], '#a8fff0') for x, y in ((12, 26), (40, 27), (26, 22), (33, 14))]
    if k == 'ogre': grotte(I, 2, 47, 46, 36, R('#8a6a54', '#241030')); [I.poly([(a, 20 + b), (a + 5, 20 + b), (a + 2 + s * 3, 6 + b)], OS, .1) for a, b, s in ((8, 4, -1), (36, 6, 1))]; I.cap(8, 46, 8, 34, 1.4, 1.4, BOIS); crane(I, 8, 32, 3.6)
    if k == 'golem': K = CAMP['royaume']; batisse(I, 12, 47, 28, 18, dict(K, toit=R('#6a7a7a')), 9, 5); tour(I, 4, 47, 11, 26, dict(K, verre='#6ad0ff'), 0, 6, nf=2); [I.ell(38 + k * 2, 14 - k * 4, 3 + k, 2.4 + k * .6, R('#a8a4b0')) for k in range(3)]
    return I.contour(.4)
def sanct(q):
    c = {'a': '#ff7a4a', 'd': '#6ab0ff', 'p': '#c07aff', 's': '#6affb0'}[q]; I = Img(36, 42); I.ell(18, 37, 15, 4.6, ROC); n = nuage(42, 36, 5, 3, 2); [I.poly([(x, 38), (x + 1, 38 - h), (x + 4, 36 - h), (x + 7, 38 - h * .92), (x + 8, 38)], ROC, .1, (-.5, -.1), motif=lambda X, Y: n * 1.4) for x, h in ((2, 17), (26, 19), (13, 31))]; [I.px([(17 + a, 15 + b)], c) for a, b in ((0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (-1, 2), (1, 2), (-2, 1), (2, 1), (-1, 5), (1, 5), (0, 8), (0, 9))]; return I.contour(.4)
def fontaine():
    I = Img(38, 34); S = R('#b8b0b0', '#2c2848'); W = R('#4a9ad8', '#123468', '#ffffff', .6, .8); I.ell(19, 26, 17, 7, S); I.ell(19, 24, 14, 5, W); I.cap(19, 24, 19, 11, 2.6, 2, S); I.ell(19, 11, 8, 3, S); I.ell(19, 10, 6, 2, W); [I.tube([(19 + s * 6, 11, 1), (19 + s * 9, 16, 1), (19 + s * 10, 23, 1)], W) for s in (-1, 1)]; I.tube([(19, 9, 1.4), (19, 3, 1)], W); return I.contour(.4)
def tourv(): I = Img(34, 58); K = dict(CAMP['royaume'], toit=R('#a8523a')); tour(I, 9, 56, 15, 38, K, 13, 3, nf=3); return I.contour(.4)
def ecole(): I = Img(52, 48); K = dict(CAMP['royaume'], toit=R('#5a7a5a', '#142030', '#e8f0b0')); batisse(I, 6, 45, 38, 15, K, 12, 5); tour(I, 18, 34, 12, 14, K, 10, 6, nf=1); return I.contour(.4)
def moulin():
    I = Img(46, 54); K = dict(CAMP['royaume'], toit=R('#8a5a34')); tour(I, 14, 52, 17, 26, K, 11, 4, nf=1)
    for t in (.5, 2.07, 3.64, 5.21): a, b = np.cos(t), np.sin(t); I.poly([(22 + a * 4 - b * 1, 22 + b * 4 + a * 1), (22 + a * 21 - b * 1, 22 + b * 21 + a * 1), (22 + a * 21 + b * -7, 22 + b * 21 + a * 7), (22 + a * 6 + b * -7, 22 + b * 6 + a * 7)], BLANC, .1, motif=lambda X, Y: -.3 * (((X + Y) % 4) < 1)); I.cap(22, 22, 22 + a * 21, 22 + b * 21, 1, .8, BOIS)
    I.ell(22, 22, 2.4, 2.4, CUIR); return I.contour(.4)
# ---------------------------------------------------------------- portraits
CH = dict(roux='#b0522c', brun='#4a2e24', blond='#d8b050', noir='#2a2434', gris='#a8a4b0', blanc='#e8e4ec')
PORT = [('blond', 'long', 0, 'diademe'), ('brun', 'court', 1, 'casque'), ('roux', 'long', 0, 'capuche'), ('gris', 'court', 2, ''), ('noir', 'chignon', 0, 'voile'), ('brun', 'court', 0, 'plume'), ('blanc', 'long', 0, 'diademe'), ('noir', 'long', 0, 'corne'), ('gris', 'court', 2, 'casque'), ('blanc', 'long', 0, 'diademe'), ('roux', 'court', 1, 'capuche'), ('noir', 'court', 0, ''), ('gris', 'chignon', 0, 'voile'), ('blanc', 'court', 2, 'capuche')]
def portrait(i):
    ch, co, ba, te = PORT[i]; n = i > 6; I = Img(48, 48); r = np.random.RandomState(i); v = np.clip(.5 + (I.X - I.Y) / 90 + nuage(48, 48, 14, 14, i) * .7, 0, .99); I.c[:] = pal(['#241a3c', '#34264e', '#463462', '#5c467a'] if n else ['#1c3a5a', '#2a5274', '#3c6c8c', '#5688a0'])[trame(v, 4)]; I.a[:] = True
    P = R('#cfc4d4', '#3a2c5c', '#ffffff') if n else R(['#e0a880', '#c88a60', '#eab890'][i % 3], '#5b2438', '#fff0d0'); H = R(CH[ch]); C = R('#54407c', '#120a2a', '#c0a8f0') if n else (BLEU if i % 2 else ROUGE); fem = i in (0, 2, 4, 6, 7, 9, 12)
    if co == 'long': I.tube([(15, 18, 7), (12, 32, 6), (13, 44, 5)], H); I.tube([(33, 18, 7), (36, 32, 6), (35, 44, 5)], H)
    if te in ('capuche', 'voile'): I.ell(24, 21, 16, 18, C)
    I.ell(24, 48, 20, 11, C if te != 'casque' else FER); I.cap(24, 32, 24, 40, 5, 5.4, P, amb=-.2); I.poly([(16, 39), (24, 46), (32, 39), (30, 48), (18, 48)], OR if not n else FER, .1)
    I.ell(24, 22, 10.4, 11.4, P); I.tube([(24, 26, 8), (24, 32, 4.6 if fem else 6)], P, sep=False); I.ell(13.6, 23, 2, 3, P); I.ell(34.4, 23, 2, 3, P)
    for s in (-1, 1): x = 24 + s * 5; I.rect(x - 2, 21, 4, 3, '#f8f4f4'); I.rect(x - 1, 21, 2, 3, '#7affa8' if n and i % 2 else ['#3a6a9a', '#4a7a4a', '#6a4a2a'][i % 3]); I.rect(x, 22, 1, 1, '#120a18'); I.rect(x - 2, 20, 5, 1, H[1]); I.rect(x - 3 + (s > 0), 17 if fem else 18, 5, 1, H[2])
    I.trait(24, 22, 23, 27, P[2]); I.rect(23, 28, 3, 1, P[2]); I.rect(21, 31, 7, 1, '#a83a4a' if fem else P[1]); fem and I.rect(22, 32, 5, 1, '#d8606a')
    if ba: I.tube([(15, 26, 2.6), (17, 34, 4), (24, 37 + ba * 2, 4.4 + ba), (31, 34, 4), (33, 26, 2.6)], H); I.rect(20, 32, 8, 1, '#5a2a34')
    if te != 'casque': I.ell(24, 13.5, 11.6, 7, H, clip=lambda X, Y: Y < 17 + np.abs(X - 22) * .25); I.tube([(14, 14, 3.4), (13.4, 22, 2.2)], H); I.tube([(34, 14, 3.4), (34.6, 22, 2.2)], H)
    if co == 'chignon': I.ell(24, 4, 5, 4, H)
    I.remue(fibres(I, .9, 9, 1.3, i), [H]); I.remue(fibres(I, .6, 9, 2, i + 3), [C])
    if te == 'casque': I.ell(24, 14, 12.6, 11, FER, clip=lambda X, Y: Y < 18); I.rect(12, 17, 25, 2, OR[4]); I.rect(23, 15, 3, 11, FER[5]); I.rect(25, 15, 1, 11, FER[2])
    if te == 'diademe': I.rect(13, 13, 23, 2, OR[5] if not n else FER[6]); I.poly([(21, 14), (24, 7), (27, 14)], OR if not n else FER, .2); I.rect(23, 11, 2, 3, '#e04060' if not n else '#7affa8')
    if te in ('capuche', 'voile'): I.tube([(10, 34, 4), (9, 20, 4), (15, 8, 4), (24, 4.6, 4), (33, 8, 4), (39, 20, 4), (38, 34, 4)], C)
    if te == 'plume': I.ell(24, 10, 15, 4.4, C); I.ell(24, 7, 10, 6, C); I.tube([(34, 9, 2.4), (42, 4, 2.6), (47, 8, 1)], BLANC)
    if te == 'corne': [I.tube([(24 + s * 9, 10, 3), (24 + s * 15, 6, 2.2), (24 + s * 14, 0, 1)], OS) for s in (-1, 1)]
    for k in range(48): I.rect(k, 0, 1, 1, '#8a6a34'); I.rect(k, 47, 1, 1, '#4a3420'); I.rect(0, k, 1, 1, '#8a6a34'); I.rect(47, k, 1, 1, '#4a3420')
    return I
def sort(s):
    I = Img(24, 24); F = R('#ff8a30', '#8a1a20', '#ffffc0', .7, .9); E = R('#8ad0ff', '#1a2a7a', '#ffffff', .7, .9); G = R('#ffe08a', '#8a5a20', '#ffffff'); V = R('#a06ae0', '#1a0a3a', '#ffffff')
    if s == 'fleche': I.tube([(3, 21, 1), (12, 12, 3), (17, 7, 4.4)], F)
    if s == 'boule': I.ell(13, 12, 8, 8, F); I.ell(14, 11, 4, 4, G, sep=False); I.tube([(5, 20, 1), (8, 16, 3)], F)
    if s in ('eclair', 'foudre'): I.poly([(14, 1), (5, 13), (11, 13), (8, 23), (19, 9), (13, 9), (18, 1)], E if s == 'eclair' else G, .2, (-.3, 0)); s == 'foudre' and [I.ell(4 + k * 8, 3, 4, 2.6, R('#6a6a8a')) for k in range(3)]
    if s == 'hate': [I.poly([(3 + k * 7, 4), (11 + k * 7, 12), (3 + k * 7, 20), (6 + k * 7, 12)], G, .2) for k in range(2)]
    if s == 'lent': I.ell(12, 12, 9, 9, V); I.ell(12, 12, 7, 7, BLANC); I.rect(12, 7, 1, 6, '#2a1a3a'); I.rect(12, 12, 4, 1, '#2a1a3a')
    if s == 'benit': [I.cap(12, 12, 12 + np.cos(t) * 10, 12 + np.sin(t) * 10, 1.6, .5, G) for t in np.arange(0, 6.2, .785)]; I.ell(12, 12, 4, 4, G)
    if s == 'ecu': I.poly([(4, 3), (20, 3), (20, 12), (12, 22), (4, 12)], E, .1, (-.4, -.1)); I.rect(11, 5, 2, 12, '#ffffff'); I.rect(7, 8, 10, 2, '#ffffff')
    if s == 'soin': I.rect(9, 3, 6, 18, '#6ae08a'); I.rect(3, 9, 18, 6, '#6ae08a'); I.rect(9, 3, 2, 18, '#c8ffd0'); I.rect(3, 9, 18, 2, '#c8ffd0')
    if s == 'faible': I.poly([(8, 2), (16, 2), (16, 11), (21, 11), (12, 22), (3, 11), (8, 11)], V, .1, (-.4, 0))
    if s == 'retour': I.poly([(3, 12), (12, 3), (21, 12)], ROUGE, .1); I.rect(6, 12, 12, 9, '#e8dcc0'); I.rect(10, 15, 4, 6, '#5a3424')
    if s == 'releve': crane(I, 11, 10, 7, OS, '#7affa8'); [I.cap(6 + k * 6, 22, 6 + k * 6, 19, 1, .6, R('#6ae08a')) for k in range(3)]
    return I.contour(.4)
# ---------------------------------------------------------------- bâtiments d'une ville : (dessin, x, y du pied)
def bats(camp):
    K = CAMP[camp]; g = camp == 'necropole'; O = {}
    def B(n, w, h, x, y, f): I = Img(w, h); f(I); O[n] = (I.contour(.4), x, y)
    KR = dict(K, toit=R('#a8483a')) if not g else K; KV = dict(K, toit=R('#4f7a4a', '#12283a', '#e0f0a0')) if not g else dict(K, toit=R('#3a5a5a', '#081820', '#a0e0c0')); KO = dict(K, toit=R('#c08a3a')) if not g else dict(K, toit=R('#6a3450', '#180820', '#e0a0c0'))
    B('hotel1', 64, 60, 174, 122, lambda I: (batisse(I, 8, 58, 46, 22, KR, 18, 1, gothique=g), fen(I, 29, 26, K['verre'])))
    B('hotel2', 74, 84, 174, 122, lambda I: (tour(I, 29, 58, 14, 34, KR, 18, 2, dr=1), batisse(I, 6, 82, 60, 26, KR, 20, 1, gothique=g)))
    B('hotel3', 96, 112, 174, 122, lambda I: (tour(I, 38, 74, 18, 44, KR, 26, 2, dr=1), tour(I, 8, 108, 14, 54, KR, 22, 3), tour(I, 72, 108, 14, 54, KR, 22, 4), batisse(I, 18, 110, 58, 34, KR, 20, 1, gothique=g)))
    B('taverne', 48, 44, 92, 190, lambda I: (batisse(I, 6, 42, 32, 16, KO, 13, 5, gothique=g), I.rect(39, 22, 7, 1, K['bois'][3]), I.rect(40, 24, 6, 6, OR[4]), I.rect(42, 26, 2, 3, '#7a3a24')))
    def marche(I): [(I.rect(x + 1, 22, 1, 14, K['bois'][3]), I.rect(x + 16, 22, 1, 14, K['bois'][3]), I.rect(x, 29, 18, 7, K['bois'][4]), [I.rect(x + k * 3, 17, 3, 6, c if k % 2 else '#f0e8dc') for k in range(6)], [I.ell(x + 3 + k * 4, 28, 1.8, 1.6, R(q)) for k, q in enumerate(('#e0a030', '#c04a3a', '#7aa040', '#8a5ae0'))]) for x, c in ((2, '#c84a3a' if not g else '#6a3a8a'), (23, '#3a6ab0' if not g else '#3a7a6a'))]
    B('marche', 44, 38, 258, 186, marche)
    B('rempart', 344, 40, 174, 236, lambda I: (courtine(I, 6, 38, 332, 20, K, 3), [tour(I, x, 39, 20, 29, K, 0, x, nf=1) for x in (0, 90, 142, 186, 236, 324)]))
    B('citadelle', 348, 62, 174, 236, lambda I: (courtine(I, 6, 60, 336, 27, K, 3), [tour(I, x, 61, 22, 38, K, 16 if x in (0, 326) or g else 0, x, nf=2, dr=x in (140, 188)) for x in (0, 88, 140, 188, 238, 326)]))
    for q in (1, 2, 3): B('mage%d' % q, 40, 46 + q * 28, 300, 128, lambda I, q=q: (tour(I, 10, 44 + q * 28, 19, 10 + q * 26, dict(K, verre='#c08aff', toit=R('#7a4ab0', '#180a3a', '#f0c0ff')), 20, 9, nf=q + 1), [I.ell(19 + a * (10 - k), 40 + q * 28 - k * 22, 2, 2, R('#d0a0ff', '#4a2a8a', '#fff')) for k in range(q) for a in (-1, 1)]))
    if not g:
        B('d1', 52, 36, 40, 214, lambda I: (batisse(I, 6, 34, 38, 13, K, 11, 11), drapeau(I, 22, 1, '#d84a3a')))
        B('d2', 54, 38, 150, 176, lambda I: (batisse(I, 4, 36, 24, 13, KV, 11, 12), [(I.cap(x, 36, x, 24, 1, 1, BOIS), I.ell(x, 20, 6, 6, BLANC), I.ell(x, 20, 4, 4, ROUGE, sep=False), I.ell(x, 20, 1.6, 1.6, OR, sep=False)) for x in (37, 48)]))
        def gr(I): tour(I, 14, 84, 20, 54, K, 0, 13, nf=2); [I.tube([(8 + k * 5, 26, 2), (14 + k * 5, 24, 2)], BOIS) for k in range(6)]; q = griffon().image().resize((42, 37), 1); A = np.array(q); m = A[..., 3] > 130; I.c[0:37, 4:46][m] = A[..., :3][m]; I.a[0:37, 4:46] |= m
        B('d3', 50, 86, 62, 116, gr)
        B('d4', 66, 50, 216, 160, lambda I: (batisse(I, 8, 48, 48, 20, KR, 15, 14), [drapeau(I, x, 2, c) for x, c in ((12, '#3a62ae'), (48, '#d84a3a'))]))
        B('d5', 78, 40, 300, 214, lambda I: (batisse(I, 6, 38, 40, 16, KO, 12, 15), [I.cap(48 + k * 7, 38, 48 + k * 7, 28, 1, 1, BOIS) for k in range(4)], I.cap(47, 31, 72, 31, .9, .9, BOIS), I.cap(47, 35, 72, 35, .9, .9, BOIS)))
        def port(I): [I.ell(35 + (k * 13) % 50 - 8, 78 + (k * 5) % 9, 11, 6, BLANC, sep=False) for k in range(8)]; [I.tube([(x, 78, 4), (x, 34, 3.6)], BLANC, motif=lambda T, Q: .2 * np.sin(Q * 8)) for x in (18, 54)]; I.ell(36, 40, 16, 26, G_, clip=lambda X, Y: Y < 78); I.rect(20, 40, 33, 36, '#fff4c0'); I.rect(26, 34, 21, 42, '#ffffff'); I.tube([(18, 32, 4.6), (22, 18, 4.6), (36, 10, 5), (50, 18, 4.6), (54, 32, 4.6)], OR); [I.cap(36, 6, 36 + np.cos(t) * 12, 6 + np.sin(t) * 9, 1.6, .5, OR) for t in (-2.6, -2.1, -1.57, -1, -.5)]
        G_ = R('#ffe8a0', '#e0a040', '#ffffff'); B('d6', 72, 88, 118, 78, port)
    else:
        B('d1', 52, 34, 40, 214, lambda I: (grotte(I, 4, 32, 42, 22, OS), [crane(I, 10 + k * 8, 27 - (k % 2) * 9, 3.4) for k in range(5)]))
        def cim(I): [(I.poly([(x, 36), (x, 25), (x + 2, 22), (x + 6, 22), (x + 8, 25), (x + 8, 36)], R('#8a849a', '#1a1430'), .1, (-.4, 0)), I.rect(x + 3, 26, 2, 6, '#2a2440'), I.rect(x + 2, 28, 4, 1, '#2a2440')) for x in (4, 18, 34, 46)]; I.tube([(29, 36, 2.4), (29, 18, 1.8), (22, 8, 1)], BOIS); I.tube([(29, 20, 1.4), (38, 10, .8)], BOIS); I.tube([(26, 14, 1), (18, 14, .6)], BOIS)
        B('d2', 58, 38, 150, 176, cim)
        B('d3', 50, 64, 62, 116, lambda I: (batisse(I, 8, 62, 32, 24, KV, 20, 13, False, True), I.ell(24, 20, 5, 5, R('#a0f0ff', '#2a5a7a', '#fff'))))
        B('d4', 70, 66, 216, 160, lambda I: (tour(I, 8, 64, 13, 36, KO, 18, 14), batisse(I, 20, 64, 40, 26, KO, 20, 15, True, True)))
        B('d5', 68, 60, 300, 214, lambda I: (batisse(I, 8, 58, 48, 24, KV, 16, 16, False, False), [I.tube([(x, 58, 3), (x, 36, 3)], OS) for x in (12, 24, 38, 50)], I.ell(32, 22, 5, 5, R('#5affa0', '#0a4a4a', '#fff'))))
        def fos(I): I.ell(50, 66, 42, 14, ROC); I.ell(50, 64, 35, 10, ['#080410', '#140a20', '#241434']); q = dragonos().image().crop((60, 0, 124, 62)); A = np.array(q); m = A[..., 3] > 130; I.c[4:66, 22:86][m] = A[..., :3][m]; I.a[4:66, 22:86] |= m; I.ell(50, 71, 38, 9, ROC, clip=lambda X, Y: Y > 69)
        B('d6', 100, 84, 112, 112, fos)
    return O
def monts(W, H, Y, X, F, base, cols, s, amp, n):
    r = np.random.RandomState(s); x1 = np.arange(W); c = base - sum(amp / (k + 1) * np.abs(((x1 * .011 * (k + 1) * n + r.rand() * 7) % 2) - 1) for k in range(3)) + nuage(1, W, 1, 5, s)[0] * 7; pe = np.sign(np.gradient(cv2.GaussianBlur(c[None].astype(np.float32), (0, 0), 4)[0]))[None] * -.18; m = Y > c[None]; ar = nuage(H, W, 24, 5, s + 1); F[m] = pal(cols)[trame(np.clip(.5 + pe + ar + nuage(H, W, 4, 4, s + 2) * .4, .01, .99), len(cols))][m]
def scene(camp):
    W, H = 348, 240; F = np.zeros((H, W, 3), np.uint8); Y, X = np.mgrid[0:H, 0:W].astype(float); g = camp == 'necropole'; t = np.ones((H, W), bool)
    pose(F, t, ['#141030', '#241a48', '#3a2860', '#583a74', '#7a5080', '#a86a80'] if g else ['#4a86c8', '#649ad4', '#82b2de', '#a4cae6', '#c8e0ea', '#f0ecd8'], np.clip(Y / 100, .01, .99)); r = np.random.RandomState(3)
    if g: [F.__setitem__((r.randint(0, 60), r.randint(0, W)), 255) for _ in range(60)]; d = np.hypot(X - 268, Y - 34); F[d < 17] = hx('#f0e8c0'); F[(np.hypot(X - 262, Y - 30) < 4) | (np.hypot(X - 273, Y - 40) < 3)] = hx('#d0c49a')
    monts(W, H, Y, X, F, 92, ['#2c2450', '#3c3064', '#50407a', '#6a5690'] if g else ['#5a78a0', '#7090b4', '#8aa8c4', '#b0c6d6'], 5, 44, 1); monts(W, H, Y, X, F, 112, ['#1e1a3c', '#2c264e', '#3c3460', '#4e4472'] if g else ['#3f6a5a', '#507e62', '#66946a', '#84ac78'], 9, 26, 1.7)
    HB = ['#1c2834', '#28383e', '#364a48', '#465c50', '#5c725c'] if g else ['#3f7038', '#548640', '#699a4a', '#80b056', '#9cc668']; m = Y > 104 + nuage(H, W, 40, 60, 8) * 14; H2 = np.zeros_like(F); herbe(H2, t, HB, 4); F[m] = H2[m]
    ch = (np.abs(X - 174 - 26 * np.sin((Y - 110) / 34)) < 5 + (Y - 110) / 14) & (Y > 118) | (np.hypot((X - 174) / 88, (Y - 168) / 16) < 1); ch = cv2.GaussianBlur(ch.astype(np.float32), (0, 0), 3) + nuage(H, W, 5, 5, 3) * .3 > .5; terre(F, ch, ['#4a4250', '#5c525c', '#70646a', '#867878', '#9c8e8a'] if g else ['#a88454', '#c29c6a', '#d6b27e', '#e4c594', '#f0d8ac'], 5); frange(F, ch, HB, 6, .8); return Image.fromarray(F)
if __name__ == '__main__':
    L = [ville(c, n) for c in CAMP for n in (0, 1)] + [cavalcade(c) for c in CAMP] + [mine(r) for r in ('or', 'bois', 'pierre', 'cristal')] + [demeure(k) for k in ('loup', 'gobelin', 'elfe', 'ogre', 'golem')] + [sanct(q) for q in 'adps'] + [fontaine(), tourv(), ecole(), moulin(), coffre()] + [res(r) for r in ('or', 'bois', 'pierre', 'cristal')]; planche([i.image() for i in L], 10, 2, '#6a8a5a').save('/tmp/l1.png')
    planche([portrait(i).image() for i in range(14)] + [arte(a).image() for a in ('epee', 'hache', 'lame', 'bouclier', 'cuirasse', 'ecaille', 'baton', 'orbe', 'couronne', 'livre', 'bottes', 'bourse', 'coeur')] + [sort(s).image() for s in ('fleche', 'hate', 'benit', 'ecu', 'lent', 'soin', 'eclair', 'faible', 'retour', 'boule', 'releve', 'foudre')], 14, 2, '#3a3040').save('/tmp/l2.png')
    o = Image.new('RGB', (700, 480))
    for i, c in enumerate(CAMP):
        b = bats(c)
        for j, S in enumerate((('hotel1', 'd1', 'd2', 'taverne'), ('hotel3', 'd6', 'mage3', 'd3', 'd4', 'd2', 'taverne', 'marche', 'd1', 'd5', 'citadelle'))):
            s = scene(c)
            for n in S: I, x, y = b[n]; q = I.image(); s.paste(q, (x - q.width // 2, y - q.height), q)
            o.paste(s, (j * 350, i * 240))
    o.resize((1400, 960), 0).save('/tmp/l3.png')
