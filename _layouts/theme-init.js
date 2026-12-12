/* SPDX-License-Identifier: MIT */
/* jshint browser: true, esversion: 11 */
/* Scaffold theme. Runs before first paint: drops `no-js` and restores a saved colour mode,
   so a page opened in Light or Dark never flashes the system palette. */
(() => {
  const root = document.documentElement;
  root.classList.remove('no-js');
  let saved = null;
  try {
    saved = localStorage.getItem('theme');
  } catch {
    /* Storage can be unavailable; the system preference remains usable. */
  }
  if (saved === 'dark' || saved === 'light') {
    root.setAttribute('data-theme', saved);
    root.setAttribute('data-theme-mode', saved);
  }
})();
