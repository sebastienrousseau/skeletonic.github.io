---
title: "परिवर्तन लॉग"
description: "Skeletonic Stylus की रिलीज़ नोट्स, v2.0.0 का पूर्ण विवरण।"
layout: page
permalink: https://skeletonic.com/hi/parivartan-log/
author: Sebastien Rousseau
language: hi
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic परिवर्तन लॉग, रिलीज़ नोट्स, v2.0.0, semver"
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

> **Translation note (2026-04-30).** v2.0.0 adds RTL support and a refreshed
> 2026 framework comparison. The English source is the canonical reference
> while these translations catch up. See <https://skeletonic.com/about/> ·
> <https://skeletonic.com/components/> · <https://skeletonic.com/benchmarks/>.

## v2.0.0 — 2026-04 (वर्तमान)

"रिलीज़-तैयारी" पास: a11y, आपूर्ति श्रृंखला, रिपॉज़िटरी स्वच्छता।

### सुलभता (WCAG 2.2)
- **`$primary` गहरा किया** `hsl(210, 100%, 42%)` पर, बटन / बैज / लिंक
  में सफ़ेद टेक्स्ट के विरुद्ध AA कंट्रास्ट के लिए।
- **`$secondary` गहरा किया** `hsl(195, 100%, 33%)` पर।
- हर इंटरैक्टिव तत्व पर **focus-visible** रिंग जोड़ी।
- एनिमेशन मॉड्यूल के चारों ओर **`@media (prefers-reduced-motion)`**
  wrapper जोड़ा।
- **`prefers-color-scheme: dark`** टोकन स्वैप जोड़ा।
- WCAG 2.2 SC 2.5.8 पूरा करने के लिए **target-size(24px)** मिक्सिन
  जोड़ा।
- स्टिकी हेडर के लिए **focus-not-obscured** scroll-margin हेल्पर
  जोड़े।

### बिल्ड और आपूर्ति श्रृंखला
- **Cascade layers** — हर ब्लॉक अब
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`
  में है।
- npm tarball के हिस्से के रूप में **CycloneDX SBOM** जनरेट।
- CI में **`size-limit` बजट** लागू: कोर स्टाइलशीट पर 8 KB gzipped
  सीमा।
- **CVE-2023-44270** (postcss line return) `pnpm.overrides` से पैच।
- npm प्रकाशन वर्कफ़्लो पर Provenance + signing
  (`--provenance --access public`)।
- lint config से संग्रहित `stylelint-a11y` प्लगइन हटाया।

### रिपॉज़िटरी स्वच्छता और उपभोक्ता पैकेज
- पुरानी `package/` डायरेक्ट्री हटाई; `dist/` अब उपभोक्ताओं के लिए
  एकमात्र सत्य स्रोत है।
- v2.0.0 इंस्टॉल पथ दर्शाने के लिए README पुनर्लिखित।
- `dist/` कमिट है; `debug/` जनरेट और gitignored है।
- नया `.github/workflows/npm-publish.yml` टैग-संचालित।

### बग फ़िक्स (P0)
- **`row $:after` parent-selector रिग्रेशन** —
  `src/stylus/components/_grid.styl` में भटका `$` को `&` से बदला।
- **`.alternate`** ने ग़लती से `animation-direction: reverse` लागू किया
  `alternate` के बजाय।
- **`.alert-*` नेमस्पेसिंग** — `.alert.success` → `.alert.alert-success`
  state क्लास से टकराव रोकने के लिए।

[GitHub पर पूर्ण v2.0.0 रिलीज़ नोट्स ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="इतिहास">

## पुरानी रिलीज़

- **v1.1.6** — आंतरिक सफ़ाई, निर्भरता बम्प।
- **v1.1.5** — Material पैलेट जोड़ा।
- **v1.1.0** — Tachyons पैलेट + ग्रिड रिफ़ैक्टर।
- **v1.0.5** — WCAG 2.2 स्वीप से पहले अंतिम "legacy" रिलीज़।
- **v1.0.0** — प्रारंभिक सार्वजनिक रिलीज़ (2018)।

कमिट-दर-कमिट इतिहास के लिए
[GitHub Releases पेज ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)
देखें।
