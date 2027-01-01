---
name: java-services
description: "Builds and repairs Java and Kotlin services, mostly with Spring Boot: versions, structure, transactions, JPA, virtual threads, pools, memory and garbage collection, containers, tests and upgrades. Use for LazyInitializationException, @Transactional that does nothing, N+1 queries, Hikari timeouts, OutOfMemoryError, long pauses, slow start, moving to a newer Java or Spring Boot version, or a new JVM service."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Java services

The JVM is quick, patient and tells you everything, if you ask it. Most faults in Java services are not in Java, but in the magic around it: an annotation that does nothing, a question to the database that nobody wrote, a pool that is too small. So look behind the annotation, before you look for a bug.

## When to use

- New or old services with Java or Kotlin, Spring Boot, Quarkus
- Transactions, JPA, pools
- Memory, pauses, hanging threads, slow start
- Moving to new versions
- For SQL itself use `sql-tuning`. For Android use `android-apps`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, building, tests, thread pictures in test | Memory picture in production: it stops the program for seconds, and **contains data of customers** |
| | Upgrades of main versions, schema changes |

Actuator: only `health` to the outside. `heapdump`, `env`, `loggers` are never public. Never read objects of strangers with Java serialization.

## Steps

### 1. Ground

`java -version`, build (`mvnw`, `gradlew`), version of Spring Boot and its end, `./mvnw verify`. Green before you begin?

### 2. Structure

By **subject**, and not by layer: `order/`, `payment/`, and in them controller, service, repository. Only the entrance of a package is `public`. Modules can be checked with Spring Modulith or ArchUnit.

### 3. Data

`record` for everything that is carried. Entities stay inside: a controller never gives out an entity. Constructor injection, fields `final`. `Optional` only as a return value.

### 4. Transactions

At the service, for one business step. And know:

- It works through a **proxy**: a call inside of the same class goes past it
- By default, it goes back only with unchecked exceptions. `rollbackFor`
- No call to foreign systems inside. It holds the connection
- `readOnly = true` for reading
- `spring.jpa.open-in-view=false`. Then mistakes show up early

### 5. JPA

Show the questions in tests, and count them. Lists with `JOIN FETCH`, `@EntityGraph`, or better a projection into a record. For reports: SQL (`JdbcClient`, jOOQ). Writing many: in groups.

### 6. Threads

Virtual threads on (`spring.threads.virtual.enabled=true`, Java 21 or newer) for services that wait much. Best from Java 24 on, because `synchronized` no longer holds them. But: the **pool of the database** is now the limit. And: no pools of virtual threads, limit with a `Semaphore`.

### 7. End times

Each HTTP client: connect, read. Hikari `connection-timeout` short (2 to 5 s). Statement timeout. Resilience4j, or the built-in `@Retryable` of Spring Framework 7, only for what may be repeated.

### 8. In the container

`-XX:MaxRAMPercentage=70`, and the limit of the container is known. Not `-Xmx` from 2015. On dying: `-XX:+ExitOnOutOfMemoryError`. Graceful shutdown is on by default in new versions; otherwise `server.shutdown=graceful`.

### 9. Test

Logic without Spring. Database with Testcontainers, and not H2. Few `@SpringBootTest`. Web layer with `@WebMvcTest`.

### 10. Prove it

Tests, number of SQL questions for each way, a real request, a little load with a look at pool and GC.

## Done when

- Each important way has a known number of SQL questions, as a test
- No transaction contains a foreign call
- The program ends cleanly, and starts within the patience of the platform
- Version of Java and Spring Boot have support for at least another year

## Common mistakes

- `@Transactional` at a `private` method.
- `catch (Exception e) { log.error("error"); }`. Where, what, why?
- `FetchType.EAGER`, to silence `LazyInitializationException`.
- Lombok `@Data` at entities: `equals` loads half of the database.
- `parallelStream()` with calls to the outside.
- `double` for money. `BigDecimal` from **text**, compared with `compareTo`.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Versions, frameworks, GC, threads, start time |
| [references/failures.md](references/failures.md) | Messages, memory, pauses, threads |
| [references/example.md](references/example.md) | 30 connections, and everybody waits |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
