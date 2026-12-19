---
title: "Sicherheit und Software-Lieferkette von Skeletonic CSS"
description: "Wie Skeletonic seinen Build- und Release-Prozess schützt, seine Softwarebestandteile offenlegt und Meldungen zu Sicherheitsproblemen bearbeitet."
layout: page
permalink: https://skeletonic.com/de/sicherheit/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "CSS-Sicherheit, SBOM, CycloneDX, npm-Provenance, OpenSSF Scorecard, Lieferkette"
language: de
schema_type: "TechArticle"
translation_key: "/security/"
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
headline: "Sicherheits- und Release-Praktiken von Skeletonic"
---

Releases von Skeletonic enthalten Links zum Quellcode, Prüfsummen der Assets und die Provenance der Pakete, sodass Sie das installierte CSS bis zu einem Build zurückverfolgen können.

## Ein Release prüfen

Das [GitHub-Release-Archiv](https://github.com/sebastienrousseau/skeletonic-stylus/releases) listet die SHA-256-Prüfsummen der hochgeladenen Pakete. Der npm-Tarball enthält außerdem eine CycloneDX-Software-Stückliste (SBOM) unter `sbom.json`.

Um die in der SBOM erfasste Paketversion zu sehen, installieren Sie das Paket und führen Sie diesen Befehl in Ihrem Projekt aus:

```sh
jq -r '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/sbom.json
```

## npm-Provenance prüfen

Das npm-Paket verweist über die [npm-Provenance](https://docs.npmjs.com/generating-provenance-statements) auf seinen Quellcode und Build.

## Eine Sicherheitslücke melden

[Melden Sie eine Sicherheitslücke vertraulich auf GitHub](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new). Geben Sie die betroffene Paketversion und Details an, mit denen der Maintainer das Problem reproduzieren und bewerten kann. Die [Sicherheitsrichtlinie der Bibliothek](https://github.com/sebastienrousseau/skeletonic-stylus/security/policy) regelt Meldungen, unterstützte Versionen und Reaktionszeiten.
