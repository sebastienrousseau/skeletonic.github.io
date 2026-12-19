---
title: "CSS-Design-Tokens und Custom Properties | Skeletonic"
description: "Passen Sie Farben, Typografie, Abstände und Fokus-Styles von Skeletonic CSS mit CSS Custom Properties an und begrenzen Sie Änderungen auf einen Abschnitt."
layout: page
permalink: https://skeletonic.com/de/tokens/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "CSS Custom Properties, Design-Tokens, Theme, Dark Mode, CSS-Variablen, Theme wechseln"
language: "de"
schema_type: "TechArticle"
translation_key: "/tokens/"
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
headline: "CSS-Design-Tokens und Custom Properties"
---

Ändern Sie Ihr Theme mit CSS. Skeletonic stellt seine Design-Tokens als Custom Properties bereit. Setzen Sie sie auf `:root` für die ganze Seite oder auf einen einzelnen Abschnitt, um nur diesen Teil Ihrer Website zu gestalten.

```css
.my-section {
  --cl-primary: oklch(0.55 0.20 280);   /* purple */
  --gr-h1: 3.6rem;
}
```

Jede Komponente, die diese Tokens über die Kaskade auflöst, übernimmt die Überschreibung automatisch.

> **OKLCH seit v2.0.** Jeder Marken-, Status- und Grau-Token ist in [oklch()](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch) definiert – wahrnehmungsgleichmäßiger Kontrast, native Unterstützung für erweiterten Farbraum (P3) und ein einziger Farbraum, der sich unter `prefers-color-scheme: dark` gleich verhält.

<hr class="hr-text" data-content="Marke">

## Marken- und Statusfarben

Klicken Sie auf ein Farbfeld, um den Token-Namen zu kopieren. Fahren Sie mit der Maus darüber, um den aktuellen Wert für die gewählte Palette und das Farbschema zu sehen.

<style>
  .token-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(11rem, 1fr));
    gap: .75rem;
    margin: 1rem 0 1.5rem;
    padding: 0;
    list-style: none;
  }
  .prose .token-grid > li { margin: 0; }
  .token-grid .token-card {
    display: grid;
    grid-template-columns: 1fr;
    justify-content: stretch;
    align-content: start;
    align-items: start;
    gap: .375rem;
    inline-size: 100%;
    min-block-size: 0;
    padding: .875rem;
    border: 1px solid var(--line-soft);
    border-radius: .625rem;
    background: var(--surface);
    color: var(--ink);
    font: inherit;
    line-height: 1.3;
    text-align: start;
    cursor: pointer;
  }
  .token-grid .token-card:hover { border-color: color-mix(in oklch, var(--swatch) 65%, var(--line-soft)); }
  .token-swatch {
    block-size: 3rem;
    border: 1px solid color-mix(in oklch, var(--swatch) 40%, transparent);
    border-radius: .375rem;
    background: var(--swatch);
  }
  .token-name { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: .8125rem; font-weight: 600; overflow-wrap: anywhere; }
  .token-use { color: var(--ink-muted); font-size: .75rem; line-height: 1.4; }
  .token-card[data-token="--cl-primary"] { --swatch: var(--cl-primary); }
  .token-card[data-token="--cl-secondary"] { --swatch: var(--cl-secondary); }
  .token-card[data-token="--cl-success"] { --swatch: var(--cl-success); }
  .token-card[data-token="--cl-info"] { --swatch: var(--cl-info); }
  .token-card[data-token="--cl-warning"] { --swatch: var(--cl-warning); }
  .token-card[data-token="--cl-danger"] { --swatch: var(--cl-danger); }
  .token-card[data-token="--cl-grey-300"] { --swatch: var(--cl-grey-300); }
  .token-card[data-token="--cl-grey-700"] { --swatch: var(--cl-grey-700); }
</style>
<ul class="token-grid" data-token-grid>
  <li><button type="button" class="token-card" data-token="--cl-primary" aria-label="--cl-primary kopieren"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-primary</span><span class="token-use">Primäre Buttons, Badges, Links</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-secondary" aria-label="--cl-secondary kopieren"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-secondary</span><span class="token-use">Sekundäre Buttons, Code-Akzent</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-success" aria-label="--cl-success kopieren"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-success</span><span class="token-use">Erfolgsmeldung, <code>code.success</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-info" aria-label="--cl-info kopieren"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-info</span><span class="token-use">Infomeldung, <code>.alert-info</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-warning" aria-label="--cl-warning kopieren"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-warning</span><span class="token-use">Warnmeldung, <code>code.warning</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-danger" aria-label="--cl-danger kopieren"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-danger</span><span class="token-use">Fehlermeldung, <code>.input-error</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-300" aria-label="--cl-grey-300 kopieren"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-300</span><span class="token-use">Rahmen, Trennlinien</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-700" aria-label="--cl-grey-700 kopieren"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-700</span><span class="token-use">Fließtext auf heller Fläche</span></button></li>
</ul>

Zu jeder Farbe gibt es einen passenden Hintergrund-Token (`--bg-primary`, `--bg-secondary`, …) für getönte Flächen.

## Fläche und Text

| Token | Standard hell | Standard dunkel |
|---|---|---|
| `--background-color` | `#ffffff` | `#0d0d10` |
| `--foreground-color` | `#000000` | `#f5f5f7` |
| `--focus-ring-color` | `var(--link-color, #007aff)` | `var(--link-color, #4ea1ff)` |

Dunkle Werte gelten automatisch innerhalb von `@media (prefers-color-scheme: dark)`. `color-scheme: light dark` ist auf `:root` deklariert, sodass auch native Formularelemente und Scrollbars umschalten.

## Graustufen (10 Stufen)

`--cl-grey-100` … `--cl-grey-1000` – einfarbige Abstufung für Rahmen, Schatten und neutrale Hintergründe.

## Linkfarben

| Token | Standard | Wann |
|---|---|---|
| `--link-color` | Markenblau | Standard-Linkfarbe |
| `--link-color-active` | Rot | Zustand `:active` |
| `--link-color-focus` | Rot | Basis des `:focus-visible`-Rings |
| `--link-color-hover` | Rot | Zustand `:hover` |
| `--link-color-visited` | Violett | `:visited` |

<hr class="hr-text" data-content="Typografie">

## Typo-Skala

| Token | Standard | Hinweise |
|---|---|---|
| `--gr-fsb` | `1.62rem` | Fließtext groß |
| `--gr-fsl` | `2.01rem` | Fließtext sehr groß |
| `--gr-fsm` | `1.62rem` | Fließtext mittel |
| `--gr-fss` | `1.23rem` | Fließtext klein |

## Überschriften-Skala (genutzt von `<h1>`–`<h6>`)

Diese Tokens steuern in v2.0.0 tatsächlich die Größe der Überschriften – setzen Sie sie auf einem beliebigen Vorfahren, um die Typografie anzupassen.

| Token | Standard |
|---|---|
| `--gr-h1` | `4.2rem` |
| `--gr-h2` | `3.3rem` |
| `--gr-h3` | `2.6rem` |
| `--gr-h4` | `2.0rem` |
| `--gr-h5` | `1.6rem` |
| `--gr-h6` | `1.3rem` |

Die Standardskala nutzt das Verhältnis 1,27 (kleine Terz) – gewählt für einen visuellen Rhythmus in jeder Größe, nicht für die Reinheit von Φⁿ.

## Zeilenhöhen

Tokens für die Zeilenhöhe von Fließtext und Überschriften, passend zu den Größen-Tokens oben:

`--gr-lh`, `--gr-lhl`, `--gr-lhm`, `--gr-lhs`, `--gr-lh-h1`, `--gr-lh-h2`, `--gr-lh-h3`, `--gr-lh-h4`, `--gr-lh-h5`, `--gr-lh-h6`.

<hr class="hr-text" data-content="Konstanten">

## Konstanten des Goldenen Schnitts

Genutzt von der Abstandsskala, den Radius-Utilities und überall dort, wo eine „natürliche“ Proportion gebraucht wird.

| Token | Wert | Zweck |
|---|---|---|
| `--gr` | `1.62` | Φ (der Goldene Schnitt) |
| `--gr-large` | `0.62` | 1/Φ |
| `--gr-medium` | `0.50` | Mitte zwischen `gr-small` und `gr-large` |
| `--gr-small` | `0.38` | 1 − 1/Φ |

[Mehr über die Komponenten →](/de/komponenten/) · [Die Utility-Klassen ansehen →](/de/utilities/) · [Abstandsskala →](/de/spacing/)
