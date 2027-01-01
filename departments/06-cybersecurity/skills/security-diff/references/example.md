# Example: six lines for sharing

*Made up.*

## 1. The change

"Customers can share an offer by link. Small change, 6 lines." Green tests.

```diff
  router.get("/offers/:id", async (req, res) => {
-   const offer = await loadOffer(req.params.id, req.user);
+   const offer = req.query.share
+     ? await db.offer.findUnique({ where: { id: req.params.id } })
+     : await loadOffer(req.params.id, req.user);
    if (!offer) return res.status(404).end();
-   audit("offer.view", req.user.id, offer.id);
+   if (req.user) audit("offer.view", req.user.id, offer.id);
    res.json(offer);
  });
```

And in `routes.ts`: `"/offers/:id"` added to the list "without login".

## 2. What may now happen?

"Now everybody can load each offer, if they add `?share=1`." Is the value of `share` checked? Nowhere.

Proof, harmless: without login, `GET /offers/1002?share=x` -> offer of test customer B.

## 3. What is gone?

- Right (`loadOffer` with user)
- Log: **without** a user nothing is written. Exactly the strange accesses are invisible

## 4. Who else?

List "without login" works by pattern: `/offers/:id` also hits `/offers/export`. This one relies on the login in front of it. So the export of all offers is open now, too.

That is not in the difference. It lies three files further on.

## 5. What goes out?

`res.json(offer)`: all fields. With `internal_margin`, `notes`, mail of the seller. For own people it was fine.

## 6. Finds

| | | |
|---|---|---|
| F1 | Critical | Each offer without login |
| F2 | Critical | Export without login, by the pattern |
| F3 | High | Internal fields in the shared answer |
| F4 | Medium | Access by link is not logged |

Second look by a colleague, only with sentences. F2: "Cannot be, export asks for a role." Looked: asks `req.user?.role !== "customer"`. Without a user: `undefined !== "customer"`: true. **Confirmed**, and a fifth find.

Verdict: BLOCK. 2 files of 2 read, plus 4 around it.

## 7. Proposal

Not "add a check". But: an own address for sharing.

```ts
router.get("/shared/:token", async (req, res) => {
  const link = await db.shareLink.findValid(hash(req.params.token));   // random, 32 bytes, with an end
  if (!link) return res.status(404).end();
  audit("offer.view_shared", link.id, link.offerId);
  res.json(publicOffer(await db.offer.findUnique({ where: { id: link.offerId } })));
});
```

Old address remains untouched. Link can be withdrawn. Only public fields.

41 lines instead of 6. Half a day more.

## 8. And the tests?

They were green: "with `?share=1` the offer appears". The fault was the expectation. New: without login and with an invented token 404. Shared answer has **exactly** these 7 fields. Each address in the list "without login" is checked by a test that lists them: whoever adds one must change the test.

## What to notice

- Six lines, five finds. The worst one did not stand in them.
- "What is gone?" found the log.
- The better repair was not a check more, but an own way.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
