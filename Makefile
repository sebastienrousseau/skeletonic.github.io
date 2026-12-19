# SPDX-License-Identifier: Apache-2.0 OR MIT
.PHONY: all build serve test audit contrast validate compress prune theme-sync clean help

all: build

help:
	@echo "Available Makefile targets:"
	@echo "  make build      - Build the site into public/ with ssg and run every check"
	@echo "  make serve      - Build, then serve public/ on http://127.0.0.1:8000"
	@echo "  make audit      - Run WCAG 2.2 AAA (Pa11y) and Lighthouse audits"
	@echo "  make contrast   - Verify color tokens against WCAG 2.2 AAA math ratios"
	@echo "  make validate   - Validate Markdown frontmatter schema integrity"
	@echo "  make compress   - Pre-compress static output with Brotli, Zstd & Gzip"
	@echo "  make prune      - Deterministically delete merged local/remote branches"
	@echo "  make theme-sync THEME_DIR=<ssg-themes>/themes/scaffold - copy _layouts/ from the theme"
	@echo "  make clean      - Remove build artifacts and temporary files"

# ssg (the version in mise.toml) renders every locale from ssg.toml with
# the _layouts/ theme; scripts/build.sh then applies the HTML fixes the
# generator does not make, prune-output.py reduces the tree to what the
# Worker serves (wrangler.jsonc), and `ssg audit` checks the final files
# (WCAG, JSON-LD, CSP/SRI, links, metadata, feeds...). check-sri.py then
# hashes every file an integrity attribute names, which ssg audit does not.
build:
	rm -rf public
	bash scripts/build.sh
	python3 scripts/prune-output.py public https://skeletonic.com
	python3 scripts/sync-primary-nav.py public
	python3 scripts/locale-switcher.py public
	python3 scripts/enrich-jsonld.py public
	python3 scripts/link-components.py public static/css/components
	ssg audit -o public -f ssg.toml --skip-network
	python3 scripts/check-sri.py public
	python3 scripts/cdn-hints.py public
	python3 scripts/check-images.py public
	python3 -c 'from subprocess import check_output; size = len(check_output(["gzip", "-n", "-9", "-c", "public/css/skeletonic-starter.min.css"])); print(f"Skeletonic Starter gzip: {size} bytes"); assert size < 1000, "Starter must be under 1,000 bytes gzipped"'

serve: build
	python3 -m http.server 8000 --bind 127.0.0.1 --directory public

# The layouts come from the scaffold theme in ssg-themes.github.io; CI
# fails when _layouts/ differs from the theme at its pinned commit.
theme-sync:
	@test -d "$(THEME_DIR)/_layouts" || { echo "theme not found at $(THEME_DIR) (set THEME_DIR)"; exit 1; }
	rm -rf _layouts
	cp -R "$(THEME_DIR)/_layouts" _layouts
	@git --no-pager diff --stat -- _layouts

test:
	node --experimental-test-coverage --test --test-coverage-include=worker/notFound.js --test-coverage-lines=100 --test-coverage-branches=100 --test-coverage-functions=100 scripts/test-worker.mjs
	python3 -m unittest scripts/test_postbuild.py

audit: contrast validate
	@if command -v pa11y-ci >/dev/null 2>&1; then \
		pa11y-ci --config .pa11yci; \
	fi

contrast:
	@/usr/bin/python3 scripts/audit-contrast.py

validate:
	@/usr/bin/python3 scripts/validate-frontmatter.py

compress:
	@bash scripts/compress-assets.sh public

prune:
	@bash scripts/prune-branches.sh origin

clean:
	@rm -rf public dist .cache coverage *.log
	@echo "Workspace cleaned."
