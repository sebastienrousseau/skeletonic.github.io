---
title: "How the Skeletonic documentation site is built"
description: "See how Skeletonic’s documentation is generated from Markdown with the Rust static site generator and checked for links, accessibility and asset integrity."
layout: page
permalink: https://skeletonic.com/made-with-ssg/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic, static site generator, ssg, rust, accessibility"
language: en-GB
schema_type: "TechArticle"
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
headline: "How the Skeletonic documentation site is built"
---

This site is built with the [Rust Static Site Generator](https://static-site-generator.com/).
It turns Markdown and layouts into HTML before a page is served. You can
read the guide or copy an example as soon as the page loads.

## Built from Markdown

The generator renders the documentation, its translations and the
sitemap from source files in the [website repository](https://github.com/sebastienrousseau/skeletonic.github.io).

## Checked before deployment

The build audits page metadata, links and accessibility. It also checks
the integrity hashes for generated stylesheets and scripts. The website
pull requests show the Lighthouse and browser checks for the preview.
