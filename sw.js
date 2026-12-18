// Tandas de acomodo · Biblioteca Viva — funcionamiento sin internet.
// La página se guarda en CACHE (cambia con cada actualización). Las portadas se guardan aparte, en
// CACHE_PORTADAS, que NO se borra al actualizar: cada portada lleva en su dirección la marca de su propia
// imagen (?v=…), así que solo se vuelve a descargar la que cambió.
const CACHE = 'tandas-bv-2026-12-18-2014-v29.1';
const CACHE_PORTADAS = 'tandas-bv-portadas';
const ES_PORTADA = url => url.pathname.includes('/portadas/');

self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(['./', './index.html', './manifest.webmanifest', './icons/192.png', './icons/512.png', './icons/maskable-512.png', './icons/apple-touch-icon.png', './icons/logo-biblioteca.jpg', './icons/escudo.png'])));
});

self.addEventListener('activate', e => e.waitUntil(
  caches.keys()
    .then(claves => Promise.all(claves.filter(k => k !== CACHE && k !== CACHE_PORTADAS).map(k => caches.delete(k))))
    .then(() => self.clients.claim())
));

// Descarga en segundo plano todas las portadas de portadas.json que falten y borra las de versiones viejas.
// Si se corta el internet, lo que ya bajó queda guardado y la próxima vez continúa con lo que falta.
let descargando = null;
async function descargarPortadas() {
  let lista;
  try {
    const r = await fetch('portadas.json', {cache: 'no-cache'});
    if (!r.ok) return;
    lista = await r.json();
  } catch (e) { return; }   // sin internet o lista dañada: se intenta en la próxima apertura
  if (!Array.isArray(lista)) return;
  const cache = await caches.open(CACHE_PORTADAS);
  const vigentes = new Set(lista.map(ruta => new URL(ruta, self.registration.scope).href));
  const guardadas = await cache.keys();
  await Promise.all(guardadas.filter(req => !vigentes.has(req.url)).map(req => cache.delete(req)));
  const tengo = new Set(guardadas.map(req => req.url));
  const faltan = [...vigentes].filter(url => !tengo.has(url));
  for (let i = 0; i < faltan.length; i += 6) {
    const lote = await Promise.all(faltan.slice(i, i + 6).map(url =>
      fetch(url).then(r => (r.ok ? cache.put(url, r) : null)).then(() => true).catch(() => false)));
    if (!lote.some(Boolean)) return;   // ninguna bajó: se perdió el internet o se llenó el espacio
  }
}

self.addEventListener('message', e => {
  if (e.data !== 'descargar-portadas') return;
  if (!descargando) descargando = descargarPortadas().catch(() => {}).finally(() => { descargando = null; });
  e.waitUntil(descargando);
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return;
  if (ES_PORTADA(url)) {
    // Portadas: primero la copia guardada; si no existe, se descarga y se guarda (no se borra al actualizar).
    e.respondWith(caches.open(CACHE_PORTADAS).then(cache => cache.match(e.request).then(r => r || fetch(e.request).then(resp => {
      if (resp.ok) cache.put(e.request, resp.clone()).catch(() => {});
      return resp;
    }))));
    return;
  }
  const guardar = r => {
    if (r.ok) { const copia = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copia)); }
    return r;
  };
  // La página: primero la red, sin usar la copia temporal del navegador (así una versión nueva subida a GitHub
  // se ve en cuanto GitHub la publica); sin internet, la copia guardada.
  e.respondWith(e.request.mode === 'navigate'
    ? fetch(new Request(e.request.url, {cache: 'no-cache'})).then(guardar).catch(() => caches.match(e.request).then(r => r || caches.match('./index.html')))
    : caches.match(e.request).then(r => r || fetch(e.request).then(guardar)));
});
