---
title: "CSS-Utility-Klassen | Skeletonic"
description: "Utility-Klassen und Attributselektoren von Skeletonic CSS für Layout, Flex, Abstände, Ausrichtung und Sichtbarkeit, mit praktischen HTML-Beispielen."
layout: page
permalink: https://skeletonic.com/de/utilities/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "CSS-Utilities, Attributselektor, HTML-Datenattribute, Flex-Utilities, Text-Utilities, CSS-Klassen vs. Attribute"
language: "de"
schema_type: "TechArticle"
translation_key: "/utilities/"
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
headline: "CSS-Utility-Klassen"
---

Greifen Sie zu einer Utility, wenn ein Element eine kleine Layout-Anpassung braucht. Skeletonic bietet für viele gängige Utilities sowohl Klassen- als auch Attributsyntax. Die Referenz unten zeigt, welche Form jede Utility unterstützt.

```html
<div class="center flex justify-center">…</div>
<div center flex justify-center>…</div>
```

Beide Selektoren entstehen aus demselben Stylus-Quellcode und erzeugen dieselben CSS-Regeln. Wählen Sie, was Ihr Team lesbarer findet. Die Attributform eignet sich besonders für handgeschriebenes HTML und KI-generiertes Markup, wo zusätzliche `class=" "`-Anführungszeichen visuell stören.

<hr class="hr-text" data-content="Layout">

## Layout

| Klasse | Attribut | Wirkung |
|---|---|---|
| `.centered` | `[centered]` | Fest positioniert, zentriert (50 %, 50 %) |
| `.center` | `[center]` | Flex-Spalte, Items + Inhalt zentriert |
| `.left` | `[left]` | Flex-Spalte, Items + Inhalt flex-start |
| `.right` | `[right]` | Flex-Spalte, Items + Inhalt flex-end |

## Flexbox

| Klasse | Attribut | Wirkung |
|---|---|---|
| `.flex` | `[flex]` | `display: flex` |
| `.justify-start` | `[justify-start]` | `justify-content: flex-start` |
| `.justify-center` | `[justify-center]` | `justify-content: center` |
| `.justify-end` | `[justify-end]` | `justify-content: flex-end` |
| `.align-start` | `[align-start]` | `align-items: flex-start` |
| `.align-center` | `[align-center]` | `align-items: center` |
| `.align-end` | `[align-end]` | `align-items: flex-end` |
| `.direction-vertical` | `[direction-vertical]` | `flex-direction: column` |
| `.direction-horizontal` | `[direction-horizontal]` | `flex-direction: row` |

## Textausrichtung & Groß-/Kleinschreibung

| Klasse | Attribut | Wirkung |
|---|---|---|
| `.text-start`, `.text-left` | – | `text-align: start` (RTL-fähig) |
| `.text-center` | – | `text-align: center` |
| `.text-end`, `.text-right` | – | `text-align: end` (RTL-fähig) |
| `.text-uppercase`, `.uppercase` | `[uppercase]` | `text-transform: uppercase` |
| `.text-lowercase`, `.lowercase` | `[lowercase]` | `text-transform: lowercase` |
| `.capitalized` | `[capitalized]` | `text-transform: capitalize` |
| `.italic` | `[italic]` | `font-style: italic` |

## Größen

| Klasse | Attribut | Wirkung |
|---|---|---|
| `.size-full-width` | – | `width: 100%` |
| `.size-full-height` | – | `min-height: 100vh` |
| `.size-full` | – | beides – voller Viewport |

## Box-Reset

| Klasse | Attribut | Wirkung |
|---|---|---|
| `.nomargin` | `[nomargin]` | `margin: 0` |
| `.nopadding` | `[nopadding]` | `padding: 0` |

## Eckenradius

Alle Werte nutzen die Konstante des Goldenen Schnitts (`var(--gr) ≈ 1.62rem`).

| Klasse | Attribut | Wirkung |
|---|---|---|
| `.radius` | `[radius]` | Alle vier Ecken abgerundet |
| `.radius-top` | `[radius-top]` | Nur die beiden oberen Ecken |
| `.radius-bottom` | `[radius-bottom]` | Nur die beiden unteren Ecken |

## Sichtbarkeit

| Klasse | Attribut | Wirkung |
|---|---|---|
| `.hidden` | `[hidden]` | `display: none` (greift auch beim nativen HTML-Attribut `hidden`) |

## Abstände – physisch und logisch

Die Abstands-Utilities folgen einer fünfstufigen Skala nach dem Goldenen Schnitt (`xs`, `sm`, `md`, `lg`, `xl`). Den aufgelösten Wert jeder Stufe zeigt [die Abstandsskala](/de/spacing/). Die logischen Formen (`-start`, `-end`) kehren sich in `<html dir="rtl">` automatisch um.

```text
.padding-{size}            .margin-{size}
.padding-top-{size}        .margin-top-{size}
.padding-bottom-{size}     .margin-bottom-{size}

.padding-start-{size}      .margin-start-{size}     ← logical (RTL-aware)
.padding-end-{size}        .margin-end-{size}       ← logical (RTL-aware)
                           .margin-auto             ← centring helper
```

Dabei ist `{size}` eines von `xs` / `sm` / `md` / `lg` / `xl`. So erzeugt `.padding-start-md` den Wert `padding-inline-start: 1.62rem` und wechselt automatisch zu `padding-inline-end`, wenn die Schreibrichtung des Containers RTL ist.

## Gruppe / Clearfix

| Klasse | Wirkung |
|---|---|
| `.group` | Fügt ein `::after`-Clearfix-Pseudoelement hinzu |

<hr class="hr-text" data-content="Warum beides?">

## Warum Klassen- **und** Attributselektoren?

Drei Gründe:

1. **Lesbarkeit beim Schreiben.** `<div center flex>` ist kürzer und schneller zu erfassen als `<div class="center flex">`. Auf Seiten mit vielen Utility-Elementen bleibt `class` mit der Attributform frei für semantische Zustandsklassen.
2. **KI-generiertes HTML.** LLMs erzeugen Attribute zuverlässiger als lange `class=" "`-Listen. In Attributen passieren seltener Tippfehler.
3. **Keine Laufzeitkosten.** Beide Formen kompilieren zu denselben Selektoren in denselben CSS-Regeln – kein JavaScript, keine Präprozessor-Schalter. Nutzen Sie eine oder beide und mischen Sie frei.

Die Attributselektoren sind gültiges HTML – es sind *benutzerdefinierte Datenattribute* im Sinne von HTML5. Sie werden korrekt dargestellt, überstehen `outerHTML` unverändert und lösen keine Validator-Warnungen aus.

[Design-Tokens ansehen →](/de/tokens/) · [Abstandsskala →](/de/spacing/) · [Cascade Layers →](/de/cascade-layers/)
