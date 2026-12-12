---
title: "Sicherheit & Lieferkette"
description: "So sichert Skeletonic Stylus v2.0.0 seine Build-Pipeline, signiert Releases und liefert ein SBOM."
layout: page
language: de
permalink: https://skeletonic.com/de/sicherheit/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "css sicherheit, sbom, cyclonedx, npm provenance, openssf scorecard, supply chain"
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

## Leistung

- **45,7&nbsp;KB minifiziert, 8,3&nbsp;KB gzipped, 6,9&nbsp;KB brotli** fuer das gesamte Core-Stylesheet.
- **Kein JavaScript** — pures Stylus zu purem CSS, keine Laufzeitkosten.
- **Cascade-Layered** — Ueberschreibungen greifen ohne `!important`.
- **`size-limit`-Budget in CI erzwungen** bei jedem Commit.

Leistung ist eine Sicherheitskontrolle. Jedes nicht ausgelieferte Byte ist ein Byte weniger, das auditiert, signiert und verifiziert werden muss.

## Lieferkette im Ueberblick

| Kontrolle | Status in v2.0.0 |
|---|---|
| **CycloneDX SBOM** | Bei jedem Release generiert, committet unter `dist/sbom.json` |
| **npm provenance** | Aktiviert (`--provenance --access public`) |
| **Signierte Git-Tags** | SSH-signiert durch den Maintainer-Schluessel |
| **Gepinnter Dependabot** | Woechentliche Aktualisierungen, automatisch geprueft |
| **Groessenbudgets** | `size-limit` mit 8-KB-gzipped-Obergrenze, bricht CI bei Regression ab |
| **Lint** | `stylelint` + a11y-Assertions bei jedem Push |
| **CodeQL** | Aktiviert fuer `javascript` und Konfigurationsdateien |
| **CVE-2023-44270** | **Behoben** via `pnpm.overrides` durch Flush von `postcss@7` |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Jeder veroeffentlichte Tarball enthaelt ein CycloneDX SBOM unter `dist/sbom.json`.
Ein frisch installiertes Paket laesst sich wie folgt verifizieren:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

Das SBOM wird mit `cyclonedx-npm` waehrend des Publish-Workflows generiert.

<hr class="hr-text" data-content="Provenance">

## npm Provenance

Das veroeffentlichte Artefakt wird mittels
[npm Package Provenance](https://docs.npmjs.com/generating-provenance-statements) signiert.

Nach der Installation laesst es sich wie folgt verifizieren:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

Die signierte Attestierung verknuepft den Tarball mit dem exakten GitHub-Actions-Lauf, der ihn erzeugt hat.

<hr class="hr-text" data-content="CVEs">

## Bekannte CVEs und Patches

| CVE | Schweregrad | Status |
|---|---|---|
| **CVE-2023-44270** (postcss line return parsing) | Mittel | **Behoben** in v2.0.0 via `pnpm.overrides` durch Upgrade von `postcss` auf >= 8.4.31 |

Die Snyk-Advisory-Datenbank und der GitHub-Security-Advisories-Feed werden kontinuierlich ueberwacht; Sicherheitspatches erscheinen als **Patch-Level-Releases**.

<hr class="hr-text" data-content="Meldung">

## Eine Sicherheitsluecke melden

Bitte **kein** oeffentliches GitHub-Issue fuer Sicherheitsmeldungen erstellen.
Stattdessen den privaten Kanal nutzen:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Ziel ist es, Meldungen innerhalb von **72 Stunden** zu bestaetigen und einen Fix innerhalb von **14 Tagen** fuer moderate Probleme bzw. **48 Stunden** fuer kritische Probleme bereitzustellen.

[Zurueck zur Startseite](/de/) · [Aenderungsprotokoll lesen](/de/aenderungsprotokoll/)
