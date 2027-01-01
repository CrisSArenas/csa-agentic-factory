# 140 entries

## Get them

`npm audit --omit=dev`, `pip-audit`, `cargo audit`, `govulncheck ./...`, `osv-scanner scan -r .`. The last one reads many kinds of lock files. Two tools show different things: different sources.

## Ask, in this order

1. **Does it get to the customer?** Only for tests and building? Then different: danger for your pipeline, not for the product
2. **Which version really lies there?** `npm ls NAME`, `pip show`
3. **Do we use the broken function?** Read the report: "only if `parse(..., {custom: true})`"
4. **Can strangers put data there?** From outside to this call: follow the way
5. **What happens then?** Crash of one request, or running code?
6. **Is something in front?** Limit for size, login
7. **Is it used in the wild?** List of known exploited holes, EPSS

`govulncheck` does question 3 for Go by itself. For others, tools with "reachability" help, and err sometimes.

## Write it down

| Entry | Gets out | Used | Reachable | Harm | Decision | Until |
|---|---|---|---|---|---|---|
| GHSA-... in `ws` 7.x | Yes | Yes | Yes, without login | Server stands still | Update to 7.5.10 today | |
| GHSA-... in `tar` | No, building | Yes | Only own files | | With the next round | |
| CVE-... in `xml-lib` | Yes | No, we only write | No | | Accepted, Ana | 1 Sep |

Format for machines: VEX. Customers ask for it more and more: list of parts (SBOM) plus "affected or not, because".

## The number on it

CVSS says how bad it **can** be, and not how bad here. 9.8 in a part that only reads your own settings: later. 5.3 in the login: today.

## Cluster

Often 40 entries hang on **one** old package at the top. Update this one, and 40 disappear. `npm ls`, `pipdeptree`, `cargo tree -i`.

## Noise

If each week 50 red ones appear and nobody looks: gate in the pipeline only for **new**, **reachable**, serious ones that **can be repaired**. The others as a list, once a week, one person.

## Tell it in one sentence

For those who pay: "63 entries, 3 concern us, all three are repaired since Tuesday. 11 remain on purpose, the list with reasons is attached." Nobody needs more, and nobody is calmed by less.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
