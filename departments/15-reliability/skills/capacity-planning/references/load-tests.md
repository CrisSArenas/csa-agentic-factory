# Load tests

## Which kind?

| Kind | Question | Form |
|---|---|---|
| Smoke | Does the test itself work? | 1 to 5 users, a minute |
| Normal | Is the busiest minute of today fine? | Expected load, 30 min |
| **To the limit** | Where does it break, and how? | Up in steps of 10 to 20%, each 5 min |
| Peak | A mail goes out, all come at once | From 10% to 300% in 30 s |
| Long | Leaks, full disks, pools? | 70%, 8 to 24 hours |

If there is time for only one: to the limit.

## The open model

In reality, visitors do not wait until the one before is ready. So let **arrivals** decide, and not a number of users:

```js
import http from 'k6/http';
import { check } from 'k6';

export const options = {
  scenarios: {
    limit: {
      executor: 'ramping-arrival-rate',
      startRate: 50, timeUnit: '1s', preAllocatedVUs: 400, maxVUs: 3000,
      stages: [
        { target: 50, duration: '3m' }, { target: 100, duration: '1m' }, { target: 100, duration: '4m' },
        { target: 150, duration: '1m' }, { target: 150, duration: '4m' }, { target: 200, duration: '1m' }, { target: 200, duration: '4m' },
      ],
    },
  },
  thresholds: {
    http_req_failed: [{ threshold: 'rate<0.02', abortOnFail: true, delayAbortEval: '30s' }],
    http_req_duration: ['p(95)<800'],
  },
};

export default function () {
  const id = 1 + Math.floor(Math.random() * 200000);
  const answer = http.get(`${__ENV.TARGET}/products/${id}`, { tags: { name: 'GET /products/{id}' } });
  check(answer, { 'is a product': (r) => r.status === 200 && r.body.includes('"price"') });
}
```

`abortOnFail` is the emergency stop. `dropped_iterations` above 0 means: the **test machine** is too small, and the result is worthless.

## Real?

| Point | Question |
|---|---|
| Mixture | 70% looking, 20% searching, 8% cart, 2% buying? Take it from the log |
| Data | Same number of rows as in production. And unevenly spread: a few things are asked most of the time |
| Cache | Once empty, once warm |
| Others | Payment, mail, AI: replaced, with **their** real slowness |
| Size | Same machines. If it is half: calculate with care. Databases do not halve simply |
| Way | Through the real entrance, with TLS |

Traces of the test must be recognizable (header), so that they get out of statistics, and mails do not go to real people.

## In production?

The most honest place, and the most dangerous one. Only with: a yes, a quiet hour, a second person at the stop, only reading or marked ways, steps of 10%, and everybody knows about it. Also the provider, if he demands it.

## Reading

For each step, in one table:

| Load | Done | p95 | Errors | Processor | Connections | Waiting for |
|---|---|---|---|---|---|---|

Look for the **bend**: load goes up, and "done" does not. What was full in this moment? Only one thing. If nothing looks full: pools, threads, locks, a limit of somebody else, or the test machine.

Repair this one, and test again: the next one appears. Mostly three to four rounds.

## In the pipeline

A small one for each release: 5 minutes, the same load, compared with the last one. 20% slower: red. So you find the change that did it, and not first in autumn.

## Checked

Checked on 2027-01-01: [kinds of tests in k6](https://grafana.com/docs/k6/latest/testing-guides/test-types/), [open and closed model](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
