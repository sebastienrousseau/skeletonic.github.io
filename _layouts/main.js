/**
 * SPDX-License-Identifier: MIT
 * Scaffold theme: colour mode, navigation drawer, search slot and
 * keyboard-reachable scroll regions. No brand strings; nothing here
 * fetches off-origin.
 */

'use strict';

(function () {
  var root = document.documentElement;
  var searchIndex = null;

  /* 1. Three-state colour mode: System, Light, Dark */
  function applyTheme(mode) {
    root.setAttribute('data-theme-mode', mode);
    if (mode === 'system') {
      root.removeAttribute('data-theme');
      try { localStorage.removeItem('theme'); } catch (e) {}
    } else {
      root.setAttribute('data-theme', mode);
      try { localStorage.setItem('theme', mode); } catch (e) {}
    }

    announceMode(mode);
  }

  /* The control's accessible name is its visible-hidden text, so the
     state span carries the current mode: "Colour theme: Dark". */
  function announceMode(mode) {
    var state = document.getElementById('mode-state');
    if (!state) return;
    var label = state.getAttribute('data-label-' + mode);
    var toggle = document.getElementById('mode-toggle');
    if (!label && toggle) label = toggle.getAttribute('data-label-' + mode);
    state.textContent = label || mode.charAt(0).toUpperCase() + mode.slice(1);
  }

  function initThemeToggle() {
    var modeToggle = document.getElementById('mode-toggle');
    if (!modeToggle) return;
    var order = ['system', 'light', 'dark'];
    function currentMode() {
      var val = root.getAttribute('data-theme');
      return val === 'light' || val === 'dark' ? val : 'system';
    }
    root.setAttribute('data-theme-mode', currentMode());
    announceMode(currentMode());
    modeToggle.addEventListener('click', function () {
      var next = order[(order.indexOf(currentMode()) + 1) % order.length];
      applyTheme(next);
    });
  }

  /* 2. Responsive Navigation Drawer */
  function initNavigationDrawer() {
    var navToggle = document.getElementById('navToggle') || document.getElementById('navbarToggle');
    var navMenu = document.getElementById('navMenu') || document.getElementById('navbarMenu');
    function navbarToggle(open) {
      if (!navToggle || !navMenu) return;
      navToggle.setAttribute('aria-expanded', String(open));
      navMenu.setAttribute('data-open', String(open));
    }

    if (!navToggle || !navMenu) return;
    navbarToggle(false);
    navToggle.addEventListener('click', function () {
      var isOpen = navToggle.getAttribute('aria-expanded') === 'true';
      navbarToggle(!isOpen);
    });
    navMenu.addEventListener('click', function (e) {
      if (e.target.closest('a')) navbarToggle(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && navToggle.getAttribute('aria-expanded') === 'true') {
        navbarToggle(false);
        navToggle.focus();
      }
    });
    document.addEventListener('click', function (e) {
      if (!navMenu.contains(e.target) && !navToggle.contains(e.target)) {
        navbarToggle(false);
      }
    });
  }

  /* 3. Search Slot & Modal Controller */
  function placeSearch() {
    var nav = document.getElementById('navMenu');
    var slot = nav ? nav.querySelector('[data-ssg-search]') : null;
    var btn = document.getElementById('ssg-search-btn');
    if (slot && btn && btn !== slot) {
      slot.replaceWith(btn);
    } else if (nav && btn && btn.parentElement !== nav) {
      nav.appendChild(btn);
    }
  }

  function loadSearchIndex() {
    if (searchIndex || typeof fetch !== 'function') return;
    var manifest = document.querySelector('link[rel="manifest"]');
    var base = manifest ? manifest.getAttribute('href').replace(/manifest\.json$/, '') : '/';
    fetch(base + 'search-index.json')
      .then(function (res) { return res.ok ? res.json() : []; })
      .then(function (data) { searchIndex = data; })
      .catch(function () { searchIndex = []; });
  }

  function searchModal(open) {
    var modal = document.getElementById('ssg-search-overlay') || document.getElementById('searchModal');
    if (open) loadSearchIndex();
    if (modal) {
      modal.classList.toggle('active', open);
    }
  }
  window.searchModal = searchModal;

  /* 4. Wide tables scroll inside their own region; make that region
     reachable and named for keyboard and screen-reader users. */
  function initScrollRegions() {
    document.querySelectorAll('.table-responsive').forEach(function (el) {
      if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex', '0');
      if (!el.hasAttribute('role')) el.setAttribute('role', 'region');
      if (!el.hasAttribute('aria-label')) {
        var caption = el.querySelector('caption');
        el.setAttribute('aria-label', caption ? caption.textContent.trim() : 'Table');
      }
    });
  }

  function init() {
    placeSearch();
    initScrollRegions();
    initThemeToggle();
    initNavigationDrawer();
  }

  placeSearch();
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
