---
title: "CSS-Animationen und reduzierte Bewegung | Skeletonic"
description: "Die optionalen CSS-Animationen von Skeletonic, und wie Sie sie auf responsiven Websites mit der Einstellung für reduzierte Bewegung einsetzen."
layout: page
permalink: https://skeletonic.com/de/animationen/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "CSS-Animationen, Keyframes, prefers-reduced-motion, bounce, pulse, fade"
load_animations: true
language: de
schema_type: "TechArticle"
translation_key: "/animations/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Ein Open-Source-CSS-Framework, das gzippt unter 1 kB beginnt, mit responsiven Layouts, fließender Typografie und optionalen UI-Komponenten."
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "0.0.16"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Erste Schritte"
nav_1_url: "/de/erste-schritte/"
nav_2_label: "Komponenten"
nav_2_url: "/de/komponenten/"
nav_3_label: "Beispiele"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Über uns"
foot_a_1_label: "Über uns"
foot_a_1_url: "/de/ueber-uns/"
foot_a_2_label: "Erstellt mit SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Rechtliches"
foot_b_1_label: "Barrierefreiheit"
foot_b_1_url: "/de/barrierefreiheit/"
foot_b_2_label: "Nutzungsbedingungen"
foot_b_2_url: "/de/nutzungsbedingungen/"
foot_b_3_label: "Datenschutzerklärung"
foot_b_3_url: "/de/datenschutz/"
foot_c_title: "Support"
foot_c_1_label: "Kontakt"
foot_c_1_url: "/de/kontakt/"
foot_d_title: "Folgen Sie uns"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "CSS-Animationen und reduzierte Bewegung"
---

<p class="anim-lede">
  Bringen Sie mit dem optionalen Animations-Stylesheet Bewegung ins Spiel. Sehen Sie sich unten eine Bewegung in der Vorschau an und kopieren Sie ihre Klasse, wenn Sie die passende gefunden haben.
</p>

<noscript>
<p class="anim-banner anim-banner--warn">
  Die Vorschau-Steuerung nutzt JavaScript. Die Animationsklassen funktionieren mit reinem CSS, sobald Sie <code>skeletonic-animations.min.css</code> laden.
</p>
</noscript>

<aside id="anim-rm-banner" class="anim-banner anim-banner--info" hidden>
  <strong>Auf Ihrem System ist „Bewegung reduzieren“ aktiviert.</strong>
  Skeletonic respektiert das – jeder Keyframe ist an
  <code>prefers-reduced-motion: no-preference</code> gebunden, daher bleiben die Elemente unten still. Um die Demos zu sehen:
  <span class="anim-banner-actions">
    <button type="button" class="button primary" data-anim-toolbar="force">
      Animationen trotzdem anzeigen
    </button>
    oder öffnen Sie DevTools → <em>Rendering</em> → <em>CSS-Medienfunktion prefers-reduced-motion emulieren</em> → <em>no-preference</em>.
  </span>
</aside>

<section class="anim-toolbar" aria-label="Filter der Animationsgalerie">
  <label class="anim-search-wrap">
    <span class="visually-hidden">Animationen durchsuchen</span>
    <input
      type="search"
      id="anim-search"
      placeholder="45 Animationen durchsuchen…"
      autocomplete="off"
      spellcheck="false"
      aria-label="Animationen nach Name filtern">
  </label>
  <div class="anim-chips" role="tablist" aria-label="Nach Familie filtern">
    <button type="button" class="anim-chip is-active" data-anim-filter="all" role="tab" aria-selected="true">Alle <span class="anim-chip-count">45</span></button>
    <button type="button" class="anim-chip" data-anim-filter="distracting" role="tab" aria-selected="false">Auffällig <span class="anim-chip-count">12</span></button>
    <button type="button" class="anim-chip" data-anim-filter="fading" role="tab" aria-selected="false">Überblenden <span class="anim-chip-count">10</span></button>
    <button type="button" class="anim-chip" data-anim-filter="flipping" role="tab" aria-selected="false">Umklappen <span class="anim-chip-count">5</span></button>
    <button type="button" class="anim-chip" data-anim-filter="sliding" role="tab" aria-selected="false">Gleiten <span class="anim-chip-count">8</span></button>
    <button type="button" class="anim-chip" data-anim-filter="rotating" role="tab" aria-selected="false">Rotieren <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="zooming" role="tab" aria-selected="false">Zoomen <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="rolling" role="tab" aria-selected="false">Rollen <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="pop" role="tab" aria-selected="false">Pop <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="vanishing" role="tab" aria-selected="false">Verschwinden <span class="anim-chip-count">2</span></button>
  </div>
  <p class="anim-empty" id="anim-empty" hidden>
    Keine Animation passt zu dieser Suche.
  </p>
</section>

<section class="anim-grid" id="anim-grid" aria-label="Animationsgalerie">
  <article class="anim-card" data-family="distracting" data-name="bounce" tabindex="0" aria-label="Klasse .bounce kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="bounce"></span></span>
    <span class="anim-name">bounce</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="pulse" tabindex="0" aria-label="Klasse .pulse kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="pulse"></span></span>
    <span class="anim-name">pulse</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="shake" tabindex="0" aria-label="Klasse .shake kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="shake"></span></span>
    <span class="anim-name">shake</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="wobble" tabindex="0" aria-label="Klasse .wobble kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="wobble"></span></span>
    <span class="anim-name">wobble</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="flash" tabindex="0" aria-label="Klasse .flash kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="flash"></span></span>
    <span class="anim-name">flash</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="heartbeat" tabindex="0" aria-label="Klasse .heartbeat kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="heartbeat"></span></span>
    <span class="anim-name">heartbeat</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="jelly" tabindex="0" aria-label="Klasse .jelly kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="jelly"></span></span>
    <span class="anim-name">jelly</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="rubber" tabindex="0" aria-label="Klasse .rubber kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="rubber"></span></span>
    <span class="anim-name">rubber</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="swing" tabindex="0" aria-label="Klasse .swing kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="swing"></span></span>
    <span class="anim-name">swing</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="tada" tabindex="0" aria-label="Klasse .tada kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="tada"></span></span>
    <span class="anim-name">tada</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="chameleonbackground" tabindex="0" aria-label="Klasse .chameleonbackground kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="chameleonbackground"></span></span>
    <span class="anim-name">chameleonbackground</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="chameleontext" tabindex="0" aria-label="Klasse .chameleontext kopieren">
    <span class="anim-stage"><span class="anim-target anim-target--text" data-anim="chameleontext">Aa</span></span>
    <span class="anim-name">chameleontext</span>
    <span class="anim-fam">Auffällig</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeIn" tabindex="0" aria-label="Klasse .fadeIn kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeIn"></span></span>
    <span class="anim-name">fadeIn</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInDown" tabindex="0" aria-label="Klasse .fadeInDown kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInDown"></span></span>
    <span class="anim-name">fadeInDown</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInUp" tabindex="0" aria-label="Klasse .fadeInUp kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInUp"></span></span>
    <span class="anim-name">fadeInUp</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInLeft" tabindex="0" aria-label="Klasse .fadeInLeft kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInLeft"></span></span>
    <span class="anim-name">fadeInLeft</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInRight" tabindex="0" aria-label="Klasse .fadeInRight kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInRight"></span></span>
    <span class="anim-name">fadeInRight</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOut" tabindex="0" aria-label="Klasse .fadeOut kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOut"></span></span>
    <span class="anim-name">fadeOut</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutDown" tabindex="0" aria-label="Klasse .fadeOutDown kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutDown"></span></span>
    <span class="anim-name">fadeOutDown</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutUp" tabindex="0" aria-label="Klasse .fadeOutUp kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutUp"></span></span>
    <span class="anim-name">fadeOutUp</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutLeft" tabindex="0" aria-label="Klasse .fadeOutLeft kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutLeft"></span></span>
    <span class="anim-name">fadeOutLeft</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutRight" tabindex="0" aria-label="Klasse .fadeOutRight kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutRight"></span></span>
    <span class="anim-name">fadeOutRight</span>
    <span class="anim-fam">Überblenden</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flip" tabindex="0" aria-label="Klasse .flip kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="flip"></span></span>
    <span class="anim-name">flip</span>
    <span class="anim-fam">Umklappen</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipInHorizontal" tabindex="0" aria-label="Klasse .flipInHorizontal kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="flipInHorizontal"></span></span>
    <span class="anim-name">flipInHorizontal</span>
    <span class="anim-fam">Umklappen</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipInVertical" tabindex="0" aria-label="Klasse .flipInVertical kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="flipInVertical"></span></span>
    <span class="anim-name">flipInVertical</span>
    <span class="anim-fam">Umklappen</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipOutHorizontal" tabindex="0" aria-label="Klasse .flipOutHorizontal kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="flipOutHorizontal"></span></span>
    <span class="anim-name">flipOutHorizontal</span>
    <span class="anim-fam">Umklappen</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipOutVertical" tabindex="0" aria-label="Klasse .flipOutVertical kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="flipOutVertical"></span></span>
    <span class="anim-name">flipOutVertical</span>
    <span class="anim-fam">Umklappen</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInDown" tabindex="0" aria-label="Klasse .slideInDown kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInDown"></span></span>
    <span class="anim-name">slideInDown</span>
    <span class="anim-fam">Gleiten</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInUp" tabindex="0" aria-label="Klasse .slideInUp kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInUp"></span></span>
    <span class="anim-name">slideInUp</span>
    <span class="anim-fam">Gleiten</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInLeft" tabindex="0" aria-label="Klasse .slideInLeft kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInLeft"></span></span>
    <span class="anim-name">slideInLeft</span>
    <span class="anim-fam">Gleiten</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInRight" tabindex="0" aria-label="Klasse .slideInRight kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInRight"></span></span>
    <span class="anim-name">slideInRight</span>
    <span class="anim-fam">Gleiten</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutDown" tabindex="0" aria-label="Klasse .slideOutDown kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutDown"></span></span>
    <span class="anim-name">slideOutDown</span>
    <span class="anim-fam">Gleiten</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutUp" tabindex="0" aria-label="Klasse .slideOutUp kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutUp"></span></span>
    <span class="anim-name">slideOutUp</span>
    <span class="anim-fam">Gleiten</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutLeft" tabindex="0" aria-label="Klasse .slideOutLeft kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutLeft"></span></span>
    <span class="anim-name">slideOutLeft</span>
    <span class="anim-fam">Gleiten</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutRight" tabindex="0" aria-label="Klasse .slideOutRight kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutRight"></span></span>
    <span class="anim-name">slideOutRight</span>
    <span class="anim-fam">Gleiten</span>
  </article>
  <article class="anim-card" data-family="rotating" data-name="spinLeft" tabindex="0" aria-label="Klasse .spinLeft kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="spinLeft"></span></span>
    <span class="anim-name">spinLeft</span>
    <span class="anim-fam">Rotieren</span>
  </article>
  <article class="anim-card" data-family="rotating" data-name="spinRight" tabindex="0" aria-label="Klasse .spinRight kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="spinRight"></span></span>
    <span class="anim-name">spinRight</span>
    <span class="anim-fam">Rotieren</span>
  </article>
  <article class="anim-card" data-family="zooming" data-name="zoomIn" tabindex="0" aria-label="Klasse .zoomIn kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="zoomIn"></span></span>
    <span class="anim-name">zoomIn</span>
    <span class="anim-fam">Zoomen</span>
  </article>
  <article class="anim-card" data-family="zooming" data-name="zoomOut" tabindex="0" aria-label="Klasse .zoomOut kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="zoomOut"></span></span>
    <span class="anim-name">zoomOut</span>
    <span class="anim-fam">Zoomen</span>
  </article>
  <article class="anim-card" data-family="rolling" data-name="rollIn" tabindex="0" aria-label="Klasse .rollIn kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="rollIn"></span></span>
    <span class="anim-name">rollIn</span>
    <span class="anim-fam">Rollen</span>
  </article>
  <article class="anim-card" data-family="rolling" data-name="rollOut" tabindex="0" aria-label="Klasse .rollOut kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="rollOut"></span></span>
    <span class="anim-name">rollOut</span>
    <span class="anim-fam">Rollen</span>
  </article>
  <article class="anim-card" data-family="pop" data-name="popIn" tabindex="0" aria-label="Klasse .popIn kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="popIn"></span></span>
    <span class="anim-name">popIn</span>
    <span class="anim-fam">Pop</span>
  </article>
  <article class="anim-card" data-family="pop" data-name="popOut" tabindex="0" aria-label="Klasse .popOut kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="popOut"></span></span>
    <span class="anim-name">popOut</span>
    <span class="anim-fam">Pop</span>
  </article>
  <article class="anim-card" data-family="vanishing" data-name="vanishIn" tabindex="0" aria-label="Klasse .vanishIn kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="vanishIn"></span></span>
    <span class="anim-name">vanishIn</span>
    <span class="anim-fam">Verschwinden</span>
  </article>
  <article class="anim-card" data-family="vanishing" data-name="vanishOut" tabindex="0" aria-label="Klasse .vanishOut kopieren">
    <span class="anim-stage"><span class="anim-target" data-anim="vanishOut"></span></span>
    <span class="anim-name">vanishOut</span>
    <span class="anim-fam">Verschwinden</span>
  </article>
</section>

<div class="anim-toast" id="anim-toast" role="status" aria-live="polite" hidden>
  Kopiert <code id="anim-toast-class">.bounce</code>
</div>

<script src="/js/animations.js" defer></script>

<hr class="hr-text" data-content="Verwendung">

## Verwendung

Binden Sie das optionale Animations-Bundle in Ihre Seite ein (diese Website macht genau das – siehe das `<link>`-Tag im Head, wenn diese Seite geladen ist):

```html
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/animations/skeletonic-animations.min.css">
```

Wenden Sie eine beliebige Klasse aus der Galerie oben an, und sie funktioniert:

```html
<div class="bounce">Bounces once over 1 s.</div>
<div class="spinLeft">Spins forever.</div>
<div class="fadeIn">Fades in over 1 s and stays visible.</div>
```

Jede Animationsklasse kommt mit sinnvollen Standardwerten – Dauer `1 s`, Timing `ease-in-out`, Füllmodus `both` und `1` Durchlauf für einmalige Animationen, `infinite` für die Endlosschleifen (`pulse`, `heartbeat`, `spinLeft`, `spinRight`, `chameleonbackground`, `chameleontext`).

Zum Anpassen:

```css
.my-target {
  animation-duration: 600ms;          /* faster */
  animation-iteration-count: infinite; /* loop */
}
```

Eine einzige Deklaration, konform mit WCAG 2.3.3 – jeder Keyframe steht in `@media (prefers-reduced-motion: no-preference)`, sodass Nutzer, die im Betriebssystem „Bewegung reduzieren“ eingestellt haben, überhaupt keine Bewegung sehen.

[Hinweise zur Barrierefreiheit →](/de/barrierefreiheit/)
