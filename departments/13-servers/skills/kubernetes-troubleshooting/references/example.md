# Example: the shop is down after lunch

*The company is made up. The commands and outputs are shortened.*

## 1. The problem in one line

> Since 13:05, about half of the orders fail with error 503. The last release was at 12:58.

Users are affected, and a release was just before. So we save the evidence and propose to go back.

```
$ kubectl config current-context
prod-eu
$ python scripts/triage.py -n shop
HIGH    pod/cart-7d9f-x2k  container app: OOMKilled, exit code 137, 6 restarts
        next: kubectl logs cart-7d9f-x2k -n shop -c app --previous --tail=100
HIGH    pod/cart-7d9f-p8m  container app: OOMKilled, exit code 137, 5 restarts
        next: kubectl logs cart-7d9f-p8m -n shop -c app --previous --tail=100
MEDIUM  service/cart  2 of 4 addresses are ready
        next: kubectl get endpointslices -n shop -l kubernetes.io/service-name=cart
```

## 2. Limit the damage

We save events, logs and the YAML of one broken pod. The owner says yes to going back. The release is managed in git, so we undo the change **there**. At 13:19, all four pods are ready and orders work.

## 3. Now the cause

| Possible cause | If true, I would see | Found |
|---|---|---|
| The limit was lowered | A change in the chart | No, still 512 MB |
| The new version needs more memory | More use from the first minute | No, it starts with 180 MB, as before |
| The new version has a leak | A line that only goes up | **Yes:** 180 to 512 MB in about 6 minutes |
| More traffic | More requests | No |

The change between the two versions shows a new cache of prices. It has no limit and no end date. Each request with a new customer adds an entry.

## 4. The repair

Not chosen: "raise the limit to 2 GB". It would run for 25 minutes instead of 6.

Chosen: a limit of 10,000 entries and 5 minutes for the cache, in git. A test fills it with 50,000 entries, and checks the size.

## 5. The proof

```
$ kubectl rollout status deployment/cart -n shop --timeout=5m
deployment "cart" successfully rolled out
```

That alone proves little, because the bad version was also ready at first. So we wait 30 minutes, five times longer than it needed to fail:

| | Bad version | Repaired |
|---|---|---|
| Memory after 30 minutes | killed 5 times | 205 MB, flat |
| Restarts | 6 | 0 |
| Errors in orders | 48% | 0.1%, as last week |

## 6. So that it does not come back

- An alert when memory stays above 85% of the limit for 5 minutes
- A load test of 15 minutes before each release of this service
- A note in the runbook: save evidence first, then go back in git

## The report

> **Cause:** version 4.12 added a price cache without a limit. Each pod ran out of memory after about 6 minutes.
> **Proof:** `OOMKilled` with exit code 137, memory rising in a straight line, and the change in `pricing.go`.
> **Effect:** 48% of the orders failed from 13:05 to 13:19.
> **Repair:** went back at 13:19. Version 4.12.1 with a limited cache runs since 15:40.
> **Not checked:** if other services use the same cache code.

## What to notice

- Going back came before understanding, but **after** saving the evidence.
- "OOMKilled" was the sign. The cause was one step deeper.
- "Ready" was not accepted as proof.
- The last line of the report is honest, and became the next task.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
