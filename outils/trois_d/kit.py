"""Kit 3D de Bannières : matières et éléments, rendus avec Blender (module bpy). Unité : le mètre, z vers le haut."""
import bpy, math, numpy as np, random
from mathutils import Vector, Matrix, noise as mn
PI = math.pi
def neuf(w, h, ech=32, fond=None, expo=0.):
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.samples = ech; S.cycles.use_denoising = True; S.cycles.max_bounces = 5; S.render.resolution_x, S.render.resolution_y = w, h; S.render.resolution_percentage = 100; S.render.film_transparent = fond is None; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = expo; M.clear(); return S
def lien(o): bpy.context.scene.collection.objects.link(o); return o
def rvb(c, a=1):
    c = c.lstrip('#'); v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple((x / 12.92 if x < .04045 else ((x + .055) / 1.055) ** 2.4) for x in v) + (a,)
# ------------------------------------------------------------------ matières
M = {}
class N:
    """petit assistant de nœuds"""
    def __init__(s, nom): s.m = bpy.data.materials.new(nom); s.m.use_nodes = True; s.t = s.m.node_tree; s.n = s.t.nodes; s.b = next(q for q in s.n if q.type == 'BSDF_PRINCIPLED')
    def add(s, t, **k):
        q = s.n.new(t)
        for a, v in k.items(): setattr(q, a, v)
        return q
    def l(s, a, b): s.t.links.new(a, b)
    def math(s, op, a, b=None):
        q = s.add('ShaderNodeMath', operation=op)
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: s.l(v, q.inputs[i])
        return q.outputs[0]
    def bruit(s, e, d=6, v=None, r=.55): q = s.add('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = e; q.inputs['Detail'].default_value = d; q.inputs['Roughness'].default_value = r; s.l(v if v is not None else s.pos(), q.inputs['Vector']); return q.outputs[0]
    def pos(s): return s.add('ShaderNodeNewGeometry').outputs['Position']
    def obj(s): return s.add('ShaderNodeTexCoord').outputs['Object']
    def rampe(s, f, L):
        q = s.add('ShaderNodeValToRGB'); e = q.color_ramp.elements
        while len(e) < len(L): e.new(.5)
        for i, (p, c) in enumerate(L): e[i].position = p; e[i].color = rvb(c)
        s.l(f, q.inputs[0]); return q.outputs[0]
    def mel(s, f, a, b, mode='MIX'):
        q = s.add('ShaderNodeMix', data_type='RGBA', blend_type=mode); I = [i for i in q.inputs if i.type == 'RGBA']; F = q.inputs[0]
        if isinstance(f, (int, float)): F.default_value = f
        else: s.l(f, F)
        for i, v in zip(I, (a, b)):
            if isinstance(v, str): i.default_value = rvb(v)
            else: s.l(v, i)
        return [o for o in q.outputs if o.type == 'RGBA'][0]
    def fin(s, c, rug=.85, bump=None, f=.4, d=.05, metal=0):
        if isinstance(c, str): s.b.inputs['Base Color'].default_value = rvb(c)
        else: s.l(c, s.b.inputs['Base Color'])
        s.b.inputs['Roughness'].default_value = rug; s.b.inputs['Metallic'].default_value = metal
        if bump is not None: q = s.add('ShaderNodeBump'); q.inputs['Strength'].default_value = f; q.inputs['Distance'].default_value = d; s.l(bump, q.inputs['Height']); s.l(q.outputs[0], s.b.inputs['Normal'])
        return s.m
def memo(f):
    def g(*a, **k):
        c = (f.__name__,) + a + tuple(sorted(k.items()))
        if c not in M: M[c] = f(*a, **k)
        return M[c]
    return g
def appareil(n, R, bw, bh):       # briques : développé d'un cylindre (R) ou d'un mur (R = 0)
    x, y, z = n.add('ShaderNodeSeparateXYZ'), None, None; n.l(n.obj(), x.inputs[0]); X, Y, Z = x.outputs
    u = n.math('MULTIPLY', n.math('ARCTAN2', Y, X), R) if R else n.math('ADD', X, Y); c = n.add('ShaderNodeCombineXYZ'); n.l(u, c.inputs[0]); n.l(Z, c.inputs[1]); b = n.add('ShaderNodeTexBrick', offset=.5); n.l(c.outputs[0], b.inputs['Vector'])
    for k, v in (('Scale', 1.), ('Mortar Size', .018), ('Mortar Smooth', .3), ('Bias', 0.), ('Brick Width', bw), ('Row Height', bh)): b.inputs[k].default_value = v
    b.inputs['Color1'].default_value = (0, 0, 0, 1); b.inputs['Color2'].default_value = (1, 1, 1, 1); b.inputs['Mortar'].default_value = (.5, .5, .5, 1); return b
@memo
def pierre(R=0, tons=('#6f675f', '#a59a8a', '#cbbfa8'), bw=.62, bh=.27, mousse=.5):
    n = N('pierre'); b = appareil(n, R, bw, bh); c = n.rampe(b.outputs[0], [(0, tons[0]), (.55, tons[1]), (1, tons[2])]); c = n.mel(.55, c, tons[1]); g = n.bruit(2.2, 8); c = n.mel(.55, c, n.rampe(g, [(.3, '#6a625c'), (.5, '#d8d0c0'), (.7, '#ffffff')]), 'MULTIPLY'); c = n.mel(n.math('MULTIPLY', b.outputs[1], .75), c, '#4a423c')
    z = n.add('ShaderNodeSeparateXYZ'); n.l(n.add('ShaderNodeTexCoord').outputs['Object'], z.inputs[0]); bas = n.math('SUBTRACT', n.math('MULTIPLY', n.bruit(1.4, 6), 1.9), n.math('MULTIPLY', z.outputs[2], .45)); c = n.mel(n.rampe(n.math('MULTIPLY', bas, mousse), [(.3, '#000000'), (.52, '#b0b0b0')]), c, '#56663a')
    h = n.math('ADD', n.math('MULTIPLY', b.outputs[1], -1.), n.math('MULTIPLY', n.bruit(9, 8), .7)); return n.fin(c, .9, h, .9, .05)
@memo
def tuile(base='#a8442c', R=0, bh=.24):
    n = N('tuile'); b = appareil(n, R, .2, bh); c = n.rampe(b.outputs[0], [(0, melc(base, '#2a1420', .35)), (.5, base), (1, melc(base, '#ffd9a0', .3))]); c = n.mel(.6, c, n.rampe(n.bruit(1.7, 8), [(.3, '#7a6a66'), (.55, '#ffffff')]), 'MULTIPLY'); c = n.mel(n.math('MULTIPLY', b.outputs[1], .8), c, '#2a1418'); c = n.mel(n.rampe(n.bruit(2.6, 8), [(.6, '#000000'), (.72, '#a0a0a0')]), c, '#6d7440'); return n.fin(c, .75, n.math('ADD', n.math('MULTIPLY', b.outputs[1], -1.), n.math('MULTIPLY', b.outputs[0], .5)), 1., .07)
def melc(a, b, t): A, B = a.lstrip('#'), b.lstrip('#'); return '#' + ''.join('%02x' % round(int(A[i:i + 2], 16) * (1 - t) + int(B[i:i + 2], 16) * t) for i in (0, 2, 4))
@memo
def bois(base='#6b4428', e=1.): n = N('bois'); m = n.add('ShaderNodeMapping'); n.l(n.obj(), m.inputs[0]); m.inputs['Scale'].default_value = (9 * e, 9 * e, 1.1 * e); g = n.bruit(2., 8, m.outputs[0]); return n.fin(n.rampe(g, [(.25, melc(base, '#120a0c', .55)), (.5, base), (.75, melc(base, '#f0c890', .35))]), .8, g, .6, .03)
@memo
def crepi(base='#e2d3b4'): n = N('crepi'); g = n.bruit(2.4, 9); return n.fin(n.mel(n.rampe(n.bruit(.9, 5), [(.35, '#000000'), (.7, '#909090')]), n.rampe(g, [(.3, melc(base, '#6a5040', .4)), (.6, base)]), melc(base, '#8a6a4a', .45)), .95, n.bruit(14, 6), .3, .02)
@memo
def uni(c, rug=.6, metal=0., lum=0.):
    n = N('uni'); m = n.fin(c, rug, None, metal=metal)
    if lum: n.b.inputs['Emission Color'].default_value = rvb(c); n.b.inputs['Emission Strength'].default_value = lum
    return m
@memo
def tissu(c): n = N('tissu'); return n.fin(n.mel(n.bruit(5, 4), melc(c, '#000000', .3), melc(c, '#ffffff', .12)), .9)
@memo
def orm(): n = N('or'); g = n.bruit(7, 5); return n.fin(n.rampe(g, [(.3, '#c07a1e'), (.6, '#ffcf55')]), .28, g, .25, .03, 1)
@memo
def fer(c='#8d939e'): n = N('fer'); g = n.bruit(6, 6); return n.fin(n.rampe(g, [(.3, melc(c, '#20222c', .5)), (.65, c)]), .38, g, .2, .02, 1)
@memo
def cristal(c='#8a4ae0'): n = N('cristal'); m = n.fin(c, .08); n.b.inputs['Transmission Weight'].default_value = .55; n.b.inputs['IOR'].default_value = 1.6; n.b.inputs['Emission Color'].default_value = rvb(c); n.b.inputs['Emission Strength'].default_value = .55; return m
@memo
def feuille(c='#5b7d2e'):
    n = N('feuille'); i = n.add('ShaderNodeObjectInfo').outputs['Random']; g = n.bruit(1.3, 3); c1 = n.rampe(n.math('ADD', n.math('MULTIPLY', g, .8), n.math('MULTIPLY', i, .25)), [(.25, melc(c, '#0c1c14', .5)), (.5, c), (.8, melc(c, '#f4e88a', .4))]); m = n.fin(c1, .65); n.b.inputs['Subsurface Weight'].default_value = .0
    tr = n.add('ShaderNodeBsdfTranslucent'); n.l(c1, tr.inputs[0]); mx = n.add('ShaderNodeMixShader'); mx.inputs[0].default_value = .35; o = next(q for q in n.n if q.type == 'OUTPUT_MATERIAL'); n.l(n.b.outputs[0], mx.inputs[1]); n.l(tr.outputs[0], mx.inputs[2]); n.l(mx.outputs[0], o.inputs[0]); return m
@memo
def sol(herbe=('#2f4a1c', '#55742c', '#86964a'), roc=('#4a413a', '#8a7d6c', '#b8aa92'), neige=99., chemin=None):
    """herbe sur le plat, roche dans les pentes, neige en hauteur ; attribut « chemin » peint sur les sommets"""
    n = N('sol'); g = n.bruit(.35, 10); f = n.bruit(5.5, 8); h = n.mel(.5, n.rampe(g, [(.3, herbe[0]), (.5, herbe[1]), (.72, herbe[2])]), n.rampe(f, [(.3, herbe[0]), (.7, herbe[2])]))
    p = n.add('ShaderNodeMapping'); n.l(n.pos(), p.inputs[0]); p.inputs['Scale'].default_value = (1, 1, 2.6); r1 = n.bruit(.8, 12, p.outputs[0], .65); r = n.rampe(r1, [(.28, roc[0]), (.5, roc[1]), (.72, roc[2])]); z = n.add('ShaderNodeSeparateXYZ'); n.l(n.add('ShaderNodeNewGeometry').outputs['Normal'], z.inputs[0]); pe = n.math('ADD', z.outputs[2], n.math('MULTIPLY', n.math('SUBTRACT', f, .5), .35)); c = n.mel(n.rampe(pe, [(.66, '#000000'), (.8, '#ffffff')]), r, h)
    q = n.add('ShaderNodeSeparateXYZ'); n.l(n.pos(), q.inputs[0]); nz = n.math('ADD', n.math('MULTIPLY', n.math('SUBTRACT', q.outputs[2], neige), .25), n.math('ADD', n.math('MULTIPLY', n.math('SUBTRACT', r1, .5), 2.2), n.math('SUBTRACT', z.outputs[2], .55))); c = n.mel(n.rampe(nz, [(.3, '#000000'), (.5, '#ffffff')]), c, '#eef3fb') if neige < 90 else c
    if chemin: a = n.add('ShaderNodeAttribute', attribute_name='chemin'); k = n.math('ADD', a.outputs['Fac'], n.math('MULTIPLY', n.math('SUBTRACT', n.bruit(2.2, 8), .5), .55)); t = n.rampe(n.bruit(3.2, 9), [(.3, chemin[0]), (.5, chemin[1]), (.75, chemin[2])]); c = n.mel(n.rampe(k, [(.42, '#000000'), (.56, '#ffffff')]), c, t)
    return n.fin(c, .95, n.math('ADD', r1, n.math('MULTIPLY', f, .5)), .9, .16)
@memo
def eau(c='#1c4a62'): n = N('eau'); m = n.add('ShaderNodeMapping'); n.l(n.pos(), m.inputs[0]); m.inputs['Scale'].default_value = (1, 2.6, 1); q = n.fin(n.rampe(n.bruit(.6, 4), [(.3, c), (.75, melc(c, '#8adcd8', .35))]), .06, n.bruit(2.4, 5, m.outputs[0]), .35, .08); return q
# ------------------------------------------------------------------ formes
def maille(V, F, m, x=0, y=0, z=0, rot=0, lisse=False, bis=0.):
    me = bpy.data.meshes.new('m'); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); me.update(); me.materials.append(m); o = lien(bpy.data.objects.new('o', me)); o.location = (x, y, z); o.rotation_euler = (0, 0, rot)
    if lisse: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if bis: b = o.modifiers.new('b', 'BEVEL'); b.width = bis; b.segments = 2; b.limit_method = 'ANGLE'
    return o
def boite(x, y, z, w, d, h, m, rot=0, bis=.03, ex=0):       # posée sur z ; ex : resserrement du haut
    a, b = w / 2, d / 2; e = 1 - ex; V = [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a * e, -b * e, h), (a * e, -b * e, h), (a * e, b * e, h), (-a * e, b * e, h)]; return maille(V, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, x, y, z, rot, bis=bis)
def tourne(P, m, x=0, y=0, z=0, n=40, lisse=True):       # profil [(r, z)] tourné
    V = []; F = []; k = len(P)
    for r, h in P: V += [(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), h) for i in range(n)]
    for j in range(k - 1):
        for i in range(n): F.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
    F.append(tuple(range((k - 1) * n, k * n))); o = maille(V, F, m, x, y, z)
    if lisse: o.data.polygons.foreach_set('use_smooth', [True] * len(F)); e = o.modifiers.new('e', 'EDGE_SPLIT'); e.split_angle = .6
    return o
def poutre(a, b, e, m):
    a, b = Vector(a), Vector(b); d = b - a; l = d.length; o = boite(0, 0, 0, e, e, l, m, bis=.015); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.location = a; return o
def fenetre(x, y, z, rot, w=.34, h=.7, lum=5., c='#ffb347'):
    dx, dy = math.sin(rot), -math.cos(rot); boite(x, y, z - .08, w + .22, .16, .1, pierre(0), rot); boite(x, y, z, w + .14, .1, h + .1, uni('#3a2c26', .9), rot, .02); boite(x + dx * .04, y + dy * .04, z + .05, w, .06, h, uni(c, .5, 0., lum), rot, 0); boite(x + dx * .08, y + dy * .08, z + .05, .04, .03, h, bois('#2c1a12'), rot, 0); boite(x + dx * .08, y + dy * .08, z + .05 + h * .5, w, .03, .04, bois('#2c1a12'), rot, 0)
def drapeau(x, y, z, c, h=1.6, l=1.3, ph=0.):
    boite(x, y, z, .06, .06, h, bois('#4a3020')); tourne([(.08, 0), (.1, .06), (0, .16)], orm(), x, y, z + h, 10); V = []; F = []; n = 14
    for i in range(n + 1):
        t = i / n; w = .13 * t * math.sin(t * 7 + ph)
        for q in (0, 1): V.append((x + t * l, y + w, z + h - .06 - q * .62 * (1 - .12 * t) - .1 * t - (q == 0) * 0 + (.0 if q == 0 else (.2 if i == n else 0)))) 
    for i in range(n): F.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    maille(V, F, tissu(c), lisse=True)
def creneaux_ronds(x, y, z, r, m, n=10):
    for i in range(n): a = 2 * PI * i / n; boite(x + math.cos(a) * r, y + math.sin(a) * r, z, .3, 2 * PI * r / n * .56, .42, m, a, .03)
def cone(x, y, z, r, h, coul, n=8):      # toit conique en rangs de tuiles superposés
    for i in range(n):
        a, b = i / n, (i + 1) / n; f = lambda t: r * (1 - t) ** 1.12 + .02; tourne([(f(a) + .05, -.05), (f(a) + .05, 0), (f(b) + .01, h / n + .02)], tuile(coul, max(.3, f((a + b) / 2)), h / n * .5), x, y, z + h * a, 36)
    tourne([(.07, 0), (.09, .12), (.03, .2), (.02, .5), (0, .55)], orm(), x, y, z + h - .08, 10)
def tour(x, y, z, r, h, toit=None, ht=2.6, fen=((0, .6),), dr=None, tons=None, n=10):
    P = pierre(round(r, 2), **({'tons': tons} if tons else {})); tourne([(r * 1.14, -1), (r * 1.14, .35), (r * 1.02, .55), (r * .97, h - .55), (r * 1.0, h - .5), (r * 1.2, h - .12), (r * 1.2, h + .1)], P, x, y, z)
    for i in range(int(r * 11)): a = 2 * PI * i / int(r * 11); boite(x + math.cos(a) * r * 1.08, y + math.sin(a) * r * 1.08, z + h - .52, .26, .13, .3, pierre(0), a, .02)
    if toit: cone(x, y, z + h + .08, r * 1.36, ht, toit); dr and drapeau(x, y, z + h + ht, dr, 1.3)
    else: creneaux_ronds(x, y, z + h + .1, r * 1.08, pierre(0), n); dr and drapeau(x, y, z + h, dr, 2.4)
    for a, t in fen: fenetre(x + math.sin(a) * r * .99, y - math.cos(a) * r * .99, z + h * t, a, .24, .62)
def toit2(x, y, z, w, d, h, coul, rot=0, deb=.28, n=9, pignon=None):      # deux pans, faîte selon x, rangs superposés
    R = Matrix.Rotation(rot, 4, 'Z'); W = w + 2 * deb
    for s in (-1, 1):
        for i in range(n):
            a, b = i / n, (i + 1) / n; D = d / 2 + deb; y0, y1 = -s * D * (1 - a), -s * D * (1 - b); H = h * (D / (d / 2)); z0, z1 = -deb * h / (d / 2) + H * a, -deb * h / (d / 2) + H * b; e = .09; V = [(-W / 2, y0, z0), (W / 2, y0, z0), (W / 2, y1, z1), (-W / 2, y1, z1), (-W / 2, y0, z0 + e), (W / 2, y0, z0 + e), (W / 2, y1, z1 + .02), (-W / 2, y1, z1 + .02)]; F = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]; maille(V, F if s > 0 else [f[::-1] for f in F], tuile(coul, 0, math.hypot(y1 - y0, z1 - z0) * .5), x, y, z, rot)
    for i in range(int(W / .34) + 1): p = R @ Vector((-W / 2 + i * .34, 0, h + .02)); boite(p.x + x, p.y + y, p.z + z, .36, .24, .13, tuile(coul), rot, .05)
    if pignon: maille([(-w / 2 + .02, -d / 2, 0), (-w / 2 + .02, d / 2, 0), (-w / 2 + .02, 0, h), (w / 2 - .02, -d / 2, 0), (w / 2 - .02, d / 2, 0), (w / 2 - .02, 0, h)], [(0, 1, 2)[::-1], (3, 4, 5)], pignon, x, y, z, rot)
def maison(x, y, z, w, d, h, coul='#a8442c', rot=0, etage=True, chem=True, porte=True, ht=None, enduit='#e2d3b4', graine=0):
    r = random.Random(graine); R = Matrix.Rotation(rot, 4, 'Z'); L = lambda a, b, c: tuple(Vector((x, y, z)) + R @ Vector((a, b, c))); hp = h * (.5 if etage else 1); B = bois('#4a2e1c'); boite(x, y, z - .6, w, d, hp + .6, pierre(0), rot, .05); ht = ht or d * .62; sa = .12 if etage else 0
    if etage:
        W, Dd = w + sa * 2, d + sa * 2; boite(x, y, z + hp, W, Dd, h - hp, crepi(enduit), rot, .02)
        for s in (-1, 1):
            Y = s * (Dd / 2 + .01); nb = max(2, round(W / 1.1))
            for i in range(nb + 1): a = -W / 2 + W * i / nb; poutre(L(a, Y, hp), L(a, Y, h), .13, B)
            for c in (hp + .05, h - .05): poutre(L(-W / 2, Y, c), L(W / 2, Y, c), .15, B)
            for i in range(nb):
                a, b = -W / 2 + W * i / nb, -W / 2 + W * (i + 1) / nb
                if (i + graine) % 2: poutre(L(a, Y, hp), L(b, Y, h), .1, B)
                elif s < 0: p = L((a + b) / 2, Y - .02, hp + (h - hp) * .28); fenetre(*p, rot, .36, (h - hp) * .45)
            X = s * (W / 2 + .01)
            for i in range(3): b = -Dd / 2 + Dd * i / 2; poutre(L(X, b, hp), L(X, b, h), .13, B)
            poutre(L(X, -Dd / 2, hp + .05), L(X, Dd / 2, hp + .05), .15, B); poutre(L(X, -Dd / 2, h - .05), L(X, Dd / 2, h - .05), .15, B); poutre(L(X, -Dd / 2, hp), L(X, 0, h), .1, B); poutre(L(X, Dd / 2, h), L(X, 0, h + ht * .8), .1, B); poutre(L(X, 0, h), L(X, 0, h + ht * .9), .12, B)
            if s > 0: fenetre(*L(X + .02, Dd * .25, hp + (h - hp) * .28), rot + PI / 2, .34, (h - hp) * .45)
    toit2(x, y, z + h, w + sa * 2, d + sa * 2, ht, coul, rot, pignon=crepi(enduit) if etage else pierre(0))
    if chem: a = w * .28; boite(*L(a, d * .16, h), .5, .5, ht + .55, pierre(0), rot, .04); boite(*L(a, d * .16, h + ht + .55), .64, .64, .14, pierre(0), rot, .03); boite(*L(a, d * .16, h + ht + .69), .3, .3, .2, tuile(coul), rot)
    if porte: a = -w * .12; Y = -d / 2 - .02; boite(*L(a, Y, -.1), .95, .16, min(hp, 1.7) + .05, pierre(0), rot, .04); boite(*L(a, Y - .07, -.1), .66, .1, min(hp, 1.7) - .1, bois('#5a3218'), rot, .02); boite(*L(a, Y - .5, -.35), 1.2, .8, .27, pierre(0), rot, .05)
    if not etage: [fenetre(*L(a, -d / 2 - .02, h * .4), rot, .34, .55) for a in ((w * .25,) if w < 3.4 else (w * .18, w * .38))]
def mur(p, q, z, h, e=.7, zq=None):       # courtine crénelée entre deux points
    (x1, y1), (x2, y2) = p, q; l = math.hypot(x2 - x1, y2 - y1); a = math.atan2(y2 - y1, x2 - x1); boite((x1 + x2) / 2, (y1 + y2) / 2, z - 1.5, l, e, h + 1.5, pierre(0), a, .04); boite((x1 + x2) / 2, (y1 + y2) / 2, z + h, l, e + .24, .16, pierre(0), a, .03); n = int(l / .78)
    for i in range(n): t = (i + .5) / n; s = -1; boite(x1 + (x2 - x1) * t + math.sin(a) * e * .42, y1 + (y2 - y1) * t - math.cos(a) * e * .42, z + h + .16, .44, .26, .46, pierre(0), a, .03)
def feuillu(nom, c, g=0, n=1500, r=1.3, h=1.9, t=.17):       # un modèle d'arbre : tronc et feuilles en petits plans
    R = np.random.RandomState(g); V = []; F = []; B = [(R.uniform(-.62, .62) * r, R.uniform(-.62, .62) * r, h + R.uniform(-.25, .85) * r, r * R.uniform(.45, .72)) for _ in range(7)] + [(0, 0, h + r * .7, r * .8)]
    for _ in range(n): b = B[R.randint(len(B))]; d = R.normal(size=3); d /= np.linalg.norm(d); p = np.array(b[:3]) + d * b[3] * R.uniform(.72, 1.05); u = np.cross(d, R.normal(size=3)); u /= np.linalg.norm(u) + 1e-6; v = np.cross(d, u) + d * R.uniform(-.5, .5); s = t * R.uniform(.6, 1.2); k = len(V); V += [p - u * s, p - v * s * .6, p + u * s, p + v * s * .6]; F.append((k, k + 1, k + 2, k + 3))
    me = bpy.data.meshes.new(nom); me.from_pydata([tuple(map(float, v)) for v in V], [], F); me.materials.append(feuille(c)); k = len(me.polygons); bm = bpy.data.objects.new('x', me); return me, B
TRONC = {}
def arbre(x, y, z, e=1., c='#5b7d2e', g=0, **k):
    q = ('f', c, g)
    if q not in M: M[q] = feuillu('f', c, g, **k)[0]
    o = lien(bpy.data.objects.new('a', M[q])); o.location = (x, y, z); o.scale = (e, e, e); o.rotation_euler = (0, 0, x * 7.3 + y); tourne([(.24 * e, -.4), (.15 * e, .5 * e), (.1 * e, 2.1 * e)], bois('#4e3a2a'), x, y, z, 8)
def sapin(x, y, z, e=1., c='#2f5a38', g=0, neige=False):
    q = ('s', c, g)
    if q not in M:
        R = np.random.RandomState(g); V = []; F = []
        for j in range(11):
            t = j / 11; zz = .5 + 3.3 * t; rr = 1.12 * (1 - t) ** .85 + .1
            for i in range(int(16 + 46 * (1 - t))):
                a = R.uniform(0, 2 * PI); l = rr * R.uniform(.75, 1.1); d = np.array([math.cos(a), math.sin(a), 0]); s = np.array([-d[1], d[0], 0]); w = .13 + .05 * R.rand(); k = len(V); p0 = d * .05 + [0, 0, zz + .34]; p1 = d * l * .6 + [0, 0, zz + .05]; p2 = d * l + [0, 0, zz - .16 + R.uniform(-.06, .06)]; V += [p0 - s * .04, p0 + s * .04, p1 + s * w, p1 - s * w, p2]; F += [(k, k + 1, k + 2, k + 3), (k + 3, k + 2, k + 4)]
        me = bpy.data.meshes.new('s'); me.from_pydata([tuple(map(float, v)) for v in V], [], F); me.materials.append(feuille(c)); M[q] = me
    o = lien(bpy.data.objects.new('s', M[q])); o.location = (x, y, z); o.scale = (e, e, e * 1.05); o.rotation_euler = (0, 0, x * 5.1 + y * 3); tourne([(.16 * e, -.4), (.1 * e, 1 * e)], bois('#4e3a2a'), x, y, z, 7)
def rocher(x, y, z, e=1., g=0, m=None):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1); o = bpy.context.object
    for v in o.data.vertices: p = v.co.normalized(); q = p * 1.1 + Vector((g * 3.1, 0, 0)); d = 1 + .55 * mn.noise(q * 1.1) + .22 * mn.noise(q * 2.7) - .16 * abs(mn.noise(q * 4.)); v.co = p * d * e; v.co.z *= .72
    o.location = (x, y, z); o.data.materials.append(m or sol()); return o
def relief(f, x0, x1, y0, y1, pas, m, ch=None):       # sol : f(x, y) hauteur ; ch(x, y) de 0 à 1 : chemin
    nx, ny = int((x1 - x0) / pas) + 1, int((y1 - y0) / pas) + 1; X = [x0 + i * pas for i in range(nx)]; Y = [y0 + j * pas for j in range(ny)]; V = [(a, b, f(a, b)) for b in Y for a in X]; F = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]; o = maille(V, F, m, lisse=True)
    if ch: a = o.data.attributes.new('chemin', 'FLOAT', 'POINT'); a.data.foreach_set('value', [float(ch(v[0], v[1])) for v in V])
    return o
def touffes(P, c='#6a8a34', h=.22, g=0):      # brins d'herbe aux points [(x, y, z)]
    R = np.random.RandomState(g); V = []; F = []
    for x, y, z in P:
        for _ in range(7): a = R.uniform(0, 6.28); l = h * R.uniform(.6, 1.4); dx, dy = math.cos(a), math.sin(a); X, Y = x + R.normal() * .09, y + R.normal() * .09; k = len(V); V += [(X - dy * .018, Y + dx * .018, z - .03), (X + dy * .018, Y - dx * .018, z - .03), (X + dx * l * .5, Y + dy * l * .5, z + l)]; F.append((k, k + 1, k + 2))
    return maille(V, F, feuille(c))
def fbm(x, y, e, s=0, o=5): return mn.fractal(Vector((x / e + s * 17.3, y / e - s * 9.1, s * 3.7)), 1., 2.1, o)
def crete(x, y, e, s=0): return mn.ridged_multi_fractal(Vector((x / e + s * 13.1, y / e + s * 5.3, s * 2.2)), .9, 2.1, 6, 1., 2.)
def camera(pos, cible, foc=50, ortho=None): c = bpy.data.cameras.new('c'); o = lien(bpy.data.objects.new('c', c)); o.location = pos; o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); c.lens = foc; c.clip_end = 2000; ortho and (setattr(c, 'type', 'ORTHO'), setattr(c, 'ortho_scale', ortho)); bpy.context.scene.camera = o; return o
def soleil(az, el, f=4., c='#ffe2b8', a=.02): l = bpy.data.lights.new('s', 'SUN'); l.energy = f; l.color = rvb(c)[:3]; l.angle = a; o = lien(bpy.data.objects.new('s', l)); o.rotation_euler = (PI / 2 - el, 0, az); return o
def ciel(haut='#4a7fc0', bas='#f0dcc0', f=1., fond=True):
    W = bpy.data.worlds.new('w'); bpy.context.scene.world = W; W.use_nodes = True; t = W.node_tree; n, l = t.nodes, t.links; bg = next(q for q in n if q.type == 'BACKGROUND'); c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(c.outputs['Generated'], s.inputs[0]); r = n.new('ShaderNodeValToRGB'); l.new(s.outputs[2], r.inputs[0]); e = r.color_ramp.elements; e[0].position = .0; e[0].color = rvb(bas); e[1].position = .38; e[1].color = rvb(haut)
    m = n.new('ShaderNodeMapping'); l.new(c.outputs['Generated'], m.inputs[0]); m.inputs['Scale'].default_value = (1.6, 1.6, 5.5); q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 1.7; q.inputs['Detail'].default_value = 9; q.inputs['Roughness'].default_value = .6; l.new(m.outputs[0], q.inputs['Vector']); k = n.new('ShaderNodeValToRGB'); k.color_ramp.elements[0].position = .5; k.color_ramp.elements[1].position = .7; l.new(q.outputs[0], k.inputs[0]); x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; I = [i for i in x.inputs if i.type == 'RGBA']; l.new(k.outputs[0], x.inputs[0]); l.new(r.outputs[0], I[0]); I[1].default_value = rvb('#fff4e4'); l.new([o for o in x.outputs if o.type == 'RGBA'][0], bg.inputs[0]); bg.inputs[1].default_value = f
def rend(ch): bpy.context.scene.render.filepath = ch; bpy.ops.render.render(write_still=True)
