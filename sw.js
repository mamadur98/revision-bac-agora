/* Service worker : met l'appli en cache pour qu'elle marche sans connexion.
   Pensez à changer VERSION quand vous modifiez l'appli (pas nécessaire pour les fichiers du dossier data). */
var VERSION = "v5";
var CACHE = "revision-agora-" + VERSION;
var FICHIERS = [
  "./",
  "./index.html",
  "./style.css",
  "./app.js",
  "./exercices.js",
  "./manifest.webmanifest",
  "./data/referentiel.js",
  "./data/questions.js",
  "./data/themes.js",
  "./data/exercices.js",
  "./icons/icon-192.png",
  "./icons/icon-512.png",
  "./icons/icon-maskable-512.png",
  "./icons/apple-touch-icon.png"
];

self.addEventListener("install", function (e) {
  // cache: "reload" : on télécharge les fichiers à neuf (pas une vieille copie gardée par le navigateur)
  e.waitUntil(caches.open(CACHE).then(function (c) {
    return c.addAll(FICHIERS.map(function (u) { return new Request(u, { cache: "reload" }); }));
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (cles) {
      return Promise.all(cles.filter(function (k) { return k.indexOf("revision-agora-") === 0 && k !== CACHE; })
        .map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;
  var url = new URL(req.url);
  // Les QCM : on essaie d'abord le réseau (nouvelles séries publiées), sinon la copie en cache.
  if (url.pathname.endsWith("/data/questions.js") || url.pathname.endsWith("/data/themes.js") ||
      url.pathname.endsWith("/data/referentiel.js") || url.pathname.endsWith("/data/exercices.js")) {
    e.respondWith(
      fetch(req).then(function (rep) {
        var copie = rep.clone();
        caches.open(CACHE).then(function (c) { c.put(req, copie); });
        return rep;
      }).catch(function () { return caches.match(req); })
    );
    return;
  }
  // Le reste : d'abord le cache (rapide et hors ligne), sinon le réseau.
  e.respondWith(
    caches.match(req, { ignoreSearch: true }).then(function (r) {
      return r || fetch(req).then(function (rep) {
        if (rep.ok && !url.pathname.includes("/prof/")) {
          var copie = rep.clone();
          caches.open(CACHE).then(function (c) { c.put(req, copie); });
        }
        return rep;
      });
    }).catch(function () { return caches.match("./index.html"); })
  );
});
