---
title: "Skeletonic CSS のインストール | CDN、npm、 Stylus"
description: "Skeletonic CSS を CDN または npm からインストールします。軽量なコアから始め、UI コンポーネントを追加し、Stylus のソースのインポートやカスタマイズの方法を学びます。CLI でスタータープロジェクトも作れます。"
layout: page
permalink: https://skeletonic.com/ja/hajimeni/
date: 2026-04-08
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic のインストール、stylus のセットアップ、css cdn、はじめに"
language: ja
schema_type: "TechArticle"
translation_key: "/getting-started/"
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
nav_4_label: "テンプレート"
nav_4_url: "/templates/"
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
headline: "Skeletonic CSS のインストール"
---

シンプルな CSS の土台として [Skeletonic Starter](/css/skeletonic-starter.min.css) をダウンロードしてください。gzip で 1 kB 未満のスタイルシートに、流動的なタイポグラフィ、レスポンシブレイアウト、基本的なコントロールが含まれています。完全な Core バンドルや UI バンドルをインストールする場合は、下の手順に従ってください。

## バンドルを選ぶ

リセット、流動的なタイポグラフィ、レスポンシブレイアウトが必要なら Core から始めます。スタイル付きのコントロールやコンポーネントが必要になったら UI スタイルシートを追加します。素の HTML なら CDN のリンクを使い、ローカルのスタイルシートや Stylus のソースを使いたい場合は npm からインストールします。

## 0. CLI でスタータープロジェクトを作る

1 つのコマンドで、動作する HTML ページと Stylus のエントリを生成します：

```bash
npx @sebastienrousseau/skeletonic-stylus@0.0.17 init
```

カレントディレクトリに `styles/index.styl` と動作する `index.html` の雛形を生成します。どちらも CDN のバンドルを参照しています。`index.html` を開けば、すぐに使い始められます。

```bash
# Add a single component's source to your project tree:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 add card

# List everything available:
npx @sebastienrousseau/skeletonic-stylus@0.0.17 list
```

## 1. ダウンロードとインストール

Skeletonic は **pnpm**、**npm**、**yarn** でインストールするか、CDN から直接読み込めます。必要なら配布ファイルを自分でホストすることもできます。

### パッケージマネージャーから（推奨）

```bash
# pnpm
pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17

# npm
npm install @sebastienrousseau/skeletonic-stylus@0.0.17

# yarn
yarn add @sebastienrousseau/skeletonic-stylus@0.0.17
```

### CDN から

コンパイル済みの CSS だけが必要なら、次のいずれかを `<head>` に置きます：

```html
<!-- jsDelivr -->
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css"
  integrity="sha384-+dBUSaihV0pzRzon3KXWX1sRPmtUk2A6yqv7uuNCIwAr8bo/q4yh71BuAgo4ix/n"
  crossorigin="anonymous">

<!-- unpkg -->
<link
  rel="stylesheet"
  href="https://unpkg.com/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css"
  integrity="sha384-+dBUSaihV0pzRzon3KXWX1sRPmtUk2A6yqv7uuNCIwAr8bo/q4yh71BuAgo4ix/n"
  crossorigin="anonymous">
```

integrity の値は、両方の CDN で固定している 0.0.17 のコアスタイルシートに対応します。パッケージのバージョンを変えるときは更新してください。

### その他の CDN

| CDN | URL | HTTPS | ファイル結合 |
|---|---|---|---|
| **jsDelivr** | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | はい | はい |
| **unpkg** | `https://unpkg.com/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css` | はい | いいえ |

### GitHub のリリースをダウンロード

[GitHub リリース v0.0.17][release] に添付された npm の tarball をダウンロードします。このガイドで使っているパッケージバージョンの、コンパイル済み CSS と Stylus のソースが含まれています。

[release]: https://github.com/sebastienrousseau/skeletonic-stylus/releases/tag/v0.0.17

### GitHub のリポジトリをクローン

メインのリポジトリをクローンすると、ビルドスクリプトを含むすべてのソースファイルが手に入ります：

```bash
git clone https://github.com/sebastienrousseau/skeletonic-stylus.git
cd skeletonic-stylus
pnpm install
pnpm run build
```

> **ヒント：**コミットには署名してください。このプロジェクトは CI で署名付きコミットを必須にしています。`git commit -S -m "..."` を使います（または git のグローバル設定で `commit.gpgsign = true` を設定します）。

## 2. コンパイル済みの CSS を使う

npm パッケージには、`css/` の下にビルド済みのバンドルが入っています。

| ファイル | 用途 | 非圧縮 / gzip / Brotli |
| --- | --- | --- |
| `core/skeletonic.min.css` | リセット、トークン、レイアウトのプリミティブ | 7.36 KiB / 2.44 KiB / 2.06 KiB |
| `core/skeletonic-ui.min.css` | スタイル付きのコントロール、コンポーネント、ユーティリティ | 97.54 KiB / 16.47 KiB / 14.28 KiB |
| `animations/skeletonic-animations.min.css` | 動きの軽減に対応したキーフレーム | 225.47 KiB / 7.86 KiB / 4.09 KiB |

フォントとパレットのバンドルも `css/` にあります。

## 3. 使い方 Stylus

ライブラリと Stylus をインストールし、パッケージの Stylus エントリポイントをプロジェクトのスタイルシートでインポートします。

```sh
npm install -D stylus
```

```stylus
// styles/main.styl
@import '@sebastienrousseau/skeletonic-stylus/stylus/skeletonic'
@import '@sebastienrousseau/skeletonic-stylus/stylus/skeletonic-ui'
```

```sh
npx stylus -I node_modules styles/main.styl
```

## 4. ブランドカラーを上書きする

Skeletonic はデザイントークンを **CSS カスタムプロパティ**として公開しているので、Stylus を再コンパイルせずにテーマを変えられます：

```css
:root {
  --cl-primary:   oklch(0.55 0.2 250);
  --cl-secondary: oklch(0.45 0.15 200);
  --cl-tertiary:  #757c8a;
}
```

これだけです。プライマリカラーを使うすべてのコンポーネントがこの設定に従います。

## 5. インストールを確認する

簡単な動作確認：

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <link rel="stylesheet"
          href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic.min.css">
    <link rel="stylesheet"
          href="https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@0.0.17/css/core/skeletonic-ui.min.css">
  </head>
  <body class="container">
    <h1>It works.</h1>
    <button type="button">Hello, world</button>
  </body>
</html>
```

HTML をブラウザで開きます。見出しはビューポートに合わせて大きさが変わり、ボタンには UI スタイルシートのスタイルが付きます。

## 6. 同梱物

パッケージには Stylus のソース、コンパイル済みのスタイルシート、CLI、CycloneDX の SBOM が含まれています。

```text
@sebastienrousseau/skeletonic-stylus@0.0.17
├── css/
│   ├── core/
│   ├── animations/
│   ├── components/
│   ├── fonts/
│   ├── hebrew-fonts/
│   └── palettes/
├── scripts/cli.mjs
├── stylus/
├── README.md
├── package.json
└── sbom.json
```

## よくある質問

**Skeletonic はどうやってインストールしますか？**`pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17` を実行します。またはコンパイル済みの CSS を CDN から直接読み込みます。ビルド工程は不要です。

**JavaScript は必要ですか？**いいえ。コアスタイルシートは純粋な CSS で、実行時のオーバーヘッドはありません。コンポーネントは JS を 1 行も書かずに動作します。

**WCAG 2.2 に対応していますか？**Skeletonic には、見えるフォーカススタイル、動きの軽減への対応、ライトとダークのパレットが含まれます。

**gzip でどのくらいの大きさですか？**Skeletonic Starter は gzip で 1 kB 未満です。0.0.17 のコアは gzip で 2.44 KiB、UI スタイルシートを読み込むとさらに 16.47 KiB 増えます。

**ライセンスは何ですか？**MIT と Apache 2.0 のデュアルライセンスで、プロジェクトに合う方を選べます。商用でも個人でも無料です。

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Skeletonic はどうやってインストールしますか？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "pnpm add @sebastienrousseau/skeletonic-stylus@0.0.17 を実行します。またはコンパイル済みの CSS を CDN から直接読み込みます。ビルド工程は不要です。"
      }
    },
    {
      "@type": "Question",
      "name": "Skeletonic に JavaScript は必要ですか？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "いいえ。コアスタイルシートは純粋な CSS で、実行時のオーバーヘッドはありません。コンポーネントは JavaScript を 1 行も書かずに動作します。"
      }
    },
    {
      "@type": "Question",
      "name": "Skeletonic は WCAG 2.2 に対応していますか？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic には、見えるフォーカススタイル、動きの軽減への対応、ライトとダークのパレットが含まれます。"
      }
    },
    {
      "@type": "Question",
      "name": "Skeletonic は gzip でどのくらいの大きさですか？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Skeletonic Starter は gzip で 1 kB 未満です。0.0.17 のコアは gzip で 2.44 KiB、UI スタイルシートを読み込むとさらに 16.47 KiB 増えます。"
      }
    },
    {
      "@type": "Question",
      "name": "Skeletonic のライセンスは何ですか？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "MIT と Apache 2.0 のデュアルライセンスで、プロジェクトに合う方を選べます。商用でも個人でも無料です。"
      }
    }
  ]
}
</script>

[コンポーネントを見る →](/ja/konponentsu/)
