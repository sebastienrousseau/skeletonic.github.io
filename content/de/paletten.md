---
title: "CSS-Farbpaletten und Marken-Tokens | Skeletonic"
description: "Die Farbpaletten Material, Tachyons und Web-Safe in Skeletonic: Farb-Tokens und Beispiele, um Farben mit gut lesbarem Kontrast zu wählen."
layout: page
permalink: https://skeletonic.com/de/paletten/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "CSS-Palette, Material, tachyons, Web-Safe, Design-Tokens"
language: de
schema_type: "TechArticle"
translation_key: "/palettes/"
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
software_version: "0.0.17"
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
headline: "CSS-Farbpaletten und Marken-Tokens"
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

Wählen Sie die Farbpalette, die zu Ihrem Projekt passt. Material, Tachyons und Web-Safe-Farben gibt es als separate Stylesheets, die Sie zusammen mit dem Core laden.

| Palette | Datei | Größe (min) |
|---|---|---|
| Material | `css/palettes/material/skeletonic-material.min.css` | ≈17,4 KB |
| Tachyons | `css/palettes/tachyons/skeletonic-tachyons.min.css` | 7,3 KB |
| Web-Safe | `css/palettes/websafe/skeletonic-websafe.min.css` | ≈3,5 KB |

Diese Seite lädt die Palette **Tachyons**, damit die Farb-Utility-Klassen unten korrekt dargestellt werden.

<hr class="hr-text" data-content="OKLCH-Anpassung">

## Interaktive OKLCH-Theme-Anpassung

Stellen Sie Helligkeit, Chroma und Farbton Ihrer Marke mit den Reglern unten ein und erzeugen Sie live WCAG-AAA-konforme OKLCH-Farbdefinitionen.

<div class="oklch-builder" id="oklchBuilder">
  <div class="oklch-control">
    <label for="oklchL">Helligkeit (L):</label>
    <input type="range" id="oklchL" min="0.2" max="0.9" step="0.01" value="0.45">
  </div>
  <div class="oklch-control">
    <label for="oklchC">Chroma (C):</label>
    <input type="range" id="oklchC" min="0.01" max="0.35" step="0.01" value="0.20">
  </div>
  <div class="oklch-control">
    <label for="oklchH">Farbton (H):</label>
    <input type="range" id="oklchH" min="0" max="360" step="1" value="250">
  </div>
  <div class="oklch-preview" id="oklchPreview">oklch(0.45 0.20 250)</div>
  <pre class="oklch-output"><code id="oklchCode" class="language-css">:root {
  --cl-primary: oklch(0.45 0.20 250);
}</code></pre>
</div>

<hr class="hr-text" data-content="Grautöne">

## Graustufen im Core von Skeletonic

Das Core-Stylesheet liefert eine barrierefreie Graustufenskala in 11 Stufen, verfügbar als `--cl-grey-100` … `--cl-grey-1000`.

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

<hr class="hr-text" data-content="Marke">

## Markenfarben (v2.0.0 – AA-Kontrast)

In v2.0.0 wurden die Tokens primary und secondary abgedunkelt, damit sie von Haus aus **WCAG 4,5:1** Kontrast zu weißem Text erreichen.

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

> **Hinweis.** `--cl-tertiary` (#757c8a) erreicht ein Kontrastverhältnis von 4,71:1 gegenüber Weiß – AA-konform für **großen Text** (≥ 18 px fett / ≥ 24 px normal), aber nicht für Fließtext. Kombinieren Sie die Farbe mit dunkleren Hintergründen oder nutzen Sie sie nur für nicht wesentliche, dekorative Elemente.

<hr class="hr-text" data-content="Tachyons">

## Utility-Klassen der Palette Tachyons

Wenn Sie `skeletonic-tachyons.min.css` laden, erhalten Sie einen vollständigen Satz Farbklassen mit je einem Zweck – dasselbe ausgelieferte Artefakt, als optionales Modul.

```html
<span class="bg-blue white pa2">.bg-blue .white</span>
<span class="bg-light-green dark-green pa2">.bg-light-green .dark-green</span>
<span class="bg-washed-yellow dark-gray pa2">.bg-washed-yellow .dark-gray</span>
```

Die vollständige Spezifikation der Palette Tachyons ist unter [tachyons.io/docs/themes/skins](https://tachyons.io/docs/themes/skins/) dokumentiert; die hier ausgelieferte Version ist die, die Skeletonic kompiliert.

[Zurück zu den Komponenten →](/de/komponenten/)
