---
title: "Contribuer"
description: "Comment signaler un problème, proposer des modifications et soumettre des demandes de fusion pour Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/fr/contribuer/
date: 2026-04-08
author: Sebastien Rousseau
language: fr
theme_color: "hsl(210, 100%, 42%)"
keywords: "contribuer, open source, pull request, ticket, conventions"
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

Skeletonic Stylus est un projet open source; toutes les contributions
sont les bienvenues — des corrections de coquilles aux nouveaux
composants.

<hr class="hr-text" data-content="Démarrage rapide">

## Démarrage rapide

```bash
# 1. Fork et clone
git clone git@github.com:VOTRE-UTILISATEUR/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Installation (pnpm via corepack)
corepack enable
pnpm install

# 3. Build
pnpm run build           # pipeline complète (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint et tests
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Conventions">

## Conventions

- **Noms de branches :** `feat/description-courte`, `fix/description-courte`, `docs/description-courte`.
- **Commits :** [Conventional Commits](https://www.conventionalcommits.org).
  Tous les commits sont signés.
- **Stylus :** indentation de 4 espaces, pas de point-virgule, préférer
  les `$variables` aux valeurs en dur, chaque classe publique vit dans
  une couche de cascade.
- **Accessibilité :** tout nouveau composant doit satisfaire WCAG 2.2 AA
  de manière démontrable; exécuter `node scripts/a11y-test.mjs` sur
  la vitrine avant d'ouvrir une PR.
- **Budget de taille :** la feuille de style principale doit rester sous
  **8 Ko gzippé**. Si votre modification dépasse ce seuil, justifiez-la
  dans la PR.

<hr class="hr-text" data-content="Pull requests">

## Pull requests

1. Ouvrir d'abord un ticket pour toute modification non triviale —
   cela évite le travail inutile.
2. Garder les PR ciblées : une modification logique par PR.
3. Mettre à jour le `CHANGELOG.md` dans la section « Unreleased ».
4. Vérifier que la CI est au vert avant de demander une revue.
5. Le squash-merge est la norme; les messages de commit seront
   nettoyés lors de la fusion.

<hr class="hr-text" data-content="Code de conduite">

## Code de conduite

En participant, vous vous engagez à respecter le
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Soyez bienveillant, patient et partez du principe que les intentions
sont bonnes.

[Ouvrir un ticket ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Ouvrir une PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
