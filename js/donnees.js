/* Données : créatures, bâtiments, sorts, artefacts, compétences, héros. Aucun calcul ici. */
(function (racine) {
  const RES = { or: 'Or', bois: 'Bois', pierre: 'Pierre', cristal: 'Cristal' };
  const CAMPS = { royaume: { nom: 'Le Royaume', d: 'Chevaliers, griffons et anges. Solide, régulier, bon en défense.', villes: ['Hautecour', 'Clairval', 'Montfaucon'] }, necropole: { nom: 'La Nécropole', d: 'Squelettes, vampires et dragons d’os. Ses morts se relèvent après chaque victoire.', villes: ['Mortelune', 'Val-Cendre', 'Noirfosse'] } };
  /* r rang, a attaque, d défense, pv, dg dégâts, v vitesse, c croissance par semaine, prix */
  const C = {
    piquier: { nom: 'Piquier', pl: 'Piquiers', camp: 'royaume', r: 1, a: 4, d: 5, pv: 10, dg: [1, 3], v: 4, c: 14, prix: { or: 60 }, cap: ['pique'], dit: 'Sa pique annule l’élan des charges.' },
    archer: { nom: 'Archer', pl: 'Archers', camp: 'royaume', r: 2, a: 6, d: 3, pv: 10, dg: [2, 3], v: 4, c: 9, prix: { or: 110 }, tir: 16, dit: 'Tire de loin. Faible au corps à corps.' },
    griffon: { nom: 'Griffon', pl: 'Griffons', camp: 'royaume', r: 3, a: 8, d: 8, pv: 25, dg: [3, 6], v: 6, vol: 1, c: 7, prix: { or: 210 }, cap: ['ripostes'], dit: 'Vole et riposte à chaque attaque reçue.' },
    homme: { nom: 'Homme d’armes', pl: 'Hommes d’armes', camp: 'royaume', r: 4, a: 11, d: 12, pv: 36, dg: [6, 9], v: 5, c: 4, prix: { or: 330 }, dit: 'Le mur de l’armée.' },
    cavalier: { nom: 'Cavalier', pl: 'Cavaliers', camp: 'royaume', r: 5, a: 15, d: 14, pv: 78, dg: [13, 19], v: 7, c: 2, prix: { or: 950 }, cap: ['charge'], dit: 'Charge : +6 % de dégâts par case parcourue.' },
    ange: { nom: 'Ange', pl: 'Anges', camp: 'royaume', r: 6, a: 20, d: 19, pv: 180, dg: [36, 46], v: 9, vol: 1, c: 1, prix: { or: 2900, cristal: 1 }, dit: 'Traverse le champ de bataille en un tour.' },
    squelette: { nom: 'Squelette', pl: 'Squelettes', camp: 'necropole', r: 1, a: 5, d: 4, pv: 9, dg: [1, 3], v: 4, c: 14, prix: { or: 60 }, mort: 1, dit: 'Nombreux, bon marché, sans peur.' },
    zombie: { nom: 'Zombie', pl: 'Zombies', camp: 'necropole', r: 2, a: 5, d: 5, pv: 18, dg: [2, 4], v: 3, c: 9, prix: { or: 110 }, mort: 1, cap: ['maladie'], dit: 'Lent. Ses coups affaiblissent la cible.' },
    spectre: { nom: 'Spectre', pl: 'Spectres', camp: 'necropole', r: 3, a: 8, d: 7, pv: 23, dg: [3, 6], v: 6, vol: 1, c: 7, prix: { or: 210 }, mort: 1, cap: ['regen'], dit: 'Vole et se soigne à chaque tour.' },
    vampire: { nom: 'Vampire', pl: 'Vampires', camp: 'necropole', r: 4, a: 11, d: 10, pv: 32, dg: [5, 8], v: 6, vol: 1, c: 4, prix: { or: 400 }, mort: 1, cap: ['drain', 'sansriposte'], dit: 'Vole la vie. On ne peut pas lui riposter.' },
    liche: { nom: 'Liche', pl: 'Liches', camp: 'necropole', r: 5, a: 14, d: 11, pv: 56, dg: [11, 16], v: 5, c: 2, prix: { or: 850 }, mort: 1, tir: 12, cap: ['nuage'], dit: 'Son tir blesse aussi les voisins de la cible.' },
    dragonos: { nom: 'Dragon d’os', pl: 'Dragons d’os', camp: 'necropole', r: 6, a: 19, d: 17, pv: 200, dg: [36, 52], v: 9, vol: 1, c: 1, prix: { or: 2700, cristal: 1 }, mort: 1, dit: 'La terreur des plaines.' },
    gobelin: { nom: 'Gobelin', pl: 'Gobelins', camp: 'neutre', r: 1, a: 4, d: 3, pv: 6, dg: [1, 3], v: 5, c: 14, prix: { or: 45 }, dit: 'Vif et lâche.' },
    loup: { nom: 'Loup', pl: 'Loups', camp: 'neutre', r: 2, a: 7, d: 4, pv: 12, dg: [2, 4], v: 7, c: 9, prix: { or: 110 }, dit: 'Rapide. Mord avant tout le monde.' },
    elfe: { nom: 'Elfe', pl: 'Elfes', camp: 'neutre', r: 3, a: 9, d: 5, pv: 15, dg: [3, 5], v: 6, c: 7, prix: { or: 230 }, tir: 24, cap: ['double'], dit: 'Tire deux flèches par tour.' },
    golem: { nom: 'Golem', pl: 'Golems', camp: 'neutre', r: 3, a: 9, d: 10, pv: 32, dg: [4, 6], v: 3, c: 6, prix: { or: 240 }, cap: ['antimagie'], dit: 'La magie glisse sur lui : dégâts divisés par deux.' },
    ogre: { nom: 'Ogre', pl: 'Ogres', camp: 'neutre', r: 4, a: 13, d: 8, pv: 44, dg: [6, 12], v: 4, c: 4, prix: { or: 320 }, dit: 'Tape fort, pense peu.' },
    dragon: { nom: 'Dragon vert', pl: 'Dragons verts', camp: 'neutre', r: 6, a: 18, d: 18, pv: 180, dg: [38, 48], v: 9, vol: 1, c: 1, prix: { or: 2600, cristal: 1 }, dit: 'Il garde ce qu’il aime : tout.' }
  };
  for (const k in C) { const c = C[k]; c.id = k; c.cap = c.cap || []; c.val = Math.round(4 * Math.sqrt((c.dg[0] + c.dg[1]) / 2 * (1 + c.a * .05) * c.pv * (1 + c.d * .05)) * (c.tir ? 1.3 : 1) * (c.vol ? 1.12 : 1) * (1 + (c.v - 5) * .04) * (c.cap.includes('drain') ? 1.2 : 1)); }
  const RANGS = { royaume: ['piquier', 'archer', 'griffon', 'homme', 'cavalier', 'ange'], necropole: ['squelette', 'zombie', 'spectre', 'vampire', 'liche', 'dragonos'] };
  const NB = { royaume: ['Caserne', 'Champ de tir', 'Tour aux griffons', 'Salle d’armes', 'Écuries', 'Portail céleste'], necropole: ['Ossuaire', 'Cimetière', 'Tombeau des plaintes', 'Manoir', 'Mausolée', 'Fosse aux dragons'] };
  const B = {
    hotel1: { nom: 'Hôtel de ville', d: '500 or par jour.', prix: {}, or: 500 },
    hotel2: { nom: 'Prévôté', d: '1000 or par jour.', prix: { or: 2000 }, or: 1000, req: ['hotel1', 'taverne'] },
    hotel3: { nom: 'Palais', d: '2000 or par jour.', prix: { or: 5000, cristal: 3 }, or: 2000, req: ['hotel2', 'marche', 'mage1'] },
    taverne: { nom: 'Taverne', d: 'On y engage de nouveaux héros.', prix: { or: 500, bois: 5 } },
    marche: { nom: 'Marché', d: 'Échange une ressource contre une autre.', prix: { or: 500, bois: 5 } },
    rempart: { nom: 'Remparts', d: 'Murs et tour de tir quand la ville est assiégée.', prix: { or: 2500, pierre: 10 } },
    citadelle: { nom: 'Citadelle', d: 'Une moitié de créatures en plus chaque semaine, murs plus solides.', prix: { or: 3000, bois: 5, pierre: 10 }, req: ['rempart'] },
    mage1: { nom: 'Tour des mages', d: 'Trois sorts du premier cercle. Rend toute l’énergie.', prix: { or: 1500, bois: 5, pierre: 5 } },
    mage2: { nom: 'Tour des mages, 2ᵉ étage', d: 'Deux sorts du deuxième cercle.', prix: { or: 1500, bois: 3, pierre: 3, cristal: 3 }, req: ['mage1'] },
    mage3: { nom: 'Tour des mages, 3ᵉ étage', d: 'Deux sorts du troisième cercle.', prix: { or: 2500, bois: 5, pierre: 5, cristal: 6 }, req: ['mage2'] },
    d1: { prix: { or: 500 } }, d2: { prix: { or: 1000, bois: 5 }, req: ['d1'] }, d3: { prix: { or: 1200, pierre: 5 }, req: ['d2'] }, d4: { prix: { or: 2200, bois: 5, pierre: 5 }, req: ['d3'] }, d5: { prix: { or: 4000, bois: 10, cristal: 3 }, req: ['d4', 'mage1'] }, d6: { prix: { or: 8000, bois: 10, pierre: 10, cristal: 8 }, req: ['d5', 'rempart'] }
  };
  function batNom(b, camp) { return b[0] === 'd' && b.length === 2 ? NB[camp][b[1] - 1] : B[b].nom; }
  function batDit(b, camp) { return b[0] === 'd' && b.length === 2 ? 'Recrute : ' + C[RANGS[camp][b[1] - 1]].pl.toLowerCase() + '.' : B[b].d; }
  /* cible : e ennemi, a allié, z zone, 0 carte */
  const S = {
    fleche: { nom: 'Trait de feu', c: 1, e: 5, cible: 'e', dg: [10, 10], d: 'Blesse une troupe.' },
    hate: { nom: 'Hâte', c: 1, e: 6, cible: 'a', eff: 1, d: 'Une troupe avance de 3 cases de plus.' },
    benit: { nom: 'Bénédiction', c: 1, e: 5, cible: 'a', eff: 1, d: 'Une troupe fait toujours ses dégâts les plus forts.' },
    ecu: { nom: 'Écu de lumière', c: 1, e: 5, cible: 'a', eff: 1, d: 'Une troupe subit 30 % de dégâts en moins.' },
    lent: { nom: 'Lenteur', c: 1, e: 6, cible: 'e', eff: 1, d: 'Une troupe avance deux fois moins loin.' },
    soin: { nom: 'Soin', c: 2, e: 8, cible: 'a', soin: [15, 12], d: 'Soigne une troupe et relève quelques blessés.' },
    eclair: { nom: 'Éclair', c: 2, e: 10, cible: 'e', dg: [25, 20], d: 'Frappe durement une troupe.' },
    faible: { nom: 'Faiblesse', c: 2, e: 8, cible: 'e', eff: 1, d: 'Une troupe perd 6 en attaque.' },
    retour: { nom: 'Retour au foyer', c: 2, e: 14, cible: '0', d: 'Sur la carte : le héros rentre dans sa ville la plus proche.' },
    boule: { nom: 'Boule de feu', c: 3, e: 15, cible: 'z', dg: [20, 13], d: 'Brûle une case et toutes ses voisines, amis compris.' },
    releve: { nom: 'Relever les morts', c: 3, e: 18, cible: 'a', soin: [50, 26], mort: 1, d: 'Ramène au combat une grande partie des tombés d’une troupe.' },
    foudre: { nom: 'Colère du ciel', c: 3, e: 22, cible: 'e', dg: [60, 36], d: 'Le plus violent des sorts.' }
  };
  const A = {
    epee: { nom: 'Épée du serment', a: 2, val: 1 }, hache: { nom: 'Hache du bûcheron roi', a: 4, val: 2 }, lame: { nom: 'Lame du crépuscule', a: 6, p: 1, val: 3 },
    bouclier: { nom: 'Bouclier de chêne', d: 2, val: 1 }, cuirasse: { nom: 'Cuirasse ancienne', d: 4, val: 2 }, ecaille: { nom: 'Manteau d’écailles', d: 5, s: 1, val: 3 },
    baton: { nom: 'Bâton de sureau', p: 2, val: 1 }, orbe: { nom: 'Orbe des marées', p: 3, s: 1, val: 2 }, couronne: { nom: 'Couronne des sages', p: 3, s: 3, val: 3 },
    livre: { nom: 'Livre relié de peau', s: 2, val: 1 }, bottes: { nom: 'Bottes de sept lieues', pm: 300, val: 2 }, bourse: { nom: 'Bourse sans fond', or: 400, val: 2 }, coeur: { nom: 'Cœur de dragon', a: 3, d: 3, p: 2, s: 2, val: 3 }
  };
  function arteDit(a) { const q = A[a], L = []; if (q.a) L.push('attaque +' + q.a); if (q.d) L.push('défense +' + q.d); if (q.p) L.push('puissance +' + q.p); if (q.s) L.push('savoir +' + q.s); if (q.pm) L.push('déplacement +20 %'); if (q.or) L.push(q.or + ' or par jour'); return L.join(', '); }
  const K = {
    assaut: { nom: 'Assaut', n: [10, 20, 30], d: 'dégâts au corps à corps +% %' }, archerie: { nom: 'Archerie', n: [15, 30, 45], d: 'dégâts de tir +% %' }, armure: { nom: 'Armure', n: [7, 14, 21], d: 'dégâts subis −% %' }, magie: { nom: 'Haute magie', n: [15, 30, 50], d: 'effet des sorts +% %' }, marche: { nom: 'Longue marche', n: [10, 20, 30], d: 'déplacement +% %' }, vue: { nom: 'Vigie', n: [2, 3, 5], d: 'voit % cases plus loin' }, finances: { nom: 'Intendance', n: [150, 300, 500], d: '% or par jour' }, moral: { nom: 'Commandement', n: [8, 14, 20], d: '% % de chances d’agir deux fois', camp: 'royaume' }, necro: { nom: 'Nécromancie', n: [10, 18, 26], d: '% % des vaincus reviennent en squelettes', camp: 'necropole' }
  };
  const compDit = (k, n) => K[k].d.replace('%', K[k].n[n - 1]);
  const H = [
    ['Aliénor', 'royaume', 'moral'], ['Gauvain', 'royaume', 'assaut'], ['Isaure', 'royaume', 'archerie'], ['Thibaud', 'royaume', 'armure'], ['Mahaut', 'royaume', 'finances'], ['Renaud', 'royaume', 'marche'], ['Bérengère', 'royaume', 'magie'],
    ['Morgause', 'necropole', 'necro'], ['Wulfram', 'necropole', 'assaut'], ['Séléné', 'necropole', 'magie'], ['Ossian', 'necropole', 'armure'], ['Lazare', 'necropole', 'marche'], ['Hécube', 'necropole', 'finances'], ['Balthus', 'necropole', 'vue']
  ].map(([nom, camp, k], id) => ({ id, nom, camp, k }));
  const D = { RES, CAMPS, C, RANGS, B, batNom, batDit, S, A, arteDit, K, compDit, H };
  if (typeof module !== 'undefined') module.exports = D; racine.Donnees = D;
})(typeof window !== 'undefined' ? window : globalThis);
