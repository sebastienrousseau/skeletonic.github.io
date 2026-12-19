---
title: "CSS の余白スケール | Skeletonic"
description: "Skeletonic CSS の余白スケールで、マージン、パディング、ギャップを一貫させます。レイアウト、フォーム、コンポーネント、ユーティリティクラスの例を紹介します。5 つの段階の見本と、利用できるクラスの形式も確認できます。"
layout: page
permalink: https://skeletonic.com/ja/spacing/
date: 2026-05-02
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css 余白スケール、黄金比、パディングユーティリティ、マージンユーティリティ、レイアウトシステム"
language: "ja"
schema_type: "TechArticle"
translation_key: "/spacing/"
name: "Skeletonic"
logo: "https://cloudcdn.pro/skeletonic/v1/logos/skeletonic.min.svg"
icon_apple: "https://cloudcdn.pro/cmn/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
extra_css: "/css/skeletonic-ui-base.min.css"
extra_css_2: "/css/site.css"
tagline: "gzip 圧縮で 1 kB 未満から始められるオープンソースの CSS フレームワーク。レスポンシブレイアウト、流動的なタイポグラフィ、オプションの UI コンポーネントを備えています。"
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
copyright_year: "2021-2026"
licence_note: "All rights reserved."
software_name: "Skeletonic"
software_language: "CSS"
software_runtime: "Any modern browser"
software_repo: "https://github.com/sebastienrousseau/skeletonic-stylus"
software_version: "0.0.17"
software_licence: "https://opensource.org/licenses/MIT"
nav_1_label: "はじめに"
nav_1_url: "/ja/hajimeni/"
nav_2_label: "コンポーネント"
nav_2_url: "/ja/konponentsu/"
nav_3_label: "サンプル"
nav_3_url: "/examples/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/skeletonic-stylus"
foot_a_title: "概要"
foot_a_1_label: "このプロジェクトについて"
foot_a_1_url: "/ja/gaiyo/"
foot_a_2_label: "SSG で作成"
foot_a_2_url: "/made-with-ssg/"
foot_b_title: "法的情報"
foot_b_1_label: "アクセシビリティ"
foot_b_1_url: "/ja/akseshibirithi/"
foot_b_2_label: "利用規約"
foot_b_2_url: "/ja/riyou-kiyaku/"
foot_b_3_label: "プライバシーポリシー"
foot_b_3_url: "/ja/puraibashi/"
foot_c_title: "サポート"
foot_c_1_label: "お問い合わせ"
foot_c_1_url: "/ja/otoiawase/"
foot_d_title: "フォロー"
foot_d_1_label: "YouTube"
foot_d_1_url: "https://www.youtube.com/@AkandeAI"
foot_d_2_label: "X (Twitter)"
foot_d_2_url: "https://twitter.com/AkandeAI"
headline: "CSS の余白スケール"
---

1 つの余白スケールでレイアウトに一貫したリズムを与えます。Skeletonic はマージン、パディング、ギャップに同じ段階を使うため、小さなコントロールにも大きなセクションにも同じ値の組み合わせを使えます。

<hr class="hr-text" data-content="スケール">

## 5 つの段階

| クラス | 値 | トークン | 用途 |
|---|---:|---|---|
| `xs` | 約 0.38&nbsp;rem | `var(--gr-small)rem` | ピル型アイコン、バッジの内側、非常に密な要素の集まり |
| `sm` | 約 0.62&nbsp;rem | `var(--gr-large)rem` | インラインフォームのギャップ、ボタングループの間隔 |
| `md` | 1.62&nbsp;rem | `var(--gr-fsb)rem` | 本文やカードのデフォルトのパディング |
| `lg` | 約 2.62&nbsp;rem | `calc(var(--gr-fsb) × Φ)` | セクションの余白 |
| `xl` | 約 4.24&nbsp;rem | `calc(var(--gr-fsb) × Φ²)` | ヒーローやランドマークの間隔 |

値は **`rem` 単位**で出力されるため、ユーザーのルートのフォントサイズに合わせて拡大縮小します。アクセシビリティや、文字サイズを正確に調整するのに適しています。

<hr class="hr-text" data-content="見本">

## 段階の見本

<style>
  .spacing-row{
    display:flex;
    align-items:center;
    gap:1rem;
    margin:.25rem 0;
    font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
    font-size:.875rem;
  }
  .spacing-row code{
    flex: 0 0 7.5rem;
    text-align:right;
  }
  .spacing-bar{
    background: oklch(0.55 0.2 250);
    height: 1rem;
    border-radius: 2px;
  }
  .spacing-bar-1 { inline-size: 0.38rem; }
  .spacing-bar-2 { inline-size: 0.62rem; }
  .spacing-bar-3 { inline-size: 1.62rem; }
  .spacing-bar-4 { inline-size: 2.62rem; }
  .spacing-bar-5 { inline-size: 4.24rem; }
</style>

<div class="spacing-row"><code>.padding-xs</code><div class="spacing-bar spacing-bar-1"></div></div>
<div class="spacing-row"><code>.padding-sm</code><div class="spacing-bar spacing-bar-2"></div></div>
<div class="spacing-row"><code>.padding-md</code><div class="spacing-bar spacing-bar-3"></div></div>
<div class="spacing-row"><code>.padding-lg</code><div class="spacing-bar spacing-bar-4"></div></div>
<div class="spacing-row"><code>.padding-xl</code><div class="spacing-bar spacing-bar-5"></div></div>

<hr class="hr-text" data-content="フォーム">

## 利用できるクラスの形式

各段階（`xs` / `sm` / `md` / `lg` / `xl`）について、ライブラリは次を出力します：

```text
.padding-{size}            .margin-{size}
.padding-top-{size}        .margin-top-{size}
.padding-bottom-{size}     .margin-bottom-{size}

.padding-start-{size}      .margin-start-{size}     ← logical, RTL-aware
.padding-end-{size}        .margin-end-{size}       ← logical, RTL-aware
                           .margin-auto             ← centring helper
```

論理形式（`-start` / `-end`）は `padding-inline-start` / `padding-inline-end`（または `margin-inline-*`）にコンパイルされるため、`<html dir="rtl">` で自動的に反転します。T シャツサイズと組み合わせると `padding-start-md`、`margin-end-lg` などになります。

> **v1.x → v2.0 の移行。**数値のスケール（`.padding-0` から `.padding-11`、パーセント基準）は、この rem 基準の 5 段階のスケールに置き換わりました。新しい仕組みはより小さく、予測しやすく、理解しやすくなっています。移行の完全な一覧は[変更履歴](/ja/henkou-rireki/)をご覧ください。

[ユーティリティクラスを見る →](/ja/utilities/) · [デザイントークン →](/ja/tokens/)
