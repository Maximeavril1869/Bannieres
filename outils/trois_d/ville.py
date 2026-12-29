import sys, time; sys.path.insert(0, '.'); from kit import *
D = len(sys.argv) > 1 and sys.argv[1] == 'fin'; S = neuf(1170, 1300, 44 if D else 14, True, .55); S.render.resolution_percentage = 100 if D else 50
BL, RG = '#33548c', '#a8442c'
def rz(x, y): return -3.4 + 5.5 * math.sin(y * .09 + .6) + 1.2 * math.sin(y * .23) + 7      # axe de la rivière
def H(x, y):
    col = 7.4 * math.exp(-(((x + 3.) / 9.5) ** 2 + ((y - 17) / 8.5) ** 2) ** 1.7); fal = 5.2 * math.exp(-(((x + 13) / 4.4) ** 2 + ((y - 7) / 4.2) ** 2) ** 2); mag = 3.4 * math.exp(-(((x - 12.5) / 4.2) ** 2 + ((y - 15) / 4.) ** 2) ** 2); h = max(col, fal, mag) + .35 * fbm(x, y, 7, 1) + .1 * fbm(x, y, 1.6, 2)
    loin = max(0., (y - 34) / 26); h += min(loin, 1.6) ** 1.2 * (1. + 4.6 * crete(x, y, 30, 3)); d = abs(x - rz(x, y)); r = max(0., 1 - d / 3.1) if y < 40 else 0; h = h * (1 - min(1, r * 1.8)) - 1.7 * min(1, r * 1.6) ** 1.5; return h
rue = [(-1, -12), (-1.4, -6), (-2.2, 0), (-4.6, 4.5), (-3, 8.5), (-.4, 11.5), (-2.6, 14)]; rue2 = [(-2.2, 0), (2, 1.6), (6, 2.2), (10.5, 2.6), (12.4, 7), (12.5, 11)]; rue3 = [(-4.6, 4.5), (-8, 3.4), (-11, 1.5)]
def seg(x, y, L):
    b = 9.
    for (a, c), (d, e) in zip(L[:-1], L[1:]): t = max(0, min(1, ((x - a) * (d - a) + (y - c) * (e - c)) / ((d - a) ** 2 + (e - c) ** 2))); b = min(b, math.hypot(x - a - t * (d - a), y - c - t * (e - c)))
    return b
def ch(x, y): d = min(seg(x, y, rue), seg(x, y, rue2) + .15, seg(x, y, rue3) + .25); p = math.hypot((x + 2.2) / 3.6, y / 2.4); return max(0, min(1, 1.35 - d * .8), min(1, 1.6 - p)) if y < 30 else 0
G = sol(neige=12.5, chemin=('#6a4e36', '#a08258', '#cdb286')); relief(H, -22, 26, -15, 36, .2, G, ch); relief(H, -80, 90, 35.8, 130, 1.1, G); maille([(-60, -20, -.75), (60, -20, -.75), (60, 45, -.75), (-60, 45, -.75)], [(0, 1, 2, 3)], eau())
Z = H; r = random.Random(5)
# --- le château
z = Z(-3, 16); boite(-3, 18.6, z - 1, 7.4, 5, 7, pierre(0), 0, .06); toit2(-3, 18.6, z + 6, 7.4, 5, 3.4, BL, pignon=pierre(0)); [fenetre(-5.4 + k * 1.6, 16.08, z + 2.6, 0, .42, 1.5) for k in range(4)]; [boite(-6.2 + k * 1.6, 15.95, z - 1, .36, .5, 5.6, pierre(0), 0, .05, .12) for k in range(5)]
tour(-7.2, 16.3, z - .5, 1.35, 9.4, BL, 4.2, ((0, .45), (.5, .72)), '#c8303a'); tour(1.2, 16.4, z - .5, 1.3, 8.2, BL, 3.8, ((0, .5), (-.5, .74)), '#c8303a'); tour(-3.2, 20.6, z, 1.9, 13, BL, 5.2, ((0, .7), (.45, .84), (-.45, .56)), '#e0b040')
Q = [(-10.4, 13.6), (-6.6, 10.6), (-4, 9.9), (-1.2, 10.1), (3.2, 11.8), (5.2, 15.6)]; zz = [Z(*q) for q in Q]
for i in (0, 1, 3, 4): mur(Q[i], Q[i + 1], min(zz[i], zz[i + 1]) + .1, 2.7)
for i, (a, b) in enumerate(Q): tour(a, b, zz[i] - .8, .95 if i not in (2, 3) else 1.05, 4.7 if i not in (2, 3) else 5.4, BL if i in (0, 5) else None, 2.4, ((0, .6),), '#c8303a' if i in (2, 3) else None, n=8)
boite(-2.6, 10, min(zz[2:4]) - .8, 2., 1.2, 4.6, pierre(0), .07, .05); boite(-2.6, 9.42, min(zz[2:4]) - .8, 1.35, .2, 3, uni('#1c1410', 1), .07, .02); [boite(-3.15 + k * .22, 9.3, min(zz[2:4]) + .1, .05, .05, 2., fer('#4a4a50'), .07, 0) for k in range(6)]
# --- le bourg
maison(-7.4, 1., Z(-7.4, 1), 4.2, 2.9, 3., RG, .12, graine=1); maison(-6.6, -4.6, Z(-6.6, -4.6), 4.8, 3.2, 3.3, '#8a5a30', .3, graine=2, enduit='#d9b98a'); maison(3.1, 5.6, Z(3.1, 5.6), 3.6, 2.7, 2.9, RG, -.18, graine=3); maison(-8.6, 6.1, Z(-8.6, 6.1), 3., 2.5, 2.7, '#6d7f3e', .1, graine=4); maison(3., -4.4, Z(3, -4.4), 3.6, 2.8, 2.9, '#7d3b34', -.35, graine=6, enduit='#e8dcc4'); maison(12.6, .2, Z(12.6, .2), 4.4, 3, 3., '#8a5a30', -.1, graine=5); maison(13.6, 5.4, Z(13.6, 5.4), 3.2, 2.5, 2.5, RG, -.3, False, graine=8)
# --- la tour des mages
z = Z(12.5, 15); T3 = ('#8a86a0', '#b8b2c6', '#e0dae8'); tour(12.5, 15, z - .5, 1.55, 6, None, 0, ((-.2, .35),), tons=T3); tour(12.5, 15, z + 5.2, 1.2, 5.4, '#6a3aa0', 4.4, ((-.2, .3), (.3, .65)), tons=T3); [fenetre(12.5 + math.sin(a) * 1.2, 15 - math.cos(a) * 1.2, z + 9.1, a, .28, .8, 16., '#a86aff') for a in (-.55, .1, .7)]
for k in range(3): a = k * 2.1 + .5; tourne([(0, -.55), (.24, 0), (0, .55)], cristal('#9a5aff'), 12.5 + math.cos(a) * 2.3, 15 + math.sin(a) * 1.6, z + 13.4 + k * .5, 6, False)
# --- le perchoir des griffons
z = Z(-13, 7); tour(-13, 7, z - .4, 1.5, 6.2, None, 0, ((.2, .5),), None); [poutre((-13 + math.cos(a) * 1.2, 7 + math.sin(a) * 1.2, z + 6), (-13 + math.cos(a) * 1.9, 7 + math.sin(a) * 1.9, z + 8.6), .16, bois('#5a3a22')) for a in np.arange(0, 6.2, .9)]
R = np.random.RandomState(2)
for k in range(70): a = R.uniform(0, 6.28); poutre((-13 + math.cos(a) * 1.5, 7 + math.sin(a) * 1.5, z + 6.5 + R.uniform(0, .5)), (-13 + math.cos(a + .9) * 1.6, 7 + math.sin(a + .9) * 1.6, z + 6.5 + R.uniform(0, .6)), .06, bois('#8a6a42'))
# --- le pont et la place
def pont(y):
    x = rz(0, y)
    for i in range(17): t = i / 16 * 2 - 1; boite(x + t * 3.6, y, -.2 + .95 * math.sqrt(1 - (t * .93) ** 2), .5, 2., .3, pierre(0), 0, .03); [boite(x + t * 3.6, y + s * .95, .05 + .95 * math.sqrt(1 - (t * .93) ** 2), .5, .2, .55, pierre(0), 0, .03) for s in (-1, 1)]
    for s in (-1.4, 1.4): boite(x + s, y, -2.2, .7, 2.1, 2.7, pierre(0), 0, .05)
pont(2.4); z = Z(-2, -.2); tourne([(1.15, -.3), (1.15, .5), (.98, .5), (.98, .3), (0, .3)], pierre(1.15), -2., -.4, z, 28); tourne([(.95, .4), (0, .4)], eau('#2a7a98'), -2., -.4, z, 28); tourne([(.24, .2), (.16, 1.3), (.5, 1.42), (.5, 1.55), (.1, 1.55), (.1, 2), (0, 2.1)], pierre(.3), -2., -.4, z, 20)
def etal(x, y, c, rot):
    z = Z(x, y); [boite(x + a * math.cos(rot) - b * math.sin(rot), y + a * math.sin(rot) + b * math.cos(rot), z - .2, .08, .08, 1.9, bois('#5a3a22')) for a in (-.8, .8) for b in (-.5, .5)]; boite(x, y, z + .65, 1.7, 1, .1, bois('#7a5232'), rot)
    for i in range(7): t = -.86 + i * .286; boite(x + t * math.cos(rot), y + t * math.sin(rot), z + 1.7, .286, 1.35, .06, tissu(c if i % 2 else '#efe6d4'), rot, 0)
    for i in range(14): q = random.Random(i + int(x * 9)); a, b = q.uniform(-.7, .7), q.uniform(-.4, .2); tourne([(0, 0), (.1, .06), (.1, .12), (0, .2)], uni(['#c83a2a', '#e0962a', '#7a9a34', '#d8c04a'][i // 4 % 4], .5), x + a * math.cos(rot), y + a * math.sin(rot) + b, z + .75, 8)
etal(.7, -1.5, '#b8303a', -.4); etal(-4.7, -1.6, '#2f5a9a', .5); etal(1.5, .9, '#c88a2a', -.2)
for i in range(9): x, y = r.uniform(-9, 5), r.uniform(-6, 5); tourne([(.2, 0), (.26, .22), (.26, .4), (.2, .62)], bois('#7a5030'), x, y, Z(x, y), 12) if .2 < ch(x, y) < .8 else None
# --- les remparts du premier plan
z = min(Z(-9, -9.5), Z(5, -9.5)); mur((-20, -7.6), (-9.6, -9.8), z, 2.2); mur((-9.6, -9.8), (-3.4, -10.4), z, 2.2); mur((1.6, -10.4), (7.4, -9.6), z, 2.2); [tour(a, b, z - 1, 1.1, 4.6, BL if c else None, 2.6, ((0, .62),), '#c8303a', n=8) for a, b, c in ((-9.6, -9.8, 1), (-3.4, -10.4, 0), (1.6, -10.4, 0), (7.4, -9.6, 1))]
# --- la nature
P = []; vu = 0; interdit = [(-3, 18, 7), (-7.4, 1, 3), (-6.6, -4.6, 3.3), (3.1, 5.6, 2.6), (-8.6, 6.1, 2.3), (3, -4.4, 2.7), (12.6, .2, 3), (13.6, 5.4, 2.4), (12.5, 15, 2.6), (-13, 7, 2.2)] + [(a, b, 1.8) for a, b in Q]
def libre(x, y, m=0): return all(math.hypot(x - a, y - b) > c + m for a, b, c in interdit) and ch(x, y) < .15 and abs(x - rz(x, y)) > 3.2 and Z(x, y) > -.4
while vu < 210:
    x, y = r.uniform(-21, 25), r.uniform(-8.5, 35)
    if not libre(x, y) or (fbm(x, y, 6, 4) < .02 and r.random() < .86) or -9 < x < 6 and y < 9 and r.random() < .8: vu += .2; continue
    vu += 1; z = Z(x, y); p = abs(Z(x + .3, y) - z) + abs(Z(x, y + .3) - z)
    if p > .45: continue
    e = r.uniform(.7, 1.15); (sapin(x, y, z, e * 1.05, r.choice(['#2c5434', '#3a6238']), r.randint(0, 3)) if y > 14 or r.random() < .45 else arbre(x, y, z, e * .85, r.choice(['#55782a', '#6d8a30', '#47692c']), r.randint(0, 3)))
for _ in range(420): x, y = r.uniform(-60, 75), r.uniform(37, 78); z = Z(x, y); z < 12 and sapin(x, y, z, r.uniform(1., 1.7), '#2c5038', r.randint(0, 3))
for _ in range(26): x, y = r.uniform(-20, 22), r.uniform(-9, 30); libre(x, y, -.6) and rocher(x, y, Z(x, y), r.uniform(.25, .8), r.randint(0, 9), G)
for _ in range(16): y = r.uniform(-12, 24); x = rz(0, y) + r.choice([-1, 1]) * r.uniform(2., 2.9); rocher(x, y, -.7, r.uniform(.2, .55), r.randint(0, 9), G)
for _ in range(9000): x, y = r.uniform(-20, 24), r.uniform(-13, 24); ch(x, y) < .25 and abs(x - rz(x, y)) > 2.3 and P.append((x, y, Z(x, y)))
touffes(P)
camera((-.5, -35, 19.5), (-.2, 9.5, 6.4), 40); soleil(-.95, .62, 4.6, '#ffdcab', .012); ciel('#3f86d8', '#ffe9cc', .95); t = time.time(); rend('/tmp/v3d.png'); print('RENDU', round(time.time() - t))
