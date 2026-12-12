---
title: "Prispejte — Skeletonic Stylus"
description: "Jak nahlasite problemy, navrhnout zmeny a odeslat pull requesty do Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/cs/prispet/
date: 2026-04-08
author: Sebastien Rousseau
language: cs
theme_color: "hsl(210, 100%, 42%)"
keywords: "prispet, open source, pull request, issue, konvence"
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

Skeletonic Stylus je open-source projekt; prispevky vsech velikosti
jsou vitany — od oprav preklepu po nove komponenty.

<hr class="hr-text" data-content="Rychly start">

## Rychly start

```bash
# 1. Fork &amp; klonovani
git clone git@github.com:YOUR-USER/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Instalace (pnpm via corepack)
corepack enable
pnpm install

# 3. Build
pnpm run build           # kompletni pipeline (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint &amp; testy
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Konvence">

## Konvence

- **Nazvy vetvi:** `feat/kratka-vec`, `fix/kratka-vec`, `docs/kratka-vec`.
- **Commity:** [Conventional Commits](https://www.conventionalcommits.org).
  Vsechny commity jsou podepsane.
- **Stylus:** 4mezerove odsazeni, zadne stredniky, preferujte `$variables`
  pred magickymi cisly, kazda verejna trida zije v kaskadove vrstve.
- **Pristupnost:** kazda nova komponenta musi prokazatelne splnovat
  WCAG 2.2 AA; pred otevrenim PR spustte
  `node scripts/a11y-test.mjs` na ukazkove strance.
- **Rozpocet velikosti:** zakladni stylesheet musi zustat pod **8 KB gzipped**.
  Pokud vase zmena tento limit prekroci, oduvodnete to v PR.

<hr class="hr-text" data-content="Pull requesty">

## Pull requesty

1. Nejprve otevrete issue pro cokoli netrivialniho — usetri to prepracovavani.
2. PR mějte fokusovane: jedna logicka zmena na PR.
3. Aktualizujte `CHANGELOG.md` v sekci „Unreleased".
4. Pred zadosti o kontrolu se ujistete, ze CI projde.
5. Vychozi je squash-merge; zpravy commitu budou upreny pri mergi.

<hr class="hr-text" data-content="Kodex chovani">

## Kodex chovani

Svou ucasti souhlasíte s dodrzovanim
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Budte laskaví, trpelivi a predpokladejte dobry umysl.

[Otevrit issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Otevrit PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
