# Skeletonic Stylus Website Runbook

Domain: skeletonic.com · Repository: sebastienrousseau/skeletonic.github.io · Worker: skeletonic
Last verified: 2026-12-08

Output directory: `public/` (built by `make build`, not committed).
Security contact: https://github.com/sebastienrousseau/skeletonic.github.io/security/advisories/new
Security policy: https://github.com/sebastienrousseau/skeletonic.github.io/security/policy
Retired paths: none.

## 1. Hosting and deploy
- [x] Workers named by product and type
  (2026-12-29: `skeletonic` is now `skeletonic-site` and
  `skeletonic-preview` is now `skeletonic-site-preview`; earlier entries use
  the old names.)
- [x] wrangler config: preview and env.production, route skeletonic.com/*
  (2026-12-08: `wrangler@4.168.0 deploy --dry-run` for `--env=""` and
  `--env=production` both pass; preview Worker `skeletonic-preview`
  serves the feat/v0.0.2 build at 732d54b.)
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (2026-12-08, preview: `/no-such-page` 404 with the site's "Page not
  found" page, `/404` and `/404/` 404 through worker/notFound.js,
  `/about` 307 to `/about/`.)
- [x] Deploy workflow: preview on pull requests, production from main
  (deploy-cloudflare.yml: dry run on pull requests, preview Worker on
  feat/** pushes, production from main; the 732d54b push deployed the
  preview.)
- [x] Deploy token created by the owner and stored as a secret
  (2026-12-08: the feat/v0.0.2 push deployed the preview with
  CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID; their values were not
  read.)
- [ ] GitHub Pages kept as fallback until one release has shipped
  (Pending: the Pages site is deleted after the production check, per
  the migration brief; /tmp/skeletonic.github.io/finish-release.sh.)

## 2. Cloudflare zone
- [ ] DNSSEC on, DS at registrar, AD returned
  (2026-12-08: `dig +dnssec skeletonic.com @1.1.1.1` has no `ad` flag.
  Pending: owner zone script.)
- [ ] Apex and www proxied; verification records DNS-only
  (Apex and www resolve to Cloudflare addresses, so they are proxied;
  the google-site-verification record is TXT. Pending: owner zone
  script replaces the GitHub origin records once Pages is retired.)
- [x] SPF -all, DMARC reject, null MX, empty DKIM (or real mail records)
  (2026-12-08: `v=spf1 -all`; DMARC `p=reject`; MX `0 .`;
  `x._domainkey` TXT `v=DKIM1; p=`.)
- [x] CAA (2026-12-08: issue and issuewild for comodoca.com,
  digicert.com, letsencrypt.org, pki.goog and ssl.com, the authorities
  Cloudflare uses.)
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites
  (2026-12-08: `http://skeletonic.com/` 301 to `https://`. SSL mode and
  TLS versions need the dashboard. Pending: owner zone script.)
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted
  (2026-12-08: the apex sends `max-age=31536000; includeSubDomains;
  preload`. Preload submission not verified. Pending: owner.)
- [x] Redirect 1: retired paths (none), ordered first
  (Not applicable: no path is retired.)
- [ ] Redirect 2: www to apex, one hop, both schemes
  (2026-12-08: `http://www.skeletonic.com/about/?q=1` takes two hops.
  Pending: owner zone script.)
- [ ] Redirect 3: /index.html to directory
  (2026-12-08: `/about/index.html` answers 200 on Pages, 307 on the
  Worker. Pending: owner zone script.)
- [ ] Redirect 4: trailing slash
  (The Worker answers `/about` with a 307. Pending: owner zone script.)
- [ ] Security headers rule, CSP covering every third-party host
  (2026-12-08: the apex sends nosniff, Referrer-Policy,
  Permissions-Policy and X-Frame-Options DENY; the CSP is a meta tag in
  each page, not a header. Pending: owner zone script.)
- [ ] Cache rule for fingerprinted assets (Pending: owner zone script.)
- [ ] WAF managed rules and the scanner/method block rule
  (Pending: owner zone script.)
- [ ] Rate limit, log read after one week (Pending: owner zone script.)
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off
  (Pending: owner zone script.)
- [ ] security.txt: Contact (the advisories URL above), Policy (the
  policy URL above), Expires
  (2026-12-08: the Worker build publishes both paths with every field,
  Expires 2027-12-01; on the live domain Cloudflare's managed
  security.txt shadows it with a personal mail address. Pending: owner
  zone script, step C.)

## 3. Build
- [x] ssg at the latest release, pinned in mise
  (2026-12-08: mise.toml `"cargo:ssg" = "0.0.77"`; CI installs the
  0.0.77 archive checked against SHA-256 4e2633b0…5452.)
- [x] Post-build script idempotent; drops unpublished outputs
  (2026-12-08: scripts/prune-output.py run twice, tree hash unchanged;
  preview: `/CNAME`, `/_headers`, `/news-sitemap.xml`,
  `/.ssg-plugin-cache.json`, `/about/sitemap.xml`, `/fr/404/` all 404.)
- [x] No development host in the output
  (2026-12-08: no `localhost`, `127.0.0.1`, `skeletonic.io` or
  `github.io` in public/ or on the preview home page.)

## 4. Pages and SEO
- [x] Canonical, og:url, hreflang, sitemap and links use /x/
  (2026-12-08: every page's canonical is `https://skeletonic.com/x/`;
  sitemap.xml lists 589 canonical URLs, all 200 on the preview with no
  redirect; ssg audit hreflang gate OK.)
- [ ] Titles <= 60, descriptions 110 to 160, unique
  (2026-12-08, public/: 6 titles over 60 characters, 374 of 589
  descriptions outside 110 to 160, 18 titles and 6 descriptions
  repeated. Open: content work across the five languages.)
- [x] One h1 per page (2026-12-08: every indexable page has one h1.)
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (2026-12-08: 404.html and the 28 thank-you pages carry
  `noindex, follow`, none is in sitemap.xml; no retired pages.)
- [x] Languages match sebastienrousseau.com: English, French, German,
  Spanish and Japanese (2026-12-18: the other 23 translations were
  withdrawn; worker/notFound.js answers 410 Gone, with
  `X-Robots-Tag: noindex`, for every URL under their prefixes, and
  `make test` checks the list against run_worker_first.)
- [x] JSON-LD valid (2026-12-08: `ssg audit` jsonld gate OK.)
- [x] llms.txt (2026-12-08: published by ssg at /llms.txt, 200.)
- [ ] Every external link 200; forms post to real endpoints
  (lychee runs in the quality gate on the pull request. Pending: the
  release PR's quality-gate run.)
- [ ] Image alt, width and height; social cards
  (`ssg audit` images gate OK. Open: the logo, banner and home-page
  icons still load from the site's origin, not cloudcdn.pro; staged for
  upload in /tmp/skeletonic.github.io/cloudcdn-incoming/.)

## 5. Search consoles
- [ ] Google Search Console verified; sitemap submitted; old ones removed
  (A google-site-verification TXT record exists. Pending: owner.)
- [ ] Bing Webmaster Tools verified; sitemap submitted (Pending: owner.)
- [ ] Ahrefs Webmaster Tools verified; site audit run (Pending: owner.)
- [ ] Fixed issues sent for validation after the release (Pending: owner.)

## 6. Release
- [ ] feat/v<next> pull request, preview checked, merged by the owner
  (feat/v0.0.2 pushed and its preview checked on 2026-12-08; the pull
  request and merge are in /tmp/skeletonic.github.io/finish-release.sh.)

## 7. Verification (live domain, after deploy)
- [ ] Every check in WEBSITE-STANDARD.md section 7 passes
  (Pending: production deploy from main.)

## Log
- 2026-12-08: built with ssg 0.0.77 into public/; `make build` passes,
  every `ssg audit` gate green. Preview Worker at 732d54b: `/` 200,
  `/no-such-page` 404, `/404` 404, 589 of 589 sitemap URLs 200 with no
  redirect, build internals 404. Live apex still served by GitHub Pages
  (`x-github-request-id` present). docs.skeletonic.com is the GitHub
  Pages site of sebastienrousseau/skeletonic-stylus (its ssg.toml
  base_url), not this repository; left unchanged.
