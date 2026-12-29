# Architecture

Page statique, sans bibliothèque ni construction. Les règles ne connaissent pas l'écran et tournent aussi dans Node.

| Fichier | Rôle |
|---|---|
| `js/donnees.js` | Créatures, bâtiments, sorts, artefacts, compétences, héros. `val` = valeur d'une créature, calculée |
| `js/combat.js` | Combat sur 11 × 9 hexagones : `neuf`, `joue(B, action)` renvoie les événements, `pense(B)` choisit pour l'ordinateur, `termine` = combat rapide |
| `js/regles.js` | Carte : chemins, pas, trésors, villes, jours, résultat des combats. État `J` = objet JSON |
| `js/conseil.js` | Le but : les six étapes de la conquête (`J.et`), le cap d'une ville (`v.cap`, `plan`), la rumeur sur les forces, et `conseil(J)`, le meilleur coup du moment avec sa raison. Règles pures, il réutilise `IA.cible` |
| `js/ia.js` | Adversaire. `tour(J, j)` est un générateur : il s'arrête à chaque pas ou bataille pour que l'écran suive |
| `js/cartes.js` | Produit par `outils/cartes.js` |
| `js/atlas.js`, `img/` | Produits par `outils/peint.py` |
| `js/dessin.js` | Carte, brouillard, mini-carte, icônes, scène de ville |
| `js/bataille.js` | Combat à l'écran : rejoue les événements de `combat.js` |
| `js/pages.js` | Ville, héros, échanges, fenêtres |
| `js/app.js` | Titre, tours, gestes, sauvegarde |
| `js/son.js` | Sons calculés |

`J` : `J.J` joueurs (0 = humain), `J.H` héros, `J.V` villes, `J.O` objets par « x,y », `J.g` hasard. Une bête arrête quiconque entre dans une case voisine (`garde`) : on se bat avant d'avancer.

Cartes : zones symétriques par rapport au centre, passages gardés, vérifiées atteignables. Terrain : `.` sol, `:` route, `T` arbres, `^` montagne, `~` eau, `#` emprise d'un bâtiment. Climats : 0 prairie, 1 neige, 2 lande, 3 automne.

Sauvegarde : `bannieres:v1:partie`, `:choix`, `:palmares`, `:zoom`, `:son`, `:musique`, `:vu`.

Outils : `node outils/cartes.js` puis `python3 outils/peint.py` puis `python3 outils/liste.py`. Changer les cartes casse les parties en cours. `creatures.py` et `lieux.py` contiennent les dessins, `pix.py` et `matiere.py` viennent d'Oracle.

Version : `APP_VERSION` dans `index.html` = `VERSION` dans `sw.js`.

`outils/trois_d/` : essai de décors en 3D (Blender), hors du jeu. `kit.py` matières et formes, `ville.py` et `carte.py` les deux scènes.
