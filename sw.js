// Transbordo: funciona sin conexión. Cambia VERSION en cada entrega.
const VERSION = "transbordo-v4";
const CORE = ["./", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});

// Solo borra cachés propias: otras apps comparten este dominio.
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith("transbordo-") && k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Red primero para recibir mejoras; copia guardada si no hay señal o tarda más de 3 segundos.
self.addEventListener("fetch", e => {
  const r = e.request;
  if (r.method !== "GET" || new URL(r.url).origin !== location.origin) return;
  const key = r.mode === "navigate" ? "./" : r;
  const net = fetch(r.url, { cache: "no-cache" }).then(res => {
    if (res.ok) { const copy = res.clone(); e.waitUntil(caches.open(VERSION).then(c => c.put(key, copy))); }
    return res;
  });
  const saved = () => caches.match(key);
  const late = new Promise(ok => setTimeout(() => saved().then(m => m && ok(m)), 3000));
  e.respondWith(Promise.race([net.catch(async () => (await saved()) || Response.error()), late]));
});
