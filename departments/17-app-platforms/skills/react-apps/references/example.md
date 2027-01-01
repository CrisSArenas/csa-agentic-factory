# Example: the search field that jumped

*Made up. The arithmetic is real.*

## 1. The complaint

> "In the product search, letters get lost when I type quickly. And sometimes there are results for 'sho', although it says 'shoes'."

A page with 2,400 products, React 18, no compiler.

## 2. The code

```jsx
const [query, setQuery] = useState("");
const [items, setItems] = useState([]);
const [filtered, setFiltered] = useState([]);
const [count, setCount] = useState(0);

useEffect(() => { fetch(`/api/products?q=${query}`).then(r => r.json()).then(setItems); }, [query]);
useEffect(() => { setFiltered(items.filter(i => i.stock > 0)); }, [items]);
useEffect(() => { setCount(filtered.length); }, [filtered]);
```

## 3. Measured

Profiler, one letter: **four** times drawn. Query, items, filtered, count. Each time all lines: 180 ms. 4 x 180 = 720 ms for one letter. Who types five letters a second has 200 ms.

Network: "s", "sh", "sho", "shoe", "shoes": five requests. The answer for "sho" took 900 ms, the one for "shoes" 200. So the older one came **later**, and won.

Two different mistakes, and both were believed to be "the slow API".

## 4. What is state at all?

| | |
|---|---|
| `query` | Yes. But it belongs into the address: people want to send the link |
| `items` | Data of the server |
| `filtered` | Can be calculated |
| `count` | Can be calculated |

Four states become one.

```jsx
const [query, setQuery] = useSearchParam("q");
const late = useDeferredValue(query);
const { data: items = [], isPending } = useQuery({
  queryKey: ["products", late],
  queryFn: ({ signal }) => fetch(`/api/products?q=${encodeURIComponent(late)}`, { signal }).then(ok),
  placeholderData: keepPreviousData,
});
const visible = items.filter(i => i.stock > 0);
```

- The library throws away old answers, and stops them (`signal`)
- Typing stays quick, and the list follows
- `encodeURIComponent`: before, a search for "a&b" searched for "a". Nobody had reported that

## 5. The 180 ms

2,400 lines, each with a picture. Visible are 12. With drawing only the visible ones: 9 ms.

| For one letter | Before | After |
|---|---|---|
| Drawn | 4 x 180 ms | 2 x 9 ms |
| Requests for "shoes" | 5, all to the end | 2 to 5, old ones stopped |
| Wrong results | 1 of 14 tries | 0 of 200 (test with random delays) |

Lines of code: 61 before, 23 after.

## 6. The test that stays

Playwright: the API is replaced. The answer for "sho" comes after 900 ms, "shoes" after 100. It types "shoes" quickly. After two seconds there must be only shoes. Without the repair it is red, with it green.

## 7. Found, and not done

- React 19 and the compiler: own task. The search would be just as quick without it
- The API sends 2,400 products with 31 fields, 6 are needed. 1.9 MB instead of 210 KB. Task for the backend, number with it

## What to notice

- Two of four states were calculated things.
- "Letters get lost" and "wrong results" had two causes.
- The repair was mostly deleting.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
