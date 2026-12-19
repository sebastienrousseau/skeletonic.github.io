---
title: "CSS Cascade Layers anpassen | Skeletonic"
description: "Laden Sie Skeletonic in einen benannten CSS Cascade Layer und passen Sie es mit eigenen Styles an. Mit Ladereihenfolge und Beispielen zum Überschreiben."
layout: page
permalink: https://skeletonic.com/de/cascade-layers/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "CSS Cascade Layers, @layer, CSS-Spezifität, !important, CSS überschreiben, Framework überschreiben"
language: "de"
schema_type: "TechArticle"
translation_key: "/cascade-layers/"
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
headline: "CSS Cascade Layers"
---

Jede Regel, die Skeletonic ausliefert, steckt in einem einzigen CSS [Cascade Layer](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer). Das kompilierte `skeletonic.min.css` beginnt mit dieser Deklaration:

```css
@layer skeletonic.reset, skeletonic.tokens, skeletonic.layout,
       skeletonic.elements, skeletonic.components, skeletonic.utilities;
@layer skeletonic { /* …everything else… */ }
```

Innerhalb des Layers folgt die Kaskade dem konzeptionellen Stapel: Reset → Tokens → Layout → Elemente → Komponenten → Utilities.

<hr class="hr-text" data-content="Warum">

## Warum das wichtig ist

**Alles, was Sie außerhalb eines Layers schreiben, gewinnt immer.** Dazu gehören Ihr Komponenten-CSS, Ihre Anpassungen für den Dark Mode und Ihre einmaligen Seiten-Styles – sie greifen ohne Spezifitätstricks, ohne `!important` und ohne den Versuch, die Selektoren des Frameworks an Spezifität zu überbieten.

Probieren Sie es aus. Fügen Sie dies in eine beliebige Seite ein, die bereits Skeletonic lädt:

```css
.button {
  background: hot pink;
  border-radius: 0;
}
```

Die Button-Überschreibung greift – obwohl der eigene `.button`-Selektor von Skeletonic genau dasselbe Element anspricht. Die Regel ohne Layer gewinnt, weil **die Kaskadenstufe ohne Layer immer über jedem benannten Layer liegt**.

<hr class="hr-text" data-content="Unter-Layer">

## Sub-Layer

Mit den sechs Sub-Layern von Skeletonic sprechen Sie das Framework mit chirurgischer Präzision an. So überschreiben Sie nur die Abstands-Tokens und lassen die Komponenten unverändert:

```css
@layer skeletonic.tokens {
  :root {
    --gr-h1: 5rem;
    --cl-primary: hsl(280, 80%, 45%);
  }
}
```

Oder Sie liefern einen eigenen Komponenten-Layer aus, der in der Kaskade *über* den Komponenten von Skeletonic, aber *unter* seinen Utilities liegt:

```css
@layer skeletonic, app-components, skeletonic.utilities;

@layer app-components {
  .my-card { /* … */ }
}
```

<hr class="hr-text" data-content="Browserunterstützung">

## Browserunterstützung

Cascade Layers gibt es seit 2022. Baseline-Unterstützung: Chrome 99, Firefox 97, Safari 15.4. **Alle Evergreen-Browser und die Safari-Versionen der letzten zwei Jahre unterstützen Layer.** Die `.browserslistrc` von Skeletonic zielt auf `> 0.5%, last 2 versions, Firefox ESR, not dead`; alle diese Browser unterstützen `@layer`.

Falls Sie doch einen älteren Browser unterstützen müssen: Ein Browser ohne Unterstützung sieht die Regeln von Skeletonic mit ihrer natürlichen Spezifität. Die Regeln gelten weiterhin, nur können Sie sie nicht mit CSS ohne Layer überschreiben. Das ist eine sanfte Degradation, kein Ausfall.

[Die @layer-Spezifikation auf MDN lesen ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) · [Design-Tokens →](/de/tokens/) · [Komponenten ansehen →](/de/komponenten/)
