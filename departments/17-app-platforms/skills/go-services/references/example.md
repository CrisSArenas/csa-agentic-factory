# Example: 41,000 goroutines

*Made up. The arithmetic is real.*

## 1. The picture

A service that compares prices of 6 suppliers. Memory rises from 90 MB to 1 GB within 26 hours, then it is killed. "Go has a memory leak. We restart it each night."

## 2. One number

`go_goroutines`: after the start 48, after 26 hours 41,000. Straight up.

```
$ curl -s localhost:6060/debug/pprof/goroutine?debug=1 | head
goroutine profile: total 41012
40931 @ ... chan send ... offers.fetchAll.func1  offers.go:38
```

40,931 stand at **one** line.

## 3. The line

```go
func fetchAll(ctx context.Context, suppliers []Supplier) []Offer {
	ctx, cancel := context.WithTimeout(ctx, 800*time.Millisecond)
	defer cancel()
	results := make(chan Offer)
	for _, s := range suppliers {
		go func() {
			offer, _ := s.Ask(ctx)
			results <- offer          // line 38
		}()
	}
	var offers []Offer
	for range suppliers {
		select {
		case o := <-results:
			offers = append(offers, o)
		case <-ctx.Done():
			return offers             // and who reads the rest?
		}
	}
	return offers
}
```

If one supplier needs longer than 800 ms, the function goes home. The others want to hand over their result, and nobody is there. They wait forever.

## 4. Does the number fit?

Log: 18,900 requests in 26 hours. Supplier 4 is too slow in 31%, and mostly alone, sometimes with a second one.

```
18,900 x 0.31 = 5,859 times.  40,931 / 5,859 = 7.0
```

7 for each time? There are only 6 suppliers! So it does not fit. What else?

A second look: `s.Ask` has the same pattern **inside**, for two addresses. And the handler is called twice, because a job asks all products each hour: 2,400 calls more each hour that are not in the log of requests.

```
(18,900 + 26 x 2,400) = 81,300 x 0.31 = 25,200 times. 40,931 / 25,200 = 1.6
```

1.6 for each: one always, a second one sometimes. **Now** it fits.

Without the calculation, we would have found one place, and not asked for the job.

## 5. Repair

```go
func fetchAll(ctx context.Context, suppliers []Supplier) []Offer {
	ctx, cancel := context.WithTimeout(ctx, 800*time.Millisecond)
	defer cancel()
	offers := make([]Offer, len(suppliers))
	var wg sync.WaitGroup
	for i, s := range suppliers {
		wg.Go(func() {
			offer, err := s.Ask(ctx)
			if err != nil {
				slog.WarnContext(ctx, "supplier failed", "supplier", s.Name(), "error", err)
				return
			}
			offers[i] = offer
		})
	}
	wg.Wait()
	return slices.DeleteFunc(offers, func(o Offer) bool { return o.Price == 0 })
}
```

Each one writes into its own place. No channel. `Wait` is short, because `Ask` respects the context. Does it? Tested: supplier 2 did not. Its HTTP client was made without `NewRequestWithContext`. Repaired too.

And `offer, _ :=`: the swallowed error. Since it is in the log, we know: supplier 4 answers "too many requests". It was not slow. It was **us**, with the job.

## 6. Test

```go
func TestFetchAllLeavesNothingBehind(t *testing.T) {
	synctest.Test(t, func(t *testing.T) {
		got := fetchAll(t.Context(), []Supplier{quick, hangsUntilCancelled})
		if len(got) != 1 { t.Fatalf("got %d offers, want 1", len(got)) }
	})   // fails by itself, if a goroutine is still waiting
}
```

Red with the old code, green with the new one. 800 ms pass in no time, because the time in it is not real.

## 7. After two weeks

Goroutines 45 to 70. Memory 95 MB. Nightly restart removed. The job spreads its 2,400 questions over the hour: supplier 4 answers in 120 ms, and is in 99% of the comparisons. Before 69%.

## What to notice

- "Memory leak" was a goroutine leak. One number showed it.
- The calculation did not fit, and that led to the job.
- `_` had hidden the most important sentence: "too many requests".

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
