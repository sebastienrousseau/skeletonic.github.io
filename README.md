<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.svg" alt="Skeletonic CSS logo" width="128" />
</p>

<h1 align="center">Skeletonic CSS</h1>

<p align="center">
  Ultra-lightweight, modular CSS library and design system built with modern CSS custom properties and zero build steps.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/skeletonic.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/skeletonic.github.io/deploy-cloudflare.yml?branch=main&style=for-the-badge&logo=github" alt="Build" /></a>
  <a href="https://github.com/sebastienrousseau/skeletonic.github.io/releases"><img src="https://img.shields.io/github/v/release/sebastienrousseau/skeletonic.github.io?style=for-the-badge&color=fc8d62&logo=git" alt="Release" /></a>
  <a href="https://static-site-generator.com/"><img src="https://img.shields.io/badge/SSG-0.0.77-66c2a5?style=for-the-badge&labelColor=555555&logo=rust" alt="Built with SSG" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/skeletonic.github.io"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/skeletonic.github.io?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" /></a>
</p>

---

## Contents

**Getting started**

- [Overview](#overview) — architecture and design principles
- [Quick Start](#quick-start) — build and serve locally in minutes

**Ecosystem & Architecture**

- [Features](#features) — core capabilities and performance highlights
- [Technology Stack](#technology-stack) — SSG, Rust, and modern web standards
- [Accessibility & Compliance](#accessibility--compliance) — 100% WCAG 2.1 AAA and Lighthouse scores

**Operational**

- [Development](#development) — make targets, quality gates, and automated testing
- [Security](#security) — Subresource Integrity (SRI) and Content Security Policy (CSP)
- [License](#license) — dual Apache-2.0 and MIT licensing

---

## Overview

`skeletonic.github.io` is engineered for speed, privacy, and accessibility. Built with **Static Site Generator (SSG)** and the **Skeletonic Design System**, it delivers lightning-fast static page generation, zero third-party tracking cookies, and responsive Apple Human Interface Guidelines (HIG) navigation.

---

## Quick Start

### Prerequisites

`ssg` at the version pinned in `mise.toml`, and Python 3:

```bash
mise install
```

### Local Build & Development

Clone the repository and compile the static assets:

```bash
git clone https://github.com/sebastienrousseau/skeletonic.github.io.git
cd skeletonic.github.io

# Build every locale into public/ and run every check (ssg audit)
mise exec -- make build

# Or build, then serve public/ on http://127.0.0.1:8000
mise exec -- make serve
```

The site is served from Cloudflare Workers static assets
(`wrangler.jsonc`): pushes to `feat/**` deploy the preview Worker on
workers.dev, and `main` deploys skeletonic.com. `_layouts/` is the
`scaffold` theme from
[ssg-themes](https://github.com/sebastienrousseau/ssg-themes.github.io),
kept in step with `make theme-sync`. The per-site checklist is
[docs/WEBSITE-RUNBOOK.md](docs/WEBSITE-RUNBOOK.md).

---

## Features

- **Static Site Generator (SSG) Compilation**: High-throughput Markdown and Tera template processing with pre-rendered HTML.
- **Apple HIG Responsive Navigation**: Sticky blur glass header with horizontal/vertical element alignment, squarcle buttons, and mobile hamburger drawer.
- **Subresource Integrity (SRI)**: SHA-384 cryptographic hashing on all external and internal stylesheets and scripts.
- **Content Security Policy (CSP)**: Hardened security headers restricting unvetted origins while permitting high-performance execution.
- **Full Client Search Engine**: Instant multi-term indexing and live modal search via `search-index.json`.
- **System Theme Auto-Detection**: Instant switching between Light, Dark, and System modes with zero visual flash.
- **Accessible navigation**: Keyboard controls, semantic landmarks, light and dark themes, and automated accessibility checks.

---

## Technology Stack

| Component | Technology | Description |
|---|---|---|
| **Static Engine** | [Static Site Generator (SSG)](https://static-site-generator.com/) | High-speed Rust static site generator |
| **Design Framework** | [Skeletonic Stylus](https://github.com/sebastienrousseau/skeletonic-stylus) | Minimalist, zero-dependency layout engine |
| **Icons & Assets** | [CloudCDN](https://cloudcdn.pro) | Distributed edge CDN for SVG vector assets |
| **Runtime** | Vanilla ECMAScript | Zero runtime framework overhead |

---

## Ecosystem

| Repository | Owns |
| --- | --- |
| [skeletonic.github.io][site-source] | Project website, installation guides, examples, translations and the deployment to skeletonic.com |
| [skeletonic-stylus][library-source] | Stylesheets, CLI, published npm package and generated component reference |

The website shows compiled CSS from the [npm package][npm-package]. Keep the
bundles in `static/css/` and the install snippets on the same published
version when updating the demos.

[site-source]: https://github.com/sebastienrousseau/skeletonic.github.io
[library-source]: https://github.com/sebastienrousseau/skeletonic-stylus
[npm-package]: https://www.npmjs.com/package/@sebastienrousseau/skeletonic-stylus

## Development

`make build` is the single gate CI runs: the ssg build, the post-build
fixes and every `ssg audit` gate (WCAG, JSON-LD, hreflang, CSP/SRI,
links, metadata, feeds, images). The other checks:

```bash
make contrast   # colour tokens against WCAG 2.2 AAA ratios
make validate   # frontmatter of every content page
make audit      # contrast, validate, then Pa11y when pa11y-ci is installed
```

---

## Security

Every deployment adheres to strict security and integrity standards:

- **Zero Inline Code Execution**: All scripts are isolated and digest-verified.
- **Cryptographic Asset Integrity**: Guaranteed Subresource Integrity via SHA-384 digests.
- **Privacy by Default**: No user tracking, analytics cookies, or third-party fingerprinting.

---

## License

Copyright © 2024 - 2026 Sebastien Rousseau. All rights reserved.

Licensed under the Apache License, Version 2.0 or the MIT license at your option.
