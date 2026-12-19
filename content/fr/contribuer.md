---
title: "Contribuer à Skeletonic CSS | Guide du développeur"
description: "Signalez un bug, proposez une modification, compilez le paquet en local et lancez les vérifications avant d'ouvrir une pull request sur Skeletonic CSS."
layout: page
permalink: https://skeletonic.com/fr/contribuer/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "contribuer, open source, pull request, ticket, conventions"
language: fr
schema_type: "TechArticle"
translation_key: "/contribute/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Un framework CSS open source qui démarre sous 1 ko gzippé, avec des mises en page adaptatives, une typographie fluide et des composants d'interface optionnels."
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
nav_1_label: "Premiers pas"
nav_1_url: "/fr/premiers-pas/"
nav_2_label: "Composants"
nav_2_url: "/fr/composants/"
nav_3_label: "Exemples"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "À propos"
foot_a_1_label: "À propos"
foot_a_1_url: "/fr/a-propos/"
foot_a_2_label: "Réalisé avec SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Mentions légales"
foot_b_1_label: "Accessibilité"
foot_b_1_url: "/fr/accessibilite/"
foot_b_2_label: "Conditions d'utilisation"
foot_b_2_url: "/fr/conditions/"
foot_b_3_label: "Politique de confidentialité"
foot_b_3_url: "/fr/confidentialite/"
foot_c_title: "Assistance"
foot_c_1_label: "Nous contacter"
foot_c_1_url: "/fr/contact/"
foot_d_title: "Suivez-nous"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Contribuer à Skeletonic CSS"
---

Un exemple plus clair, une petite correction ou un nouveau composant peuvent améliorer Skeletonic pour tout le monde. Commencez par un problème reproductible ou suivez les étapes ci-dessous pour créer et tester une modification en local.

<hr class="hr-text" data-content="Mise en route rapide">

## Mise en route rapide

```bash
# 1. Fork &amp; clone
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Install (pnpm via corepack)
corepack enable
pnpm install

# 3. Build
pnpm run build           # full pipeline (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint &amp; test
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Conventions">

## Conventions

- **Noms des branches :** `feat/short-thing`, `fix/short-thing`, `docs/short-thing`.
- **Commits :** [Conventional Commits](https://www.conventionalcommits.org). Tous les commits sont signés.
- **Stylus :** retrait de 4 espaces, pas de points-virgules, privilégiez `$variables` plutôt que les nombres magiques, chaque classe publique se trouve dans une couche de cascade.
- **Accessibilité :** tout nouveau composant doit respecter de manière vérifiable les normes WCAG 2.2 niveau AA ; lancez `node scripts/a11y-test.mjs` sur la vitrine avant d'ouvrir une PR.
- **Budget de taille :** Skeletonic Starter doit rester sous **1 ko gzippé** (1 000 octets) et le Core sous **3 ko gzippés**. Le système d'intégration continue (CI) interrompt la compilation si l'un ou l'autre de ces fichiers dépasse la limite fixée.

<hr class="hr-text" data-content="Pull requests">

## Pull requests

1. Pour toute modification non triviale, veuillez d'abord ouvrir un ticket : cela évitera d'avoir à refaire le travail.
2. Veillez à ce que les PR restent ciblées : un seul changement logique par PR.
3. Mettez à jour `CHANGELOG.md` dans la rubrique « Non publié ».
4. Assurez-vous que le CI est au vert avant de demander une révision.
5. La fusion « squash » est activée par défaut ; les messages de commit seront nettoyés lors de la fusion.

<hr class="hr-text" data-content="Code de conduite">

## Code de conduite

En participant, vous vous engagez à respecter le [Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). Faites preuve de bienveillance, de patience et partez du principe que chacun agit de bonne foi.

[Créer un ticket ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) · [Créer une pull request ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
