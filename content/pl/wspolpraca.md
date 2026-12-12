---
title: "Wspolpraca"
description: "Jak zglaszac problemy, proponowac zmiany i przesylac pull requesty do Skeletonic Stylus."
layout: page
permalink: https://skeletonic.com/pl/wspolpraca/
date: 2026-04-08
author: Sebastien Rousseau
language: pl
theme_color: "hsl(210, 100%, 42%)"
keywords: "wspolpraca, open source, pull request, zgloszenie, konwencje"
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

Skeletonic Stylus to projekt open source; wklad kazdego rozmiaru jest mile widziany — od poprawek literowek po nowe komponenty.

<hr class="hr-text" data-content="Szybki start">

## Szybki start

```bash
# 1. Fork i klonowanie
git clone git@github.com:TWOJ-UZYTKOWNIK/skeletonic-stylus.git
cd skeletonic-stylus

# 2. Instalacja (pnpm via corepack)
corepack enable
pnpm install

# 3. Budowanie
pnpm run build           # pelny pipeline (stylus → prettier → stylelint → autoprefixer → csso)

# 4. Lint i testy
pnpm run lint
node scripts/a11y-test.mjs
```

<hr class="hr-text" data-content="Konwencje">

## Konwencje

- **Nazwy galezi:** `feat/krotki-opis`, `fix/krotki-opis`, `docs/krotki-opis`.
- **Commity:** [Conventional Commits](https://www.conventionalcommits.org). Wszystkie commity sa podpisane.
- **Stylus:** 4-spacjowe wciecie, bez srednikow, preferuj `$variables` nad magicznymi liczbami, kazda publiczna klasa zyje w warstwie kaskadowej.
- **Dostepnosc:** kazdy nowy komponent musi wykazywac zgodnosc z WCAG 2.2 AA; uruchom `node scripts/a11y-test.mjs` na stronie showcasowej przed otwarciem PR.
- **Budzet rozmiaru:** glowny arkusz stylow musi pozostac ponizej **8 KB gzipped**. Jesli Twoja zmiana go przekracza, uzasadnij to w PR.

<hr class="hr-text" data-content="Pull requesty">

## Pull requesty

1. Najpierw otworz issue dla wszystkiego, co nie jest trywialne — oszczedzi przerobek.
2. PR powinien byc skupiony: jedna logiczna zmiana na PR.
3. Zaktualizuj `CHANGELOG.md` w sekcji „Unreleased".
4. Upewnij sie, ze CI jest zielone przed proba o review.
5. Squash-merge jest domyslny; wiadomosci commitow beda porzadkowane przy mergowaniu.

<hr class="hr-text" data-content="Kodeks postepowania">

## Kodeks postepowania

Uczestniczac, zgadzasz sie przestrzegac
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Badz zyczliwy, cierpliwy, zakladaj dobre intencje.

[Otworz issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Otworz PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
