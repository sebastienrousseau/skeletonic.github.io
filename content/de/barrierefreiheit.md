---
title: "Barrierefreiheit und WCAG 2.2 in Skeletonic CSS"
description: "Wie Skeletonic mit Tastaturfokus, Kontrast, Sprunglinks, reduzierter Bewegung sowie hellen und dunklen Themes umgeht, und was Ihre Website noch testen muss."
layout: page
permalink: https://skeletonic.com/de/barrierefreiheit/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "WCAG 2.2, Barrierefreiheit, Focus Visible, Sprunglink, prefers-reduced-motion, Kontrast"
language: de
schema_type: "TechArticle"
translation_key: "/accessibility/"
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
headline: "Barrierefreiheit in Skeletonic CSS"
---

Beginnen Sie mit semantischem HTML. Skeletonic liefert sichtbare Fokus-Styles, Unterstützung für reduzierte Bewegung und logische CSS-Eigenschaften für Layouts von rechts nach links. Mit den Prüfungen unten kontrollieren Sie Farben, Beschriftungen und Tastaturbedienung der Seiten, die Sie bauen.

<hr class="hr-text" data-content="Sofort einsatzbereit">

## Funktionen für Barrierefreiheit

| WCAG 2.2 SC | Was die Bibliothek bietet | Prüfung |
|---|---|---|
| **1.4.3 Kontrast (Minimum) – AA** | `--cl-primary` und `--cl-secondary` auf ≥ 4,5:1 gegenüber Weiß abgedunkelt | DevTools → Kontrastprüfung |
| **1.4.11 Nicht-Text-Kontrast – AA** | Formularrahmen, Buttons, Badges: alle ≥ 3:1 | Ebenso |
| **2.4.7 Fokus sichtbar – AA** | Jedes fokussierbare Element hat einen `:focus-visible`-Ring (gelb auf dunklem, blau auf hellem Hintergrund) | Mit `Tab` durch eine beliebige Seite |
| **2.4.11 Fokus nicht verdeckt – AA (neu in 2.2)** | Sticky Header mit reduzierter Höhe + scroll-margin beim Fokus | Mit `Tab` am Sticky Header vorbei |
| **2.5.8 Zielgröße – AA (neu in 2.2)** | Buttons / Links: Trefferfläche ≥ 24×24 CSS-px | DevTools-Boxmodell |
| **1.4.12 Textabstand – AA** | Alle Elemente respektieren vom Nutzer überschriebene Zeilenhöhe und Zeichenabstände | In den DevTools überschreiben |
| **2.3.3 Animation durch Interaktionen – AAA** | Alle Animationsklassen stehen in `@media (prefers-reduced-motion: no-preference)` | Reduzierte Bewegung im Betriebssystem |
| **1.4.10 Reflow – AA** | Das Layout funktioniert bei 320 px ohne horizontales Scrollen | Schmaler Viewport in den DevTools |
| **Dark Mode** | `prefers-color-scheme: dark` tauscht Tokens automatisch aus | Dark-Mode-Schalter des Betriebssystems |
| **RTL & logische Eigenschaften (3.1.2 / 1.4.10)** | Jedes richtungsabhängige CSS nutzt `margin-inline-*`, `padding-inline-*`, `border-inline-*`, `inset-inline-*`, `text-align: start/end`. Seitenleisten, Link-Effekte und Akzentstreifen von Codeblöcken kehren sich bei `<html dir="rtl">` um | `<html dir="rtl">` umschalten |
| **`forced-colors: active`** (Windows HCM) | Jede Fokusregel hat einen `CanvasText`-Outline-Fallback. Im HCM verschwindet kein Inhalt | Edge → Einstellungen → Hoher Kontrast |

<hr class="hr-text" data-content="Mixins">

## Optionale Stylus-Mixins

Wenn Sie aus dem Quellcode kompilieren, stehen in `src/stylus/utilities/mixins.styl` folgende Mixins bereit:

| Mixin | Verwendung |
|---|---|
| `focus-ring()` | Kontrastreicher Fokusring, der `:focus-visible` respektiert |
| `visually-hidden()` | Text nur für Screenreader, der fokussierbar bleibt |
| `skip-link()` | Anker, der beim Fokus sichtbar wird |
| `reduced-motion()` | Umschließt einen beliebigen Block mit `prefers-reduced-motion: no-preference` |
| `forced-colors()` | Anpassungen für den Windows-Hochkontrastmodus |
| `target-size(24px)` | Vergrößert jedes klickbare Element auf eine Mindest-Tippfläche |

Beispiel:

```stylus
// Apply a strong focus ring on a custom button
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="Sprunglink">

## Der Sprunglink-Helfer

Fügen Sie dies **als Erstes in `<body>`** ein:

```html
<a href="#main-content" class="skip-link">Skip to main content</a>
```

Die Klasse ist **nicht** im Core-Stylesheet enthalten (das Seitengewicht bleibt also gleich); es ist ein vierzeiliges Snippet, das Sie selbst schreiben, oder Sie nutzen das mitgelieferte Mixin `skip-link()`. Diese Website nutzt es – fokussieren Sie die Seite und drücken Sie Tab, dann erscheint es oben links.

<hr class="hr-text" data-content="RTL">

## RTL von Haus aus

Setzen Sie `dir="rtl"` auf `<html>` (oder einen beliebigen Teilbaum), und die Inline-Achse kehrt sich um, ohne dass Sie eine einzige Zeile CSS hinzufügen:

```html
<html lang="ar" dir="rtl">
  …
  <body>
    <a href="#main" class="skip-link">تخطي إلى المحتوى</a>
    …
  </body>
</html>
```

Was sich automatisch umkehrt: Paddings, Margins, Rahmen, die Ausrichtung von Formularen und Tabellen, die Off-Canvas-Hamburger-Seitenleiste in `components/navbar.styl` und die 12 Unterstreichungseffekte `.link-1`…`.link-12` (sie behalten ihre Bedeutung „from-start“ / „from-end“ unter RTL ausdrücklich bei, über einen `[dir="rtl"]`-Override-Block in `elements/link-effects.styl`). Was sich nicht umkehrt: `<code>`- und `<pre>`-Blöcke, die `direction: ltr` behalten, weil Code üblicherweise von links nach rechts läuft.

<hr class="hr-text" data-content="Anpassbare Überschriften">

## Anpassbare Überschriften über `--gr-h1`…`--gr-h6`

v2.0.0 verknüpft die Regeln `<h1>`–`<h6>` mit CSS Custom Properties zur Laufzeit, sodass Sie die Typografie ohne Neukompilieren von Stylus anpassen können. Die Standardwerte folgen dem Verhältnis 1,27 (kleine Terz):

```css
:root {
  --gr-h1: 4.2rem;
  --gr-h2: 3.3rem;
  --gr-h3: 2.6rem;
  --gr-h4: 2.0rem;
  --gr-h5: 1.6rem;
  --gr-h6: 1.3rem;
}
```

Auf einem beliebigen Vorfahren überschreiben:

```css
.my-section {
  --gr-h1: 3.0rem;  /* tighter for an in-page hero */
  --gr-h2: 2.4rem;
}
```

Zeilenhöhen folgen demselben Muster: `--gr-lh-h1` … `--gr-lh-h6`.

<hr class="hr-text" data-content="Überprüfung">

## Eigene Seiten prüfen

Die Bibliothek liefert unter `scripts/` ein Skript `a11y-test.mjs`, das [axe-core](https://github.com/dequelabs/axe-core) gegen jede angegebene URL ausführt.

```bash
node scripts/a11y-test.mjs https://example.com
```

Die CI führt dieses Skript bei jedem Push gegen die Showcase-Seite von `dist/index.html` aus.

[Mehr zum Release v2.0.0 →](/de/aenderungsprotokoll/) · [Zur Sicherheitsseite →](/de/sicherheit/)
