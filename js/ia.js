/* L'adversaire : bâtit, recrute, puis envoie ses héros vers le meilleur rapport gain / distance. Il ne triche pas sur la carte : il ne voit que ce qu'il a découvert. */
(function (racine) {
  const D = racine.Donnees || require('./donnees.js'), R = racine.Regles || require('./regles.js'), X = racine.Combat || require('./combat.js');
  const ORDRE = ['d2', 'taverne', 'hotel2', 'd3', 'mage1', 'rempart', 'd4', 'marche', 'hotel3', 'citadelle', 'd5', 'mage2', 'd6', 'mage3'];
  function villes(J, j) {
    const P = J.J[j];
    for (const v of J.V.filter((q) => q.j === j)) {
      const E = ORDRE.filter((b) => !v.bat[b]); let b = E.find((q) => R.etatBat(J, v, q) === 'ok'); const voulu = E.find((q) => R.etatBat(J, v, q) !== 'requis');
      if (voulu && R.etatBat(J, v, voulu) === 'cher' && v.bat.marche) for (const r in D.B[voulu].prix) { const m = D.B[voulu].prix[r] - P.res[r]; if (m > 0 && r !== 'or') R.echange(J, j, 'or', r, Math.min(m, 6)); }
      if (voulu && R.etatBat(J, v, voulu) === 'ok') b = voulu; if (b) R.construit(J, v, b);
    }
    const H = J.H.filter((h) => h.j === j), n = Math.min(3, 1 + Math.floor((J.jour + 4) / 7)); for (const v of J.V.filter((q) => q.j === j && q.bat.taverne)) if (H.length < n + (H.length === 0 ? 1 : 0) && P.tav.length && R.peutEngager(J, j, v) && (P.res.or > 5000 || !H.length)) { H.push(R.engage(J, j, P.tav.shift(), v)); break; }
    for (const v of J.V.filter((q) => q.j === j)) { const garde = J.jour % 7 === 0 || J.jour < 3 ? 0 : 1200; for (let i = 5; i >= 0; i--) { let m = R.maxRecrue(J, v, i); if (P.res.or < garde) break; if (m > 0) R.recrute(J, v, i, m); } }
  }
  function prendGarnison(J, h, v, tout) { for (let i = 0; i < 6; i++) { const s = v.garn[i]; if (s && (tout || true) && R.ajoute(h.armee, s.k, s.n)) v.garn[i] = null; } if (h.armee.every(Boolean)) for (let i = 0; i < 6; i++) { const s = v.garn[i]; if (!s) continue; let m = 0; h.armee.forEach((q, a) => { if (q.n * D.C[q.k].val < h.armee[m].n * D.C[h.armee[m].k].val) m = a; }); if (s.n * D.C[s.k].val > h.armee[m].n * D.C[h.armee[m].k].val) { v.garn[i] = h.armee[m]; h.armee[m] = s; } } }
  const but = (J, h, chef, o, k) => {     // intérêt d'un objet
    const P = J.J[h.j]; if (o.t === 'res') return o.r === 'or' ? 700 : 600; if (o.t === 'coffre') return 1300; if (o.t === 'arte') return 900 + 900 * o.r; if (o.t === 'mine') return o.j === h.j ? 0 : (o.r === 'or' ? 4200 : o.r === 'cristal' ? 2200 : 2400) * (o.j >= 0 ? 1.2 : 1);
    if (o.t === 'sanct' || o.t === 'ecole') return (o.vus || []).includes(h.id) ? 0 : chef ? 1100 : 250; if (o.t === 'moulin') return o.sem === Math.floor((J.jour - 1) / 7) ? 0 : 450; if (o.t === 'tour') return o['v' + h.j] ? 0 : 500; if (o.t === 'demeure') return chef && o.dispo > 3 && P.res.or > 2500 && (h.armee.includes(null) || h.armee.some((s) => s && s.k === o.k)) ? 1000 : 0; return 0;
  };
  function cible(J, h, chef, exclus) {
    const M = R.carte(J), C = R.chemins(J, h), f = R.force(h); let best = null, w = 0; const marge = [.72, .82, .88][J.diff] || .8, essai = (x, y, v, e) => { const k = y * M.w + x, c = C.get(k); if (!c || v <= 0 || exclus.has(k)) return; let z = v; if (c.g && !(e && e.contre === 'monstre' && c.g[0] === x && c.g[1] === y)) { const r = R.danger(J, h, { contre: 'monstre', x: c.g[0], y: c.g[1] }); if (r > marge) return; z += 300 - 900 * r * r; } if (e) { const r = R.danger(J, h, e); if (r > marge) return; z -= 1500 * r * r; } z = z / (300 + c.d); if (z > w) { w = z; best = { x, y, d: c.d }; } };
    for (const k in J.O) { const [x, y] = k.split(',').map(Number); if (!R.connu(J, h.j, x, y)) continue; const o = J.O[k]; if (o.t === 'monstre') essai(x, y, 500 + Math.min(1800, R.valArmee([o]) * .35) * (chef ? 1 : .4), { contre: 'monstre', x, y }); else essai(x, y, but(J, h, chef, o)); }
    for (const v of J.V) { if (!R.connu(J, h.j, v.x, v.y)) continue; if (v.j !== h.j) essai(v.x, v.y, v.j < 0 ? 6500 : 12000, R.defense(J, v).length ? { contre: 'ville', v: v.id } : null); else { const g = R.valArmee(v.garn) + v.dispo.reduce((s, n, i) => s + Math.min(n, R.maxRecrue(J, v, i)) * D.C[D.RANGS[v.camp][i]].val, 0) * .8; if (chef && (v.x !== h.x || v.y !== h.y)) essai(v.x, v.y, g > f * .25 ? 900 + g * .9 : 0); } }
    for (const q of J.H) if (q.j !== h.j && R.connu(J, h.j, q.x, q.y) && R.aVue(J, h.j, q.x, q.y) && !J.V.some((v) => v.x === q.x && v.y === q.y)) essai(q.x, q.y, 3500 + R.force(q) * .5, { contre: 'heros', d: q.id });
    /* l'inconnu */
    for (const [k, c] of C) { if (c.arret && c.g) continue; const x = k % M.w, y = k / M.w | 0; let n = 0; for (const [a, b] of [[3, 0], [-3, 0], [0, 3], [0, -3], [5, 0], [-5, 0], [0, 5], [0, -5]]) if (x + a >= 0 && y + b >= 0 && x + a < M.w && y + b < M.h && !R.connu(J, h.j, x + a, y + b)) n++; if (n > 1) essai(x, y, 90 * n * (chef ? 1 : 1.4)); }
    return best && Object.assign(best, { C });
  }
  /* joue le tour du joueur j ; suite(e) est appelée à chaque événement visible (déplacement, combat) */
  function* tour(J, j) {
    villes(J, j); const H = J.H.filter((h) => h.j === j).sort((a, b) => R.force(b) - R.force(a)); let chef = H[0];
    for (const h of H) {
      const v = J.V.find((q) => q.x === h.x && q.y === h.y && q.j === j); if (v && (h === chef || H.length === 1) && (J.jour > 1 || H.length > 1)) prendGarnison(J, h, v); const ex = new Set(); let garde = 0;
      while (J.H.includes(h) && J.fin === null && garde++ < 40) {
        const c = cible(J, h, h === chef, ex); if (!c) break; const T = R.trajet(J, c.C, c.x, c.y); if (!T || !T.length) { ex.add(c.y * R.carte(J).w + c.x); continue; } let bouge = 0, stop = 0;
        for (const [x, y] of T) {
          const e = R.pas(J, h, x, y); if (e && e.t === 'fatigue') { stop = 1; break; } bouge = 1; yield { t: 'pas', h, x, y }; if (!e) continue;
          if (e.t === 'combat') { if (e.contre === 'heros' || e.contre === 'ville' && J.V[e.v].j >= 0) { const B = yield { t: 'bataille', h, e }; const Q = B || X.termine(R.prepare(J, h, e)); const cible0 = e.contre === 'ville' ? J.V[e.v].nom : (J.H.find((q) => q.id === e.d) || {}).nom, r = R.finCombat(J, h, e, Q); yield { t: 'issue', h, e, r, nom: cible0 }; } else R.finCombat(J, h, e, X.termine(R.prepare(J, h, e))); break; }
          if (e.t === 'coffre') R.coffre(J, h, e.x, e.y, h === chef && J.J[j].res.or > 3000 ? 'xp' : 'or'); if (e.t === 'demeure') { const o = J.O[R.cle(e.x, e.y)]; R.recruteDemeure(J, h, e.x, e.y, o.dispo); } if (e.t === 'echange') { stop = 0; ex.add(y * R.carte(J).w + x); } if (e.t === 'ville') { const w = J.V[e.v]; if (h === chef) { for (let i = 5; i >= 0; i--) R.recrute(J, w, i, 999); prendGarnison(J, h, w); } } if (e.t === 'prise') yield { t: 'issue', h, e: { contre: 'ville', v: e.v }, r: { gagne: true }, nom: J.V[e.v].nom }; break;
        }
        if (J.H.includes(h) && h.x === c.x && h.y === c.y) ex.add(c.y * R.carte(J).w + c.x); if (stop) break; if (!bouge) ex.add(c.y * R.carte(J).w + c.x);
      }
    }
  }
  function joueTour(J, j) { const G = tour(J, j); let r = G.next(); while (!r.done) r = G.next(); }
  const Y = { tour, joueTour, villes, cible }; if (typeof module !== 'undefined') module.exports = Y; racine.IA = Y;
})(typeof window !== 'undefined' ? window : globalThis);
