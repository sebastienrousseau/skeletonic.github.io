---
title: "更新日志"
description: "Skeletonic Stylus 发布说明，包含 v2.0.0 完整详情。"
language: zh-hans
layout: page
permalink: https://skeletonic.com/zh-hans/geng-xin-ri-zhi/
author: Sebastien Rousseau
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic 更新日志, 发布说明, v2.0.0, semver"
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

## v2.0.0 — 2026-04（当前版本）

"发布就绪"审查：无障碍、供应链、仓库整理。

### 无障碍（WCAG 2.2）
- **`$primary` 加深**至 `hsl(210, 100%, 42%)`，满足按钮/徽章/链接中白色文本的 AA 对比度。
- **`$secondary` 加深**至 `hsl(195, 100%, 33%)`。
- 为每个交互元素添加 **focus-visible** 焦点环。
- 为动画模块添加 **`@media (prefers-reduced-motion)`** 包裹。
- 添加 **`prefers-color-scheme: dark`** 令牌切换。
- 添加 **target-size(24px)** 混入以满足 WCAG 2.2 SC 2.5.8。
- 添加 **focus-not-obscured** scroll-margin 辅助，用于固定页头。

### 构建与供应链
- **级联层** — 每个块现在都位于 `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}` 中。
- **CycloneDX SBOM** 作为 npm 压缩包的一部分生成。
- **`size-limit` 预算** 在 CI 中强制执行：核心样式表 8 KB gzip 上限。
- **CVE-2023-44270**（postcss 换行）通过 `pnpm.overrides` 修补。
- npm 发布工作流启用来源验证与签名（`--provenance --access public`）。
- 从代码检查配置中移除已归档的 `stylelint-a11y` 插件。

### 仓库整理与消费者包
- 移除遗留 `package/` 目录；`dist/` 现在是消费者的唯一来源。
- README 重写以反映 v2.0.0 安装路径。
- `dist/` 已提交；`debug/` 按需生成并 gitignore。
- 新的 `.github/workflows/npm-publish.yml` 基于标签驱动。

### Bug 修复（P0）
- **`row $:after` 父选择器回归** — 将 `src/stylus/components/_grid.styl` 中错误的 `$` 替换为 `&`。
- **`.alternate`** 错误地应用了 `animation-direction: reverse` 而非 `alternate`。
- **`.alert-*` 命名空间** — `.alert.success` → `.alert.alert-success`，避免与状态类冲突。

[GitHub 上的完整 v2.0.0 发布说明 ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="历史版本">

## 历史版本

- **v1.1.6** — 内部清理，依赖更新。
- **v1.1.5** — 新增 Material 色板。
- **v1.1.0** — Tachyons 色板 + 栅格重构。
- **v1.0.5** — WCAG 2.2 全面审查前的最后一个"遗留"版本。
- **v1.0.0** — 首个公开发布（2018）。

逐提交历史请查看 [GitHub Releases 页面 ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)。
