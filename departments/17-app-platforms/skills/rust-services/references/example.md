# Example: a quick service that stood still

*Made up. The arithmetic is real.*

## 1. The surprise

A service for logins, rewritten from Python to Rust. In the test: 11,000 requests a second. In production, each Monday at 8: p99 of 6 seconds. On **all** ways, also `/health`. "But Rust is fast."

4 cores, `axum`, `tokio`.

## 2. Numbers

| | Sunday | Monday, 8:00 |
|---|---|---|
| Requests a second | 40 | 310 |
| Of these logins | 1 | 18 |
| p99 | 9 ms | 6,100 ms |
| Processor | 3% | 100% |

The test with 11,000 had asked `/health`.

## 3. tokio-console

Tasks with `busy: 240 ms` without a pause. All in `login`.

```rust
async fn login(State(app): State<App>, Json(form): Json<Login>) -> Result<Json<Token>, AppError> {
    let user = app.users.by_mail(&form.mail).await?;
    let hash = PasswordHash::new(&user.hash)?;
    Argon2::default().verify_password(form.password.as_bytes(), &hash)?;   // 240 ms
    Ok(Json(app.tokens.issue(&user)?))
}
```

Checking a password is slow **on purpose**: 240 ms of pure calculating. In an async function, this holds a worker. There are 4.

```
18 logins a second x 0.24 s = 4.3 seconds of work for each second. There are 4.
```

Above 4: the line grows without an end. And as all workers calculate, nobody answers `/health` either.

## 4. First repair: out of the way

```rust
let _permit = app.hashing.acquire().await?;          // Semaphore with 3
let ok = tokio::task::spawn_blocking(move || {
    let hash = PasswordHash::new(&stored)?;
    Argon2::default().verify_password(password.as_bytes(), &hash)
}).await?;
```

`spawn_blocking` has up to 512 threads of its own. Without the limit, 200 logins would fight for 4 cores, and need 64 MB of memory each: 12.8 GB. So a `Semaphore` with 3: one core stays free for everything else.

| | Before | After |
|---|---|---|
| `/health`, p99 | 6,100 ms | 4 ms |
| Product pages, p99 | 6,100 ms | 12 ms |
| Login, p99 | 6,300 ms | **9,000 ms** |

All are quick, except for the logins. They got slower! Calculated: 3 x (1 / 0.24) = 12.5 a second are possible, and 18 come. The work does not get less by moving it.

## 5. Second repair: less work

Look at who logs in 18 times a second: 11 of them are **machines**. Scripts of customers that log in for each call, with name and password.

- They get a token that is valid for an hour. Two weeks of writing to 14 customers
- Until then: after a successful check, the result is kept in memory for 60 seconds, under a key made with a secret (HMAC), never the password
- And 2 cores more for Mondays

| | |
|---|---|
| Real checks a second | 7 |
| Needed | 7 x 0.24 = 1.7 cores |
| Login, p99 | 310 ms |

Making Argon2 weaker was proposed too. No: it protects the passwords, and it is set by the security department.

## 6. One more find

`clippy` with `-W clippy::unwrap_used` in the ways of visitors: 23. One of them: `form.mail.split('@').nth(1).unwrap()`. A mail without `@`: panic, connection cut, no line in the log. In the log of the load balancer: 30 a day. Nobody had known what they were.

## 7. What stays

- Test with the **real** mixture from the log
- `tokio` metric "longest poll time", alarm above 10 ms
- Rule for reviews: what calculates, goes to `spawn_blocking` with a limit

## What to notice

- "Fast" was measured at a page that does nothing.
- The first repair saved the others, and not the logins. That was worth saying openly.
- The language was not the limit. 4.3 is more than 4, in each language.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
