---
title: "更新日誌"
description: "Skeletonic Stylus 發行說明，包含 v2.0.0 完整內容。"
language: zh-hant
layout: page
permalink: https://skeletonic.com/zh-hant/geng-xin-ri-zhi/
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic 更新日誌, 發行說明, v2.0.0, 語意化版本"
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

## v2.0.0 — 2026-04（當前版本）

「發行就緒」審查：無障礙、供應鏈、儲存庫整理。

### 無障礙（WCAG 2.2）
- **`$primary` 加深**至 `hsl(210, 100%, 42%)`，使按鈕/徽章/連結中的白色文字達到 AA 對比度。
- **`$secondary` 加深**至 `hsl(195, 100%, 33%)`。
- 為每個互動元素添加 **focus-visible** 焦點環。
- 在動畫模組中添加 **`@media (prefers-reduced-motion)`** 包裹。
- 添加 **`prefers-color-scheme: dark`** token 切換。
- 添加 **target-size(24px)** mixin 以滿足 WCAG 2.2 SC 2.5.8。
- 添加 **focus-not-obscured** scroll-margin 輔助，用於固定頁首。

### 建置與供應鏈
- **級聯層** — 每個區塊現在都位於 `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}` 中。
- **CycloneDX SBOM** 作為 npm 壓縮檔的一部分生成。
- **`size-limit` 預算**在 CI 中強制執行：核心樣式表 8 KB gzip 上限。
- **CVE-2023-44270**（postcss 換行解析）透過 `pnpm.overrides` 修補。
- npm 發佈工作流程啟用來源驗證與簽署（`--provenance --access public`）。
- 從 lint 設定中移除已歸檔的 `stylelint-a11y` 外掛。

### 儲存庫整理與消費者套件
- 移除舊版 `package/` 目錄；`dist/` 現在是消費者的唯一真實來源。
- README 重寫以反映 v2.0.0 安裝路徑。
- `dist/` 已提交；`debug/` 為生成目錄且已加入 gitignore。
- 新的 `.github/workflows/npm-publish.yml` 由標籤驅動。

### 錯誤修正（P0）
- **`row $:after` 父選擇器回歸** — 將 `src/stylus/components/_grid.styl` 中的雜散 `$` 替換為 `&`。
- **`.alternate`** 錯誤地套用 `animation-direction: reverse` 而非 `alternate`。
- **`.alert-*` 命名空間化** — `.alert.success` → `.alert.alert-success`，避免與狀態類別衝突。

[GitHub 上的完整 v2.0.0 發行說明 ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="歷史">

## 舊版發行

- **v1.1.6** — 內部清理、依賴更新。
- **v1.1.5** — 新增 Material 色板。
- **v1.1.0** — Tachyons 色板 + 格線重構。
- **v1.0.5** — WCAG 2.2 全面審查前的最後一個「舊版」發行。
- **v1.0.0** — 首次公開發行（2018）。

逐提交歷史請參閱 [GitHub Releases 頁面 ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)。
