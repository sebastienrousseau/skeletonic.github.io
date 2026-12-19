---
title: "Animations CSS et réduction des animations | Skeletonic"
description: "Les styles d'animation CSS optionnels de Skeletonic, et comment les utiliser en respectant la préférence de réduction des animations."
layout: page
permalink: https://skeletonic.com/fr/animations/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "animations CSS, keyframes, prefers-reduced-motion, bounce, pulse, fade"
load_animations: true
language: fr
schema_type: "TechArticle"
translation_key: "/animations/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Un framework CSS open source qui démarre sous 1 ko gzippé, avec des mises en page adaptatives, une typographie fluide et des composants d'interface optionnels."
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "0.0.17"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "Premiers pas"
nav_1_url: "/fr/premiers-pas/"
nav_2_label: "Composants"
nav_2_url: "/fr/composants/"
nav_3_label: "Exemples"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "À propos"
foot_a_1_label: "À propos"
foot_a_1_url: "/fr/a-propos/"
foot_a_2_label: "Réalisé avec SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Mentions légales"
foot_b_1_label: "Accessibilité"
foot_b_1_url: "/fr/accessibilite/"
foot_b_2_label: "Conditions d'utilisation"
foot_b_2_url: "/fr/conditions/"
foot_b_3_label: "Politique de confidentialité"
foot_b_3_url: "/fr/confidentialite/"
foot_c_title: "Assistance"
foot_c_1_label: "Nous contacter"
foot_c_1_url: "/fr/contact/"
foot_d_title: "Suivez-nous"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Animations CSS et réduction des animations"
---

<p class="anim-lede">
  Ajoutez du mouvement grâce à la feuille de style d'animation disponible en option. Prévisualisez un mouvement
  ci-dessous et copiez sa classe lorsque vous trouvez celle qui vous convient.
</p>

<noscript>
<p class="anim-banner anim-banner--warn">
  Les contrôles d'aperçu utilisent JavaScript. Les classes d'animation fonctionnent avec
  CSS une fois que vous avez chargé le fichier <code>skeletonic-animations.min.css</code>.
</p>
</noscript>

<aside id="anim-rm-banner" class="anim-banner anim-banner--info" hidden>
  <strong>La réduction des animations est activée sur votre système.</strong>
  Skeletonic respecte ce réglage : chaque keyframe est conditionnée par
  <code>prefers-reduced-motion: no-preference</code>, donc les éléments ci-dessous
  restent immobiles. Pour voir les démos :
  <span class="anim-banner-actions">
    <button type="button" class="button primary" data-anim-toolbar="force">
      Afficher quand même les animations
    </button>
    ou ouvrez DevTools → <em>Rendu</em> → <em>Émuler la fonctionnalité CSS
    prefers-reduced-motion</em> → <em>no-preference</em>.
  </span>
</aside>

<section class="anim-toolbar" aria-label="Filtres de la galerie d'animations">
  <label class="anim-search-wrap">
    <span class="visually-hidden">Rechercher des animations</span>
    <input
      type="search"
      id="anim-search"
      placeholder="Rechercher parmi 45 animations…"
      autocomplete="off"
      spellcheck="false"
      aria-label="Filtrer les animations par nom">
  </label>
  <div class="anim-chips" role="tablist" aria-label="Filtrer par famille">
    <button type="button" class="anim-chip is-active" data-anim-filter="all" role="tab" aria-selected="true">Toutes <span class="anim-chip-count">45</span></button>
    <button type="button" class="anim-chip" data-anim-filter="distracting" role="tab" aria-selected="false">Accrocheuses <span class="anim-chip-count">12</span></button>
    <button type="button" class="anim-chip" data-anim-filter="fading" role="tab" aria-selected="false">Fondus <span class="anim-chip-count">10</span></button>
    <button type="button" class="anim-chip" data-anim-filter="flipping" role="tab" aria-selected="false">Retournements <span class="anim-chip-count">5</span></button>
    <button type="button" class="anim-chip" data-anim-filter="sliding" role="tab" aria-selected="false">Glissements <span class="anim-chip-count">8</span></button>
    <button type="button" class="anim-chip" data-anim-filter="rotating" role="tab" aria-selected="false">Rotations <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="zooming" role="tab" aria-selected="false">Zooms <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="rolling" role="tab" aria-selected="false">Roulements <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="pop" role="tab" aria-selected="false">Pop <span class="anim-chip-count">2</span></button>
    <button type="button" class="anim-chip" data-anim-filter="vanishing" role="tab" aria-selected="false">Disparitions <span class="anim-chip-count">2</span></button>
  </div>
  <p class="anim-empty" id="anim-empty" hidden>
    Aucune animation ne correspond à cette recherche.
  </p>
</section>

<section class="anim-grid" id="anim-grid" aria-label="Galerie d'animations">
  <article class="anim-card" data-family="distracting" data-name="bounce" tabindex="0" aria-label="Copier la classe .bounce">
    <span class="anim-stage"><span class="anim-target" data-anim="bounce"></span></span>
    <span class="anim-name">bounce</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="pulse" tabindex="0" aria-label="Copier la classe .pulse">
    <span class="anim-stage"><span class="anim-target" data-anim="pulse"></span></span>
    <span class="anim-name">pulse</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="shake" tabindex="0" aria-label="Copier la classe .shake">
    <span class="anim-stage"><span class="anim-target" data-anim="shake"></span></span>
    <span class="anim-name">shake</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="wobble" tabindex="0" aria-label="Copier la classe .wobble">
    <span class="anim-stage"><span class="anim-target" data-anim="wobble"></span></span>
    <span class="anim-name">wobble</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="flash" tabindex="0" aria-label="Copier la classe .flash">
    <span class="anim-stage"><span class="anim-target" data-anim="flash"></span></span>
    <span class="anim-name">flash</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="heartbeat" tabindex="0" aria-label="Copier la classe .heartbeat">
    <span class="anim-stage"><span class="anim-target" data-anim="heartbeat"></span></span>
    <span class="anim-name">heartbeat</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="jelly" tabindex="0" aria-label="Copier la classe .jelly">
    <span class="anim-stage"><span class="anim-target" data-anim="jelly"></span></span>
    <span class="anim-name">jelly</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="rubber" tabindex="0" aria-label="Copier la classe .rubber">
    <span class="anim-stage"><span class="anim-target" data-anim="rubber"></span></span>
    <span class="anim-name">rubber</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="swing" tabindex="0" aria-label="Copier la classe .swing">
    <span class="anim-stage"><span class="anim-target" data-anim="swing"></span></span>
    <span class="anim-name">swing</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="tada" tabindex="0" aria-label="Copier la classe .tada">
    <span class="anim-stage"><span class="anim-target" data-anim="tada"></span></span>
    <span class="anim-name">tada</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="chameleonbackground" tabindex="0" aria-label="Copier la classe .chameleonbackground">
    <span class="anim-stage"><span class="anim-target" data-anim="chameleonbackground"></span></span>
    <span class="anim-name">chameleonbackground</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="distracting" data-name="chameleontext" tabindex="0" aria-label="Copier la classe .chameleontext">
    <span class="anim-stage"><span class="anim-target anim-target--text" data-anim="chameleontext">Aa</span></span>
    <span class="anim-name">chameleontext</span>
    <span class="anim-fam">Accrocheuses</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeIn" tabindex="0" aria-label="Copier la classe .fadeIn">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeIn"></span></span>
    <span class="anim-name">fadeIn</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInDown" tabindex="0" aria-label="Copier la classe .fadeInDown">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInDown"></span></span>
    <span class="anim-name">fadeInDown</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInUp" tabindex="0" aria-label="Copier la classe .fadeInUp">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInUp"></span></span>
    <span class="anim-name">fadeInUp</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInLeft" tabindex="0" aria-label="Copier la classe .fadeInLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInLeft"></span></span>
    <span class="anim-name">fadeInLeft</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeInRight" tabindex="0" aria-label="Copier la classe .fadeInRight">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeInRight"></span></span>
    <span class="anim-name">fadeInRight</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOut" tabindex="0" aria-label="Copier la classe .fadeOut">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOut"></span></span>
    <span class="anim-name">fadeOut</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutDown" tabindex="0" aria-label="Copier la classe .fadeOutDown">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutDown"></span></span>
    <span class="anim-name">fadeOutDown</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutUp" tabindex="0" aria-label="Copier la classe .fadeOutUp">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutUp"></span></span>
    <span class="anim-name">fadeOutUp</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutLeft" tabindex="0" aria-label="Copier la classe .fadeOutLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutLeft"></span></span>
    <span class="anim-name">fadeOutLeft</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="fading" data-name="fadeOutRight" tabindex="0" aria-label="Copier la classe .fadeOutRight">
    <span class="anim-stage"><span class="anim-target" data-anim="fadeOutRight"></span></span>
    <span class="anim-name">fadeOutRight</span>
    <span class="anim-fam">Fondus</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flip" tabindex="0" aria-label="Copier la classe .flip">
    <span class="anim-stage"><span class="anim-target" data-anim="flip"></span></span>
    <span class="anim-name">flip</span>
    <span class="anim-fam">Retournements</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipInHorizontal" tabindex="0" aria-label="Copier la classe .flipInHorizontal">
    <span class="anim-stage"><span class="anim-target" data-anim="flipInHorizontal"></span></span>
    <span class="anim-name">flipInHorizontal</span>
    <span class="anim-fam">Retournements</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipInVertical" tabindex="0" aria-label="Copier la classe .flipInVertical">
    <span class="anim-stage"><span class="anim-target" data-anim="flipInVertical"></span></span>
    <span class="anim-name">flipInVertical</span>
    <span class="anim-fam">Retournements</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipOutHorizontal" tabindex="0" aria-label="Copier la classe .flipOutHorizontal">
    <span class="anim-stage"><span class="anim-target" data-anim="flipOutHorizontal"></span></span>
    <span class="anim-name">flipOutHorizontal</span>
    <span class="anim-fam">Retournements</span>
  </article>
  <article class="anim-card" data-family="flipping" data-name="flipOutVertical" tabindex="0" aria-label="Copier la classe .flipOutVertical">
    <span class="anim-stage"><span class="anim-target" data-anim="flipOutVertical"></span></span>
    <span class="anim-name">flipOutVertical</span>
    <span class="anim-fam">Retournements</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInDown" tabindex="0" aria-label="Copier la classe .slideInDown">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInDown"></span></span>
    <span class="anim-name">slideInDown</span>
    <span class="anim-fam">Glissements</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInUp" tabindex="0" aria-label="Copier la classe .slideInUp">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInUp"></span></span>
    <span class="anim-name">slideInUp</span>
    <span class="anim-fam">Glissements</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInLeft" tabindex="0" aria-label="Copier la classe .slideInLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInLeft"></span></span>
    <span class="anim-name">slideInLeft</span>
    <span class="anim-fam">Glissements</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideInRight" tabindex="0" aria-label="Copier la classe .slideInRight">
    <span class="anim-stage"><span class="anim-target" data-anim="slideInRight"></span></span>
    <span class="anim-name">slideInRight</span>
    <span class="anim-fam">Glissements</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutDown" tabindex="0" aria-label="Copier la classe .slideOutDown">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutDown"></span></span>
    <span class="anim-name">slideOutDown</span>
    <span class="anim-fam">Glissements</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutUp" tabindex="0" aria-label="Copier la classe .slideOutUp">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutUp"></span></span>
    <span class="anim-name">slideOutUp</span>
    <span class="anim-fam">Glissements</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutLeft" tabindex="0" aria-label="Copier la classe .slideOutLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutLeft"></span></span>
    <span class="anim-name">slideOutLeft</span>
    <span class="anim-fam">Glissements</span>
  </article>
  <article class="anim-card" data-family="sliding" data-name="slideOutRight" tabindex="0" aria-label="Copier la classe .slideOutRight">
    <span class="anim-stage"><span class="anim-target" data-anim="slideOutRight"></span></span>
    <span class="anim-name">slideOutRight</span>
    <span class="anim-fam">Glissements</span>
  </article>
  <article class="anim-card" data-family="rotating" data-name="spinLeft" tabindex="0" aria-label="Copier la classe .spinLeft">
    <span class="anim-stage"><span class="anim-target" data-anim="spinLeft"></span></span>
    <span class="anim-name">spinLeft</span>
    <span class="anim-fam">Rotations</span>
  </article>
  <article class="anim-card" data-family="rotating" data-name="spinRight" tabindex="0" aria-label="Copier la classe .spinRight">
    <span class="anim-stage"><span class="anim-target" data-anim="spinRight"></span></span>
    <span class="anim-name">spinRight</span>
    <span class="anim-fam">Rotations</span>
  </article>
  <article class="anim-card" data-family="zooming" data-name="zoomIn" tabindex="0" aria-label="Copier la classe .zoomIn">
    <span class="anim-stage"><span class="anim-target" data-anim="zoomIn"></span></span>
    <span class="anim-name">zoomIn</span>
    <span class="anim-fam">Zooms</span>
  </article>
  <article class="anim-card" data-family="zooming" data-name="zoomOut" tabindex="0" aria-label="Copier la classe .zoomOut">
    <span class="anim-stage"><span class="anim-target" data-anim="zoomOut"></span></span>
    <span class="anim-name">zoomOut</span>
    <span class="anim-fam">Zooms</span>
  </article>
  <article class="anim-card" data-family="rolling" data-name="rollIn" tabindex="0" aria-label="Copier la classe .rollIn">
    <span class="anim-stage"><span class="anim-target" data-anim="rollIn"></span></span>
    <span class="anim-name">rollIn</span>
    <span class="anim-fam">Roulements</span>
  </article>
  <article class="anim-card" data-family="rolling" data-name="rollOut" tabindex="0" aria-label="Copier la classe .rollOut">
    <span class="anim-stage"><span class="anim-target" data-anim="rollOut"></span></span>
    <span class="anim-name">rollOut</span>
    <span class="anim-fam">Roulements</span>
  </article>
  <article class="anim-card" data-family="pop" data-name="popIn" tabindex="0" aria-label="Copier la classe .popIn">
    <span class="anim-stage"><span class="anim-target" data-anim="popIn"></span></span>
    <span class="anim-name">popIn</span>
    <span class="anim-fam">Pop</span>
  </article>
  <article class="anim-card" data-family="pop" data-name="popOut" tabindex="0" aria-label="Copier la classe .popOut">
    <span class="anim-stage"><span class="anim-target" data-anim="popOut"></span></span>
    <span class="anim-name">popOut</span>
    <span class="anim-fam">Pop</span>
  </article>
  <article class="anim-card" data-family="vanishing" data-name="vanishIn" tabindex="0" aria-label="Copier la classe .vanishIn">
    <span class="anim-stage"><span class="anim-target" data-anim="vanishIn"></span></span>
    <span class="anim-name">vanishIn</span>
    <span class="anim-fam">Disparitions</span>
  </article>
  <article class="anim-card" data-family="vanishing" data-name="vanishOut" tabindex="0" aria-label="Copier la classe .vanishOut">
    <span class="anim-stage"><span class="anim-target" data-anim="vanishOut"></span></span>
    <span class="anim-name">vanishOut</span>
    <span class="anim-fam">Disparitions</span>
  </article>
</section>

<div class="anim-toast" id="anim-toast" role="status" aria-live="polite" hidden>
  Copié <code id="anim-toast-class">.bounce</code>
</div>

<script src="/js/animations.js" defer></script>

<hr class="hr-text" data-content="Utilisation">

## Utilisation

Ajoutez le bundle d'animations optionnel à votre page (c'est exactement ce que fait ce site – voir la balise `<link>` dans l'en-tête lorsque cette page est chargée) :

```html
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/animations/skeletonic-animations.min.css">
```

Appliquez n'importe quelle classe de la galerie ci-dessus et cela fonctionnera :

```html
<div class="bounce">Bounces once over 1 s.</div>
<div class="spinLeft">Spins forever.</div>
<div class="fadeIn">Fades in over 1 s and stays visible.</div>
```

Chaque classe d'animation est fournie avec des valeurs par défaut raisonnables : une durée de `1 s`, un timing `ease-in-out`, un mode de remplissage `both` et `1` itération pour les animations ponctuelles, ainsi que `infinite` pour les boucles continues (`pulse`, `heartbeat`, `spinLeft`, `spinRight`, `chameleonbackground`, `chameleontext`).

Pour personnaliser :

```css
.my-target {
  animation-duration: 600ms;          /* faster */
  animation-iteration-count: infinite; /* loop */
}
```

Déclaration unique, conforme à la norme WCAG 2.3.3 : chaque keyframe est placée dans `@media (prefers-reduced-motion: no-preference)` ; ainsi, un utilisateur ayant activé l'option « Réduire les animations » au niveau du système d'exploitation ne perçoit absolument aucun mouvement.

[Consultez les remarques relatives à l'accessibilité →](/fr/accessibilite/)
