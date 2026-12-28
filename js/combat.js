/* Combat sur hexagones, 11 × 9, rangées impaires décalées. Aucune image ici.
   camp 0 = assaillant (à gauche), camp 1 = défenseur (à droite). */
(function (racine) {
  const D = racine.Donnees || require('./donnees.js'), W = 11, H = 9, MUR = 7;
  const hasard = (B) => { B.g = (B.g + 0x6D2B79F5) | 0; let t = Math.imul(B.g ^ (B.g >>> 15), 1 | B.g); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const cube = (x, y) => { const q = x - ((y - (y & 1)) >> 1); return [q, y, -q - y]; };
  const dist = (a, b) => { const p = cube(a.x, a.y), q = cube(b.x, b.y); return Math.max(Math.abs(p[0] - q[0]), Math.abs(p[1] - q[1]), Math.abs(p[2] - q[2])); };
  const VOIS = [[[1, 0], [-1, 0], [0, -1], [-1, -1], [0, 1], [-1, 1]], [[1, 0], [-1, 0], [1, -1], [0, -1], [1, 1], [0, 1]]];
  const voisins = (x, y) => VOIS[y & 1].map(([a, b]) => [x + a, y + b]).filter(([a, b]) => a >= 0 && b >= 0 && a < W && b < H);
  const vivants = (B, c) => B.T.filter((t) => t.n > 0 && (c === undefined || t.c === c));
  const en = (B, x, y) => B.T.find((t) => t.n > 0 && t.x === x && t.y === y);
  const comp = (B, c, k) => { const h = B.H[c]; const n = h && h.comp[k]; return n ? D.K[k].n[n - 1] : 0; };
  /* héros : { a, d, p, s, mana, comp, sorts } déjà totalisés (artefacts compris) ; armée : [{k, n}] */
  function neuf(o) {
    const B = { g: o.graine | 0, H: [o.h0 || null, o.h1 || null], T: [], tour: 0, file: [], fin: null, siege: o.siege || 0, murs: null, obst: [], sort: [0, 0], pertes: [{}, {}], sol: o.sol || 'prairie', ev: [] };
    [o.a0, o.a1].forEach((A, c) => { const L = A.filter((s) => s && s.n > 0).slice(0, 9), R = L.length, ys = R > 5 ? [...Array(R).keys()].map((i) => Math.round(i * 8 / (R - 1))) : { 1: [4], 2: [2, 6], 3: [1, 4, 7], 4: [1, 3, 5, 7], 5: [0, 2, 4, 6, 8] }[R] || []; L.forEach((s, i) => B.T.push({ id: B.T.length, c, k: s.k, n: s.n, n0: s.n, pv: D.C[s.k].pv, x: c ? W - 1 : 0, y: ys[i], tirs: D.C[s.k].tir || 0, rip: 1, eff: {} })); });
    if (B.siege) { B.murs = Array(H).fill(B.siege > 1 ? 3 : 2); }
    else { const n = 3 + (hasard(B) * 4 | 0); for (let i = 0; i < n; i++) { const x = 3 + (hasard(B) * 5 | 0), y = hasard(B) * H | 0; if (!B.obst.some(([a, b]) => a === x && Math.abs(b - y) < 2)) B.obst.push([x, y, hasard(B) * 3 | 0]); } }
    manche(B); return B;
  }
  const vit = (t) => { let v = D.C[t.k].v + (t.eff.hate ? 3 : 0); if (t.eff.lent) v = Math.ceil(v / 2); return v; };
  function manche(B) {
    B.tour++; B.sort = [0, 0]; for (const t of vivants(B)) { t.rip = 1; t.garde = 0; t.attendu = 0; for (const e in t.eff) if (--t.eff[e] <= 0) delete t.eff[e]; if (D.C[t.k].cap.includes('regen') && t.pv < D.C[t.k].pv) { t.pv = D.C[t.k].pv; B.ev.push({ t: 'soin', id: t.id, q: 0 }); } }
    if (B.siege) siege(B);
    B.file = vivants(B).sort((p, q) => vit(q) - vit(p) || p.c - q.c || p.y - q.y).map((t) => t.id); B.att = []; verifie(B);
  }
  function siege(B) {      // le bélier de l'assaillant, puis la tour du défenseur
    const L = B.murs.map((m, y) => [m, y]).filter(([m]) => m > 0); if (L.length && B.tour > 0 && hasard(B) < .85) { const y = B.murs[4] > 0 && hasard(B) < .4 ? 4 : L[hasard(B) * L.length | 0][1]; B.murs[y]--; B.ev.push({ t: 'mur', y, reste: B.murs[y] }); }
    const V = vivants(B, 0); if (V.length && vivants(B, 1).length) { const t = V[hasard(B) * V.length | 0]; const q = Math.round((B.siege > 1 ? 26 : 14) * (1 + B.tour * .08)); const m = blesse(B, t, q); B.ev.push({ t: 'tour', id: t.id, q, m }); }
  }
  const actif = (B) => B.T[B.file[0]];
  function suivant(B) { B.file.shift(); while (B.file.length && B.T[B.file[0]].n <= 0) B.file.shift(); if (!B.file.length && B.att.length) { B.file = B.att.filter((i) => B.T[i].n > 0).reverse(); B.att = []; } verifie(B); if (!B.fin && !B.file.length) manche(B); }
  function verifie(B) { const a = vivants(B, 0).length, b = vivants(B, 1).length; if (!a || !b) B.fin = { g: a ? 0 : 1 }; else if (B.tour > 60) B.fin = { g: 1 }; }
  function bloque(B, t, x, y) { if (en(B, x, y) && en(B, x, y) !== t) return true; if (B.obst.some(([a, b]) => a === x && b === y)) return true; return !!(B.murs && x === MUR && B.murs[y] > 0 && !(y === 4 && t.c === 1)); }
  function portee(B, t) {     // cases accessibles : clé y*W+x → { d, de }
    const v = vit(t), P = new Map([[t.y * W + t.x, { d: 0 }]]);
    if (D.C[t.k].vol) { for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const d = dist(t, { x, y }); if (d && d <= v && !bloque(B, t, x, y)) P.set(y * W + x, { d, vol: 1 }); } return P; }
    const F = [[t.x, t.y]]; while (F.length) { const [x, y] = F.shift(), c = P.get(y * W + x); if (c.d >= v) continue; for (const [a, b] of voisins(x, y)) if (!P.has(b * W + a) && !bloque(B, t, a, b)) { P.set(b * W + a, { d: c.d + 1, de: y * W + x }); F.push([a, b]); } } return P;
  }
  function chemin(P, x, y) { const L = []; let k = y * W + x; while (k !== undefined) { L.unshift([k % W, k / W | 0]); k = P.get(k) && P.get(k).de; } return L; }
  const colle = (B, t) => voisins(t.x, t.y).some(([a, b]) => { const e = en(B, a, b); return e && e.c !== t.c; });
  const peutTirer = (B, t) => t.tirs > 0 && !colle(B, t);
  const attq = (B, t) => D.C[t.k].a + (B.H[t.c] ? B.H[t.c].a : 0) - (t.eff.faible ? 6 : 0) - (t.eff.malade ? 2 : 0);
  const defs = (B, t) => D.C[t.k].d + (B.H[t.c] ? B.H[t.c].d : 0) + (t.garde ? 4 : 0);
  /* dégâts [min, max] ; o.tir, o.pas (cases de charge), o.de {x,y} position de frappe */
  function degats(B, t, v, o) {
    o = o || {}; const c = D.C[t.k], q = attq(B, t) - defs(B, v); let m = q >= 0 ? Math.min(3, 1 + q * .05) : Math.max(.3, 1 + q * .025);
    if (o.tir) { m *= 1 + comp(B, t.c, 'archerie') / 100; if (dist(t, v) > 6) m *= .5; if (B.murs && t.c === 0 && v.x > MUR && B.murs[v.y] > 0) m *= .5; } else { m *= 1 + comp(B, t.c, 'assaut') / 100; if (c.tir) m *= .5; if (c.cap.includes('charge') && o.pas && !D.C[v.k].cap.includes('pique')) m *= 1 + .06 * o.pas; }
    m *= 1 - comp(B, v.c, 'armure') / 100; if (v.eff.ecu) m *= .7; const a = t.eff.benit ? c.dg[1] : c.dg[0]; return [Math.max(1, Math.round(a * t.n * m)), Math.max(1, Math.round(c.dg[1] * t.n * m))];
  }
  const tire = (B, [a, b]) => Math.round(a + (b - a) * (hasard(B) + hasard(B)) / 2);
  const morts = (v, q) => { const p = D.C[v.k].pv, tot = (v.n - 1) * p + v.pv - q; return tot <= 0 ? v.n : v.n - Math.ceil(tot / p); };
  function blesse(B, v, q) { const p = D.C[v.k].pv, tot = (v.n - 1) * p + v.pv - q, m = morts(v, q); v.n -= m; v.pv = v.n > 0 ? tot - (v.n - 1) * p : 0; B.pertes[v.c][v.k] = (B.pertes[v.c][v.k] || 0) + m; return m; }
  function soigne(B, v, q, max) { const p = D.C[v.k].pv, n = v.n, tot = Math.min((v.n > 0 ? (v.n - 1) * p + v.pv : 0) + q, Math.min(v.n0, max === undefined ? 1e9 : max) * p); v.n = Math.max(v.n, Math.ceil(tot / p)); v.pv = tot - (v.n - 1) * p; if (v.pv <= 0) v.pv = p; B.pertes[v.c][v.k] = Math.max(0, (B.pertes[v.c][v.k] || 0) - (v.n - n)); return v.n - n; }
  function frappe(B, t, v, o) {
    const c = D.C[t.k], q = Math.min(tire(B, degats(B, t, v, o)), 1e9), avant = (v.n - 1) * D.C[v.k].pv + v.pv, m = blesse(B, v, q); B.ev.push({ t: o.tir ? 'tir' : 'coup', id: t.id, v: v.id, q, m, rip: o.rip });
    if (c.cap.includes('maladie') && v.n > 0 && !D.C[v.k].mort) v.eff.malade = 3;
    if (c.cap.includes('drain') && t.n > 0) { const r = soigne(B, t, Math.min(q, avant) * .5 | 0); B.ev.push({ t: 'soin', id: t.id, q: r }); }
    if (o.tir && c.cap.includes('nuage')) for (const [a, b] of voisins(v.x, v.y)) { const w = en(B, a, b); if (w && !D.C[w.k].mort) { const z = Math.round(q * .4), n = blesse(B, w, z); B.ev.push({ t: 'coup', id: t.id, v: w.id, q: z, m: n, nuage: 1 }); } }
  }
  /* action : {t:'va',x,y} {t:'coup',v,x,y} {t:'tir',v} {t:'attend'} {t:'garde'} {t:'sort',s,x,y} ; renvoie les événements */
  function joue(B, A) {
    B.ev = []; const t = actif(B); if (B.fin || !t) return B.ev;
    if (A.t === 'sort') { lance(B, A); verifie(B); if (!B.fin && t.n <= 0) suivant(B); return B.ev; }
    if (A.t === 'attend' && !t.attendu) { t.attendu = 1; B.att.push(t.id); suivant(B); return B.ev; }
    if (A.t === 'garde' || A.t === 'attend') { t.garde = 1; B.ev.push({ t: 'garde', id: t.id }); suivant(B); return B.ev; }
    if (A.t === 'va' || A.t === 'coup') {
      const P = portee(B, t), c = P.get(A.y * W + A.x); if (!c) return B.ev; if (c.d) { B.ev.push({ t: 'va', id: t.id, L: c.vol ? [[t.x, t.y], [A.x, A.y]] : chemin(P, A.x, A.y), vol: c.vol }); t.x = A.x; t.y = A.y; }
      if (A.t === 'coup') { const v = B.T[A.v]; if (!v || v.n <= 0 || v.c === t.c || dist(t, v) !== 1) { suivant(B); return B.ev; } frappe(B, t, v, { pas: c.d }); if (v.n > 0 && (v.rip > 0 || D.C[v.k].cap.includes('ripostes')) && !D.C[t.k].cap.includes('sansriposte')) { v.rip--; frappe(B, v, t, { rip: 1 }); } }
    }
    if (A.t === 'tir') { const v = B.T[A.v]; if (!v || v.n <= 0 || v.c === t.c || !peutTirer(B, t)) return B.ev; for (let i = 0; i < (D.C[t.k].cap.includes('double') ? 2 : 1); i++) if (v.n > 0) { t.tirs--; frappe(B, t, v, { tir: 1 }); } }
    verifie(B); if (B.fin) return B.ev; const mo = comp(B, t.c, 'moral'); if (mo && t.n > 0 && !t.bis && !D.C[t.k].mort && hasard(B) * 100 < mo) { t.bis = 1; B.ev.push({ t: 'moral', id: t.id }); return B.ev; } t.bis = 0; suivant(B); return B.ev;
  }
  const force = (B, c, s) => { const S = D.S[s], h = B.H[c], f = 1 + comp(B, c, 'magie') / 100; const q = S.dg || S.soin; return q ? Math.round((q[0] + q[1] * h.p) * f) : Math.max(2, Math.round((1 + h.p) * f)); };
  function cibles(B, c, s) { const S = D.S[s]; if (S.mort) return B.T.filter((t) => t.c === c && t.n < t.n0 && (t.n > 0 || !en(B, t.x, t.y))); if (S.soin) return vivants(B, c).filter((t) => t.n < t.n0 || t.pv < D.C[t.k].pv); return S.cible === 'a' ? vivants(B, c) : vivants(B, 1 - c); }
  const peutSort = (B, c, s) => { const h = B.H[c]; return !!h && !B.sort[c] && h.sorts.includes(s) && D.S[s].cible !== '0' && h.mana >= D.S[s].e; };
  function lance(B, A) {
    const c = actif(B).c, S = D.S[A.s]; if (!peutSort(B, c, A.s)) return; const f = force(B, c, A.s); let L; if (S.cible === 'z') L = [[A.x, A.y], ...voisins(A.x, A.y)].map(([a, b]) => en(B, a, b)).filter(Boolean); else L = cibles(B, c, A.s).filter((t) => t.x === A.x && t.y === A.y).slice(0, 1); if (!L.length) return;
    B.H[c].mana -= S.e; B.sort[c] = 1; B.ev.push({ t: 'sort', s: A.s, c, x: A.x, y: A.y }); for (const v of L) { if (S.dg) { const q = Math.round(f * (D.C[v.k].cap.includes('antimagie') ? .5 : 1)); B.ev.push({ t: 'coup', v: v.id, q, m: blesse(B, v, q), magie: 1 }); } else if (S.soin) { const q = soigne(B, v, f, S.mort ? undefined : v.n + Math.ceil(v.n0 * .15)); B.ev.push({ t: 'soin', id: v.id, q }); } else { v.eff[A.s] = f; if (A.s === 'hate') delete v.eff.lent; if (A.s === 'lent') delete v.eff.hate; B.ev.push({ t: 'effet', id: v.id, s: A.s }); } }
  }
  const val = (t) => D.C[t.k].val, reste = (t) => (t.n > 0 ? t.n - 1 + t.pv / D.C[t.k].pv : 0);
  /* choix de l'ordinateur : gain estimé moins riposte */
  function pense(B) {
    const t = actif(B), c = t.c, h = B.H[c], E = vivants(B, 1 - c), moy = ([a, b]) => (a + b) / 2, prix = (v, q) => Math.min(reste(v), q / D.C[v.k].pv) * val(v);
    if (h && !B.sort[c]) { let m = null, w = 0; const enjeu = E.reduce((s, e) => s + reste(e) * val(e), 0); for (const s of h.sorts) { if (!peutSort(B, c, s)) continue; const S = D.S[s], f = force(B, c, s); const L = S.cible === 'z' ? E : cibles(B, c, s); for (const v of L) { let g = 0; if (S.dg) { for (const u of S.cible === 'z' ? [v, ...voisins(v.x, v.y).map(([a, b]) => en(B, a, b)).filter(Boolean)] : [v]) g += (u.c === c ? -1.2 : 1) * prix(u, f * (D.C[u.k].cap.includes('antimagie') ? .5 : 1)); } else if (S.soin) g = Math.min((v.n0 - reste(v)) * D.C[v.k].pv, f) / D.C[v.k].pv * val(v) * .9; else if (!v.eff[s]) g = reste(v) * val(v) * { hate: D.C[v.k].tir ? 0 : .08, benit: .09, ecu: .1, lent: D.C[v.k].tir ? 0 : .1, faible: .09 }[s]; if (g > w) { w = g; m = { t: 'sort', s, x: v.x, y: v.y }; } } } if (m && w > enjeu * .035 && w > D.S[m.s].e * 2) return m; }
    if (peutTirer(B, t)) { let m = null, w = -1; for (const v of E) { const q = moy(degats(B, t, v, { tir: 1 })) * (D.C[t.k].cap.includes('double') ? 2 : 1), g = prix(v, q) * (D.C[v.k].tir ? 1.25 : 1); if (g > w) { w = g; m = { t: 'tir', v: v.id }; } } return m; }
    const P = portee(B, t); let m = null, w = -1e9; for (const v of E) for (const [x, y] of voisins(v.x, v.y)) { const p = P.get(y * W + x); if (!p) continue; const q = moy(degats(B, t, v, { pas: p.d })); let g = prix(v, q) * (D.C[v.k].tir ? 1.4 : 1); const r = Object.assign({}, v, { n: v.n - morts(v, q) }); if (r.n > 0 && (v.rip > 0 || D.C[v.k].cap.includes('ripostes')) && !D.C[t.k].cap.includes('sansriposte')) g -= prix(t, moy(degats(B, r, t, {}))) * .8; g -= p.d * .01; if (g > w) { w = g; m = { t: 'coup', v: v.id, x, y }; } }
    const def = B.murs && c === 1 && B.murs.some((z) => z > 0); if (m && (w > 0 || !def)) return m; if (def && !m) return { t: 'garde' };
    if (def) return { t: 'garde' };
    /* s'approcher : distance réelle si possible */
    let b = null, bd = 1e9; const cible = E.slice().sort((p, q) => dist(t, p) - dist(t, q))[0]; const R = route(B, t, E); for (const [k, p] of P) { const x = k % W, y = k / W | 0, d = R ? (R.has(k) ? R.get(k) : 99) : dist({ x, y }, cible) + Math.abs(y - 4) * .01; if (d < bd - 1e-6 || (Math.abs(d - bd) < 1e-6 && p.d < P.get(b).d)) { bd = d; b = k; } }
    if (b === null || P.get(b).d === 0) return { t: t.attendu ? 'garde' : 'attend' }; return { t: 'va', x: b % W, y: b / W | 0 };
  }
  function route(B, t, E) { if (D.C[t.k].vol) return null; const R = new Map(), F = []; for (const v of E) for (const [x, y] of voisins(v.x, v.y)) if (!R.has(y * W + x) && !bloque(B, t, x, y)) { R.set(y * W + x, 1); F.push([x, y]); } while (F.length) { const [x, y] = F.shift(), d = R.get(y * W + x); for (const [a, b] of voisins(x, y)) if (!R.has(b * W + a) && !bloque(B, t, a, b)) { R.set(b * W + a, d + 1); F.push([a, b]); } } return R.has(t.y * W + t.x) ? R : null; }
  function termine(B) { let i = 0; while (!B.fin && i++ < 4000) joue(B, pense(B)); if (!B.fin) B.fin = { g: 1 }; return B; }
  const survivants = (B, c) => { const o = []; for (const t of B.T) if (t.c === c && t.n > 0) { const e = o.find((q) => q.k === t.k); if (e) e.n += t.n; else o.push({ k: t.k, n: t.n }); } return o; };
  const X = { W, H, MUR, neuf, joue, pense, termine, survivants, actif, vivants, en, voisins, dist, portee, chemin, peutTirer, degats, morts, vit, cibles, peutSort, force, bloque, attq, defs, reste };
  if (typeof module !== 'undefined') module.exports = X; racine.Combat = X;
})(typeof window !== 'undefined' ? window : globalThis);
