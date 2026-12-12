---
title: "Tillganglighet — WCAG 2.2 i v2.0.0"
description: "Vad v2.0.0 levererar direkt for WCAG 2.2-uppfyllnad — fokusringar, kontrast, skip-lankar, rorelse och morkt lage."
layout: page
permalink: https://skeletonic.com/sv/tillganglighet/
date: 2026-04-08
author: Sebastien Rousseau
language: sv
theme_color: "hsl(210, 100%, 42%)"
keywords: "wcag 2.2, tillganglighet, focus visible, skip-lank, prefers reduced motion, kontrast"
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

> **Skeletonic Stylus v2.0.0 levererar WCAG 2.2-uppfyllnad som
> standardbeteende, inte som ett valfritt tema.** Denna sida dokumenterar vad
> som ar inbyggt och vilka mixins du kan valja till for finare kontroll.

<hr class="hr-text" data-content="Direkt ur ladan">

## Vad du far gratis

| WCAG 2.2 SC | Vad v2.0.0 gor | Hur du verifierar |
|---|---|---|
| **1.4.3 Kontrast (Minimum) — AA** | `--cl-primary` och `--cl-secondary` morkade till ≥ 4.5:1 mot vitt | DevTools → kontrastkontroll |
| **1.4.11 Icke-textkontrast — AA** | Formularkantar, knappar, marken alla ≥ 3:1 | Samma |
| **2.4.7 Fokus synligt — AA** | Varje fokuserbart element har en `:focus-visible`-ring (gul pa morka bakgrunder, bla pa ljusa) | `Tab` genom valfri sida |
| **2.4.11 Fokus inte dolt — AA (nytt i 2.2)** | Fast header har reducerad hojd + fokus scroll-margin | `Tab` forbi den fasta headern |
| **2.5.8 Malstorlek — AA (nytt i 2.2)** | Knappar / lankar: ≥ 24x24 CSS px traffyta | DevTools boxmodell |
| **1.4.12 Textavstand — AA** | Alla element respekterar anvandarens radhojds-/teckenavstandsoverskrivningar | Overskriv i DevTools |
| **2.3.3 Animation fran interaktioner — AAA** | Alla animationsklasser ar inlindade i `@media (prefers-reduced-motion: no-preference)` | Reducerad rorelse pa OS-niva |
| **1.4.10 Omflode — AA** | Layouten fungerar vid 320 px utan horisontell scrollning | DevTools smal viewport |
| **Morkt lage** | `prefers-color-scheme: dark` byter tokens automatiskt | OS morkt lage-vaxel |

<hr class="hr-text" data-content="Mixins">

## Stylus-mixins du kan valja till

Om du kompilerar fran kallkod ar foljande mixins tillgangliga i
`src/stylus/utilities/mixins.styl`:

| Mixin | Anvandning |
|---|---|
| `focus-ring()` | Hogkontrastfokusring som respekterar `:focus-visible` |
| `visually-hidden()` | Skarmlasar-exklusiv text som forblir fokuserbar |
| `skip-link()` | Ankare som blir synligt vid fokus |
| `reduced-motion()` | Lindar valfritt block i `prefers-reduced-motion: no-preference` |
| `forced-colors()` | Anpassningar for Windows hogkontrastlage |
| `target-size(24px)` | Paddar valfritt klickbart element till en minsta traffyta |

Exempel:

```stylus
// Applicera en stark fokusring pa en anpassad knapp
.my-button
    focus-ring()
    target-size(28px)
```

<hr class="hr-text" data-content="Skip-lank">

## Skip-lank-hjalpen

Placera detta **forst inuti `<body>`**:

```html
<a href="#main-content" class="skip-link">Hoppa till huvudinnehall</a>
```

Klassen finns **inte** i karn-stylesheetet (sa sidvikten paverkas inte);
det ar en 4-raders kodsnutt du satter ihop sjalv eller anvander den
medfoljande `skip-link()`-mixin. Denna webbplats anvander den — fokusera
sidan och tryck Tab for att se den visas uppe till vanster.

<hr class="hr-text" data-content="Verifiering">

## Verifiera dina egna sidor

Biblioteket levererar ett `a11y-test.mjs`-skript under `scripts/` som kor
[axe-core](https://github.com/dequelabs/axe-core) mot varje URL du anger.

```bash
node scripts/a11y-test.mjs https://example.com
```

CI kor detta skript mot `dist/index.html`-visningssidan vid varje push.

[Las om v2.0.0-releasen →](/sv/andringslogg/) ·
[Se sakerhetssidan →](/sv/sakerhet/)
