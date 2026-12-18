// SPDX-License-Identifier: Apache-2.0 OR MIT
/* jshint esversion: 11, module: true */
/* global Response, URL */
// Runs only for the paths in assets.run_worker_first (wrangler.jsonc).
//
// /404 and /404/: the 404 page is published as the root 404.html, which
// static assets would otherwise serve at /404 with a 200 status: search
// engines then report it as a soft 404.
//
// Retired locales: the site keeps the languages of sebastienrousseau.com
// (English, French, German, Spanish and Japanese). The other 23
// translations were withdrawn on 18 December 2026; every URL under their
// prefix answers 410 Gone so crawlers drop it rather than retry a 404.
// scripts/test-worker.mjs checks that run_worker_first routes exactly
// these prefixes here.
export const RETIRED_LOCALES = new Set([
  "ar", "bn", "cs", "fil", "ha", "he", "hi", "id", "it", "ko", "nl",
  "pl", "pt-br", "ro", "ru", "sv", "th", "tr", "uk", "vi", "yo",
  "zh-hans", "zh-hant",
]);

const gone = () => new Response("Gone\n", {
  status: 410,
  headers: {
    "Content-Type": "text/plain; charset=utf-8",
    "Cache-Control": "public, max-age=86400",
    "X-Robots-Tag": "noindex",
  },
});

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const first = url.pathname.split("/")[1];
    if (RETIRED_LOCALES.has(first)) return gone();
    const page = await env.ASSETS.fetch(new URL("/404", request.url));
    return new Response(page.body, { status: 404, headers: page.headers });
  },
};
