/* Règles de la carte : jours, héros, villes, trésors. L'état J est un simple objet enregistrable. Aucune image ici. */
(function (racine) {
  const D = racine.Donnees || require('./donnees.js'), X = racine.Combat || require('./combat.js');
  const PLACES = 6, HEROS_MAX = 4;
  const alea = (J) => { J.g = (J.g + 0x6D2B79F5) | 0; let t = Math.imul(J.g ^ (J.g >>> 15), 1 | J.g); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const pioche = (J, L) => L[alea(J) * L.length | 0], cle = (x, y) => x + ',' + y;
  const carte = (J) => (racine.Cartes || require('./cartes.js')).find((c) => c.id === J.c);
  const DEP = [{ or: 12000, bois: 20, pierre: 20, cristal: 8 }, { or: 8000, bois: 12, pierre: 12, cristal: 4 }, { or: 6000, bois: 10, pierre: 10, cristal: 3 }];
  /* o : { c carte, camp (0 : royaume, 1 : nécropole), diff 0-2, graine } ; joueur 0 = humain */
  function neuve(o) {
    const M = (racine.Cartes || require('./cartes.js')).find((c) => c.id === o.c), camps = o.camp ? ['necropole', 'royaume'] : ['royaume', 'necropole'];
    const J = { v: 1, c: M.id, g: o.graine | 0, jour: 1, tour: 0, diff: o.diff, J: camps.map((camp, i) => ({ camp, ia: o.auto || i ? 1 : 0, res: Object.assign({}, i && !o.auto ? DEP[2 - o.diff] : DEP[o.auto ? 1 : o.diff]), vu: Array(M.h).fill('0'.repeat(M.w)), vivant: 1, sans: 0 })), H: [], V: [], O: {}, fin: null, pris: [], morts: [] };
    const noms = { royaume: D.CAMPS.royaume.villes.slice(), necropole: D.CAMPS.necropole.villes.slice() };
    for (const t of M.villes) { const camp = t.j >= 0 ? camps[t.j] : t.n % 2 ? 'necropole' : 'royaume', V = { id: J.V.length, nom: noms[camp].shift() || 'Sans-Nom', camp, x: t.x, y: t.y, j: t.j, bat: { hotel1: 1, d1: 1 }, dispo: [0, 0, 0, 0, 0, 0], garn: vide(), fait: 0, sorts: [] }; if (t.j >= 0) { V.bat.d2 = 1; V.bat.taverne = 1; V.garn[0] = { k: D.RANGS[camp][0], n: 20 }; V.garn[1] = { k: D.RANGS[camp][1], n: 8 }; } else { V.bat.d2 = 1; V.garn[0] = { k: D.RANGS[camp][0], n: 40 }; V.garn[1] = { k: D.RANGS[camp][1], n: 24 }; V.garn[2] = { k: D.RANGS[camp][2], n: 9 }; } J.V.push(V); }
    for (const q of M.objets) { const z = Object.assign({}, q); delete z.x; delete z.y; if (z.t === 'monstre') z.n = Math.max(1, Math.round(z.n * [.8, 1, 1.2][o.auto ? 1 : o.diff])); if (z.t === 'mine') z.j = -1; if (z.t === 'demeure') z.dispo = D.C[z.k].c; if (z.t === 'arte') z.a = tireArte(J, z.r); J.O[cle(q.x, q.y)] = z; }
    J.V.forEach((V) => croit(J, V)); [0, 1].forEach((j) => { const V = J.V.find((v) => v.j === j); offre(J, j); const h = engage(J, j, J.J[j].tav.shift(), V, 1); h.armee[0] = { k: D.RANGS[V.camp][0], n: 26 }; h.armee[1] = { k: D.RANGS[V.camp][1], n: 10 }; offre(J, j); });
    J.J.forEach((_, j) => { J.V.filter((v) => v.j === j).forEach((v) => voit(J, j, v.x, v.y, 6)); }); debutJour(J, 0); return J;
  }
  const vide = () => [null, null, null, null, null, null];
  function tireArte(J, r) { const L = Object.keys(D.A).filter((a) => D.A[a].val === r && !J.pris.includes(a)); const a = pioche(J, L.length ? L : Object.keys(D.A).filter((q) => D.A[q].val === r)); J.pris.push(a); return a; }
  function offre(J, j) { const L = D.H.filter((h) => !J.H.some((q) => q.id === h.id) && !J.J.some((p) => (p.tav || []).includes(h.id))), c = J.J[j].camp, A = L.filter((h) => h.camp === c), T = J.J[j].tav = (J.J[j].tav || []).filter((i) => !J.H.some((q) => q.id === i)); while (T.length < 2 && L.length) { const s = A.length && (T.length === 0 || alea(J) < .5) ? A : L, h = pioche(J, s); L.splice(L.indexOf(h), 1); if (A.includes(h)) A.splice(A.indexOf(h), 1); T.push(h.id); } }
  function engage(J, j, id, V, gratuit) {
    const f = D.H.find((h) => h.id === id), r = f.camp === 'royaume'; if (!gratuit) J.J[j].res.or -= 2500; const h = { id, nom: f.nom, camp: f.camp, j, x: V.x, y: V.y, a: r ? 2 : 1, d: r ? 2 : 1, p: r ? 1 : 2, s: r ? 1 : 2, niv: 1, xp: 0, pm: 0, mana: 0, armee: vide(), arte: [], comp: { [f.k]: 1 }, sorts: ['fleche'], attente: 0 }; h.armee[0] = { k: D.RANGS[f.camp][0], n: 12 + (alea(J) * 8 | 0) }; h.mana = manaMax(h); h.pm = pmMax(h); J.H.push(h); visite(J, h, V); voit(J, j, h.x, h.y, vue(h)); return h;
  }
  const total = (h, q) => h[q] + h.arte.reduce((s, a) => s + (D.A[a][q] || 0), 0), nk = (h, k) => (h.comp[k] ? D.K[k].n[h.comp[k] - 1] : 0);
  const manaMax = (h) => total(h, 's') * 10, pmMax = (h) => Math.round((1500 + h.arte.reduce((s, a) => s + (D.A[a].pm || 0), 0)) * (1 + nk(h, 'marche') / 100)), vue = (h) => 5 + nk(h, 'vue');
  const fiche = (h) => h && { a: total(h, 'a'), d: total(h, 'd'), p: total(h, 'p'), s: total(h, 's'), mana: h.mana, comp: h.comp, sorts: h.sorts.slice(), nom: h.nom, camp: h.camp, id: h.id };
  const valArmee = (A) => A.reduce((s, q) => s + (q ? q.n * D.C[q.k].val : 0), 0), force = (h) => valArmee(h.armee) * (1 + (total(h, 'a') + total(h, 'd')) * .025 + total(h, 'p') * .012 + h.niv * .01);
  function voit(J, j, x, y, r) { const M = carte(J), P = J.J[j]; for (let b = Math.max(0, y - r); b <= Math.min(M.h - 1, y + r); b++) { let l = P.vu[b]; for (let a = Math.max(0, x - r); a <= Math.min(M.w - 1, x + r); a++) if (l[a] === '0' && (a - x) ** 2 + (b - y) ** 2 <= r * r + r) l = l.slice(0, a) + '1' + l.slice(a + 1); P.vu[b] = l; } }
  const connu = (J, j, x, y) => J.J[j].vu[y] && J.J[j].vu[y][x] === '1';
  const aVue = (J, j, x, y) => J.H.some((h) => h.j === j && (h.x - x) ** 2 + (h.y - y) ** 2 <= (vue(h) + 1) ** 2) || J.V.some((v) => v.j === j && (v.x - x) ** 2 + (v.y - y) ** 2 <= 49);
  /* ---- terrain ---- */
  const MUR = '^T~#', libre = (M, x, y) => y >= 0 && x >= 0 && y < M.h && x < M.w && !MUR.includes(M.sol[y][x]);
  const cout = (M, x, y) => (M.sol[y][x] === ':' ? 70 : M.bio[y][x] === '2' ? 125 : 100);
  function garde(J, x, y) { for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) { const o = J.O[cle(x + a, y + b)]; if (o && o.t === 'monstre') return [x + a, y + b]; } return null; }
  /* plus courts chemins depuis un héros ; ia : ne s'arrête pas à l'inconnu */
  function chemins(J, h, o) {
    o = o || {}; const M = carte(J), R = new Map([[h.y * M.w + h.x, { d: 0 }]]), F = [[0, h.x, h.y]], occ = new Map(); J.H.forEach((q) => { if (q !== h) occ.set(q.y * M.w + q.x, q); }); const max = o.max || 1e9;
    const pousse = (e) => { let i = F.push(e) - 1; while (i) { const p = (i - 1) >> 1; if (F[p][0] <= F[i][0]) break; [F[p], F[i]] = [F[i], F[p]]; i = p; } }, tire = () => { const t = F[0], z = F.pop(); if (F.length) { F[0] = z; let i = 0; for (;;) { let k = 2 * i + 1; if (k >= F.length) break; if (k + 1 < F.length && F[k + 1][0] < F[k][0]) k++; if (F[i][0] <= F[k][0]) break; [F[k], F[i]] = [F[i], F[k]]; i = k; } } return t; };
    while (F.length) {
      const [d, x, y] = tire(), k = y * M.w + x, c = R.get(k); if (d > c.d) continue; if (c.arret) { if (c.g) { const q = c.g[1] * M.w + c.g[0]; if (q !== k && (!R.has(q) || R.get(q).d > d + 1)) R.set(q, { d: d + 1, de: k, arret: true, g: c.g }); } continue; }
      for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) {
        if (!a && !b) continue; const X1 = x + a, Y1 = y + b, K = Y1 * M.w + X1; if (!libre(M, X1, Y1) || (!o.tout && !connu(J, h.j, X1, Y1))) continue; if (a && b && !libre(M, X1, y) && !libre(M, x, Y1)) continue;
        const nd = d + cout(M, X1, Y1) * (a && b ? 1.41 : 1); if (nd > max || (R.has(K) && R.get(K).d <= nd)) continue; const ob = J.O[cle(X1, Y1)], q = occ.get(K), v = J.V.find((w) => w.x === X1 && w.y === Y1); const g = !o.sansGarde && garde(J, X1, Y1);
        const vq = q && (q.j === h.j || connu(J, h.j, X1, Y1)); R.set(K, { d: nd, de: k, arret: !!(ob || vq || g || (v && v.j !== h.j)), g }); pousse([nd, X1, Y1]);
      }
    }
    return R;
  }
  function trajet(J, R, x, y) { const w = carte(J).w, L = []; let k = y * w + x; if (!R.has(k)) return null; while (R.get(k).de !== undefined) { L.unshift([k % w, k / w | 0]); k = R.get(k).de; } return L; }
  /* un pas ; renvoie un événement ou null. L'événement « combat » attend finCombat ; « coffre » attend coffre(). */
  function pas(J, h, x, y) {
    const M = carte(J), c = Math.round(cout(M, x, y) * (x !== h.x && y !== h.y ? 1.41 : 1)); if (h.pm < c) return { t: 'fatigue' }; const o = J.O[cle(x, y)], q = J.H.find((z) => z !== h && z.x === x && z.y === y), v = J.V.find((z) => z.x === x && z.y === y);
    const g = garde(J, x, y); if (g) return { t: 'combat', contre: 'monstre', x: g[0], y: g[1] };      // on se bat avant d'avancer
    if (q && q.j === h.j) return { t: 'echange', h: q }; if (q && !v) { h.pm -= c; return { t: 'combat', contre: 'heros', d: q.id }; }
    if (v && v.j !== h.j) { h.pm -= c; const A = defense(J, v); if (A.length) return { t: 'combat', contre: 'ville', v: v.id }; prend(J, h, v); h.x = x; h.y = y; voit(J, h.j, x, y, vue(h)); return { t: 'prise', v: v.id }; }
    h.pm -= c; if (!(o && o.t === 'coffre')) { h.x = x; h.y = y; } voit(J, h.j, x, y, vue(h)); let e = null; if (o) e = o.t === 'coffre' ? { t: 'coffre', x, y, v: o.v } : ramasse(J, h, x, y, o); if (v) { visite(J, h, v); e = { t: 'ville', v: v.id }; }
    return e;
  }
  const defense = (J, v) => { const q = J.H.find((h) => h.x === v.x && h.y === v.y && h.j === v.j), L = []; for (const s of [...(q ? q.armee : []), ...v.garn]) if (s) { const e = L.find((z) => z.k === s.k); if (e) e.n += s.n; else L.push({ k: s.k, n: s.n }); } return L.sort((a, b) => b.n * D.C[b.k].val - a.n * D.C[a.k].val).slice(0, 9); };
  const LOT = { or: [500, 1000], bois: [4, 8], pierre: [4, 8], cristal: [2, 4] }, PAR_JOUR = { or: 750, bois: 2, pierre: 2, cristal: 1 };
  function ramasse(J, h, x, y, o) {
    const P = J.J[h.j], k = cle(x, y), sem = Math.floor((J.jour - 1) / 7);
    if (o.t === 'res') { const [a, b] = LOT[o.r]; let n = a + Math.round(alea(J) * (b - a)); if (o.r === 'or') n = Math.round(n / 50) * 50; P.res[o.r] += n; delete J.O[k]; return { t: 'gain', r: o.r, n }; }
    if (o.t === 'arte') { delete J.O[k]; h.arte.push(o.a); return { t: 'arte', a: o.a }; }
    if (o.t === 'mine') { if (o.j === h.j) return null; o.j = h.j; return { t: 'mine', r: o.r }; }
    if (o.t === 'demeure') return { t: 'demeure', x, y };
    if (o.t === 'fontaine') { if (h.mana >= manaMax(h)) return null; h.mana = manaMax(h); return { t: 'dit', d: 'L’eau est glacée. ' + h.nom + ' retrouve toute son énergie.' }; }
    if (o.t === 'tour') { if (o['v' + h.j]) return null; o['v' + h.j] = 1; voit(J, h.j, x, y, 13); return { t: 'dit', d: 'Du haut de la tour, on voit loin.' }; }
    if (o.t === 'moulin') { if (o.sem === sem) return null; o.sem = sem; const r = pioche(J, ['bois', 'pierre', 'cristal']), n = r === 'cristal' ? 2 : 4; P.res[r] += n; return { t: 'gain', r, n, m: 1 }; }
    if (o.t === 'sanct' || o.t === 'ecole') { o.vus = o.vus || []; if (o.vus.includes(h.id)) return null; o.vus.push(h.id); if (o.t === 'ecole') return { t: 'xp', n: 1000, niv: gagneXp(J, h, 1000) }; h[o.q]++; return { t: 'dit', d: h.nom + ' gagne 1 en ' + { a: 'attaque', d: 'défense', p: 'puissance', s: 'savoir' }[o.q] + '.' }; }
    return null;
  }
  function coffre(J, h, x, y, choix) { const o = J.O[cle(x, y)], M = carte(J); if (!o) return; delete J.O[cle(x, y)]; h.x = x; h.y = y; if (choix === 'or') { J.J[h.j].res.or += o.v; return { n: 0 }; } return { n: gagneXp(J, h, o.v - 500) }; }
  const seuil = (n) => (n <= 1 ? 0 : Math.round((800 * (n - 1) + 150 * (n - 1) * (n - 1)) / 50) * 50);
  function gagneXp(J, h, n) { h.xp += Math.round(n); let k = 0; while (h.xp >= seuil(h.niv + 1) && h.niv < 30) { h.niv++; k++; const p = h.camp === 'royaume' ? [.35, .35, .15, .15] : [.2, .2, .32, .28]; let r = alea(J), i = 0; while (i < 3 && r >= p[i]) r -= p[i++]; h[['a', 'd', 'p', 's'][i]]++; h.attente = h.attente || 0; h.attente++; if (J.J[h.j].ia) { choisit(J, h, choix(J, h)[0]); } } return k; }
  /* deux compétences proposées ; même réponse tant qu'on n'a pas choisi */
  function choix(J, h) { if (h.prop) return h.prop; const T = Object.keys(D.K).filter((k) => !D.K[k].camp || D.K[k].camp === h.camp), nb = Object.keys(h.comp).length, L = T.filter((k) => (h.comp[k] || 0) < 3 && (h.comp[k] || nb < 6)), o = []; while (o.length < 2 && L.length) { const k = pioche(J, L); L.splice(L.indexOf(k), 1); o.push(k); } return (h.prop = o); }
  function choisit(J, h, k) { if (k) h.comp[k] = (h.comp[k] || 0) + 1; h.attente--; delete h.prop; }
  /* ---- combats ---- */
  function prepare(J, h, e) {
    let d = null, A, siege = 0; if (e.contre === 'monstre') { const o = J.O[cle(e.x, e.y)], n = Math.min(o.n, o.n > 60 ? 5 : o.n > 24 ? 4 : o.n > 7 ? 3 : o.n > 2 ? 2 : 1); A = [...Array(n).keys()].map((i) => ({ k: o.k, n: Math.floor(o.n / n) + (i < o.n % n ? 1 : 0) })); }
    else if (e.contre === 'heros') { d = J.H.find((q) => q.id === e.d); A = d.armee; } else { const v = J.V[e.v]; A = defense(J, v); d = J.H.find((q) => q.x === v.x && q.y === v.y && q.j === v.j) || null; siege = v.bat.citadelle ? 2 : v.bat.rempart ? 1 : 0; }
    return X.neuf({ graine: (alea(J) * 2 ** 31) | 0, h0: fiche(h), h1: fiche(d), a0: h.armee, a1: A, siege, sol: ['prairie', 'neige', 'lande', 'automne'][+carte(J).bio[h.y][h.x]] });
  }
  /* applique le résultat ; fuite : l'assaillant s'est retiré */
  function finCombat(J, h, e, B) {
    const R = { gagne: B.fin.g === 0, xp: 0, niv: 0, arte: [], releves: null }, d = e.contre === 'heros' ? J.H.find((q) => q.id === e.d) : e.contre === 'ville' ? J.H.find((q) => q.x === J.V[e.v].x && q.y === J.V[e.v].y && q.j === J.V[e.v].j) : null, S0 = X.survivants(B, 0), S1 = X.survivants(B, 1);
    const xp = (c) => Object.entries(B.pertes[c]).reduce((s, [k, n]) => s + n * D.C[k].pv, 0); h.mana = B.H[0] ? B.H[0].mana : h.mana; if (d && B.H[1]) d.mana = B.H[1].mana;
    const sauve1 = (q) => { const L = J.V.filter((v) => v.j === q.j && !(e.contre === 'ville' && v.id === e.v) && !J.H.some((z) => z !== q && z.x === v.x && z.y === v.y)); if (!L.length) return false; L.sort((a, b) => Math.hypot(a.x - q.x, a.y - q.y) - Math.hypot(b.x - q.x, b.y - q.y)); q.armee = vide(); q.x = L[0].x; q.y = L[0].y; q.pm = 0; visite(J, q, L[0]); R.sauf = 1; return true; };
    if (R.gagne) {
      ordonne(h, S0); if (nk(h, 'necro')) { let pv = 0; for (const [k, n] of Object.entries(B.pertes[1])) pv += n * Math.min(D.C[k].pv, 40); const n = Math.floor(pv * nk(h, 'necro') / 100 / 14); if (n > 0 && ajoute(h.armee, 'squelette', n)) R.releves = n; }
      R.xp = Math.round(xp(1) * 1.1); if (d && B.fin.fuite === 1 && sauve1(d)) R.xp += 100; else if (d) { R.arte = d.arte.slice(); h.arte.push(...d.arte); R.xp += 300 + d.niv * 50; meurt(J, d); }
      if (e.contre === 'monstre') delete J.O[cle(e.x, e.y)]; if (e.contre === 'ville') { const v = J.V[e.v]; v.garn = vide(); prend(J, h, v); h.x = v.x; h.y = v.y; voit(J, h.j, v.x, v.y, vue(h)); }
      if (e.contre === 'heros' && d) voit(J, h.j, h.x, h.y, vue(h)); R.niv = gagneXp(J, h, R.xp);
    } else {
      if (e.contre === 'monstre') { const o = J.O[cle(e.x, e.y)]; o.n = Math.max(1, S1.reduce((s, q) => s + q.n, 0)); }
      if (d && e.contre === 'heros') ordonne(d, S1); if (e.contre === 'ville') { const v = J.V[e.v], G = vide(); if (d) d.armee = vide(); S1.forEach((q) => { if (!(d && ajoute(d.armee, q.k, q.n))) ajoute(G, q.k, q.n); }); v.garn = G; if (d && !d.armee.some(Boolean)) d.armee[0] = null; }
      if (d) { if (B.fin.fuite !== 0) d.arte.push(...h.arte); R.niv1 = gagneXp(J, d, xp(0) * 1.1 + 300); } if (!(B.fin.fuite === 0 && sauve1(h))) meurt(J, h);
    }
    verifie(J); return R;
  }
  function ordonne(h, S) { const ordre = h.armee.filter(Boolean).map((s) => s.k), A = vide(); let i = 0; for (const k of [...new Set(ordre)]) { const s = S.find((q) => q.k === k); if (s && s.n > 0 && i < PLACES) A[i++] = { k, n: s.n }; } h.armee = A; }
  function meurt(J, h) { J.H.splice(J.H.indexOf(h), 1); J.morts.push(h.nom); }
  function ajoute(A, k, n) { const s = A.find((q) => q && q.k === k); if (s) { s.n += n; return true; } const i = A.indexOf(null); if (i < 0) return false; A[i] = { k, n }; return true; }
  function verifie(J) { J.J.forEach((P, j) => { if (P.vivant && !J.V.some((v) => v.j === j) && !J.H.some((h) => h.j === j)) P.vivant = 0; }); const L = J.J.map((P, j) => j).filter((j) => J.J[j].vivant); if (L.length === 1 && J.fin === null) J.fin = L[0]; }
  /* ---- villes ---- */
  function prend(J, h, v) { v.j = h.j; v.fait = Math.max(v.fait, 0); visite(J, h, v); voit(J, h.j, v.x, v.y, 6); verifie(J); }
  function visite(J, h, v) { if (v.j !== h.j) return; for (const s of v.sorts) if (!h.sorts.includes(s)) h.sorts.push(s); if (v.bat.mage1) h.mana = Math.max(h.mana, manaMax(h)); }
  const crc = (v, i) => { const c = D.C[D.RANGS[v.camp][i]].c; return Math.round(c * (v.bat.citadelle ? 1.5 : 1)); };
  function croit(J, v) { for (let i = 0; i < 6; i++) if (v.bat['d' + (i + 1)]) v.dispo[i] += crc(v, i); }
  const paye = (P, prix, n) => { for (const r in prix) P.res[r] -= prix[r] * (n || 1); }, peut = (P, prix, n) => Object.keys(prix).every((r) => P.res[r] >= prix[r] * (n || 1));
  function etatBat(J, v, b) { if (v.bat[b]) return 'fait'; if ((D.B[b].req || []).some((q) => !v.bat[q])) return 'requis'; if (v.fait === J.jour) return 'demain'; return peut(J.J[v.j], D.B[b].prix) ? 'ok' : 'cher'; }
  function construit(J, v, b) { if (etatBat(J, v, b) !== 'ok') return false; paye(J.J[v.j], D.B[b].prix); v.bat[b] = 1; v.fait = J.jour; if (b[0] === 'd' && b.length === 2) v.dispo[b[1] - 1] = crc(v, b[1] - 1); if (b.startsWith('mage')) { const c = +b[4], L = Object.keys(D.S).filter((s) => D.S[s].c === c && s !== 'fleche'); for (let i = 0; i < (c === 1 ? 3 : 2) && L.length; i++) { const s = pioche(J, L); L.splice(L.indexOf(s), 1); v.sorts.push(s); } J.H.filter((h) => h.x === v.x && h.y === v.y).forEach((h) => visite(J, h, v)); } return true; }
  const maxRecrue = (J, v, i) => { const c = D.C[D.RANGS[v.camp][i]], P = J.J[v.j]; return Math.max(0, Math.min(v.dispo[i], ...Object.keys(c.prix).map((r) => Math.floor(P.res[r] / c.prix[r])))); };
  function recrute(J, v, i, n, A) { n = Math.min(n, maxRecrue(J, v, i)); const k = D.RANGS[v.camp][i]; if (n <= 0) return 0; const h = J.H.find((q) => q.x === v.x && q.y === v.y && q.j === v.j); if (!ajoute(A || (h && (h.armee.some((s) => s && s.k === k) || h.armee.includes(null)) ? h.armee : v.garn), k, n)) return 0; paye(J.J[v.j], D.C[k].prix, n); v.dispo[i] -= n; return n; }
  function recruteDemeure(J, h, x, y, n) { const o = J.O[cle(x, y)], c = D.C[o.k], P = J.J[h.j]; n = Math.min(n, o.dispo, ...Object.keys(c.prix).map((r) => Math.floor(P.res[r] / c.prix[r]))); if (n <= 0 || !ajoute(h.armee, o.k, n)) return 0; paye(P, c.prix, n); o.dispo -= n; return n; }
  const TAUX = { or: 1, bois: 125, pierre: 125, cristal: 250 }, perte = (J, j) => { const n = J.V.filter((v) => v.j === j && v.bat.marche).length; return n > 1 ? .55 : .42; };
  const change = (J, j, de, a) => (de === 'or' ? { donne: Math.round(TAUX[a] / perte(J, j) / 10) * 10, recoit: 1 } : a === 'or' ? { donne: 1, recoit: Math.round(TAUX[de] * perte(J, j)) } : { donne: Math.ceil(TAUX[a] / TAUX[de] / perte(J, j)), recoit: 1 });
  function echange(J, j, de, a, n) { const c = change(J, j, de, a), R = J.J[j].res; n = Math.min(n, Math.floor(R[de] / c.donne)); if (n <= 0) return 0; R[de] -= n * c.donne; R[a] += n * c.recoit; return n; }
  const peutEngager = (J, j, v) => J.J[j].res.or >= 2500 && J.H.filter((h) => h.j === j).length < HEROS_MAX && !J.H.some((h) => h.x === v.x && h.y === v.y);
  /* ---- temps ---- */
  function revenu(J, j) { const R = { or: 0, bois: 0, pierre: 0, cristal: 0 }; for (const v of J.V) if (v.j === j) R.or += v.bat.hotel3 ? 2000 : v.bat.hotel2 ? 1000 : 500; for (const k in J.O) { const o = J.O[k]; if (o.t === 'mine' && o.j === j) R[o.r] += PAR_JOUR[o.r]; } for (const h of J.H) if (h.j === j) R.or += nk(h, 'finances') + h.arte.reduce((s, a) => s + (D.A[a].or || 0), 0); return R; }
  function debutJour(J, j) { for (const h of J.H) if (h.j === j) { h.pm = pmMax(h); h.mana = Math.min(Math.max(h.mana, manaMax(h)), h.mana + 2 + total(h, 's')); const v = J.V.find((q) => q.x === h.x && q.y === h.y); if (v) visite(J, h, v); } }
  function finTour(J) {     // passe au joueur suivant ; renvoie { semaine } si une semaine commence
    const j = J.tour, P = J.J[j]; if (!J.V.some((v) => v.j === j)) { if (++P.sans >= 7) { J.H = J.H.filter((h) => h.j !== j); verifie(J); } } else P.sans = 0; const r = {}; J.tour++; if (J.tour >= J.J.length) { J.tour = 0; J.jour++; J.J.forEach((Q, i) => { const R = revenu(J, i); for (const q in R) Q.res[q] += R[q]; }); if (J.jour % 7 === 1) { r.semaine = Math.floor((J.jour - 1) / 7) + 1; J.V.forEach((v) => croit(J, v)); for (const k in J.O) { const o = J.O[k]; if (o.t === 'demeure') o.dispo += D.C[o.k].c; if (o.t === 'monstre') o.n = Math.ceil(o.n * 1.06); } J.J.forEach((_, i) => { J.J[i].tav = []; }); J.J.forEach((_, i) => offre(J, i)); } } debutJour(J, J.tour); return r;
  }
  function rentre(J, h) { const S = D.S.retour; if (!h.sorts.includes('retour') || h.mana < S.e) return false; const L = J.V.filter((v) => v.j === h.j && !J.H.some((q) => q.x === v.x && q.y === v.y)).sort((a, b) => (a.x - h.x) ** 2 + (a.y - h.y) ** 2 - (b.x - h.x) ** 2 - (b.y - h.y) ** 2); if (!L.length) return false; h.mana -= S.e; h.x = L[0].x; h.y = L[0].y; visite(J, h, L[0]); voit(J, h.j, h.x, h.y, vue(h)); return true; }
  function danger(J, h, e) { const q = e.contre === 'monstre' ? valArmee([{ k: J.O[cle(e.x, e.y)].k, n: J.O[cle(e.x, e.y)].n }]) : e.contre === 'heros' ? force(J.H.find((z) => z.id === e.d)) : valArmee(defense(J, J.V[e.v])) * (J.V[e.v].bat.citadelle ? 1.3 : J.V[e.v].bat.rempart ? 1.18 : 1); return q / Math.max(1, force(h)); }
  const Z = { PLACES, HEROS_MAX, alea, cle, carte, neuve, total, nk, manaMax, pmMax, vue, fiche, valArmee, force, voit, connu, aVue, libre, cout, garde, chemins, trajet, pas, defense, coffre, seuil, choix, choisit, prepare, finCombat, ajoute, visite, crc, etatBat, construit, maxRecrue, recrute, recruteDemeure, change, echange, peutEngager, engage, offre, revenu, finTour, rentre, danger, peut, vide, PAR_JOUR };
  if (typeof module !== 'undefined') module.exports = Z; racine.Regles = Z;
})(typeof window !== 'undefined' ? window : globalThis);
