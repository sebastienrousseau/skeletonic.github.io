/**
 * SPDX-License-Identifier: MIT
 * Scaffold theme: colour mode, navigation drawer, search slot and
 * keyboard-reachable scroll regions. No brand strings; nothing here
 * fetches off-origin.
 */

/* jshint browser: true, esversion: 11 */

(() => {
  'use strict';

  const root = document.documentElement;
  let searchIndex = null;

  /* 1. Three-state colour mode: System, Light, Dark */
  function applyTheme(mode) {
    root.setAttribute('data-theme-mode', mode);
    if (mode === 'system') {
      root.removeAttribute('data-theme');
      try { localStorage.removeItem('theme'); } catch { /* storage unavailable */ }
    } else {
      root.setAttribute('data-theme', mode);
      try { localStorage.setItem('theme', mode); } catch { /* storage unavailable */ }
    }

    announceMode(mode);
  }

  /* The control's accessible name is its visible-hidden text, so the
     state span carries the current mode: "Colour theme: Dark". */
  function announceMode(mode) {
    const state = document.getElementById('mode-state');
    if (!state) return;
    let label = state.getAttribute(`data-label-${mode}`);
    const toggle = document.getElementById('mode-toggle');
    if (!label && toggle) label = toggle.getAttribute(`data-label-${mode}`);
    state.textContent = label || mode.charAt(0).toUpperCase() + mode.slice(1);
  }

  function initThemeToggle() {
    const modeToggle = document.getElementById('mode-toggle');
    if (!modeToggle) return;
    const order = ['system', 'light', 'dark'];
    function currentMode() {
      const val = root.getAttribute('data-theme');
      return val === 'light' || val === 'dark' ? val : 'system';
    }
    root.setAttribute('data-theme-mode', currentMode());
    announceMode(currentMode());
    modeToggle.addEventListener('click', () => {
      const next = order[(order.indexOf(currentMode()) + 1) % order.length];
      applyTheme(next);
    });
  }

  /* 2. Responsive Navigation Drawer */
  function initNavigationDrawer() {
    const navToggle = document.getElementById('navToggle') || document.getElementById('navbarToggle');
    const navMenu = document.getElementById('navMenu') || document.getElementById('navbarMenu');
    function navbarToggle(open) {
      if (!navToggle || !navMenu) return;
      navToggle.setAttribute('aria-expanded', String(open));
      navMenu.setAttribute('data-open', String(open));
    }

    if (!navToggle || !navMenu) return;
    navbarToggle(false);
    navToggle.addEventListener('click', () => {
      const isOpen = navToggle.getAttribute('aria-expanded') === 'true';
      navbarToggle(!isOpen);
    });
    navMenu.addEventListener('click', (e) => {
      if (e.target.closest('a')) navbarToggle(false);
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && navToggle.getAttribute('aria-expanded') === 'true') {
        navbarToggle(false);
        navToggle.focus();
      }
    });
    document.addEventListener('click', (e) => {
      if (!navMenu.contains(e.target) && !navToggle.contains(e.target)) {
        navbarToggle(false);
      }
    });
  }

  /* 3. Search Slot & Modal Controller */
  function placeSearch() {
    const nav = document.getElementById('navMenu');
    const slot = nav ? nav.querySelector('[data-ssg-search]') : null;
    const btn = document.getElementById('ssg-search-btn');
    if (slot && btn && btn !== slot) {
      slot.replaceWith(btn);
    } else if (nav && btn && btn.parentElement !== nav) {
      nav.appendChild(btn);
    }
  }

  function loadSearchIndex() {
    if (searchIndex || typeof fetch !== 'function') return;
    const manifest = document.querySelector('link[rel="manifest"]');
    const base = manifest ? manifest.getAttribute('href').replace(/manifest\.json$/, '') : '/';
    fetch(`${base}search-index.json`)
      .then((res) => (res.ok ? res.json() : []))
      .then((data) => { searchIndex = data; })
      .catch(() => { searchIndex = []; });
  }

  function searchModal(open) {
    const modal = document.getElementById('ssg-search-overlay') || document.getElementById('searchModal');
    if (open) loadSearchIndex();
    if (modal) {
      modal.classList.toggle('active', open);
    }
  }
  window.searchModal = searchModal;

  /* 4. Wide tables scroll inside their own region; make that region
     reachable and named for keyboard and screen-reader users. */
  function initScrollRegions() {
    document.querySelectorAll('.table-responsive').forEach((el) => {
      if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex', '0');
      if (!el.hasAttribute('role')) el.setAttribute('role', 'region');
      if (!el.hasAttribute('aria-label')) {
        const caption = el.querySelector('caption');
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
