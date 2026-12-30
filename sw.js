// sw.js — service worker: pozwala działać offline.
// Pliki aplikacji: najpierw sieć (żeby dostawać poprawki), gdy brak sieci — kopia z pamięci.
// Pliki Pythona (Pyodide z CDN): najpierw pamięć — są duże i się nie zmieniają.

const WERSJA = "trener-v16";
// Osobna pamięć na Pythona i biblioteki: zostaje po aktualizacji aplikacji, żeby nie pobierać ich od nowa.
// Przy zmianie wersji Pyodide w worker.js zmień też tę nazwę.
const PAMIEC_PYTHONA = "pyodide-v0.29.3";
const PLIKI_APLIKACJI = [
  "./", "index.html", "styles.css", "app.js", "compare.js", "storage.js", "runner.js", "worker.js", "ai.js", "powtorki.js", "pisanie.js", "py/ocena_kodu.py", "py/warianty.py", "py/sledzenie.py", "py/udawane_api.py",
  "data/exercises.json", "data/lessons.json", "data/plan.json", "data/pisanie.json", "manifest.webmanifest", "icons/icon-180.png", "icons/icon-512.png",
];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(WERSJA).then((c) => c.addAll(PLIKI_APLIKACJI)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys()
      .then((klucze) => Promise.all(klucze.filter((k) => k !== WERSJA && k !== PAMIEC_PYTHONA).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET") return;

  if (url.hostname === "cdn.jsdelivr.net") {
    // Pyodide: z pamięci, a jeśli nie ma — pobierz i zapamiętaj.
    e.respondWith(
      caches.match(e.request).then((z) => z || fetch(e.request).then((odp) => {
        if (odp.ok) { const kopia = odp.clone(); caches.open(PAMIEC_PYTHONA).then((c) => c.put(e.request, kopia)); }
        return odp;
      }))
    );
    return;
  }

  if (url.origin === location.origin) {
    // Aplikacja: z sieci, a bez sieci — z pamięci.
    e.respondWith(
      fetch(e.request).then((odp) => {
        if (odp.ok) { const kopia = odp.clone(); caches.open(WERSJA).then((c) => c.put(e.request, kopia)); }
        return odp;
      }).catch(() => caches.match(e.request, { ignoreSearch: true }))
    );
  }
});
