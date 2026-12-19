---
title: "CSS バンドルサイズのベンチマーク | Skeletonic"
description: "日付入りの CSS フレームワークのベンチマークで、ミニファイ、gzip、Brotli のバンドルサイズを比較し、CDN のファイルから測定を再現します。計測した内容、数値を正しく読むための注意点、30 秒で再現する手順も説明します。"
layout: page
permalink: https://skeletonic.com/ja/benchmarks/
date: 2026-04-30
author: Sebastien Rousseau
theme_color: "#315777"
keywords: "css フレームワーク サイズ、brotli ベンチマーク、tailwind v4 サイズ、pico css サイズ、bulma サイズ、bootstrap サイズ、skeletonic stylus サイズ"
language: "ja"
schema_type: "TechArticle"
translation_key: "/benchmarks/"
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
headline: "CSS バンドルサイズのベンチマーク"
---

<style>
  .calc-row { display: flex; flex-wrap: wrap; align-items: center; gap: 1.5rem; }
  .calc-field { flex: 1; min-inline-size: 200px; }
  .calc-label { display: block; margin-block-end: .5rem; font-weight: 600; }
  .calc-input { inline-size: 100%; padding: .5rem; border: 1px solid var(--line-soft); border-radius: .375rem; background: var(--surface); color: var(--ink); }
</style>

バンドルサイズは、何を読み込むかで決まります。このベンチマークは、2026 年 4 月 30 日時点で選んだ CDN バンドルのミニファイ、gzip、Brotli のサイズを記録したものです。下のコマンドで、リリース予定のバージョンについて測定を繰り返せます。現在の Skeletonic のコアと UI のサイズは[インストールガイド](/ja/hajimeni/)をご覧ください。

<hr class="hr-text" data-content="計算ツール">

## Skeletonic Starter を測定する

[Starter スタイルシートそのものをダウンロード](/css/skeletonic-starter.min.css)します。保存したフォルダでこのコマンドを実行してください。gzip のレベル 9 で圧縮した後のバイト数を数え、gzip ヘッダーからファイル名とタイムスタンプを除きます。

```sh
gzip -n -9 -c skeletonic-starter.min.css | wc -c
```

この結果は Starter スタイルシートの計測値です。下の表は、以前のベンチマーク用バンドルを当時のバージョンのまま記録したものです。

## 帯域幅 &amp; 節約量のライブ計算

競合フレームワークを選んで、Skeletonic がサイト全体でユーザーにもたらす帯域幅の節約量を見積もります。

<div class="calc-card" id="frameworkCalc">
  <div class="calc-row">
    <div class="calc-field">
      <label for="calcFramework" class="calc-label">比較対象：</label>
      <select id="calcFramework" class="calc-input">
        <option value="bootstrap" selected>Bootstrap 5.3（30.9 KB gzip）</option>
        <option value="tailwind">Tailwind Play CDN（123.1 KB gzip）</option>
        <option value="bulma">Bulma 1.0（64.9 KB gzip）</option>
        <option value="pico">Pico CSS 2.1（11.6 KB gzip）</option>
      </select>
    </div>
    <div class="calc-field">
      <label for="calcPages" class="calc-label">月間ページビュー（千）：</label>
      <input type="number" id="calcPages" value="50" min="1" max="100000" class="calc-input">
    </div>
  </div>
  <div class="calc-grid">
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedBytes">1.1 GB</div>
      <div class="calc-stat-lbl">月間の帯域幅節約量</div>
    </div>
    <div class="calc-stat">
      <div class="calc-stat-val" id="calcSavedPercent">75% 軽量</div>
      <div class="calc-stat-lbl">ペイロード削減</div>
    </div>
  </div>
</div>

<hr class="hr-text" data-content="結果">

## バンドルサイズ：次が返すバイト数 `wc -c`

| フレームワーク | バージョン | 非圧縮 | gzip −9 | brotli −q 11 |
|---|---|---:|---:|---:|
| **Skeletonic** | 2.0.0 | **40,567** | **7,981** | **6,916** |
| Pico CSS | 2.1.1 | 83,319 | 11,651 | 10,098 |
| Bootstrap | 5.3.8 | 232,111 | 30,887 | 22,970 |
| Bulma | 1.0.4 | 677,931 | 64,854 | 36,338 |
| Beer CSS | 4.0.21 | 90,191 | 16,985 | 14,748 |
| Tailwind Play CDN（JS） | 最新 | 407,279 | 123,126 | 104,668 |
| Open Props *（トークンのみ）* | 1.7.23 | 29,566 | 7,682 | 6,250 |
| Shoelace `themes/light.css` *（トークンのみ）* | 2.20.1 | 19,536 | 4,179 | 3,180 |

数値はすべてバイト単位です。**Brotli** は 2026 年の本番 CDN が HTTPS で配信する形式で、実際の転送量で重要なのはこの行です。

<hr class="hr-text" data-content="計測した内容">

## 計測した内容

| 凡例 | URL |
|---|---|
| Skeletonic | `https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css` |
| Pico CSS | `https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css` |
| Bootstrap | `https://cdn.jsdelivr.net/npm/bootstrap@5.3/dist/css/bootstrap.min.css` |
| Bulma | `https://cdn.jsdelivr.net/npm/bulma@1/css/bulma.min.css` |
| Beer CSS | `https://cdn.jsdelivr.net/npm/beercss@latest/dist/cdn/beer.min.css` |
| Tailwind Play CDN | `https://cdn.tailwindcss.com` |
| Open Props | `https://cdn.jsdelivr.net/npm/open-props@latest/open-props.min.css` |
| Shoelace | `https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@latest/dist/themes/light.css` |

<hr class="hr-text" data-content="注意点">

## 数値を正直に読む

- **Open Props** と **Shoelace `themes/light.css`** はトークンライブラリで、コンポーネントフレームワークではありません。`--cl-*` 風のデザイントークンを提供しますが、コンポーネントはすべて自分で書く必要があります。この前提なしに「より小さい」と並べるのは誤解を招きます。Skeletonic、Bootstrap、Bulma、Pico と同じ問題を解決しているわけではないからです。

- **Tailwind Play CDN**（`cdn.tailwindcss.com`）は、実行時にユーティリティクラスをコンパイルする JavaScript のシムです。407 KB（非圧縮）/ 123 KB（gzip）/ 105 KB（brotli）は CSS ではなく **JS** バンドルのサイズです。本番用の Tailwind v4 ビルドは不要部分が削除され、通常は gzip で 10 KB を大きく下回りますが、それは Skeletonic が避けるよう設計された Oxide のビルドパイプラインを導入した場合に限ります。**JS なし、ツールチェーンなしの CSS を求めるなら、Tailwind では Tailwind Play CDN が唯一の選択肢で、しかもこの表で桁違いに最大のペイロードです。**

- 上の **Bootstrap** の数値は CSS のみです。完全な `bootstrap.bundle.min.js`（Popper + Bootstrap JS。モーダル／ドロップダウン／ツールチップに必要）では、さらに **約 81 KB（gzip）**が加わります。Skeletonic の JS は**ゼロ**です。

- **Bulma** はデフォルトですべてを同梱しています。モジュール化した Bulma のビルドはずっと小さくなりますが、やはり Sass のパイプラインが必要です。

- **Pico CSS** は、同じ重量級でビルド工程が不要な、最も近い競合です。Pico は*クラスレス*で、セマンティックな HTML のみ、グリッドシステムもユーティリティクラスもなく、カスタマイズの余地も限られます。Skeletonic はクラスベースです。使い勝手のトレードオフは異なりますが、重さは同程度です。

- **Skeletonic 2.0.0** には v2.0.0 の RTL リファクタリング（論理プロパティの宣言 95 件、`[dir="rtl"]` の上書き 19 件）が含まれます。RTL 対応前のバンドルは gzip で約 7.5 KB でした。古いドキュメントで見かけるのはこの過去の数値です。

<hr class="hr-text" data-content="再現">

## 30 秒で再現する

```bash
mkdir -p /tmp/skel-bench && cd /tmp/skel-bench

curl -sL "https://cdn.jsdelivr.net/npm/@sebastienrousseau/skeletonic-stylus@3.0.0/css/core/skeletonic.min.css" -o skeletonic.css
curl -sL "https://cdn.jsdelivr.net/npm/bootstrap@5.3/dist/css/bootstrap.min.css"                                   -o bootstrap.css
curl -sL "https://cdn.jsdelivr.net/npm/bulma@1/css/bulma.min.css"                                                  -o bulma.css
curl -sL "https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css"                                           -o pico.css
curl -sL "https://cdn.jsdelivr.net/npm/open-props@latest/open-props.min.css"                                       -o open-props.css
curl -sL "https://cdn.jsdelivr.net/npm/beercss@latest/dist/cdn/beer.min.css"                                       -o beer.css
curl -sL "https://cdn.tailwindcss.com"                                                                              -o tailwind.css
curl -sL "https://cdn.jsdelivr.net/npm/@shoelace-style/shoelace@latest/dist/themes/light.css"                      -o shoelace.css

printf '%-14s %10s %10s %10s\n' FILE RAW GZIP BROTLI
for f in *.css; do
  printf '%-14s %10d %10d %10d\n' "$f" \
    "$(wc -c < "$f")" \
    "$(gzip -9c "$f" | wc -c)" \
    "$(brotli -q 11 -c "$f" | wc -c)"
done
```

`brotli` が入っていない場合はインストールしてください：macOS では `brew install brotli`、Debian/Ubuntu では `apt-get install brotli`。上の表の数値は、これらのコマンドが返す値そのものです。

[2026 年のポジショニングについて読む →](/ja/gaiyo/) · [Skeletonic のインストール方法 →](/ja/hajimeni/)
