---
title: "CSS デザイントークンとカスタムプロパティ | Skeletonic"
description: "CSS カスタムプロパティで Skeletonic CSS の色、タイポグラフィ、余白、フォーカススタイルをカスタマイズし、変更を 1 つのセクションだけに限定する方法を紹介します。グレースケールや文字サイズのスケールも一覧できます。"
layout: page
permalink: https://skeletonic.com/ja/tokens/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css カスタムプロパティ、デザイントークン、テーマ、ダークモード、css 変数、テーマの変更"
language: "ja"
schema_type: "TechArticle"
translation_key: "/tokens/"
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
software_version: "0.0.16"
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
headline: "CSS デザイントークンとカスタムプロパティ"
---

CSS でテーマを変えられます。Skeletonic はデザイントークンをカスタムプロパティとして公開しています。ページ全体なら `:root` に、サイトの一部だけなら個々のセクションに設定します。

```css
.my-section {
  --cl-primary: oklch(0.55 0.20 280);   /* purple */
  --gr-h1: 3.6rem;
}
```

カスケードを通じてこれらのトークンを解決するコンポーネントは、すべて自動的に上書きを反映します。

> **v2.0 から OKLCH。**ブランド、ステータス、グレーのトークンはすべて [oklch()](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch) で定義されています。知覚的に均一なコントラスト、ネイティブな広色域（P3）への対応、`prefers-color-scheme: dark` でも同じように振る舞う 1 つの色空間が得られます。

<hr class="hr-text" data-content="ブランド">

## ブランドとステータスの色

スウォッチをクリックするとトークン名をコピーします。カーソルを合わせると、現在のパレットと配色で解決された実際の値を確認できます。

<style>
  .token-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(11rem, 1fr));
    gap: .75rem;
    margin: 1rem 0 1.5rem;
    padding: 0;
    list-style: none;
  }
  .prose .token-grid > li { margin: 0; }
  .token-grid .token-card {
    display: grid;
    grid-template-columns: 1fr;
    justify-content: stretch;
    align-content: start;
    align-items: start;
    gap: .375rem;
    inline-size: 100%;
    min-block-size: 0;
    padding: .875rem;
    border: 1px solid var(--line-soft);
    border-radius: .625rem;
    background: var(--surface);
    color: var(--ink);
    font: inherit;
    line-height: 1.3;
    text-align: start;
    cursor: pointer;
  }
  .token-grid .token-card:hover { border-color: color-mix(in oklch, var(--swatch) 65%, var(--line-soft)); }
  .token-swatch {
    block-size: 3rem;
    border: 1px solid color-mix(in oklch, var(--swatch) 40%, transparent);
    border-radius: .375rem;
    background: var(--swatch);
  }
  .token-name { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: .8125rem; font-weight: 600; overflow-wrap: anywhere; }
  .token-use { color: var(--ink-muted); font-size: .75rem; line-height: 1.4; }
  .token-card[data-token="--cl-primary"] { --swatch: var(--cl-primary); }
  .token-card[data-token="--cl-secondary"] { --swatch: var(--cl-secondary); }
  .token-card[data-token="--cl-success"] { --swatch: var(--cl-success); }
  .token-card[data-token="--cl-info"] { --swatch: var(--cl-info); }
  .token-card[data-token="--cl-warning"] { --swatch: var(--cl-warning); }
  .token-card[data-token="--cl-danger"] { --swatch: var(--cl-danger); }
  .token-card[data-token="--cl-grey-300"] { --swatch: var(--cl-grey-300); }
  .token-card[data-token="--cl-grey-700"] { --swatch: var(--cl-grey-700); }
</style>
<ul class="token-grid" data-token-grid>
  <li><button type="button" class="token-card" data-token="--cl-primary" aria-label="--cl-primary をコピー"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-primary</span><span class="token-use">プライマリボタン、バッジ、リンク</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-secondary" aria-label="--cl-secondary をコピー"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-secondary</span><span class="token-use">セカンダリボタン、コードのアクセント</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-success" aria-label="--cl-success をコピー"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-success</span><span class="token-use">成功のアラート、<code>code.success</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-info" aria-label="--cl-info をコピー"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-info</span><span class="token-use">情報のアラート、<code>.alert-info</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-warning" aria-label="--cl-warning をコピー"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-warning</span><span class="token-use">警告のアラート、<code>code.warning</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-danger" aria-label="--cl-danger をコピー"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-danger</span><span class="token-use">エラーのアラート、<code>.input-error</code></span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-300" aria-label="--cl-grey-300 をコピー"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-300</span><span class="token-use">枠線、区切り線</span></button></li>
  <li><button type="button" class="token-card" data-token="--cl-grey-700" aria-label="--cl-grey-700 をコピー"><span class="token-swatch" aria-hidden="true"></span><span class="token-name">--cl-grey-700</span><span class="token-use">明るい背景の上の文字</span></button></li>
</ul>

各色には、色付きの面に使う背景トークン（`--bg-primary`、`--bg-secondary`、…）が対になっています。

## 背景面と文字

| トークン | ライトのデフォルト | ダークのデフォルト |
|---|---|---|
| `--background-color` | `#ffffff` | `#0d0d10` |
| `--foreground-color` | `#000000` | `#f5f5f7` |
| `--focus-ring-color` | `var(--link-color, #007aff)` | `var(--link-color, #4ea1ff)` |

`@media (prefers-color-scheme: dark)` の中では自動的にダークの値が適用されます。`color-scheme: light dark` を `:root` で宣言しているため、ネイティブのフォームコントロールやスクロールバーも切り替わります。

## グレースケール（10 段階）

`--cl-grey-100` … `--cl-grey-1000`：枠線、影、ニュートラルな背景に使う単一色相の段階。

## リンクの色

| トークン | デフォルト | 適用される状態 |
|---|---|---|
| `--link-color` | ブランドの青 | デフォルトのリンク色 |
| `--link-color-active` | 赤 | `:active` （状態） |
| `--link-color-focus` | 赤 | `:focus-visible` （リングの基調色） |
| `--link-color-hover` | 赤 | `:hover` （状態） |
| `--link-color-visited` | 紫 | `:visited` |

<hr class="hr-text" data-content="タイポグラフィ">

## 文字サイズのスケール

| トークン | デフォルト | 備考 |
|---|---|---|
| `--gr-fsb` | `1.62rem` | 本文（大） |
| `--gr-fsl` | `2.01rem` | 本文（特大） |
| `--gr-fsm` | `1.62rem` | 本文（中） |
| `--gr-fss` | `1.23rem` | 本文（小） |

## 見出しのスケール（`<h1>`–`<h6>` が使用）

v2.0.0 で実際に見出しのサイズを決めているトークンです。タイポグラフィのテーマを変えるには、任意の祖先要素で設定します。

| トークン | デフォルト |
|---|---|
| `--gr-h1` | `4.2rem` |
| `--gr-h2` | `3.3rem` |
| `--gr-h3` | `2.6rem` |
| `--gr-h4` | `2.0rem` |
| `--gr-h5` | `1.6rem` |
| `--gr-h6` | `1.3rem` |

デフォルトのスケールは比率 1.27（短三度）です。Φⁿ の純粋さではなく、どのサイズでも見た目のリズムが整うことを重視して選んでいます。

## 行の高さ

本文と見出しの行の高さのトークンです。上のサイズのトークンと組み合わせて使います：

`--gr-lh`, `--gr-lhl`, `--gr-lhm`, `--gr-lhs`, `--gr-lh-h1`, `--gr-lh-h2`, `--gr-lh-h3`, `--gr-lh-h4`, `--gr-lh-h5`, `--gr-lh-h6`.

<hr class="hr-text" data-content="定数">

## 黄金比の定数

余白スケール、角丸のユーティリティ、そして「自然な」比率が必要なあらゆる場面で使います。

| トークン | 値 | 用途 |
|---|---|---|
| `--gr` | `1.62` | Φ（黄金比） |
| `--gr-large` | `0.62` | 1/Φ |
| `--gr-medium` | `0.50` | `gr-small` と `gr-large` の中間 |
| `--gr-small` | `0.38` | 1 − 1/Φ |

[コンポーネントを読む →](/ja/konponentsu/) · [ユーティリティクラスを見る →](/ja/utilities/) · [余白の段階 →](/ja/spacing/)
