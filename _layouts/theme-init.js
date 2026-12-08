/* SPDX-License-Identifier: MIT */
/* Scaffold theme. Runs before first paint: drops `no-js` and restores a saved colour mode,
   so a page opened in Light or Dark never flashes the system palette. */
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js');
  try {
    var saved = localStorage.getItem('theme');
    if (saved === 'dark' || saved === 'light') {
      root.setAttribute('data-theme', saved);
      root.setAttribute('data-theme-mode', saved);
    }
  } catch (error) {
    /* Storage can be unavailable; the system preference remains usable. */
  }
})();
