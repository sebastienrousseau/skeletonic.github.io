---
title: "Skeletonic CSS Security and Software Supply Chain"
description: "Learn how the Skeletonic project protects its build and release process, publishes software inventory information, and handles reports of security issues."
layout: page
permalink: https://skeletonic.com/security/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css security, sbom, cyclonedx, npm provenance, openssf scorecard, supply chain"
language: en-GB
schema_type: "TechArticle"
translation_key: "/security/"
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
headline: "Skeletonic security and release practices"
---

Skeletonic releases include source links, asset checksums and package
provenance so you can trace the CSS you install back to a build.

## Verify a release

The [GitHub release archive](https://github.com/sebastienrousseau/skeletonic-stylus/releases)
lists the SHA-256 checksums of uploaded packages. The npm tarball also
contains a CycloneDX software bill of materials at `sbom.json`.

To see the package version recorded in its SBOM, install the package and
run this command from your project:

```sh
jq -r '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/sbom.json
```

## Check npm provenance

The npm package links to its source and build through
[npm provenance](https://docs.npmjs.com/generating-provenance-statements).

## Report a vulnerability

[Report a vulnerability privately on GitHub](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new).
Include the affected package version and details that help the maintainer
reproduce and assess the issue. The
[library security policy](https://github.com/sebastienrousseau/skeletonic-stylus/security/policy)
covers reporting, supported versions and response times.
