---
title: "Skeletonic CSS の変更履歴とリリースノート"
description: "Skeletonic CSS のリリースノートで、新機能、修正、スタイルシートの変更点を確認できます。アップグレード前に変更内容をご確認ください。最新版から過去のリリースまで、バージョンごとに日付の新しい順でまとめています。"
layout: page
permalink: https://skeletonic.com/ja/henkou-rireki/
date: 2026-05-03
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "skeletonic 変更履歴、リリースノート、v2.0.0、oklch、css grid、コンテナクエリ、view transitions、semver"
language: ja
schema_type: "TechArticle"
translation_key: "/changelog/"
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
headline: "Skeletonic CSS リリースノート"
---

## skeletonic.com – 2026-05 サイトリニューアル

ライブラリ v2.0.0 と同時に公開されたドキュメントサイトの更新です。ライブラリのバンドルには含まれず、このサイト自体の変更点をまとめたものです。

- **28 のロケール。**英語と 27 の翻訳（ar、bn、cs、de、es、fil、fr、ha、he、hi、id、it、ja、ko、nl、pl、pt-br、ro、ru、sv、th、tr、uk、vi、yo、zh-hans、zh-hant）。フッターにロケール切り替えがあり、選択が保存されていなければ、各ページが `Accept-Language` からユーザーの希望言語を判定します。
- **サービスワーカー。**静的アセットはキャッシュ優先、HTML はネットワーク優先（タイムアウト 3 秒）で、ネットワークに届かないときはローカライズされた `/<locale>/offline/` ページを表示します。
- **ヒーローのロゴ。**プログレッシブエンハンスメントによるブランドマークです。`<h1>` のテキストは DOM に残る（text-indent: -9999px）ため、スクリーンリーダー、検索エンジン、リーダーモード、CSS 無効の訪問者もページタイトルを取得できます。見た目は CSS で CDN 配信の SVG に置き換えます。
- **遅延読み込みの検索。**`/js/search-data.json`（約 51 kB 非圧縮 / 約 10 kB gzip）は、⌘K で最初に開いたときだけ取得されます。モジュールレベルの Promise がレスポンスをキャッシュするため、2 回目以降はネットワーク通信が発生しません。
- **CI ゲート。**`node scripts/verify-site.mjs` は CI と同じチェックをローカルで実行します：ドキュメントのビルドの有無、アセットの 200 応答、ライト + ダークでの axe-core、ロケールごとの `<html lang>`、サービスワーカーの登録、コンソールエラーなし、主要ページすべてでモバイル Lighthouse 100×4。
- **ダークモードのコントラスト確認。**すべてのコンポーネントを `light-dark()` で確認し、両方の配色で axe-core により検証しました。10 ページ × 2 配色で WCAG 2.2 違反はゼロです。

---

## v2.0.0 – 2026-05（最新）

「2026 Baseline」のメジャーリリースです。2024〜2026 年の Baseline で登場したモダンな CSS 機能をすべて、ライブラリの土台に取り込みました。利用者がすでに使っていたクラス名は維持し、その下のトークン、レイアウトのプリミティブ、モーションユーティリティは根本から新しくなっています。

### モダンなカラーシステム – OKLCH

- ブランド、ステータス、グレー、キーワードのすべてのカラートークンが `hsl()` から `oklch()` に移行します。`$grey-100` から `$grey-1000` まで知覚的に均一な段階、対応ディスプレイでのネイティブな広色域（P3）、どの濃さでも一貫したコントラストを実現します。
- サーフェスのトークン（`--background-color`、`--foreground-color`）と `prefers-color-scheme: dark` の上書きも OKLCH のため、ダークモードでライトとダークの間の彩度のずれがなくなりました。

### ネイティブの CSS カスケードレイヤー

- `skeletonic.styl` は、レイヤーの順序を冒頭で宣言するようになりました：

  ```css
  @layer skeletonic.base, skeletonic.layout,
         skeletonic.elements, skeletonic.components;
  ```

  各サブツリーは対応する `@layer` の中でインポートされます。レイヤーなしの上書きをプロジェクトのどこに置いても常に優先されます。詳細度の争いも `!important` も不要です。

### ネイティブ CSS Grid – `.grid`、`.grid-cols-N`、 `.col-span-N`

- 従来の `.flex-1`…`.flex-12` の Flexbox グリッドは、モダンな CSS Grid システムに置き換わりました：

  ```html
  <section class="grid grid-cols-3">
    <article class="card">…</article>
    <article class="card">…</article>
    <article class="card col-span-2">spans two cells</article>
  </section>
  ```

  `.grid` は `display: grid; gap: var(--gr-fsb)` を設定し、`.grid-cols-N` は `grid-template-columns: repeat(N, minmax(0, 1fr))` を生成し、`.col-span-N` は単に `grid-column: span N` です。CSS は少なく、レイアウトの表現力は高く、マージンの相殺による癖もありません。

### コンテナクエリ対応： `.card`

- `components/card.styl` は `container-type: inline-size` を設定します。カード内部のレイアウトはビューポートではなく**カード自身の幅**に反応するため、サイドバーにあって幅が狭いカードは、広いページでも自分で並びを変えます。
- 親要素に応じたスタイル（例：リンクを含む `.alert`）のための `:has()` と組み合わせて、ライブラリは 2026 Baseline の水準になりました。

### モダンなモーションユーティリティ

- `src/stylus/utilities/animations.styl` で導入されたもの：
  - **View Transitions API** のユーティリティ：`.view-transition-name-root`、`-header`、`-main`、`-footer`、`-article`、`-section`。SPA 風のページ遷移の前後にそれぞれ指定すると、ブラウザが名前付きの要素をネイティブにクロスフェードまたはモーフィングします。
  - **スクロール駆動アニメーション**のプリミティブ：`.scroll-timeline` と `.animate-on-scroll` がネイティブの `scroll-timeline-name` / `animation-timeline: view()` API に接続します。
- すべてネイティブで GPU アクセラレーション対応、JavaScript ランタイムは不要です。

### バンドル &amp; 品質ゲート

- コンパイル済みバンドル：**38.8&nbsp;KB 非圧縮 / 7.7&nbsp;KB gzip / 6.7&nbsp;KB brotli**。CI の上限 48 / 10 / 8&nbsp;KB を下回っています。
- axe-core ゲートは合格：デモページで WCAG&nbsp;2.2 違反はゼロです。
- CycloneDX SBOM を更新し、npm の公開ワークフローが v2.0.0 の tarball に署名して provenance を付与します。

### 移行メモ（v1.1.7 → v2.0.0）

- **カラートークン。**名前は変わりません（`--cl-primary`、`--bg-success`、`$grey-500` など）が、解決される値は OKLCH になります。見た目は v1.1.7 に近いものの、ピクセル単位では一致しません。デザインシステムのスクリーンショットを確認してください。
- **グリッドシステム。**`.flex-1`…`.flex-12` は削除されました。`<div class="grid grid-cols-{N}"><div class="col-span-{M}">…` に置き換えてください。新しい構文は [/components/#grid](/ja/konponentsu/#grid) を参照してください。
- **余白ユーティリティ。**12 段階のパーセント基準のスケール（`.padding-0`…`.padding-11`、`.margin-0`…`.margin-11`）は、rem 基準の 5 段階の T シャツサイズのスケールに置き換わりました：`xs` / `sm` / `md` / `lg` / `xl`。つまり `.padding-3` → `.padding-md`（1.62 rem）、`.margin-bottom-5` → `.margin-bottom-lg`（約 2.62 rem）です。5 段階で同じ見た目の範囲をより分かりやすくカバーし、コンパイル後の CSS を約 4 KB 削減します。全段階は [/spacing/](/ja/spacing/) をご覧ください。
- **カスケードレイヤー。**Skeletonic に勝つための `!important` による上書きがあれば、ほぼ確実に削除できます。

[GitHub のすべてのリリース ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases)

<hr class="hr-text" data-content="履歴">

## v1.1.7 – 2026-04

「リリース準備」の総点検：アクセシビリティ、サプライチェーン、リポジトリの整備。

### アクセシビリティ（WCAG 2.2）&amp; 国際化
- **論理プロパティによる RTL**：`margin-`、`padding-`、`border-`、`float`、`text-align`、および絶対配置の方向に関する宣言はすべて論理プロパティ（`margin-inline-*`、`inset-inline-*`、`text-align: start/end`、`float: inline-start/end`）になりました。`<html dir="rtl">` を設定するとインライン軸が反転します。
- **`--gr-h1`…`--gr-h6` の見出しトークンが実際に使われるようになりました。**以前は `<h1>`-`<h6>` のルールが別の手作業のスケールを使い、エクスポートされたトークンは使えない Φⁿ の値（h1 ≈ 29 rem）を持っていました。
- ボタン／バッジ／リンクの白い文字に対して AA のコントラストを満たすよう、**`$primary` / `$secondary` を暗く調整**。
- すべてのインタラクティブ要素に **focus-visible** のリングを追加。
- アニメーションモジュールを **`@media (prefers-reduced-motion)`** で囲むラッパーを追加。
- **`prefers-color-scheme: dark`** によるトークンの切り替えを追加。

### ビルド &amp; サプライチェーン
- npm の tarball の一部として **CycloneDX SBOM** を生成。
- CI で **`size-limit` の予算**を強制。
- **CVE-2023-44270**（postcss の改行文字）を `pnpm.overrides` で修正。

## 過去のリリース

- **v1.1.6** – 内部の整理、依存関係の更新。
- **v1.1.5** – Material パレットを追加。
- **v1.1.0** – Tachyons パレット + グリッドのリファクタリング。
- **v1.0.5** – WCAG 2.2 対応の総点検前の、最後の「レガシー」リリース。
- **v1.0.0** – 最初の公開リリース（2018 年）。

コミットごとの履歴は [GitHub の Releases ページ ↗](https://github.com/sebastienrousseau/skeletonic-stylus/releases) をご覧ください。
