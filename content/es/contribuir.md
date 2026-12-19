---
title: "Contribuir a Skeletonic CSS | Guía para desarrolladores"
description: "Cómo informar de un error, proponer un cambio, compilar el paquete en local y pasar las comprobaciones antes de enviar una pull request a Skeletonic CSS."
layout: page
permalink: https://skeletonic.com/es/contribuir/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "contribuir, código abierto, pull request, issue, convenciones"
language: es
schema_type: "TechArticle"
translation_key: "/contribute/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "Un framework CSS de código abierto que empieza por debajo de 1 kB comprimido con gzip, con diseños adaptables, tipografía fluida y componentes de interfaz opcionales."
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
nav_1_label: "Primeros pasos"
nav_1_url: "/es/primeros-pasos/"
nav_2_label: "Componentes"
nav_2_url: "/es/componentes/"
nav_3_label: "Ejemplos"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "Acerca de"
foot_a_1_label: "Acerca de"
foot_a_1_url: "/es/acerca-de/"
foot_a_2_label: "Hecho con SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Legal"
foot_b_1_label: "Accesibilidad"
foot_b_1_url: "/es/accesibilidad/"
foot_b_2_label: "Condiciones de uso"
foot_b_2_url: "/es/terminos/"
foot_b_3_label: "Política de privacidad"
foot_b_3_url: "/es/privacidad/"
foot_c_title: "Soporte"
foot_c_1_label: "Contacto"
foot_c_1_url: "/es/contacto/"
foot_d_title: "Síguenos"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Contribuye a Skeletonic CSS"
---

Un ejemplo más claro, una pequeña corrección o un componente nuevo pueden mejorar Skeletonic para todos. Empieza con una issue reproducible o sigue los pasos de abajo para compilar y probar un cambio en local.

<hr class="hr-text" data-content="Inicio rápido">

## Inicio rápido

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

## Convenciones

- **Nombres de rama:** `feat/short-thing`, `fix/short-thing`, `docs/short-thing`.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org). Todos los commits van firmados.
- **Stylus:** sangría de 4 espacios, sin punto y coma, mejor `$variables` que números mágicos, y toda clase pública vive en una cascade layer.
- **Accesibilidad:** todo componente nuevo debe cumplir de forma demostrable WCAG 2.2 AA; ejecuta `node scripts/a11y-test.mjs` contra la página de muestra antes de abrir una PR.
- **Presupuesto de tamaño:** Skeletonic Starter debe quedarse por debajo de **1 kB comprimido con gzip** (1.000 bytes) y el núcleo por debajo de **3 KB comprimido con gzip**. La CI hace fallar el build si alguno supera su presupuesto.

<hr class="hr-text" data-content="Pull requests">

## Pull requests

1. Para cualquier cambio no trivial, abre antes una issue: te ahorra rehacer trabajo.
2. Mantén las PR enfocadas: un cambio lógico por PR.
3. Actualiza el `CHANGELOG.md` en "Unreleased".
4. Asegúrate de que la CI está en verde antes de pedir revisión.
5. Por defecto se usa squash-merge; los mensajes de commit se limpian al fusionar.

<hr class="hr-text" data-content="Código de conducta">

## Código de conducta

Al participar, aceptas respetar el [Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/). Sé amable, ten paciencia y presupón buena fe.

[Abrir una issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) · [Abrir una PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
