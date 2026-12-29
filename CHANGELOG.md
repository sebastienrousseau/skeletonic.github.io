Changelog
=========

All notable changes to skeletonic.com, the Skeletonic website, are
documented in this file. Releases are signed tags `v<VERSION>`.

## [Unreleased]

### Changed

- The Cloudflare Workers say what they are: `skeletonic` is now
  `skeletonic-site` and `skeletonic-preview` is now
  `skeletonic-site-preview`. The route and the site are unchanged.

## [0.0.4] - 2026-12-19

### Highlights

- **Five languages**: English, French, German, Spanish and Japanese, all
  indexed; the 23 withdrawn translations answer 410 Gone.
- **Lighter pages**: each page loads only the UI components it uses, and
  every image comes from cloudcdn.pro.
- **Search ready**: the Ahrefs site audit is clear, with Article
  structured data and IndexNow on every deploy.

### Changed

- Refresh all 59 theme previews and publish the generator’s measured
  quality scorecards as a comparison table and a downloadable report.
- Describe the purpose of every SSG template, make the catalogue searchable
  by use case and refresh the redesigned preview screens.
- Align breadcrumb text and separators, contain the full media frame image
  and show the native accordion after the SSG transform. Keep the preview
  table inside its keyboard-scrollable region when text is enlarged.
- Add an assistant, a CloudCDN photo carousel, a frosted bento grid and a
  review workbench. Browse 59 SSG themes from Templates.
- Add live examples for file input, meters, steps and summary lists, alongside
  more form controls, navigation and empty or loading states.
- Replace isolated snippets on Examples with four responsive layouts readers
  can explore, copy or download.
- Group the Components guide by purpose, with live previews, expandable HTML
  and a directory that fits both touchscreens and wide displays.
- Publish the framework’s Starter stylesheet and verify the homepage’s
  under 1 kB gzip claim against the built file.
- Use the same framework builds in both component references, including ten
  distinct divider treatments and a golden-ratio media example.
- Use the English guides as canonicals for translated shells that still
  contain English copies. Keep the preview out of search results.
- Reserve scrollbar space. Buttons animate colour changes without animating size.
- Typography, gutters, gaps and control sizes scale together with the viewport.
  The form and its code sample reflow based on the space inside the guide.
- The theme control uses drawn icons, and navigation hover states use visible
  underlines. The homepage’s project name and layout fields update the preview.
- The site uses Skeletonic as the brand name, with the logo’s blue-grey
  palette. The form preview uses a single aligned column of fields and
  larger touch controls. Shared type, spacing and colour tints derive from
  the golden ratio. The form and markup stack on narrow screens.
- The component reference pairs the live contact form with its HTML and adds
  a section index. The site uses a shared spacing scale and light and dark
  palettes. Code tokens stay inline even when they share names with utilities.
- The homepage now uses the official Skeletonic logo and explains the core,
  the optional UI bundle and CSS theming. English pages have page-specific
  search titles and descriptions, and the main guides use current examples. The 27 translated homepages
  share the new masthead and link directly to their local guides.
- Keep the five languages of sebastienrousseau.com: English, French,
  German, Spanish and Japanese, each rebuilt from the current English. The
  other 23 translations are withdrawn, and the Worker answers 410 Gone with
  `X-Robots-Tag: noindex` for every URL under their prefixes (#92).
- Index all five languages. `locale-indexing.json` lists the indexed
  locales; for a while only English and French were (#93), then German,
  Spanish and Japanese joined with descriptions of 110 to 160 characters
  (#96). The sitemap lists 103 pages.
- Lead every size claim with Skeletonic Starter, under 1 kB gzipped (929
  bytes, and `make build` fails at 1,000), in every tagline, FAQ and its
  FAQPage JSON-LD (#90).
- Pin install commands, CDN links, the release link and
  `software_version` to skeletonic-stylus 0.0.17, with the core SRI hash
  and the gzipped sizes measured on the published files (#91, #100).
- Serve every image from cloudcdn.pro: the logo, theme previews, icons
  and favicon. `scripts/check-images.py` fails the build on an image file
  in the output or an image URL on any other host (#97).
- Link only the UI components a page uses. `scripts/link-components.py`
  replaces the full UI bundle with one file per page set, the UI base plus
  the component stylesheets the page's markup needs, in bundle order
  (#98).
- Reserve the shared preview Worker for the documentation branch, check
  the guide pages before and after a preview deploy, and give 13 English
  pages specific titles and fuller descriptions (#88).

### SEO and structured data

- Clear the Ahrefs site audit: footer links use canonical URLs, guides,
  the about pages and the changelogs are `Article`s with machine-readable
  dates and an image, homepages name the project as an `Organization`,
  Templates lists every theme in an `ItemList`, and offline pages are
  noindex (#94, #95, #99).
- Notify IndexNow of the changed sitemap URLs after each production deploy
  (`scripts/indexnow.py`), and list the docs sitemap in robots.txt (#94).
- Trim page weight: the logo is 2.6 KB gzipped instead of 5.4 KB, and
  Lighthouse CI also measures French and Japanese pages (#93).

### Dependencies

- GitHub Actions group updates, including codeql-action 4.39.7 for
  GHSA-r4rr-x8p7-qv2x (#87, #89).

### Added

- The home page puts installation, grid, typography and native form examples
  in one guide with direct links to the component documentation. The
  examples page shows working grid, form and alert patterns alongside their HTML.

## [0.0.3] - 2026-12-12

### Fixed

- Code blocks lost their stylesheet on every page that has one (393
  pages). `scripts/build.sh` rewrote `public/highlight.<hash>.css` after
  ssg had written that file's SHA-384 into each page's `integrity`
  attribute, so browsers refused the file. The rewrite is gone: ssg's own
  rules are a GitHub light theme with a dark-mode override, and axe finds
  no contrast failures in code blocks in either mode. The rewrite also
  put a dark background under dark text in light mode, which the blocked
  file had been hiding.
- `scripts/check-sri.py` runs in `make build`, so in CI: it hashes every
  file an `integrity` attribute names and fails on a mismatch. It reports
  393 failures on the previous build and none on this one; `ssg audit`
  reported none on either.
- `manifest.json` had `short_name` and `theme_color` set to `null`. The
  home page now sets the keys ssg reads for them, `short_name` and
  `theme-color` (`#0071df`, the sRGB colour Chrome paints for the brand's
  `oklch(0.55 0.2 250)`).
- The footer reads `© 2021-2026 Sebastien Rousseau`, from the year the
  project started on GitHub (skeletonic.github.io, May 2021).

## [0.0.2] - 2026-12-12

### Hosting and build

- skeletonic.com moves from GitHub Pages to Cloudflare Workers static
  assets (`wrangler.jsonc`, `worker/notFound.js`, `deploy-cloudflare.yml`):
  a preview Worker on workers.dev for `feat/**` pushes, production from
  `main`, a real 404 status for missing pages. The Pages workflow, the
  CNAME files and the committed `docs/` output are removed; the build
  writes to `public/`, which is not committed.
- Built with ssg 0.0.77, pinned in `mise.toml` and in CI with the release
  archive's SHA-256. `scripts/build.sh` (was `build-i18n.sh`) runs
  `ssg build` once for every locale: 0.0.77 renders `content/<lang>/`
  natively, and a bare `ssg` now prints its help and exits 0, which the
  old script would have taken for a successful build.
- `scripts/prune-output.py` drops what the Worker must not serve (nested
  sitemap/feed/robots copies, the news sitemap, ssg caches, the
  per-locale 404 copies), publishes `404.html` and the thank-you pages
  as noindex, writes the sitemap from each page's canonical URL, and
  publishes `security.txt` at `/` and `/.well-known/`.
- `_layouts/` is declared as the `scaffold` theme of ssg-themes and
  checked against it in CI (`make theme-sync`). The 17 layouts no page
  used, the unused `templates/` set, `config.toml`, `config/ssg.json` and
  the root `main.js` are removed.
- The layouts are rebuilt in the gallery's shape so the theme passes
  every ssg-themes gate: one `base.html` shell with header and footer
  partials that the page, home, contact, thanks, 404 and offline layouts
  extend; AAA colour tokens in light, dark and Display P3; the
  System / Light / Dark mode control; 44 px targets; reflow at 320 px.
  The layouts are anonymous: the brand, navigation, footer links,
  contact form labels and copyright line are flat front-matter keys on
  every page, added by a script. Site-only styles move to
  `static/css/site.css`. Every URL is unchanged.
- The page CSP no longer allows `'unsafe-eval'`, cdn.jsdelivr.net,
  unpkg.com or Google Fonts, none of which a page loaded; images are
  allowed from cloudcdn.pro, and the form from formspree.io. The logo
  loads from cloudcdn.pro. Arabic and Hebrew pages set `dir="rtl"` from
  front matter, and 404 pages use the noindex 404 layout.
- Search uses the generator's own search widget, which the build no
  longer strips; the legacy title patch, which overwrote the JSON-LD
  software name, is removed.
- Layout fixes: `<meta charset>` was empty, `datePublished` was empty
  (the Article JSON-LD failed `ssg audit`), and the cloudcdn.pro button
  images had a malformed `crossorigin` attribute.
- Inline code on the home, components and getting-started pages showed
  `&lt;link&gt;` instead of `<link>`.
- robots.txt, security.txt and the service worker named skeletonic.io or
  skeletonic.github.io; they now name skeletonic.com, and security.txt
  expires within a year.
- Dependabot: codeql-action 4.39.5 (PR #81); the `bundler` entry, for a
  Gemfile the repository does not have, is removed.

v1.1.8 - 2026-08
---------------------------

### Build & supply chain

- Bumped all four pinned `github/codeql-action/*` steps
  (`init`, `analyze`, `autobuild`, `upload-sarif`) from v4.37.3 to
  v4.37.5.
- Narrowed the foreign-framework guard in `build-site.yml`. It matched
  `bootstrap`/`bulma`/`tailwind` as bare names in JavaScript, which
  flagged `docs/js/main.js` - those names are data rows in the site's
  own framework-weight calculator. Stylesheets are still matched by
  bare name; only the JavaScript pattern was narrowed, to a framework
  stylesheet reference or a CDN URL.
- Repointed the media-queries source link at `main`; it referenced the
  deleted `feat/v1.1.7` branch and returned 404 across all 83 locale
  pages.
- Set the Lighthouse performance assertion to `warn` at 0.9 and raised
  the sample count to 5. The site scores 1.00 locally; the 0.86 seen in
  CI is shared-runner CPU contention, which the score's CPU-bound
  metrics are sensitive to. Accessibility, best-practices and SEO
  remain hard errors.

v1.1.7 - 2026-04
---------------------------

The "release-readiness" pass: a11y, supply chain, repo hygiene.

### Accessibility (WCAG 2.2)

- **`$primary` darkened** to `hsl(210, 100%, 42%)` for AA contrast
  against white text in buttons / badges / links.
- **`$secondary` darkened** to `hsl(195, 100%, 33%)`.
- Added **focus-visible** rings on every interactive element.
- Added **`@media (prefers-reduced-motion)`** wrapper around the
  animations module.
- Added **`prefers-color-scheme: dark`** token swap.
- Added **target-size(24px)** mixin to satisfy WCAG 2.2 SC 2.5.8.
- Added **focus-not-obscured** scroll-margin helpers for sticky headers.

### Build & supply chain

- **Cascade layers** - every block now lives in
  `@layer skeletonic.{reset,tokens,layout,elements,components,utilities}`.
- **CycloneDX SBOM** generated as part of the npm tarball.
- **`size-limit` budgets** enforced in CI: 8 KB gzipped ceiling on the
  core stylesheet.
- **CVE-2023-44270** (postcss line return) patched via `pnpm.overrides`.
- Provenance + signing on the npm publish workflow
  (`--provenance --access public`).
- Removed archived `stylelint-a11y` plugin from the lint config.

### Repo hygiene & consumer package

- Legacy `package/` directory removed; `dist/` is now the single source
  of truth for consumers.
- README rewritten to reflect v1.1.7 install paths.
- `dist/` is committed; `debug/` is generated and gitignored.
- New `.github/workflows/npm-publish.yml` is tag-driven.

### Bug fixes (P0)

- **`row $:after` parent-selector regression** - replaced stray `$`
  with `&` in `src/stylus/components/_grid.styl`.
- **`.alternate`** mistakenly applied `animation-direction: reverse`
  instead of `alternate`.
- **`.alert-*` namespacing** - `.alert.success` →
  `.alert.alert-success` to avoid collisions with state classes.

[Full v1.1.7 release notes on GitHub](https://github.com/sebastienrousseau/skeletonic-stylus/releases/tag/v1.1.7)

Older releases
--------------

- **v1.1.6** - internal cleanup, dependency bumps.
- **v1.1.5** - added Material palette.
- **v1.1.0** - Tachyons palette + grid refactor.
- **v1.0.5** - last "legacy" release before the WCAG 2.2 sweep.
- **v1.0.0** - initial public release (2018).

For a commit-by-commit history see the
[GitHub Releases page](https://github.com/sebastienrousseau/skeletonic-stylus/releases).

[Unreleased]: https://github.com/sebastienrousseau/skeletonic.github.io/compare/v0.0.4...HEAD
[0.0.4]: https://github.com/sebastienrousseau/skeletonic.github.io/compare/v0.0.3...v0.0.4
[0.0.3]: https://github.com/sebastienrousseau/skeletonic.github.io/compare/v0.0.2...v0.0.3
[0.0.2]: https://github.com/sebastienrousseau/skeletonic.github.io/compare/v0.0.1...v0.0.2
