---
title: "Skeletonic CSS Security and Software Supply Chain"
description: "Learn how the Skeletonic project protects its build and release process, publishes software inventory information, and handles reports of security issues."
layout: page
permalink: https://skeletonic.com/security/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "css security, sbom, cyclonedx, npm provenance, openssf scorecard, supply chain"
language: en-GB
name: "Skeletonic Stylus"
logo: "/images/logo.svg"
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
nav_1_label: "Get started"
nav_1_url: "/getting-started/"
nav_2_label: "Components"
nav_2_url: "/components/"
nav_3_label: "Examples"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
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
headline: "Skeletonic security and release practices"
---

## Performance

- **39.9&nbsp;KB minified · 7.5&nbsp;KB gzipped · 6.3&nbsp;KB brotli** for the full core stylesheet.
- **Zero JavaScript** — pure Stylus → pure CSS, no runtime cost.
- **Cascade-layered** — overrides win without `!important`.
- **`size-limit` budget enforced** in CI on every commit.

Performance is a security control. Every byte not shipped is one fewer
byte to audit, sign, and verify.

## Supply-chain TL;DR

| Control | v2.0.0 status |
|---|---|
| **CycloneDX SBOM** | Generated on every release, committed under `dist/sbom.json` |
| **npm provenance** | Enabled (`--provenance --access public`) |
| **Signed git tags** | SSH-signed by maintainer key |
| **Pinned Dependabot** | Weekly bumps, autoreviewed |
| **Size budgets** | `size-limit` 8 KB gzipped ceiling, fails CI on regression |
| **Lint** | `stylelint` + a11y assertions on every push |
| **CodeQL** | Enabled for `javascript` and config files |
| **CVE-2023-44270** | **Patched** via `pnpm.overrides` flushing `postcss@7` |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

Every published tarball includes a CycloneDX SBOM at `dist/sbom.json`.
You can verify a freshly installed package with:

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

The SBOM is generated with `cyclonedx-npm` during the publish workflow.

<hr class="hr-text" data-content="Provenance">

## npm provenance

The published artefact is signed using
[npm package provenance](https://docs.npmjs.com/generating-provenance-statements).

You can verify it after installation with:

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

The signed attestation links the tarball back to the exact GitHub
Actions run that produced it.

<hr class="hr-text" data-content="CVEs">

## Known CVEs &amp; patches

| CVE | Severity | Status |
|---|---|---|
| **CVE-2023-44270** (postcss line return parsing) | Moderate | **Patched** in v2.0.0 via `pnpm.overrides` upgrading `postcss` to ≥ 8.4.31 |

The Snyk advisory database and GitHub Security Advisories feed are
monitored continuously. Security patches ship as **patch-level releases**.

<hr class="hr-text" data-content="Reporting">

## Reporting a vulnerability

Please **do not** open a public GitHub issue for a security report.
Instead, use the private channel at:

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

Reports are acknowledged within **72 hours**. Fixes ship within
**14 days** for moderate issues, **48 hours** for critical ones.

[Back to home →](/) · [Read the changelog →](/changelog/)
