---
title: "Contributing to Skeletonic CSS | Developer Guide"
description: "Learn how to report a bug, propose a change, build the package locally, and run the checks before submitting a Skeletonic CSS pull request."
layout: page
permalink: https://skeletonic.com/contribute/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "contribute, open source, pull request, issue, conventions"
language: en-GB
schema_type: "TechArticle"
translation_key: "/contribute/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "An open-source CSS framework that starts under 1 kB gzipped, with responsive layouts, fluid type and optional UI components."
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
foot_a_1_url: "/about/"
foot_a_2_label: "Made with SSG"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "Legal"
foot_b_1_label: "Accessibility"
foot_b_1_url: "/accessibility/"
foot_b_2_label: "Terms of use"
foot_b_2_url: "/terms/"
foot_b_3_label: "Privacy Policy"
foot_b_3_url: "/privacy/"
foot_c_title: "Support"
foot_c_1_label: "Contact Us"
foot_c_1_url: "/contact/"
foot_d_title: "Follow Us"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "Contribute to Skeletonic CSS"
---

A clearer example, a small fix or a new component can make Skeletonic
better for everyone. Start with a reproducible issue or use the steps
below to build and test a change locally.

<hr class="hr-text" data-content="Quick start">

## Quick start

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

- **Branch names:** `feat/short-thing`, `fix/short-thing`, `docs/short-thing`.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org).
  All commits are signed.
- **Stylus:** 4-space indent, no semicolons, prefer `$variables` over magic
  numbers, every public class lives in a cascade layer.
- **Accessibility:** any new component must demonstrably meet WCAG 2.2 AA;
  run `node scripts/a11y-test.mjs` against the showcase before opening a PR.
- **Size budget:** Skeletonic Starter must stay under **1 kB gzipped**
  (1,000 bytes) and the core under **3 KB gzipped**. CI fails the build
  when either grows past its budget.

<hr class="hr-text" data-content="Pull requests">

## Pull requests

1. Open an issue first for anything non-trivial – saves rework.
2. Keep PRs focused: one logical change per PR.
3. Update the `CHANGELOG.md` under "Unreleased".
4. Make sure CI is green before requesting review.
5. Squash-merge is the default; commit messages will be cleaned up at merge.

<hr class="hr-text" data-content="Code of conduct">

## Code of conduct

By participating, you agree to abide by the
[Contributor Covenant 2.1](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).
Be kind, be patient, assume good intent.

[Open an issue ↗](https://github.com/sebastienrousseau/skeletonic-stylus/issues) ·
[Open a PR ↗](https://github.com/sebastienrousseau/skeletonic-stylus/pulls)
