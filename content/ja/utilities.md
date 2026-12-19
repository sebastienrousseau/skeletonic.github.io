---
title: "CSS ユーティリティクラス | Skeletonic"
description: "レイアウト、Flexbox、余白、配置、表示のための Skeletonic CSS ユーティリティクラスと属性セレクタを、実用的な HTML の例とともに紹介します。サイズ、角丸、物理と論理の余白のクラスも確認できます。"
layout: page
permalink: https://skeletonic.com/ja/utilities/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css ユーティリティ、属性セレクタ、html データ属性、flex ユーティリティ、テキストユーティリティ、css クラスと属性"
language: "ja"
schema_type: "TechArticle"
translation_key: "/utilities/"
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
headline: "CSS ユーティリティクラス"
---

要素のレイアウトを細かく調整したいときはユーティリティを使います。Skeletonic では、多くの一般的なユーティリティにクラス形式と属性形式の両方があります。下のリファレンスで、各ユーティリティがどちらの形式に対応しているかを確認できます。

```html
<div class="center flex justify-center">…</div>
<div center flex justify-center>…</div>
```

どちらのセレクタも同じ Stylus のソースから生成され、同じ CSS ルールになります。チームが読みやすい方を選んでください。属性形式は、手書きの HTML や AI が生成したマークアップで特に便利です。余分な `class=" "` の引用符が見た目のノイズになるからです。

<hr class="hr-text" data-content="レイアウト">

## レイアウト

| クラス | 属性 | 効果 |
|---|---|---|
| `.centered` | `[centered]` | 固定位置で中央に配置（50%, 50%） |
| `.center` | `[center]` | Flex の縦並び、アイテムとコンテンツを中央揃え |
| `.left` | `[left]` | Flex の縦並び、アイテムとコンテンツを flex-start に揃える |
| `.right` | `[right]` | Flex の縦並び、アイテムとコンテンツを flex-end に揃える |

## Flexbox

| クラス | 属性 | 効果 |
|---|---|---|
| `.flex` | `[flex]` | `display: flex` |
| `.justify-start` | `[justify-start]` | `justify-content: flex-start` |
| `.justify-center` | `[justify-center]` | `justify-content: center` |
| `.justify-end` | `[justify-end]` | `justify-content: flex-end` |
| `.align-start` | `[align-start]` | `align-items: flex-start` |
| `.align-center` | `[align-center]` | `align-items: center` |
| `.align-end` | `[align-end]` | `align-items: flex-end` |
| `.direction-vertical` | `[direction-vertical]` | `flex-direction: column` |
| `.direction-horizontal` | `[direction-horizontal]` | `flex-direction: row` |

## テキストの揃えと大文字小文字

| クラス | 属性 | 効果 |
|---|---|---|
| `.text-start`, `.text-left` | – | `text-align: start` （RTL 対応） |
| `.text-center` | – | `text-align: center` |
| `.text-end`, `.text-right` | – | `text-align: end` （RTL 対応） |
| `.text-uppercase`, `.uppercase` | `[uppercase]` | `text-transform: uppercase` |
| `.text-lowercase`, `.lowercase` | `[lowercase]` | `text-transform: lowercase` |
| `.capitalized` | `[capitalized]` | `text-transform: capitalize` |
| `.italic` | `[italic]` | `font-style: italic` |

## サイズ

| クラス | 属性 | 効果 |
|---|---|---|
| `.size-full-width` | – | `width: 100%` |
| `.size-full-height` | – | `min-height: 100vh` |
| `.size-full` | – | 両方：ビューポート全体 |

## ボックスのリセット

| クラス | 属性 | 効果 |
|---|---|---|
| `.nomargin` | `[nomargin]` | `margin: 0` |
| `.nopadding` | `[nopadding]` | `padding: 0` |

## 角丸

すべての値に黄金比の定数（`var(--gr) ≈ 1.62rem`）を使います。

| クラス | 属性 | 効果 |
|---|---|---|
| `.radius` | `[radius]` | 4 つの角すべて |
| `.radius-top` | `[radius-top]` | 上の 2 つの角のみ |
| `.radius-bottom` | `[radius-bottom]` | 下の 2 つの角のみ |

## 表示

| クラス | 属性 | 効果 |
|---|---|---|
| `.hidden` | `[hidden]` | `display: none` （ネイティブの HTML の `hidden` 属性にも一致） |

## 余白：物理と論理

余白ユーティリティは黄金比の 5 段階のスケール（`xs`、`sm`、`md`、`lg`、`xl`）に従います。各段階の正確な値は[余白の段階](/ja/spacing/)をご覧ください。論理形式の余白（`-start`、`-end`）は `<html dir="rtl">` で自動的に反転します。

```text
.padding-{size}            .margin-{size}
.padding-top-{size}        .margin-top-{size}
.padding-bottom-{size}     .margin-bottom-{size}

.padding-start-{size}      .margin-start-{size}     ← logical (RTL-aware)
.padding-end-{size}        .margin-end-{size}       ← logical (RTL-aware)
                           .margin-auto             ← centring helper
```

ここで `{size}` は `xs` / `sm` / `md` / `lg` / `xl` のいずれかです。つまり `.padding-start-md` は `padding-inline-start: 1.62rem` を生成し、コンテナの書字方向が RTL のときは自動的に `padding-inline-end` に反転します。

## グループ / clearfix

| クラス | 効果 |
|---|---|
| `.group` | `::after` の clearfix 擬似要素を追加します |

<hr class="hr-text" data-content="なぜ両方？">

## なぜクラス**と**属性セレクタの両方があるのか

理由は 3 つあります：

1. **書きやすさと読みやすさ。**`<div center flex>` は `<div class="center flex">` より短く、一目で読み取れます。ユーティリティを多用するページでは、属性形式を使うことで `class` をセマンティックな状態クラスのために空けておけます。
2. **AI が生成する HTML。**LLM は長い `class=" "` のリストよりも属性の方を確実に出力します。属性はタイプミスに強いのです。
3. **実行時のオーバーヘッドなし。**どちらの形式も同じ CSS ルールの同じセレクタにコンパイルされます。JavaScript もプリプロセッサの切り替えも不要です。どちらか、あるいは両方を選び、自由に組み合わせられます。

属性セレクタは正しい HTML です。HTML5 の*カスタムデータ属性*にあたり、正しく表示され、`outerHTML` もそのまま通り、バリデータも警告を出しません。

[デザイントークンを見る →](/ja/tokens/) · [余白の段階 →](/ja/spacing/) · [カスケードレイヤー →](/ja/cascade-layers/)
