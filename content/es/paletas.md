---
title: "Paletas de color CSS y tokens de marca | Skeletonic"
description: "Explora las paletas de color Material, Tachyons y web-safe de Skeletonic. Tokens de color y ejemplos para elegir colores con un contraste legible."
layout: page
permalink: https://skeletonic.com/es/paletas/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "paleta css, material, tachyons, websafe, design tokens"
language: es
schema_type: "TechArticle"
translation_key: "/palettes/"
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
software_version: "0.0.17"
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
headline: "Paletas de color CSS y tokens de marca"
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

Elige la paleta de color que encaje con tu proyecto. Material, Tachyons y los colores web-safe están disponibles como hojas de estilos separadas, listas para cargar junto al núcleo.

| Paleta | Archivo | Tamaño (min) |
|---|---|---|
| Material | `css/palettes/material/skeletonic-material.min.css` | ≈17,4 KB |
| Tachyons | `css/palettes/tachyons/skeletonic-tachyons.min.css` | 7,3 KB |
| Web-safe | `css/palettes/websafe/skeletonic-websafe.min.css` | ≈3,5 KB |

Esta página carga la paleta **Tachyons** para que las clases de utilidad de color de abajo se muestren bien.

<hr class="hr-text" data-content="Personalizador OKLCH">

## Personalizador interactivo de temas OKLCH

Ajusta abajo los controles de luminosidad, croma y tono de tu marca para generar en vivo definiciones de color OKLCH conformes con WCAG AAA.

<div class="oklch-builder" id="oklchBuilder">
  <div class="oklch-control">
    <label for="oklchL">Luminosidad (L):</label>
    <input type="range" id="oklchL" min="0.2" max="0.9" step="0.01" value="0.45">
  </div>
  <div class="oklch-control">
    <label for="oklchC">Croma (C):</label>
    <input type="range" id="oklchC" min="0.01" max="0.35" step="0.01" value="0.20">
  </div>
  <div class="oklch-control">
    <label for="oklchH">Tono (H):</label>
    <input type="range" id="oklchH" min="0" max="360" step="1" value="250">
  </div>
  <div class="oklch-preview" id="oklchPreview">oklch(0.45 0.20 250)</div>
  <pre class="oklch-output"><code id="oklchCode" class="language-css">:root {
  --cl-primary: oklch(0.45 0.20 250);
}</code></pre>
</div>

<hr class="hr-text" data-content="Grises">

## Skeletonic: grises del núcleo

La hoja de estilos del núcleo incluye una escala de grises accesible de 11 pasos, expuesta como `--cl-grey-100` … `--cl-grey-1000`.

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

<hr class="hr-text" data-content="Marca">

## Colores de marca (v2.0.0 – contraste AA)

En la v2.0.0, los tokens primario y secundario se oscurecieron para cumplir de serie un contraste **WCAG 4.5:1** con texto blanco.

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

> **Nota.** `--cl-tertiary` (#757c8a) alcanza un contraste de 4,71:1 sobre blanco: cumple AA para **texto grande** (≥ 18 px en negrita / ≥ 24 px normal), pero no para el texto de cuerpo. Combínalo con fondos más oscuros o úsalo solo en elementos decorativos no esenciales.

<hr class="hr-text" data-content="Tachyons">

## Tachyons: clases de utilidad de la paleta

Al cargar `skeletonic-tachyons.min.css` tienes un conjunto completo de clases de color de un solo uso: el mismo artefacto publicado, como módulo opcional.

```html
<span class="bg-blue white pa2">.bg-blue .white</span>
<span class="bg-light-green dark-green pa2">.bg-light-green .dark-green</span>
<span class="bg-washed-yellow dark-gray pa2">.bg-washed-yellow .dark-gray</span>
```

La especificación completa de la paleta Tachyons está documentada en [tachyons.io/docs/themes/skins](https://tachyons.io/docs/themes/skins/); la versión incluida aquí es la que compila Skeletonic.

[Volver a los componentes →](/es/componentes/)
