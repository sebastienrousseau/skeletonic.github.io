---
title: "บันทึกการเปลี่ยนแปลง"
description: "บันทึกรีลีสของ Skeletonic Stylus พร้อมรายละเอียดฉบับเต็มของ v2.0.0"
layout: page
permalink: https://skeletonic.com/th/banthuek-kan-plian/
author: Sebastien Rousseau
language: th
theme_color: "hsl(210, 100%, 42%)"
keywords: "บันทึกการเปลี่ยนแปลง skeletonic, บันทึกรีลีส, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (ปัจจุบัน)

รอบ "ความพร้อมเผยแพร่": a11y, supply chain, ความเป็นระเบียบของ repo

### การเข้าถึง (WCAG 2.2)
- **`$primary` ทำให้เข้มขึ้น** เป็น `hsl(210, 100%, 42%)` สำหรับคอนทราสต์ AA
  กับข้อความสีขาวในปุ่ม / ป้ายกำกับ / ลิงก์
- **`$secondary` ทำให้เข้มขึ้น** เป็น `hsl(195, 100%, 33%)`
- เพิ่ม **วงแหวน focus-visible** บนทุกอิลิเมนต์แบบโต้ตอบ
- เพิ่ม **`@media (prefers-reduced-motion)`** ครอบโมดูลแอนิเมชัน
- เพิ่ม **`prefers-color-scheme: dark`** การสลับโทเค็น
- เพิ่ม **mixin target-size(24px)** เพื่อรองรับ WCAG 2.2 SC 2.5.8
- เพิ่ม **ตัวช่วย scroll-margin สำหรับ focus-not-obscured** สำหรับส่วนหัว sticky

### Build และ supply chain
- **Cascade layers** — ทุกบล็อกอยู่ใน
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`
- **CycloneDX SBOM** สร้างเป็นส่วนหนึ่งของ npm tarball
- **งบประมาณ `size-limit`** บังคับใน CI: เพดาน 8 KB gzipped สำหรับ
  สไตล์ชีตหลัก
- **CVE-2023-44270** (postcss line return) แก้ไขผ่าน `pnpm.overrides`
- Provenance + การลงนามใน npm publish workflow
  (`--provenance --access public`)
- ลบปลั๊กอิน `stylelint-a11y` ที่ถูกเก็บถาวรออกจากการตั้งค่า lint

### ความเป็นระเบียบของ repo และแพ็กเกจผู้บริโภค
- ลบไดเรกทอรี `package/` แบบเก่า; `dist/` เป็นแหล่งข้อมูลเดียว
  สำหรับผู้บริโภค
- เขียน README ใหม่ให้สะท้อนเส้นทางติดตั้ง v2.0.0
- `dist/` ถูกคอมมิต; `debug/` ถูกสร้างและ gitignore
- `.github/workflows/npm-publish.yml` ใหม่ขับเคลื่อนด้วยแท็ก

### แก้ไขบั๊ก (P0)
- **regression `row $:after` ของ parent-selector** — แทนที่ `$` ที่หลงเหลือ
  ด้วย `&` ใน `src/stylus/components/_grid.styl`
- **`.alternate`** ตั้งค่า `animation-direction: reverse` แทนที่จะเป็น
  `alternate` โดยผิดพลาด
- **namespace `.alert-*`** — `.alert.success` → `.alert.alert-success`
  เพื่อหลีกเลี่ยงการชนกับคลาสสถานะ

[บันทึกรีลีส v2.0.0 ฉบับเต็มบน GitHub ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="ประวัติ">

## รีลีสก่อนหน้า

- **v1.1.6** — ทำความสะอาดภายใน อัปเดต dependencies
- **v1.1.5** — เพิ่มชุดสี Material
- **v1.1.0** — ชุดสี Tachyons + ปรับปรุงกริด
- **v1.0.5** — รีลีส "legacy" สุดท้ายก่อนการปรับปรุง WCAG 2.2
- **v1.0.0** — รีลีสสาธารณะครั้งแรก (2018)

สำหรับประวัติแบบคอมมิตต่อคอมมิต ดู
[หน้า GitHub Releases ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)
