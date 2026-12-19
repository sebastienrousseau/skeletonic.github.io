---
title: "Animaciones CSS y movimiento reducido | Skeletonic"
description: "Explora los estilos de animación CSS opcionales de Skeletonic y cómo usarlos con las preferencias de movimiento reducido en sitios web adaptables."
layout: page
permalink: https://skeletonic.com/es/animaciones/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "animaciones css, keyframes, prefers-reduced-motion, bounce, pulse, fade"
load_animations: true
language: es
schema_type: "TechArticle"
translation_key: "/animations/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Un framework CSS de código abierto que empieza por debajo de 1 kB comprimido con gzip, con diseños adaptables, tipografía fluida y componentes de interfaz opcionales."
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
nav_1_label: "Primeros pasos"
nav_1_url: "/es/primeros-pasos/"
nav_2_label: "Componentes"
nav_2_url: "/es/componentes/"
nav_3_label: "Ejemplos"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Acerca de"
foot_a_1_label: "Acerca de"
foot_a_1_url: "/es/acerca-de/"
foot_a_2_label: "Hecho con SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Legal"
foot_b_1_label: "Accesibilidad"
foot_b_1_url: "/es/accesibilidad/"
foot_b_2_label: "Condiciones de uso"
foot_b_2_url: "/es/terminos/"
foot_b_3_label: "Política de privacidad"
foot_b_3_url: "/es/privacidad/"
foot_c_title: "Soporte"
foot_c_1_label: "Contacto"
foot_c_1_url: "/es/contacto/"
foot_d_title: "Síguenos"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Animaciones CSS y movimiento reducido"
---

<p class="anim-lede">
  Añade movimiento con la hoja de estilos de animación opcional. Previsualiza un movimiento abajo y copia su clase cuando encuentres el que buscas.
</p>

<noscript>
<p class="anim-banner anim-banner--warn">
  Los controles de vista previa usan JavaScript. Las clases de animación funcionan solo con CSS en cuanto cargas <code>skeletonic-animations.min.css</code>.
</p>
</noscript>

<aside id="anim-rm-banner" class="anim-banner anim-banner--info" hidden>
  <strong>Tu sistema tiene activado Reducir movimiento.</strong>
  Skeletonic lo respeta: cada keyframe está condicionado por
  <code>prefers-reduced-motion: no-preference</code>, así que los elementos de abajo se quedarán quietos. Para previsualizar las demos:
  <span class="anim-banner-actions">
    <button type="button" class="button primary" data-anim-toolbar="force">
      Mostrar animaciones de todos modos
    </button>
    o abre DevTools → <em>Rendering</em> → <em>Emulate CSS media feature prefers-reduced-motion</em> → <em>no-preference</em>.
  </span>
</aside>

<section class="anim-toolbar" aria-label="Filtros de la galería de animaciones">
  <label class="anim-search-wrap">
    <span class="visually-hidden">Buscar animaciones</span>
    <input
      type="search"
      id="anim-search"
      placeholder="Buscar entre 45 animaciones…"
      autocomplete="off"
      spellcheck="false"
      aria-label="Filtrar animaciones por nombre">
  </label>
  <div class="anim-chips" role="tablist" aria-label="Filtrar por familia">
    <button type="button" class="anim-chip is-active" data-anim-filter="all" role="tab" aria-selected="true">Todas <span class="anim-chip-count">45</span></button>
    <button type="button" class="anim-chip" data-anim-filter="distracting" role="tab" aria-selected="false">Llamativas <span class="anim-chip-count">12</span></button>
    <button type="button" class="anim-chip" data-anim-filter="fading" role="tab" aria-selected="false">Desvanecer <span class="anim-chip-count">10</span></button>
    <button type="button" class="anim-chip" data-anim-filter="flipping" role="tab" aria-selected="false">Voltear <span class="anim-chip-count">5</span></button>
    <button type="button" class="anim-chip" data-anim-filter="sliding" role="tab" aria-selected="false">Deslizar <span class="anim-chip-count">8</span></button>
    <button type="button" class="anim-chip" data-anim-filter="rotating" role="tab" aria-selected="false">Rotar <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="zooming" role="tab" aria-selected="false">Zoom <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="rolling" role="tab" aria-selected="false">Rodar <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="pop" role="tab" aria-selected="false">Pop <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="vanishing" role="tab" aria-selected="false">Desaparecer <span class="anim-chip-count">2</span></button>
  </div>
  <p class="anim-empty" id="anim-empty" hidden>
    Ninguna animación coincide con esa búsqueda.
  </p>
</section>

<section class="anim-grid" id="anim-grid" aria-label="Galería de animaciones">
  <article class="anim-card" data-family="distracting" data-name="bounce" tabindex="0" aria-label="Copiar la clase .bounce">
    <span class="anim-stage"><span class="anim-target" data-anim="bounce"></span></span>
    <span class="anim-name">bounce</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="pulse" tabindex="0" aria-label="Copiar la clase .pulse">
    <span class="anim-stage"><span class="anim-target" data-anim="pulse"></span></span>
    <span class="anim-name">pulse</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="shake" tabindex="0" aria-label="Copiar la clase .shake">
    <span class="anim-stage"><span class="anim-target" data-anim="shake"></span></span>
    <span class="anim-name">shake</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="wobble" tabindex="0" aria-label="Copiar la clase .wobble">
    <span class="anim-stage"><span class="anim-target" data-anim="wobble"></span></span>
    <span class="anim-name">wobble</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="flash" tabindex="0" aria-label="Copiar la clase .flash">
    <span class="anim-stage"><span class="anim-target" data-anim="flash"></span></span>
    <span class="anim-name">flash</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="heartbeat" tabindex="0" aria-label="Copiar la clase .heartbeat">
    <span class="anim-stage"><span class="anim-target" data-anim="heartbeat"></span></span>
    <span class="anim-name">heartbeat</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="jelly" tabindex="0" aria-label="Copiar la clase .jelly">
    <span class="anim-stage"><span class="anim-target" data-anim="jelly"></span></span>
    <span class="anim-name">jelly</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="rubber" tabindex="0" aria-label="Copiar la clase .rubber">
    <span class="anim-stage"><span class="anim-target" data-anim="rubber"></span></span>
    <span class="anim-name">rubber</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="swing" tabindex="0" aria-label="Copiar la clase .swing">
    <span class="anim-stage"><span class="anim-target" data-anim="swing"></span></span>
    <span class="anim-name">swing</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="tada" tabindex="0" aria-label="Copiar la clase .tada">
    <span class="anim-stage"><span class="anim-target" data-anim="tada"></span></span>
    <span class="anim-name">tada</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="chameleonbackground" tabindex="0" aria-label="Copiar la clase .chameleonbackground">
    <span class="anim-stage"><span class="anim-target" data-anim="chameleonbackground"></span></span>
    <span class="anim-name">chameleonbackground</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="chameleontext" tabindex="0" aria-label="Copiar la clase .chameleontext">
    <span class="anim-stage"><span class="anim-target anim-target--text" data-anim="chameleontext">Aa</span></span>
    <span class="anim-name">chameleontext</span>
    <span class="anim-fam">Llamativas</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeIn" tabindex="0" aria-label="Copiar la clase .fadeIn">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeIn"></span></span>
    <span class="anim-name">fadeIn</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInDown" tabindex="0" aria-label="Copiar la clase .fadeInDown">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInDown"></span></span>
    <span class="anim-name">fadeInDown</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInUp" tabindex="0" aria-label="Copiar la clase .fadeInUp">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInUp"></span></span>
    <span class="anim-name">fadeInUp</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInLeft" tabindex="0" aria-label="Copiar la clase .fadeInLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInLeft"></span></span>
    <span class="anim-name">fadeInLeft</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInRight" tabindex="0" aria-label="Copiar la clase .fadeInRight">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInRight"></span></span>
    <span class="anim-name">fadeInRight</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOut" tabindex="0" aria-label="Copiar la clase .fadeOut">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOut"></span></span>
    <span class="anim-name">fadeOut</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutDown" tabindex="0" aria-label="Copiar la clase .fadeOutDown">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutDown"></span></span>
    <span class="anim-name">fadeOutDown</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutUp" tabindex="0" aria-label="Copiar la clase .fadeOutUp">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutUp"></span></span>
    <span class="anim-name">fadeOutUp</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutLeft" tabindex="0" aria-label="Copiar la clase .fadeOutLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutLeft"></span></span>
    <span class="anim-name">fadeOutLeft</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutRight" tabindex="0" aria-label="Copiar la clase .fadeOutRight">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutRight"></span></span>
    <span class="anim-name">fadeOutRight</span>
    <span class="anim-fam">Desvanecer</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flip" tabindex="0" aria-label="Copiar la clase .flip">
    <span class="anim-stage"><span class="anim-target" data-anim="flip"></span></span>
    <span class="anim-name">flip</span>
    <span class="anim-fam">Voltear</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipInHorizontal" tabindex="0" aria-label="Copiar la clase .flipInHorizontal">
    <span class="anim-stage"><span class="anim-target" data-anim="flipInHorizontal"></span></span>
    <span class="anim-name">flipInHorizontal</span>
    <span class="anim-fam">Voltear</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipInVertical" tabindex="0" aria-label="Copiar la clase .flipInVertical">
    <span class="anim-stage"><span class="anim-target" data-anim="flipInVertical"></span></span>
    <span class="anim-name">flipInVertical</span>
    <span class="anim-fam">Voltear</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipOutHorizontal" tabindex="0" aria-label="Copiar la clase .flipOutHorizontal">
    <span class="anim-stage"><span class="anim-target" data-anim="flipOutHorizontal"></span></span>
    <span class="anim-name">flipOutHorizontal</span>
    <span class="anim-fam">Voltear</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipOutVertical" tabindex="0" aria-label="Copiar la clase .flipOutVertical">
    <span class="anim-stage"><span class="anim-target" data-anim="flipOutVertical"></span></span>
    <span class="anim-name">flipOutVertical</span>
    <span class="anim-fam">Voltear</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInDown" tabindex="0" aria-label="Copiar la clase .slideInDown">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInDown"></span></span>
    <span class="anim-name">slideInDown</span>
    <span class="anim-fam">Deslizar</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInUp" tabindex="0" aria-label="Copiar la clase .slideInUp">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInUp"></span></span>
    <span class="anim-name">slideInUp</span>
    <span class="anim-fam">Deslizar</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInLeft" tabindex="0" aria-label="Copiar la clase .slideInLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInLeft"></span></span>
    <span class="anim-name">slideInLeft</span>
    <span class="anim-fam">Deslizar</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInRight" tabindex="0" aria-label="Copiar la clase .slideInRight">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInRight"></span></span>
    <span class="anim-name">slideInRight</span>
    <span class="anim-fam">Deslizar</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutDown" tabindex="0" aria-label="Copiar la clase .slideOutDown">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutDown"></span></span>
    <span class="anim-name">slideOutDown</span>
    <span class="anim-fam">Deslizar</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutUp" tabindex="0" aria-label="Copiar la clase .slideOutUp">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutUp"></span></span>
    <span class="anim-name">slideOutUp</span>
    <span class="anim-fam">Deslizar</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutLeft" tabindex="0" aria-label="Copiar la clase .slideOutLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutLeft"></span></span>
    <span class="anim-name">slideOutLeft</span>
    <span class="anim-fam">Deslizar</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutRight" tabindex="0" aria-label="Copiar la clase .slideOutRight">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutRight"></span></span>
    <span class="anim-name">slideOutRight</span>
    <span class="anim-fam">Deslizar</span>
  </article>
  <article class="anim-card" data-family="rotating" data-name="spinLeft" tabindex="0" aria-label="Copiar la clase .spinLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="spinLeft"></span></span>
    <span class="anim-name">spinLeft</span>
    <span class="anim-fam">Rotar</span>
  </article>
  <article class="anim-card" data-family="rotating" data-name="spinRight" tabindex="0" aria-label="Copiar la clase .spinRight">
    <span class="anim-stage"><span class="anim-target" data-anim="spinRight"></span></span>
    <span class="anim-name">spinRight</span>
    <span class="anim-fam">Rotar</span>
  </article>
  <article class="anim-card" data-family="zooming" data-name="zoomIn" tabindex="0" aria-label="Copiar la clase .zoomIn">
    <span class="anim-stage"><span class="anim-target" data-anim="zoomIn"></span></span>
    <span class="anim-name">zoomIn</span>
    <span class="anim-fam">Zoom</span>
  </article>
  <article class="anim-card" data-family="zooming" data-name="zoomOut" tabindex="0" aria-label="Copiar la clase .zoomOut">
    <span class="anim-stage"><span class="anim-target" data-anim="zoomOut"></span></span>
    <span class="anim-name">zoomOut</span>
    <span class="anim-fam">Zoom</span>
  </article>
  <article class="anim-card" data-family="rolling" data-name="rollIn" tabindex="0" aria-label="Copiar la clase .rollIn">
    <span class="anim-stage"><span class="anim-target" data-anim="rollIn"></span></span>
    <span class="anim-name">rollIn</span>
    <span class="anim-fam">Rodar</span>
  </article>
  <article class="anim-card" data-family="rolling" data-name="rollOut" tabindex="0" aria-label="Copiar la clase .rollOut">
    <span class="anim-stage"><span class="anim-target" data-anim="rollOut"></span></span>
    <span class="anim-name">rollOut</span>
    <span class="anim-fam">Rodar</span>
  </article>
  <article class="anim-card" data-family="pop" data-name="popIn" tabindex="0" aria-label="Copiar la clase .popIn">
    <span class="anim-stage"><span class="anim-target" data-anim="popIn"></span></span>
    <span class="anim-name">popIn</span>
    <span class="anim-fam">Pop</span>
  </article>
  <article class="anim-card" data-family="pop" data-name="popOut" tabindex="0" aria-label="Copiar la clase .popOut">
    <span class="anim-stage"><span class="anim-target" data-anim="popOut"></span></span>
    <span class="anim-name">popOut</span>
    <span class="anim-fam">Pop</span>
  </article>
  <article class="anim-card" data-family="vanishing" data-name="vanishIn" tabindex="0" aria-label="Copiar la clase .vanishIn">
    <span class="anim-stage"><span class="anim-target" data-anim="vanishIn"></span></span>
    <span class="anim-name">vanishIn</span>
    <span class="anim-fam">Desaparecer</span>
  </article>
  <article class="anim-card" data-family="vanishing" data-name="vanishOut" tabindex="0" aria-label="Copiar la clase .vanishOut">
    <span class="anim-stage"><span class="anim-target" data-anim="vanishOut"></span></span>
    <span class="anim-name">vanishOut</span>
    <span class="anim-fam">Desaparecer</span>
  </article>
</section>

<div class="anim-toast" id="anim-toast" role="status" aria-live="polite" hidden>
  Copiado <code id="anim-toast-class">.bounce</code>
</div>

<script src="/js/animations.js" defer></script>

<hr class="hr-text" data-content="Uso">

## Uso

Incluye el paquete opcional de animaciones en tu página (este sitio hace exactamente eso: mira la etiqueta `<link>` en el head cuando cargas esta página):

```html
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/animations/skeletonic-animations.min.css">
```

Aplica cualquier clase de la galería de arriba y funciona:

```html
<div class="bounce">Bounces once over 1 s.</div>
<div class="spinLeft">Spins forever.</div>
<div class="fadeIn">Fades in over 1 s and stays visible.</div>
```

Cada clase de animación trae valores por defecto razonables: duración `1 s`, timing `ease-in-out`, modo de relleno `both` e iteración `1` para las animaciones de una vez, `infinite` para los bucles continuos (`pulse`, `heartbeat`, `spinLeft`, `spinRight`, `chameleonbackground`, `chameleontext`).

Para personalizar:

```css
.my-target {
  animation-duration: 600ms;          /* faster */
  animation-iteration-count: infinite; /* loop */
}
```

Una sola declaración, conforme a WCAG 2.3.3: cada keyframe está dentro de `@media (prefers-reduced-motion: no-preference)`, así que quien haya activado "reducir movimiento" en su sistema no verá ningún movimiento.

[Ver las notas de accesibilidad →](/es/accesibilidad/)
