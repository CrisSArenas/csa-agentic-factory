# Example: 612 lines, and then 48

*Made up. The arithmetic is real.*

## 1. The task

> "Users can mark an article as a favorite. Spec: heart at the article, list 'My favorites'. At most 500."

## 2. First result of an agent, 25 minutes

14 files, +612 lines. All tests green. In it:

- `FavoriteService`, `IFavoriteRepository`, `FavoriteRepositoryImpl`, `FavoriteFactory`
- Cache with Redis, because "favorites are read often"
- Setting `MAX_FAVORITES`, `FAVORITES_CACHE_TTL`, `ENABLE_FAVORITES_V2`
- New package for queues, "for notifications in the future"
- `docs/FAVORITES.md`, 90 lines
- Repaired beside it: three warnings in the search

Would it work? Yes. Who cares for it from tomorrow on? All.

## 3. Anew: looking first

Is there something similar? Yes: "Articles seen last". One table, one query, one route, one component. In this project, nobody has services with interfaces.

Ladder:

| Needed | Where |
|---|---|
| Each article only once for each user | Unique index. Database |
| Twice clicked | The same index: `ON CONFLICT DO NOTHING` |
| At most 500 | Count in the same query |
| Heart | Component `IconButton` exists |
| List | The list of "seen last", other source |

## 4. Slices

**1.** Table, set a favorite, seen in the database. Test: twice set = one line.

```ts
export async function addFavorite(userId: string, articleId: string) {
  const added = await db.query(
    `INSERT INTO favorites (user_id, article_id)
     SELECT $1, $2 WHERE (SELECT count(*) FROM favorites WHERE user_id = $1) < 500
     ON CONFLICT DO NOTHING RETURNING article_id`, [userId, articleId]);
  return added.rowCount === 1 || (await isFavorite(userId, articleId)) ? "ok" : "full";
}
```

**2.** Heart at the article. In the browser: clicked, reloaded, still red. Good.

**3.** Take away. **4.** List. **5.** Text at 500.

## 5. Edges from the list

| | |
|---|---|
| Not logged in | Heart leads to the login, and then back |
| List of somebody else | There is no user id in the address. Not possible |
| Article is deleted | Foreign key with `ON DELETE CASCADE`. In the list nothing is missing |
| Two at the same time at 499 | Both could pass: 501. Does it matter? No. Written down, not solved |
| Empty list | "Nothing marked yet. Click the heart at an article." |

## 6. Read the change

+48 lines, 5 files, and a migration. Deleted while reading: a comment, an unused import, a parameter `limit = 500` that nobody gives.

## 7. Compared

| | First | Second |
|---|---|---|
| Lines | 612 | 48 |
| New packages | 2 | 0 |
| New things in running | Redis | None |
| Time for the review | "I'll look tomorrow" | 6 minutes |
| Finds of the review | | 1: heart had no name for screen readers |

And the three warnings in the search? An own change, 4 lines, on the same day.

Is the cache missing? 30,000 users, 12 favorites on average = 360,000 lines. Query with the index: 0.4 ms. It would have been a cache for something that is quicker than the cache.

## What to notice

- Both did what was ordered. Only one of them one wants to have in the house.
- "Is there something similar?" took four minutes, and decided everything.
- One edge was seen, and left open on purpose. That is also an answer.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
