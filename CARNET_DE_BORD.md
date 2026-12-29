# Carnet de bord

Version en ligne : **1.1.0**

## 29/12/2026 — 1.1.0 : un but, et un conseiller

Retour de Maxime : visuels « un peu cheap » (château, carte, ressources), et « construit sans vrai but ». Il veut garder toute la profondeur, bien expliquée.

- Cap de la ville : on choisit ce qu'on vise (anges, dragons d'os, palais). Étapes, délai et ressource manquante affichés, bâtiments utiles en tête. Les autres disent à quoi ils servent.
- Six étapes de la première mine à la capitale ennemie, chacune récompensée. Le joueur seul reçoit ces dons, pas l'ordinateur : la partie est donc un peu plus facile qu'en 1.0.0.
- Bouton « Que faire ? » : meilleur coup du moment, sa raison, l'étape en cours, la rumeur sur l'ennemi. Il ne tient compte que de ce que le joueur a découvert, sauf la rumeur.
- Essais : `tests/e2e.py` choisissait toujours la Nécropole par erreur ; le Royaume est maintenant joué aussi.

Mesures : en suivant le conseiller à la lettre contre l'adversaire « Paisible », deux parties sur trois gagnées (17 et 23 jours), la troisième encore en cours au jour 30.

En cours, pas dans le jeu : essai de décors modelés en 3D puis photographiés (Blender), ville du Royaume et coin de carte. En attente de l'avis de Maxime. Sources et images dans `outils/trois_d/`. Pour relancer : Python 3.13, `pip install bpy numpy`, puis depuis ce dossier `python ville.py` (brouillon, 30 s, `/tmp/v3d.png`) ou `python ville.py fin` (6 min) ; pareil pour `carte.py` (`/tmp/c3d.png`).

## 28/12/2026 — 1.0.0 : première version

Choix de Maxime : médiéval-fantastique classique ; contre l'ordinateur seulement ; des cartes d'abord, la campagne ensuite ; durée selon la taille de la carte ; deux camps très travaillés ; combats à la main avec bouton de combat rapide ; pixel art riche ; iPad et iPhone.

- Deux camps de six créatures (Royaume, Nécropole) et six créatures neutres. Quatre ressources, un bâtiment par jour, recrues chaque semaine.
- Six cartes (deux petites, deux moyennes, deux grandes), quatre climats.
- Combat : hexagones, ripostes, tir, vol, charge, douze sorts, sièges avec murs, porte, bélier et tour.
- Adversaire : il découvre la carte comme le joueur. La difficulté change ses ressources de départ, sa prudence et le nombre de bêtes sauvages, pas ses dégâts.

Mesures (ordinateur contre ordinateur) : toutes les parties finissent, 10 à 100 jours. À effectifs de semaine égaux, le Royaume gagne de 17 % à 77 % selon les rangs présents (55 % armée complète).

Vérifié : 8 tests de règles, partie au doigt et siège défendu dans un navigateur sur cinq formats. Non vérifié : vrai appareil, sons, plaisir et difficulté d'une partie humaine complète.

## À faire
- Campagne avec une histoire et un héros qui garde ses progrès.
- Autres camps, créatures améliorées, bateaux : idées, rien de décidé.
