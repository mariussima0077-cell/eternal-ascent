// Eternal Ascent - service worker: jocul și pozele pornesc din cache (rapid, merge și fără net).
// Update-ul îl face pagina (src/updater.js): citește version.json, descarcă doar fișierele schimbate în cache 'ea', repornește.
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.endsWith('/version.json') || u.search.indexOf('fresh=') >= 0) return;
  const base = self.registration.scope;
  let key = u.href.split('?')[0].split('#')[0];
  if (key === base) key = base + 'index.html';   // v0.165: frame.html (rama de PC) are cheia ei
  e.respondWith(caches.open('ea').then(c => c.match(key).then(r => r || fetch(e.request).then(n => {
    if (n.ok && n.type === 'basic') c.put(key, n.clone());
    return n;
  }))));
});
