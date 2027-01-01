# From looking to a test

Only for: ways that earn money, things that broke twice, things that one cannot test lower down. 5 to 15 in total.

```ts
import { test, expect } from "@playwright/test";

test("a customer downloads the invoice of an order", async ({ page }) => {
  await page.goto("/orders");
  await page.getByRole("link", { name: "Order 417" }).click();
  const coming = page.waitForEvent("download");
  await page.getByRole("button", { name: "Invoice (PDF)" }).click();
  expect((await coming).suggestedFilename()).toBe("invoice-2026-00417.pdf");
});
```

## Finding things

In this order: role and name, label, text, `data-testid`. Not: `.btn-primary > span:nth-child(2)`. If you cannot find it by role and name, a screen reader cannot either.

## Waiting

Never `waitForTimeout(2000)`. Wait for what a person would see: `await expect(page.getByText("Saved")).toBeVisible()`. It tries again by itself.

## Data

Each test makes its own: by API or directly into the database, with a random mark. Nothing relies on order 417 that somebody else may delete. Login once, stored (`storageState`), by role.

## Others

Replace payment, mail, map: `page.route("**/pay/**", ...)`. With real recorded answers. Plus **one** test that talks to their test system, once a day.

## Pictures

`await expect(page).toHaveScreenshot()` for few, calm pages. Same machine as in the pipeline, clock fixed, animations off, changing things covered. With 200 pictures, somebody clicks "accept all".

## When it fails

`trace: "on-first-retry"`: recording with each step, network, console. `npx playwright show-trace`. Repeated until green is no repair: count how many needed a second try.

## Generate, and then improve

`npx playwright codegen http://localhost:3000` writes along while you click. Then: throw away half, better names, a real check at the end. An agent can also do it: give it the two sentences, and let it first look by itself.

## In the pipeline

Against a built version, and not the development server. Side by side. Above 5 minutes: fewer, or several machines. Chromium always, Safari and Firefox by night.

## What belongs here, and what does not

| Question | Where |
|---|---|
| Is 10% calculated rightly? | Test of the logic |
| Is the code used only once? | Test with the database |
| Does the entrance refuse strangers? | Test of the service |
| Can a person with a phone really use the code and pay? | **Here** |

If a browser test fails, and the message says "expected 31.37, got 34.85", the fault belongs one level lower. Write the test there too, and ask whether this one is still needed.

## Names

`a customer downloads the invoice of an order`, and not `test_invoice_2`. Whoever reads the red line in the morning knows at once what people cannot do right now.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
