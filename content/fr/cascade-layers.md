---
language: "fr"
title: "Couches de cascade CSS – contrôler la cascade"
description: "Skeletonic ships inside @layer skeletonic so any CSS you write outside that layer wins, regardless of selector specificity. No more !important, no more order tricks."
layout: page
permalink: https://skeletonic.com/fr/cascade-layers/
canonical_guide: https://skeletonic.com/cascade-layers/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css cascade layers, @layer, css specificity, !important, override css, framework override"
name: "Skeletonic"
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
software_name: "Skeletonic"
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

> **La documentation détaillée de cette section est actuellement fournie en anglais ci-dessous. Nous travaillons à sa traduction complète.** <!-- i18n-summary -->

Every rule shipped by Skeletonic is wrapped in a single CSS
[cascade layer](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer).
The compiled `skeletonic.min.css` starts with this declaration:

```css
@layer skeletonic.reset, skeletonic.tokens, skeletonic.layout,
       skeletonic.elements, skeletonic.components, skeletonic.utilities;
@layer skeletonic { /* …everything else… */ }
```

Inside the layer, the cascade order matches the conceptual stack:
reset → tokens → layout → elements → components → utilities.

<hr class="hr-text" data-content="Why">

## Why this matters

**Anything you write outside a layer always wins.** That includes
your component CSS, your dark-mode tweaks, your one-off page styles –
they take effect without specificity tricks, without `!important`,
without trying to out-specify the framework's selectors.

Try it. Drop this into any page that already loads Skeletonic:

```css
.button {
  background: hot pink;
  border-radius: 0;
}
```

The button override applies – even though Skeletonic's own `.button`
selector targets exactly the same element. The unlayered rule wins
because **the unlayered cascade tier is always above any named layer**.

<hr class="hr-text" data-content="Sub-layers">

## Sub-layers

Skeletonic's six sub-layers let you target the framework with surgical
precision. To override only the spacing tokens but leave the components
alone:

```css
@layer skeletonic.tokens {
  :root {
    --gr-h1: 5rem;
    --cl-primary: hsl(280, 80%, 45%);
  }
}
```

Or to ship your own component layer that participates in the cascade
*above* Skeletonic's components but *below* its utilities:

```css
@layer skeletonic, app-components, skeletonic.utilities;

@layer app-components {
  .my-card { /* … */ }
}
```

<hr class="hr-text" data-content="Browser support">

## Browser support

Cascade layers are a 2022 feature. Baseline support: Chrome 99,
Firefox 97, Safari 15.4. **All evergreen browsers and the last two
years of Safari ship layer support.** Skeletonic's
`.browserslistrc` targets `> 0.5%, last 2 versions, Firefox ESR, not
dead`, all of which support `@layer`.

In the unlikely case you need to support an older browser, an
unsupported browser will see Skeletonic's rules with their natural
specificity – the rules still apply, you just can't override with
unlayered CSS. That's a graceful degradation, not a breakage.

[Read the @layer spec on MDN ↗](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) ·
[Design tokens →](/tokens/) ·
[Browse the components →](/components/)
