// SPDX-License-Identifier: Apache-2.0 OR MIT
// Opens and closes the language selector that scripts/locale-switcher.py
// adds to every page. The links already point at the right page, so the
// menu works as a plain list of links without this script.
(function () {
  "use strict";
  var box = document.querySelector(".lang-switcher");
  if (!box) return;
  var toggle = box.querySelector(".lang-toggle");
  var menu = box.querySelector(".lang-menu");

  function setOpen(open) {
    menu.hidden = !open;
    toggle.setAttribute("aria-expanded", String(open));
  }

  toggle.addEventListener("click", function (event) {
    event.stopPropagation();
    setOpen(menu.hidden);
  });
  document.addEventListener("click", function (event) {
    if (!menu.hidden && !box.contains(event.target)) setOpen(false);
  });
  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape" || menu.hidden) return;
    setOpen(false);
    toggle.focus();
  });
})();
