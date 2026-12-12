---
title: "Journal des modifications"
description: "Notes de version pour Skeletonic Stylus, avec la v2.0.0 détaillée."
layout: page
permalink: https://skeletonic.com/fr/journal/
author: Sebastien Rousseau
language: fr
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic changelog, notes de version, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (actuelle)

La passe de « préparation au déploiement » : a11y, chaîne d'approvisionnement, hygiène du dépôt.

### Accessibilité (WCAG 2.2)
- **`$primary` assombri** à `hsl(210, 100%, 42%)` pour un contraste AA
  sur texte blanc dans les boutons / badges / liens.
- **`$secondary` assombri** à `hsl(195, 100%, 33%)`.
- Ajout d'anneaux **focus-visible** sur chaque élément interactif.
- Ajout du wrapper **`@media (prefers-reduced-motion)`** autour du
  module d'animations.
- Ajout du basculement de jetons **`prefers-color-scheme: dark`**.
- Ajout du mixin **target-size(24px)** pour satisfaire WCAG 2.2 SC 2.5.8.
- Ajout d'aides **focus-not-obscured** avec scroll-margin pour les en-têtes collants.

### Build et chaîne d'approvisionnement
- **Couches de cascade** — chaque bloc vit désormais dans
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **SBOM CycloneDX** généré dans le tarball npm.
- **Budgets `size-limit`** appliqués en CI : plafond de 8 Ko gzippé
  sur la feuille de style principale.
- **CVE-2023-44270** (retour à la ligne postcss) corrigé via `pnpm.overrides`.
- Provenance et signature sur le workflow de publication npm
  (`--provenance --access public`).
- Suppression du plugin archivé `stylelint-a11y` de la configuration de lint.

### Hygiène du dépôt et paquet consommateur
- Suppression de l'ancien répertoire `package/`; `dist/` est désormais
  la source unique de vérité pour les consommateurs.
- README réécrit pour refléter les chemins d'installation v2.0.0.
- `dist/` est commité; `debug/` est généré et gitignored.
- Nouveau `.github/workflows/npm-publish.yml` déclenché par tag.

### Correctifs de bogues (P0)
- **Régression `row $:after` du sélecteur parent** — remplacement de
  `$` erroné par `&` dans `src/stylus/components/_grid.styl`.
- **`.alternate`** appliquait par erreur `animation-direction: reverse`
  au lieu de `alternate`.
- **Nommage `.alert-*`** — `.alert.success` → `.alert.alert-success`
  pour éviter les collisions avec les classes d'état.

[Notes de version complètes v2.0.0 sur GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="Historique">

## Versions antérieures

- **v1.1.6** — nettoyage interne, mises à jour de dépendances.
- **v1.1.5** — ajout de la palette Material.
- **v1.1.0** — palette Tachyons + refonte de la grille.
- **v1.0.5** — dernière version « legacy » avant le balayage WCAG 2.2.
- **v1.0.0** — première version publique (2018).

Pour un historique commit par commit, consultez la
[page des Releases GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases).
