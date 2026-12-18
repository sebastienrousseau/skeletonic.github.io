/**
 * skeletonic.com: retire the service worker.
 *
 * Until the cargo-ssg migration (19 September 2026) every page registered
 * this worker, which served CSS, JavaScript and images cache-first. No page
 * registers it now, but a browser that installed it keeps it and serves the
 * copies it cached then. Browsers check this file for updates, so this
 * version removes every cache the old one made, unregisters itself and
 * reloads the open pages, which then load from the network.
 */

self.addEventListener("install", () => {
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith("skeletonic-")).map((k) => caches.delete(k))))
      .then(() => self.registration.unregister())
      .then(() => self.clients.matchAll({ type: "window" }))
      .then((clients) => Promise.all(clients.map((client) => client.navigate(client.url)))),
  );
});
