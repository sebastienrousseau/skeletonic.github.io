---
title: "セキュリティとサプライチェーン"
description: "Skeletonic Stylus v2.0.0 がビルドパイプラインをどのように保護し、リリースに署名し、SBOM を提供するかについて。"
layout: page
permalink: https://skeletonic.com/ja/sekiyurithi/
date: 2026-04-08
author: Sebastien Rousseau
language: ja
theme_color: "hsl(210, 100%, 42%)"
keywords: "css セキュリティ, sbom, cyclonedx, npm プロベナンス, openssf スコアカード, サプライチェーン"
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

## パフォーマンス

- フルコアスタイルシートで **ミニファイ済み 38.8&nbsp;KB · gzip圧縮 7.7&nbsp;KB · brotli 6.7&nbsp;KB**。
- **JavaScript ゼロ** — 純粋な Stylus → 純粋な CSS、ランタイムコストなし。
- **カスケードレイヤー採用** — `!important` なしでオーバーライドが優先されます。
- **`size-limit` バジェット** がすべてのコミットで CI により強制されます。

パフォーマンスはセキュリティコントロールです。配信しないバイトは、監査、署名、検証が不要なバイトです。

## サプライチェーンの要約

| 対策 | v2.0.0 のステータス |
|---|---|
| **CycloneDX SBOM** | リリースごとに生成、`dist/sbom.json` にコミット |
| **npm プロベナンス** | 有効 (`--provenance --access public`) |
| **署名済み git タグ** | メンテナーキーで SSH 署名 |
| **固定された Dependabot** | 週次バンプ、自動レビュー |
| **サイズバジェット** | `size-limit` gzip圧縮 8 KB 上限、回帰で CI が失敗 |
| **リント** | `stylelint` + a11y アサーションを毎プッシュ |
| **CodeQL** | `javascript` と設定ファイルに対して有効 |
| **CVE-2023-44270** | `pnpm.overrides` で `postcss@7` をフラッシュして **パッチ済み** |

<hr class="hr-text" data-content="SBOM">

## CycloneDX SBOM

公開されるすべての tarball には `dist/sbom.json` に CycloneDX SBOM が含まれています。新しくインストールしたパッケージを以下のコマンドで確認できます：

```bash
pnpm add @sebastienrousseau/skeletonic-stylus@3.0.0
jq '.metadata.component.version' \
  node_modules/@sebastienrousseau/skeletonic-stylus/dist/sbom.json
# → "2.0.0"
```

SBOM は公開ワークフロー中に `cyclonedx-npm` で生成されます。

<hr class="hr-text" data-content="プロベナンス">

## npm プロベナンス

公開されたアーティファクトは [npm パッケージプロベナンス](https://docs.npmjs.com/generating-provenance-statements) を使用して署名されています。

インストール後、以下のコマンドで確認できます：

```bash
npm view @sebastienrousseau/skeletonic-stylus@3.0.0 --json | \
  jq '.dist."npm-signature"'
```

署名された証明は、tarball をそれを生成した正確な GitHub Actions 実行に紐づけます。

<hr class="hr-text" data-content="CVE">

## 既知の CVE とパッチ

| CVE | 深刻度 | ステータス |
|---|---|---|
| **CVE-2023-44270** (postcss 改行パーシング) | 中 | `pnpm.overrides` で `postcss` を 8.4.31 以上にアップグレードして v2.0.0 で **パッチ済み** |

Snyk アドバイザリデータベースと GitHub Security Advisories フィードが継続的に監視されています。セキュリティパッチは **パッチレベルリリース** として配信されます。

<hr class="hr-text" data-content="報告">

## 脆弱性の報告

セキュリティレポートに関して、公開 GitHub Issue を作成 **しないでください**。代わりに、以下のプライベートチャネルを使用してください：

> [github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new](https://github.com/sebastienrousseau/skeletonic-stylus/security/advisories/new)

報告は **72時間以内** に確認されます。中程度の問題には **14日以内**、重大な問題には **48時間以内** に修正が配信されます。

[ホームに戻る →](/ja/) · [変更履歴を読む →](/ja/henkou-rireki/)
