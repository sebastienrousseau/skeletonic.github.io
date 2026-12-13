// SPDX-License-Identifier: Apache-2.0 OR MIT
import assert from "node:assert/strict";
import test from "node:test";
import worker from "../worker/notFound.js";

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
