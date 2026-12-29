import sys, time; sys.path.insert(0, '.'); from kit import *
D = len(sys.argv) > 1 and sys.argv[1] == 'fin'; S = neuf(1170, 1500, 44 if D else 14, True, .5); S.render.resolution_percentage = 100 if D else 50; r = random.Random(3)
# une case = 2 m ; vue plongeante
route = [(-1.5, 1.6), (-1, -1.5), (1.5, -4), (3.2, -7), (3, -10), (5.5, -14)]; r2 = [(-1, -1.5), (-4.5, -3.2), (-8, -3.4), (-13, -5)]
def seg(x, y, L):
    b = 9.
    for (a, c), (d, e) in zip(L[:-1], L[1:]): t = max(0, min(1, ((x - a) * (d - a) + (y - c) * (e - c)) / ((d - a) ** 2 + (e - c) ** 2))); b = min(b, math.hypot(x - a - t * (d - a), y - c - t * (e - c)))
    return b
def lac(x, y): return math.hypot((x + 7.6) / 4.2, (y + 10.6) / 2.9) + .16 * fbm(x, y, 2.4, 6)
def mont(x, y): return max(0, min(1, (x - 5.2 + .6 * (y - 4) * .3 + 1.1 * fbm(x, y, 3, 8)) / 3.2)) * max(0, min(1, (y + 3.4) / 3.)) + max(0, min(1, (y - 9.5 + .8 * fbm(x, y, 3, 9)) / 2.6)) 
def H(x, y): h = .22 * fbm(x, y, 5, 1) + .06 * fbm(x, y, 1.1, 2); m = min(1., mont(x, y)); h += m * (1.1 + 1.75 * crete(x, y, 4.6, 5)) if m else 0; l = lac(x, y); return h - max(0, min(1, (1.25 - l) * 2.2)) * 1.1
def ch(x, y): return max(0, min(1, 1.25 - min(seg(x, y, route), seg(x, y, r2) + .12) * 1.05))
G = sol(neige=4.9, chemin=('#6a4e36', '#a58660', '#d4b98c')); relief(H, -13, 14, -17, 16, .13, G, ch); maille([(-13, -16, -.42), (-1, -16, -.42), (-1, -5, -.42), (-13, -5, -.42)], [(0, 1, 2, 3)], eau()); Z = H; BL = '#33548c'
# le château, en réduction
def chateau(X, Y, e=.36):
    n0 = len(bpy.context.scene.collection.objects); av = set(bpy.context.scene.collection.objects); boite(0, 3.2, 0, 6, 4, 6.4, pierre(0), 0, .06); toit2(0, 3.2, 6.4, 6, 4, 2.8, BL, pignon=pierre(0)); [fenetre(-1.8 + k * 1.2, 1.18, 3, 0, .36, 1.3) for k in range(4)]; tour(-3.6, 1.6, 0, 1.2, 8.6, BL, 3.8, ((0, .5), (.3, .75)), '#c8303a'); tour(3.6, 1.6, 0, 1.2, 7.6, BL, 3.6, ((0, .5),), '#c8303a'); tour(.2, 5, 0, 1.6, 11.5, BL, 4.6, ((0, .72), (.5, .85)), '#c8303a')
    Q = [(-6.4, 1.4), (-4.4, -2.6), (-1.3, -3.4), (1.3, -3.4), (4.4, -2.6), (6.4, 1.4)]; [mur(Q[i], Q[i + 1], 0, 2.6) for i in (0, 1, 3, 4)]; [tour(a, b, 0, .95, 4.4 if i not in (2, 3) else 5, BL if i in (0, 1, 4, 5) else None, 2.2, ((0, .6),), n=8) for i, (a, b) in enumerate(Q)]; boite(0, -3.4, 0, 1.4, 1, 4.2, pierre(0), 0, .05); boite(0, -3.92, 0, 1.15, .16, 2.7, bois('#4a2c1a'))
    maison(-3.4, -6.2, 0, 3.4, 2.4, 2.6, '#a8442c', .2, graine=1); maison(3.9, -6., 0, 3.2, 2.4, 2.6, '#8a5a30', -.25, graine=3); grp(av, X, Y, Z(X, Y) - .05, e)
def grp(av, X, Y, z, e, rot=0):
    p = lien(bpy.data.objects.new('g', None))
    for o in list(bpy.context.scene.collection.objects):
        if o not in av and o is not p: o.parent = p
    p.location = (X, Y, z); p.scale = (e, e, e); p.rotation_euler = (0, 0, rot); return p
def fait(f, X, Y, e=1., rot=0): av = set(bpy.context.scene.collection.objects); f(); return grp(av, X, Y, Z(X, Y), e, rot)
chateau(-1.6, 4.4)
def tasor():
    R = np.random.RandomState(1)
    for k in range(190): a = R.uniform(0, 6.28); d = R.rand() ** .6 * .82; o = tourne([(.13, 0), (.13, .035), (0, .035)], orm(), math.cos(a) * d, math.sin(a) * d, max(.0, .52 * (1 - d / .85)) + R.uniform(-.03, .05), 14, False); o.rotation_euler = (R.normal() * .35, R.normal() * .35, 0)
    [tourne([(.0, 0), (.09, .06), (0, .13)], cristal(c), x, y, .42, 6, False) for x, y, c in ((-.2, -.3, '#e02a4a'), (.32, -.22, '#2a8ae0'))]
def rondins():
    for i, (y, z) in enumerate(((-.42, 0), (0, 0), (.42, 0), (-.21, .36), (.21, .36), (0, .72))): o = tourne([(0, -.95), (.2, -.95), (.21, .95), (0, .95)], bois('#7a5030', 1.5), (i % 2) * .08, y, z + .2, 16); o.rotation_euler = (0, PI / 2, 0); [tourne([(.165, 0), (0, .004)], uni('#d8ac70', .8), 0, 0, 0, 16)] and None; q = tourne([(0, 0), (.17, 0), (.17, .02), (0, .02)], uni('#d9ae74', .85), (i % 2) * .08 + .95, y, z + .2, 16); q.rotation_euler = (0, PI / 2, 0); q = tourne([(0, 0), (.17, 0), (.17, .02), (0, .02)], uni('#d9ae74', .85), (i % 2) * .08 - .97, y, z + .2, 16); q.rotation_euler = (0, PI / 2, 0)
PB = pierre(0, tons=('#77736e', '#a39d94', '#c6c0b4'), mousse=0.)
def blocs(): [boite(x, y, z, .62, .5, .4, PB, a, .05) for x, y, z, a in ((-.5, -.2, 0, .1), (.22, -.25, 0, -.12), (-.1, .32, 0, .3), (.62, .25, 0, .5), (-.2, -.05, .4, -.2), (.35, .08, .4, .25), (.05, 0, .8, .1))]
def gemmes():
    for i, (x, y, h, a, b, c) in enumerate(((0, 0, 1.25, 0, 0, '#9a4ae8'), (-.35, -.1, .85, -.4, .1, '#b45af0'), (.36, .02, .95, .36, 0, '#7a3ae0'), (.1, -.34, .62, .1, .45, '#c06af8'), (-.18, .3, .8, -.2, -.3, '#8a4af0'), (.5, -.3, .5, .6, .3, '#a05af0'))): o = tourne([(.13, -.1), (.17, h * .55), (0, h)], cristal(c), x, y, 0, 6, False); o.rotation_euler = (-b, a, i)
    [rocher(x, y, 0, .22, k, uni('#5a5262', .9)) for k, (x, y) in enumerate(((-.6, -.3), (.62, .1), (0, -.55)))]
def coffre():
    B = bois('#7a4a24', 1.6); boite(0, 0, 0, 1.15, .75, .5, B, 0, .03); o = tourne([(0, -.575), (.375, -.575), (.375, .575), (0, .575)], B, 0, 0, .5, 28); o.rotation_euler = (0, PI / 2, 0)
    for x in (-.45, .45): boite(x, 0, -.01, .1, .8, .53, orm(), 0, .01); q = tourne([(.0, -.05), (.4, -.05), (.4, .05), (0, .05)], orm(), x, 0, .5, 28); q.rotation_euler = (0, PI / 2, 0)
    boite(0, -.39, .34, .24, .06, .3, orm(), 0, .02)
def scierie():
    maison(-.6, .6, 0, 3.2, 2.3, 2.3, '#8a5a30', 0, False, graine=2); [poutre((.9 + a * 1.9, -1. + b * 1.7, 0), (.9 + a * 1.9, -1. + b * 1.7, 1.9), .12, bois('#5a3a22')) for a in (0, 1) for b in (0, 1)]; toit2(1.85, -.15, 1.9, 2.3, 2., .5, '#7a5a3a', n=5); boite(1.8, -.2, .6, 2., .8, .1, bois('#8a6238')); o = tourne([(0, -.02)] + [(.55, -.02), (.55, .02), (0, .02)], fer('#c0c4cc'), 1.8, -.2, .78, 40); o.rotation_euler = (PI / 2, 0, 0)
    for i in range(5): q = tourne([(0, -.9), (.17, -.9), (.17, .9), (0, .9)], bois('#7a5030', 1.5), -.9 + (i % 3) * .0, -1.35 - (i % 3) * .34 + (i > 2) * .17, .17 + (i > 2) * .3, 14); q.rotation_euler = (0, PI / 2, 0)
def mine():
    [rocher(x, y, z, e, k, G) for k, (x, y, z, e) in enumerate(((0, 1.5, .5, 1.9), (-1.7, 1., .2, 1.2), (1.8, 1.1, .2, 1.3), (-.2, 2., 1.8, 1.2)))]; B = bois('#6a4426'); boite(0, .02, 0, 1.25, .5, 1.6, uni('#0c0a0c', 1)); [poutre((s * .72, -.3, -.1), (s * .62, -.3, 1.75), .2, B) for s in (-1, 1)]; poutre((-1, -.3, 1.8), (1, -.3, 1.8), .24, B); [boite(0, -.6 - i * .32, .0, .9, .1, .06, B) for i in range(6)]; [boite(s * .3, -1.4, .06, .06, 2.2, .06, fer(), 0, 0) for s in (-1, 1)]; boite(0, -1.5, .16, .8, .95, .5, bois('#5a3a24'), 0, .03, -.15); R = np.random.RandomState(3); [rocher(R.uniform(-.3, .3), -1.5 + R.uniform(-.35, .35), .68 + R.uniform(0, .12), .15, k, orm()) for k in range(12)]; [rocher(x, -.4, y, .16, k, orm()) for k, (x, y) in enumerate(((-1.4, .9), (1.4, 1.1), (1.15, .5), (-1.1, .35)))]; fenetre(-1.02, -.42, 1.2, 0, .12, .2, 14.)
def moulin():
    P = pierre(1.); tourne([(1.25, -.4), (1.2, .2), (.86, 3.2), (.98, 3.3)], crepi('#e4d8bc'), 0, 0, 0); cone(0, 0, 3.3, 1.12, 1.3, '#7a4a2c', 5); boite(0, -1.14, 0, .6, .2, 1.25, bois('#5a3218')); fenetre(0, -.98, 1.9, 0, .26, .45)
    for k in range(4):
        a = k * PI / 2 + .42; u = Vector((math.cos(a), 0, math.sin(a))); v = Vector((-math.sin(a), 0, math.cos(a))); c = Vector((0, -1.35, 2.95)); poutre(c, c + u * 2.3, .09, bois('#5a3a22')); q = [c + u * .5 + v * .06, c + u * 2.25 + v * .06, c + u * 2.25 + v * .62, c + u * .5 + v * .62]; maille([tuple(p + Vector((0, -.05, 0))) for p in q], [(0, 1, 2, 3)], tissu('#eee2c8')); [poutre(c + u * (.5 + i * .29), c + u * (.5 + i * .29) + v * .62, .035, bois('#5a3a22')) for i in range(7)]
    o = tourne([(0, -.3), (.14, -.3), (.14, .12), (0, .12)], bois('#4a3020'), 0, -1.2, 2.95, 12); o.rotation_euler = (PI / 2, 0, 0)
# --- un cavalier : chair en capsules fondues, puis matières
def chair(L, m, vox=.035, lisse=6):
    bpy.ops.object.select_all(action='DESELECT'); av = []
    for P in L:
        for (x1, y1, z1, r1), (x2, y2, z2, r2) in zip(P[:-1], P[1:]):
            a, b = Vector((x1, y1, z1)), Vector((x2, y2, z2)); n = max(2, int((b - a).length / .04))
            for i in range(n + 1): t = i / n; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r1 + (r2 - r1) * t, location=a.lerp(b, t)); av.append(bpy.context.object)
    [o.select_set(True) for o in av]; bpy.context.view_layer.objects.active = av[0]; bpy.ops.object.join(); o = bpy.context.object; q = o.modifiers.new('r', 'REMESH'); q.mode = 'VOXEL'; q.voxel_size = vox; q.use_smooth_shade = True; s = o.modifiers.new('s', 'SMOOTH'); s.iterations = lisse; s.factor = .5; o.data.materials.clear(); o.data.materials.append(m); return o
@memo
def pelage(c): n = N('pelage'); n1 = n.bruit(3, 5); return n.fin(n.rampe(n1, [(.3, melc(c, '#1a0c10', .45)), (.55, c), (.8, melc(c, '#ffe0b0', .3))]), .55, n.bruit(30, 4), .15, .01)
def cavalier():
    C = pelage('#8a5530'); K = pelage('#2a1c1a'); F = fer('#aeb4c0'); RG = tissu('#b02834')
    chair([[(-.72, 0, 1.25, .3), (-.2, 0, 1.2, .31), (.45, 0, 1.26, .3)], [(.5, 0, 1.35, .26), (.82, 0, 1.75, .19), (.95, 0, 2.05, .15)], [(.95, 0, 2.08, .15), (1.22, 0, 1.92, .1), (1.36, 0, 1.82, .085)]] + [[(x, s * .15, 1.1, .17), (x + a, s * .16, .68, .09), (x + b, s * .16, .34, .06), (x + c, s * .16, .06, .075)] for x, s, a, b, c in ((-.72, -1, -.06, -.16, -.1), (-.68, 1, .1, .02, .1), (.5, -1, .2, .3, .22), (.48, 1, .02, .0, .02))], C)
    chair([[(.98, 0, 2.2, .05), (.78, 0, 2.0, .08), (.52, 0, 1.68, .08)], [(-.98, 0, 1.4, .07), (-1.2, 0, 1.15, .09), (-1.24, 0, .7, .04)]], K, .03); [tourne([(.05, 0), (.0, .16)], C, .93, s * .08, 2.18, 8) for s in (-1, 1)]; [tourne([(.022, 0), (0, .03)], uni('#0a0606', .1), 1.06, s * .125, 2.06, 8) for s in (-1, 1)]
    V = []; Fa = []; n = 12
    for i in range(n + 1):
        t = i / n * 2 - 1; V += [(-.62, t * .36, 1.58 - .72 * abs(t) ** 2.2 + .0), (.42, t * .36, 1.6 - .72 * abs(t) ** 2.2)]
    Fa = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]; o = maille(V, Fa, RG, lisse=True); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .05
    chair([[(-.1, 0, 1.68, .19), (-.08, 0, 2.02, .2), (-.06, 0, 2.2, .19)], [(-.08, -.24, 2.22, .1), (.1, -.36, 2.0, .08), (.34, -.3, 1.98, .07)], [(-.08, .24, 2.22, .1), (.12, .32, 2.0, .08), (.36, .18, 1.95, .07)]], F); chair([[(-.05, s * .2, 1.68, .13), (.2, s * .36, 1.42, .1), (.1, s * .36, 1.02, .075), (.24, s * .37, .98, .06)] for s in (-1, 1)], F)
    chair([[(-.06, 0, 2.42, .06), (-.05, 0, 2.58, .15)]], pelage('#d8a078')); tourne([(.185, 0), (.19, .12), (.15, .26), (.06, .34), (0, .36)], F, -.06, 0, 2.52, 24); boite(.1, 0, 2.52, .05, .06, .2, F); chair([[(-.08, 0, 2.9, .05), (-.24, 0, 3.0, .07), (-.42, 0, 2.86, .04)]], RG, .025)
    V = []; m = 10
    for i in range(m + 1):
        for j in range(7): t = i / m; u = j / 6 * 2 - 1; V.append((-.2 - .85 * t - .1 * math.sin(t * 5 + u), u * (.24 + .24 * t), 2.32 - 1.05 * t + .07 * math.sin(u * 7 + t * 3)))
    o = maille(V, [(i * 7 + j, i * 7 + j + 1, (i + 1) * 7 + j + 1, (i + 1) * 7 + j) for i in range(m) for j in range(6)], tissu('#2c4c8c'), lisse=True); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03
    poutre((.34, -.32, 1.2), (.3, -.32, 3.9), .05, bois('#6a4426')); drapeau(.3, -.32, 2.35, '#c8303a', 1.5, -1.0); tourne([(0, 0), (.24, .02), (.26, .05), (0, .09)], F, .42, .3, 1.98, 24).rotation_euler = (PI / 2, 0, 0)
fait(tasor, 1.9, -1.7, .95); fait(rondins, -5.3, -.5, .9, .35); fait(blocs, 2.6, 1.2, .95, .2); fait(gemmes, -5.7, -5.9, 1.); fait(coffre, 5.2, -8.4, 1.1, -.25); fait(scierie, -7., 5.2, .62, .05); fait(mine, 4.9, 2.2, .72, -.15); fait(moulin, -1.9, -7.4, .74); fait(cavalier, -.2, -3.5, .95, -.35)
P = []; N0 = 0; I = [(-1.6, 4.6, 3.6), (-7, 5.2, 1.7), (4.9, 1.6, 1.8), (-1.9, -7.2, 1.2), (1.3, -1.6, .9), (-5.6, -.6, .9), (2.9, 1.7, .8), (-5.7, -5.9, 1.1), (5.7, -8.6, .9), (-.2, -3.5, 1.7)]
def libre(x, y, m=0): return all(math.hypot(x - a, y - b) > c + m for a, b, c in I) and ch(x, y) < .1 and lac(x, y) > 1.45
while N0 < 150:
    x, y = r.uniform(-12.5, 13), r.uniform(-16, 14); f = fbm(x, y, 4.2, 4); N0 += .15
    if not libre(x, y, .25) or f < .06 or mont(x, y) > .45: continue
    N0 += 1; e = r.uniform(.42, .66); (sapin if (f > .3 or r.random() < .45) else arbre)(x, y, Z(x, y), e, r.choice(['#2c5434', '#3a6238']) if (f > .3) else r.choice(['#55782a', '#6d8a30', '#47692c']), r.randint(0, 3))
for _ in range(50): x, y = r.uniform(-12, 13), r.uniform(-16, 13); libre(x, y, -.2) and rocher(x, y, Z(x, y), r.uniform(.1, .32), r.randint(0, 9), G)
for _ in range(11000): x, y = r.uniform(-9, 9), r.uniform(-15, 11); ch(x, y) < .2 and lac(x, y) > 1.35 and mont(x, y) < .25 and P.append((x, y, Z(x, y)))
touffes(P, '#6a8a34', .13)
for _ in range(260): x, y = r.uniform(-9, 9), r.uniform(-15, 9); libre(x, y, -.3) and mont(x, y) < .1 and tourne([(0, 0), (.05, .02), (0, .05)], uni(r.choice(['#e8e0f0', '#e85a6a', '#f0c040', '#9a7ae8']), .6), x, y, Z(x, y) + .1, 6)
camera((0, -27.5, 28), (-.6, -1.9, 0), 50, 18.4); soleil(-.85, .72, 4.4, '#ffe0b4', .012); ciel('#6a94cc', '#d8d4cc', .75); t = time.time(); rend('/tmp/c3d.png'); print('RENDU', round(time.time() - t))
