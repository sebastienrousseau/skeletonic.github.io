---
title: "Palettes de couleurs CSS et couleurs de marque | Skeletonic"
description: "Les palettes Material, Tachyons et web-safe de Skeletonic, avec des tokens de couleur et des exemples pour choisir des couleurs au contraste lisible."
layout: page
permalink: https://skeletonic.com/fr/palettes/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "palette CSS, Material, tachyons, couleurs web, design tokens"
language: fr
schema_type: "TechArticle"
translation_key: "/palettes/"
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
headline: "Palettes de couleurs CSS et couleurs de marque"
---

<style>
  .swatch-grey-100 { background-color: var(--cl-grey-100); }
  .swatch-grey-200 { background-color: var(--cl-grey-200); }
  .swatch-grey-300 { background-color: var(--cl-grey-300); }
  .swatch-grey-400 { background-color: var(--cl-grey-400); }
  .swatch-grey-500 { background-color: var(--cl-grey-500); color: #fff; }
  .swatch-grey-600 { background-color: var(--cl-grey-600); color: #fff; }
  .swatch-grey-700 { background-color: var(--cl-grey-700); color: #fff; }
  .swatch-grey-900 { background-color: var(--cl-grey-900); color: #fff; }
  .swatch-primary { background-color: hsl(210, 100%, 42%); color: #fff; }
  .swatch-secondary { background-color: hsl(195, 100%, 33%); color: #fff; }
  .swatch-tertiary { background-color: #757c8a; color: #09090b; }
  .prose pre.oklch-output { margin-block-start: 1rem; }
</style>

Choisissez la palette de couleurs qui convient à votre projet. Les palettes Material, Tachyons et les couleurs « web-safe » sont disponibles sous forme de feuilles de style distinctes, prêtes à être chargées en même temps que le noyau.

| Palette | Fichier | Taille (min.) |
|---|---|---|
| Material | `css/palettes/material/skeletonic-material.min.css` | ≈17,4 Ko |
| Tachyons | `css/palettes/tachyons/skeletonic-tachyons.min.css` | 7,3 Ko |
| Web-safe | `css/palettes/websafe/skeletonic-websafe.min.css` | ≈3,5 Ko |

Cette page charge la palette **Tachyons** afin que les classes utilitaires de couleur ci-dessous s'affichent correctement.

<hr class="hr-text" data-content="Personnalisation OKLCH">

## Outil interactif de personnalisation des thèmes OKLCH

Réglez les curseurs de luminosité, de saturation et de teinte de votre marque ci-dessous pour générer en temps réel des définitions de couleurs OKLCH conformes à la norme WCAG AAA.

<div class="oklch-builder" id="oklchBuilder">
  <div class="oklch-control">
    <label for="oklchL">Luminosité (L) :</label>
    <input type="range" id="oklchL" min="0.2" max="0.9" step="0.01" value="0.45">
  </div>
  <div class="oklch-control">
    <label for="oklchC">Chroma (C) :</label>
    <input type="range" id="oklchC" min="0.01" max="0.35" step="0.01" value="0.20">
  </div>
  <div class="oklch-control">
    <label for="oklchH">Teinte (H) :</label>
    <input type="range" id="oklchH" min="0" max="360" step="1" value="250">
  </div>
  <div class="oklch-preview" id="oklchPreview">oklch(0.45 0.20 250)</div>
  <pre class="oklch-output"><code id="oklchCode" class="language-css">:root {
  --cl-primary: oklch(0.45 0.20 250);
}</code></pre>
</div>

<hr class="hr-text" data-content="Gris">

## Les gris du noyau Skeletonic

La feuille de style principale propose une échelle de gris accessible en 11 niveaux, représentée par `--cl-grey-100` … `--cl-grey-1000`.

<div class="row">
  <div class="flex-3 padding-3 text-center swatch-grey-100">
    100
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-300">
    300
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-500">
    500
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-700">
    700
  </div>
</div>

<div class="row">
  <div class="flex-3 padding-3 text-center swatch-grey-200">
    200
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-400">
    400
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-600">
    600
  </div>
  <div class="flex-3 padding-3 text-center swatch-grey-900">
    900
  </div>
</div>

<hr class="hr-text" data-content="Marque">

## Couleurs de la marque (v2.0.0 – contraste AA)

Dans la version 2.0.0, les couleurs primaire et secondaire ont été assombries afin de respecter d'emblée le rapport de contraste **4,5:1 prévu par les WCAG** par rapport au texte blanc.

<div class="row margin-top-3">
  <div class="flex-4 padding-3 text-center swatch-primary">
    <strong>--cl-primary</strong><br>hsl(210 100% 42%)
  </div>
  <div class="flex-4 padding-3 text-center swatch-secondary">
    <strong>--cl-secondary</strong><br>hsl(195 100% 33%)
  </div>
  <div class="flex-4 padding-3 text-center swatch-tertiary">
    <strong>--cl-tertiary</strong><br>#757c8a
  </div>
</div>

> **Remarque :** `--cl-tertiary` (#757c8a) offre un rapport de contraste de 4,71:1
> sur fond blanc – conforme à la norme AA pour **les textes de grande taille** (≥ 18 px en gras /
> ≥ 24 px en normal), mais pas pour le corps du texte. Associez-la à une couleur plus foncée
> en arrière-plan ou ne l'utilisez que pour des éléments décoratifs non essentiels.

<hr class="hr-text" data-content="Tachyons">

## Classes utilitaires de la palette Tachyons

Lorsque vous chargez `skeletonic-tachyons.min.css`, vous obtenez un ensemble complet de classes de couleurs à usage unique : c'est le même fichier livré, en module optionnel.

```html
<span class="bg-blue white pa2">.bg-blue .white</span>
<span class="bg-light-green dark-green pa2">.bg-light-green .dark-green</span>
<span class="bg-washed-yellow dark-gray pa2">.bg-washed-yellow .dark-gray</span>
```

La spécification complète de la palette Tachyons est disponible à l'adresse [tachyons.io/docs/themes/skins](https://tachyons.io/docs/themes/skins/) ; la version fournie ici est celle que Skeletonic compile.

[Retour aux composants →](/fr/composants/)
