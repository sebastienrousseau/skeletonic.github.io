---
title: "変更履歴"
description: "Skeletonic Stylus のリリースノート。v2.0.0 の詳細を掲載しています。"
layout: page
permalink: https://skeletonic.com/ja/henkou-rireki/
author: Sebastien Rousseau
language: ja
theme_color: "hsl(210, 100%, 42%)"
keywords: "skeletonic 変更履歴, リリースノート, v2.0.0, semver"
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

## v2.0.0 — 2026-04 (現行)

「リリース準備」パス：a11y、サプライチェーン、リポジトリの整備。

### アクセシビリティ (WCAG 2.2)
- **`$primary` を暗く調整** — `hsl(210, 100%, 42%)` に変更し、ボタン/バッジ/リンクの白いテキストに対する AA コントラストを確保。
- **`$secondary` を暗く調整** — `hsl(195, 100%, 33%)` に変更。
- すべてのインタラクティブ要素に **focus-visible** リングを追加。
- アニメーションモジュールに **`@media (prefers-reduced-motion)`** ラッパーを追加。
- **`prefers-color-scheme: dark`** トークン切替を追加。
- WCAG 2.2 SC 2.5.8 を満たす **target-size(24px)** ミックスインを追加。
- 固定ヘッダー用の **focus-not-obscured** scroll-margin ヘルパーを追加。

### ビルドとサプライチェーン
- **カスケードレイヤー** — すべてのブロックが `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}` に配置。
- npm tarball の一部として **CycloneDX SBOM** を生成。
- CI で **`size-limit` バジェット** を強制：コアスタイルシートの gzip圧縮 8 KB 上限。
- **CVE-2023-44270** (postcss 改行) を `pnpm.overrides` でパッチ。
- npm 公開ワークフローでプロベナンス＋署名 (`--provenance --access public`)。
- アーカイブ済みの `stylelint-a11y` プラグインをリント設定から削除。

### リポジトリの整備とコンシューマーパッケージ
- レガシーの `package/` ディレクトリを削除。`dist/` がコンシューマー向けの唯一の真実のソースに。
- v2.0.0 のインストールパスを反映するよう README を書き直し。
- `dist/` はコミット済み、`debug/` は生成されて gitignore されます。
- 新しい `.github/workflows/npm-publish.yml` はタグ駆動。

### バグ修正 (P0)
- **`row $:after` 親セレクターの回帰** — `src/stylus/components/_grid.styl` で誤った `$` を `&` に置換。
- **`.alternate`** が `alternate` ではなく `animation-direction: reverse` を誤って適用していた問題を修正。
- **`.alert-*` の名前空間化** — `.alert.success` → `.alert.alert-success` に変更し、ステートクラスとの衝突を回避。

[GitHub で v2.0.0 の完全なリリースノートを見る ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="履歴">

## 過去のリリース

- **v1.1.6** — 内部クリーンアップ、依存関係のバンプ。
- **v1.1.5** — Material パレットを追加。
- **v1.1.0** — Tachyons パレット + グリッドのリファクタリング。
- **v1.0.5** — WCAG 2.2 一括対応前の最後の「レガシー」リリース。
- **v1.0.0** — 初回公開リリース (2018)。

コミットごとの履歴は [GitHub リリースページ ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases) をご覧ください。
