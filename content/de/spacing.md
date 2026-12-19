---
title: "CSS-Abstandsskala | Skeletonic"
description: "Mit der Abstandsskala von Skeletonic CSS setzen Sie einheitliche Margins, Paddings und Gaps. Mit Beispielen für Layouts, Formulare und Utility-Klassen."
layout: page
permalink: https://skeletonic.com/de/spacing/
date: 2026-05-02
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "CSS-Abstandsskala, Goldener Schnitt, Padding-Utility, Margin-Utility, Layout-System"
language: "de"
schema_type: "TechArticle"
translation_key: "/spacing/"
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
headline: "CSS-Abstandsskala"
---

Geben Sie Layouts mit einer einzigen Abstandsskala einen einheitlichen Rhythmus. Skeletonic nutzt dieselben Stufen für Margins, Paddings und Gaps, sodass kleine Bedienelemente und große Abschnitte dieselben Werte teilen.

<hr class="hr-text" data-content="Skala">

## Die fünf Stufen

| Klasse | Wert | Token | Verwendung |
|---|---:|---|---|
| `xs` | ~0,38&nbsp;rem | `var(--gr-small)rem` | Pill-Icons, Badge-Innenabstand, sehr dichte Gruppen |
| `sm` | ~0,62&nbsp;rem | `var(--gr-large)rem` | Abstände in Inline-Formularen, Trenner in Button-Gruppen |
| `md` | 1,62&nbsp;rem | `var(--gr-fsb)rem` | Standard-Padding für Inhalt und Karten |
| `lg` | ~2,62&nbsp;rem | `calc(var(--gr-fsb) × Φ)` | Luft zwischen Abschnitten |
| `xl` | ~4,24&nbsp;rem | `calc(var(--gr-fsb) × Φ²)` | Abstand für Hero und Hauptbereiche |

Die Werte werden als **`rem`-Einheiten** ausgegeben und skalieren daher mit der Basis-Schriftgröße der Nutzer – ideal für Barrierefreiheit und genau passend zur Typo-Skala.

<hr class="hr-text" data-content="Visuell">

## Visuelle Skala

<style>
  .spacing-row{
    display:flex;
    align-items:center;
    gap:1rem;
    margin:.25rem 0;
    font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
    font-size:.875rem;
  }
  .spacing-row code{
    flex: 0 0 7.5rem;
    text-align:right;
  }
  .spacing-bar{
    background: oklch(0.55 0.2 250);
    height: 1rem;
    border-radius: 2px;
  }
  .spacing-bar-1 { inline-size: 0.38rem; }
  .spacing-bar-2 { inline-size: 0.62rem; }
  .spacing-bar-3 { inline-size: 1.62rem; }
  .spacing-bar-4 { inline-size: 2.62rem; }
  .spacing-bar-5 { inline-size: 4.24rem; }
</style>

<div class="spacing-row"><code>.padding-xs</code><div class="spacing-bar spacing-bar-1"></div></div>
<div class="spacing-row"><code>.padding-sm</code><div class="spacing-bar spacing-bar-2"></div></div>
<div class="spacing-row"><code>.padding-md</code><div class="spacing-bar spacing-bar-3"></div></div>
<div class="spacing-row"><code>.padding-lg</code><div class="spacing-bar spacing-bar-4"></div></div>
<div class="spacing-row"><code>.padding-xl</code><div class="spacing-bar spacing-bar-5"></div></div>

<hr class="hr-text" data-content="Formulare">

## Verfügbare Klassenformen

Für jede Stufe (`xs` / `sm` / `md` / `lg` / `xl`) erzeugt die Bibliothek:

```text
.padding-{size}            .margin-{size}
.padding-top-{size}        .margin-top-{size}
.padding-bottom-{size}     .margin-bottom-{size}

.padding-start-{size}      .margin-start-{size}     ← logical, RTL-aware
.padding-end-{size}        .margin-end-{size}       ← logical, RTL-aware
                           .margin-auto             ← centring helper
```

Die logischen Formen (`-start` / `-end`) werden zu `padding-inline-start` / `padding-inline-end` (oder `margin-inline-*`) kompiliert und kehren sich daher in `<html dir="rtl">` automatisch um. Kombiniert mit der T-Shirt-Größe ergeben sie `padding-start-md`, `margin-end-lg` usw.

> **Migration von v1.x auf v2.0.** Die numerische Skala (`.padding-0` bis `.padding-11`, prozentbasiert) wurde durch diese fünfstufige, rem-basierte Skala ersetzt. Das neue System ist kürzer, vorhersehbarer und leichter nachzuvollziehen. Die vollständige Migrationsliste steht im [Changelog](/de/aenderungsprotokoll/).

[Utility-Klassen ansehen →](/de/utilities/) · [Design-Tokens →](/de/tokens/)
