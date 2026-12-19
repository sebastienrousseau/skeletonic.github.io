---
title: "Responsive CSS-Breakpoints | Skeletonic"
description: "Wie sich der Container von Skeletonic CSS an Viewport-Größen anpasst und welche Breakpoints Sie nutzen, wenn Ihre Inhalte ein anderes Layout brauchen."
layout: page
permalink: https://skeletonic.com/de/breakpoints/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "CSS-Breakpoints, responsives Design, Mobile First, Container Queries, em-Breakpoints"
language: "de"
schema_type: "TechArticle"
translation_key: "/breakpoints/"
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
headline: "Responsive CSS-Breakpoints"
---

Beginnen Sie mit einem `.container` für eine gut lesbare Seitenbreite. Skeletonic passt den Container an, wenn der Viewport wächst, vom Smartphone bis zum großen Bildschirm. Nutzen Sie die Referenz unten, wenn ein Layout einen eigenen Breakpoint braucht.

<hr class="hr-text" data-content="Warum">

## Warum so viele?

Zwei Gründe:

1. **Es gibt nicht den einen „richtigen“ Breakpoint** für jedes Projekt. Moderne Container Queries lösen das endlich auf Komponentenebene, aber der Container auf Seitenebene muss trotzdem eine Breite wählen. 38 kleine Stufen machen eine falsche Wahl weniger falsch als 4 große.
2. **`em`-basierte Queries passen sich den Einstellungen der Nutzer an.** Jede Query ist relativ zu `em` – wer die Basis-Schriftgröße auf 24 px gestellt hat, bekommt automatisch größere Schwellenwerte. Das Layout bricht also um, wenn *dessen* Text mehr Platz braucht, nicht wenn Ihr Designer es vermutet hat.

<hr class="hr-text" data-content="Verwendung">

## Sie müssen nicht darüber nachdenken

Die 38 Stufen sind eine Voreinstellung, die der `.container` intern nutzt. Wenn Sie eigenes Komponenten-CSS schreiben, nehmen Sie für Responsivität auf Komponentenebene lieber **Container Queries** – sie gehören inzwischen zur Baseline (Chrome 105+, Safari 16+, Firefox 110+):

```css
.card {
  container-type: inline-size;
}

@container (min-width: 30em) {
  .card { padding: 2rem; }
}
```

Für Responsivität auf Seitenebene greifen die meisten Teams zu den Standard-Breakpoints `48em` (≈ 768 px, Tablet hochkant), `64em` (≈ 1024 px, Laptop) und `80em` (≈ 1280 px, Desktop). Die 38-stufige Skala von Skeletonic deckt all diese ab, dazu die Lücken dazwischen.

<hr class="hr-text" data-content="Bereich">

## Der gesamte Bereich

Der kleinste Schwellenwert ist `13.75em` (220 px – Feature-Phones, Detailansichten auf Smartwatches). Der größte ist `480em` (7680 px – 8K-Projektion oder Displays auf Werbetafeln). Dazwischen hat jede sinnvolle Viewport-Größe mindestens eine passende Stufe.

Wenn Sie die genaue Skala prüfen möchten: Sie wird von einer einzigen `for`-Schleife in [`src/stylus/layout/media-queries.styl`](https://github.com/sebastienrousseau/skeletonic-stylus/blob/main/src/stylus/layout/media-queries.styl) erzeugt.

[Einführung in Container Queries (MDN) ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) · [Cascade Layers →](/de/cascade-layers/) · [Komponenten ansehen →](/de/komponenten/)
