---
title: "Seguridad &amp; supply chain"
description: "Paano sinisiguro ng Skeletonic Stylus v2.0.0 ang build pipeline nito, nilalagdaan ang mga release, at nagpapadala ng SBOM."
layout: page
permalink: https://skeletonic.com/fil/seguridad/
date: 2026-04-08
author: Sebastien Rousseau
language: fil
theme_color: "hsl(210, 100%, 42%)"
keywords: "css security, sbom, cyclonedx, npm provenance, openssf scorecard, supply chain"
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

## Performance

- **38.8&nbsp;KB minified · 7.7&nbsp;KB gzipped · 6.7&nbsp;KB brotli** para sa buong core stylesheet.
- **Walang JavaScript** — purong Stylus → purong CSS, walang runtime cost.
- **Cascade-layered** — nananalo ang mga override nang walang `!important`.
- **`size-limit` budget na ipinatutupad** sa CI sa bawat commit.

Ang performance ay isang security control. Bawat byte na hindi ipinapadala ay isang byte na mas kaunti ang kailangang i-audit, lagdaan, at i-verify.

## Supply-chain TL;DR

| Kontrol | Status sa v2.0.0 |
|---|---|
| **CycloneDX SBOM** | Ginagawa sa bawat release, kinokompromiso sa ilalim ng `dist/sbom.json` |
| **npm provenance** | Naka-enable (`--provenance --access public`) |
| **Signed git tag** | SSH-signed ng maintainer key |
| **Naka-pin na Dependabot** | Lingguhang bump, awtomatikong nire-review |
| **Size budget** | `size-limit` 8 KB gzipped na limitasyon, nabigo ang CI sa regression |
| **Lint** | `stylelint` + a11y assertion sa bawat push |
| **CodeQL** | Naka-enable para sa `javascript` at config file |
| **CVE-2023-44270** | **Na-patch** sa pamamagitan ng `pnpm.overrides` na nagfu-flush ng `postcss@7` |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Bawat na-publish na tarball ay may kasamang CycloneDX SBOM sa `dist/sbom.json`.
Maaari mong i-verify ang isang bagong na-install na package gamit ang:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

Ang SBOM ay ginagawa gamit ang `cyclonedx-npm` sa panahon ng publish workflow.

<hr class="hr-text" data-content="Provenance">

## npm provenance

Ang na-publish na artefact ay nilalagdaan gamit ang
[npm package provenance](https://docs.npmjs.com/generating-provenance-statements).

Maaari mo itong i-verify pagkatapos ng pag-install gamit ang:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

Ikinokonekta ng signed attestation ang tarball pabalik sa eksaktong GitHub Actions run na gumawa nito.

<hr class="hr-text" data-content="Mga CVE">

## Mga kilalang CVE &amp; patch

| CVE | Kalubhaan | Status |
|---|---|---|
| **CVE-2023-44270** (postcss line return parsing) | Katamtaman | **Na-patch** sa v2.0.0 sa pamamagitan ng `pnpm.overrides` na nag-a-upgrade ng `postcss` sa ≥ 8.4.31 |

Patuloy na minomonitor ang Snyk advisory database at ang GitHub Security Advisories feed; ang mga security patch ay ipinapadala bilang **patch-level na release**.

<hr class="hr-text" data-content="Pag-ulat">

## Pag-ulat ng isang kahinaan

Mangyaring **huwag** magbukas ng pampublikong GitHub issue para sa isang ulat ng seguridad.
Sa halip, gamitin ang pribadong channel sa:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Ang mga ulat ay kinikilala sa loob ng **72 oras** at ang pag-aayos ay ipinapadala sa loob ng
**14 na araw** para sa mga katamtamang isyu, **48 oras** para sa mga kritikal.

[Bumalik sa home →](/fil/) · [Basahin ang talaan ng pagbabago →](/fil/talaan-ng-pagbabago/)
