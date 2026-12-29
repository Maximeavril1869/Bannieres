/* Service worker Bannières : précache + stale-while-revalidate. */
const VERSION = 'v1.1.0';
const CACHE = 'bannieres-' + VERSION;
/*LISTE*/const ASSETS = ['./', 'index.html', 'style.css', 'manifest.webmanifest', 'js/app.js', 'js/atlas.js', 'js/bataille.js', 'js/cartes.js', 'js/combat.js', 'js/conseil.js', 'js/dessin.js', 'js/donnees.js', 'js/ia.js', 'js/pages.js', 'js/regles.js', 'js/son.js', 'icons/apple-touch-icon.png', 'icons/icon-192.png', 'icons/icon-512.png', 'img/atlas.png', 'img/bat_automne.png', 'img/bat_lande.png', 'img/bat_neige.png', 'img/bat_prairie.png', 'img/carte_cendres.png', 'img/carte_cols.png', 'img/carte_couronne.png', 'img/carte_gue.png', 'img/carte_hiver.png', 'img/carte_marches.png', 'img/ville_necropole.png', 'img/ville_royaume.png'];/*FIN*/
self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(ASSETS.map((u) => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting())); });
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.startsWith('bannieres-') && k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.open(CACHE).then(async (c) => {
    const hit = await c.match(e.request, { ignoreSearch: true });
    const net = fetch(e.request.mode === 'navigate' ? e.request.url : e.request, { cache: 'no-cache' }).then((r) => { if (r && r.ok) c.put(e.request, r.clone()); return r; }).catch(() => hit);
    return hit || net;
  }));
});
