// SPDX-License-Identifier: Apache-2.0 OR MIT
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import test from "node:test";
import worker, { RETIRED_LOCALES } from "../worker/notFound.js";

test("the Worker serves the static error page with an HTTP 404", async (t) => {
  for (const route of ["/404", "/404/"]) {
    await t.test(route, async () => {
      const fetch = t.mock.fn(async () => new Response("<h1>Page not found</h1>", {
        headers: { "Content-Type": "text/html; charset=utf-8" },
      }));
      const request = new Request(`https://skeletonic.com${route}?test=1`);
      const response = await worker.fetch(request, { ASSETS: { fetch } });
      assert.equal(fetch.mock.callCount(), 1);
      assert.equal(fetch.mock.calls[0].arguments[0].href, "https://skeletonic.com/404");
      assert.equal(response.status, 404);
      assert.equal(response.headers.get("Content-Type"), "text/html; charset=utf-8");
      assert.equal(await response.text(), "<h1>Page not found</h1>");
    });
  }
});

const KEPT_LOCALES = ["de", "es", "fr", "ja"];

const wranglerConfig = () => {
  const text = readFileSync(new URL("../wrangler.jsonc", import.meta.url), "utf8");
  return JSON.parse(text.replace(/^\s*\/\/.*$/gm, ""));
};

test("every URL under a retired locale answers 410 Gone", async (t) => {
  for (const route of ["/ar", "/ar/", "/zh-hans/composants/", "/pt-br/a/b/?x=1"]) {
    await t.test(route, async () => {
      const fetch = t.mock.fn();
      const request = new Request(`https://skeletonic.com${route}`);
      const response = await worker.fetch(request, { ASSETS: { fetch } });
      assert.equal(fetch.mock.callCount(), 0);
      assert.equal(response.status, 410);
      assert.equal(response.headers.get("X-Robots-Tag"), "noindex");
      assert.equal(await response.text(), "Gone\n");
    });
  }
});

test("the kept locales are never retired", () => {
  for (const code of KEPT_LOCALES) assert.equal(RETIRED_LOCALES.has(code), false, code);
  assert.equal(RETIRED_LOCALES.size, 23);
});

test("run_worker_first routes exactly /404 and the retired prefixes", () => {
  const routes = wranglerConfig().assets.run_worker_first;
  const expected = ["/404", "/404/"];
  for (const code of RETIRED_LOCALES) expected.push(`/${code}`, `/${code}/*`);
  assert.deepEqual([...routes].sort(), expected.sort());
});

test("no retired locale is still built from content/", () => {
  for (const code of RETIRED_LOCALES) {
    assert.equal(existsSync(new URL(`../content/${code}`, import.meta.url)), false, code);
  }
});
