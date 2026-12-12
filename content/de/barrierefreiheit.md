---
title: "Barrierefreiheit — WCAG 2.2 in v2.0.0"
description: "Was v2.0.0 standardmäßig für WCAG-2.2-Konformität mitbringt — Fokusringe, Kontrast, Skip-Links, Bewegung und Dunkelmodus."
layout: page
language: de
permalink: https://skeletonic.com/de/barrierefreiheit/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "wcag 2.2, accessibility, focus visible, skip link, prefers reduced motion, contrast"
name: "Skeletonic Stylus"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui.min.css"
extra_css_2: "/css/site.css"
tagline: "An accessible, modular Stylus CSS library: WCAG 2.2 ready, cascade-layered, about 7.5 KB gzipped."
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic Stylus"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "3.0.0"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "About"
nav_1_url: "/about/index.html"
nav_cta_label: "Get in touch"
nav_cta_url: "/contact/index.html"
foot_a_title: "About"
foot_a_1_label: "About us"
foot_a_1_url: "/about/index.html"
foot_a_2_label: "Made with SSG"
foot_a_2_url: "/made-with-ssg/index.html"
foot_b_title: "Legal"
foot_b_1_label: "Accessibility"
foot_b_1_url: "/accessibility/index.html"
foot_b_2_label: "Terms of use"
foot_b_2_url: "/terms/index.html"
foot_b_3_label: "Privacy Policy"
foot_b_3_url: "/privacy/index.html"
foot_c_title: "Support"
foot_c_1_label: "Contact Us"
foot_c_1_url: "/contact/index.html"
foot_d_title: "Follow Us"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
---

> **Translation note (2026-04-30).** v2.0.0 adds RTL support and a refreshed
> 2026 framework comparison. The English source is the canonical reference
> while these translations catch up. See <https://skeletonic.com/about/> ·
> <https://skeletonic.com/components/> · <https://skeletonic.com/benchmarks/>.

> **Skeletonic Stylus v2.0.0 liefert WCAG-2.2-Konformität als
> Standardverhalten — nicht als optionales Theme.** Diese Seite
> dokumentiert, was bereits integriert ist und welche Mixins Sie für
> eine feinere Steuerung aktivieren können.

<hr class="hr-text" data-content="Standardmäßig enthalten">

## Was Sie ohne Zusatzaufwand erhalten

| WCAG 2.2 SC | Was v2.0.0 bietet | So prüfen Sie es |
|---|---|---|
| **1.4.3 Contrast (Minimum) — AA** | `--cl-primary` und `--cl-secondary` auf ≥ 4,5:1 gegenüber Weiß abgedunkelt | DevTools → Kontrastprüfung |
| **1.4.11 Non-text Contrast — AA** | Formularrahmen, Buttons und Badges durchgehend ≥ 3:1 | Ebenso |
| **2.4.7 Focus Visible — AA** | Jedes fokussierbare Element hat einen `:focus-visible`-Ring (Gelb auf dunklem Hintergrund, Blau auf hellem) | Mit `Tab` durch die Seite navigieren |
| **2.4.11 Focus Not Obscured — AA (neu in 2.2)** | Sticky-Header mit reduzierter Höhe + Focus-Scroll-Margin | `Tab` über den Sticky-Header hinaus |
| **2.5.8 Target Size — AA (neu in 2.2)** | Buttons / Links: ≥ 24×24 CSS px Trefferfläche | DevTools-Boxmodell |
| **1.4.12 Text Spacing — AA** | Alle Elemente respektieren benutzerdefinierte Zeilenhöhe / Zeichenabstände | In DevTools überschreiben |
| **2.3.3 Animation from Interactions — AAA** | Alle Animationsklassen in `@media (prefers-reduced-motion: no-preference)` eingebettet | Bewegung reduzieren auf OS-Ebene |
| **1.4.10 Reflow — AA** | Layout funktioniert bei 320 px ohne horizontales Scrollen | DevTools mit schmalem Viewport |
| **Dunkelmodus** | `prefers-color-scheme: dark` tauscht Tokens automatisch | Dunkelmodus im Betriebssystem umschalten |

<hr class="hr-text" data-content="Mixins">

## Stylus-Mixins zur optionalen Nutzung

Wenn Sie aus dem Quellcode kompilieren, stehen Ihnen die folgenden Mixins
in `src/stylus/utilities/mixins.styl` zur Verfügung:

| Mixin | Verwendung |
|---|---|
| `focus-ring()` | Kontrastreicher Fokusring mit `:focus-visible`-Unterstützung |
| `visually-hidden()` | Nur für Screenreader sichtbarer Text, der fokussierbar bleibt |
| `skip-link()` | Anker, der beim Fokussieren sichtbar wird |
| `reduced-motion()` | Umschließt jeden Block mit `prefers-reduced-motion: no-preference` |
| `forced-colors()` | Anpassungen für den Windows-Modus „Hoher Kontrast" |
| `target-size(24px)` | Vergrößert jedes klickbare Element auf eine Mindest-Trefferfläche |

Beispiel:

```stylus
// Einen starken Fokusring auf einen eigenen Button anwenden
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="Skip-Link">

## Der Skip-Link-Helfer

Fügen Sie dieses Element **als erstes innerhalb von `<body>`** ein:

```html
<a href="#main-content" class="skip-link">Zum Hauptinhalt springen</a>
```

Die Klasse ist **nicht** im Kern-Stylesheet enthalten (die Seitengröße
bleibt also unverändert); es handelt sich um ein 4-Zeilen-Snippet, das
Sie selbst erstellen oder über das mitgelieferte `skip-link()`-Mixin
einbinden. Diese Website nutzt es — fokussieren Sie die Seite und
drücken Sie Tab, um es oben links erscheinen zu sehen.

<hr class="hr-text" data-content="Überprüfung">

## Eigene Seiten überprüfen

Die Bibliothek enthält ein `a11y-test.mjs`-Skript unter `scripts/`, das
[axe-core](https://github.com/dequelabs/axe-core) gegen jede URL
ausführt, die Sie angeben.

```bash
node scripts/a11y-test.mjs https://example.com
```

Die CI-Pipeline führt dieses Skript bei jedem Push gegen die
`dist/index.html`-Showcase-Seite aus.

[Mehr zum v2.0.0-Release erfahren →](/de/aenderungsprotokoll/) ·
[Zur Sicherheitsseite →](/de/sicherheit/)
