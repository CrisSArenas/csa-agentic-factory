# Java decisions

## Versions

State of 2027-01-01.

| | Now | Know |
|---|---|---|
| Java, long support | 25 (since September 2025), before it 21 and 17 | New: 25. The one after it is planned for September 2027 |
| Java, newest | A new one each March and September, with half a year of support | For trying out |
| Spring Boot | 4.1 and 4.2. Free support for 4.0 ended on 31 December 2026, for 3.5 on 30 June 2026 | Needs Java 17 or newer. Since 4.0 without Undertow, with Jackson 3, and smaller starters |
| Kotlin | 2.5, 2.4 | |

Which Java? All builds are nearly the same: Temurin, Corretto, Zulu, Liberica, Microsoft, Red Hat. Oracle has its own terms. One for all in the company.

## Framework

| | |
|---|---|
| Spring Boot | The normal case. Most people know it |
| Quarkus, Micronaut | Quick start, little memory, functions |
| Plain: Javalin, Helidon, `HttpServer` | Small |
| Spring WebFlux | Hardly needed anymore, since there are virtual threads. Only for streams |

## Java or Kotlin?

Kotlin: shorter, no `null` by accident, good with Spring. Needs people who know it, and the build is slower. Both in one project work. Don't write Java in Kotlin. New team with Java knowledge: Java 25 has records, patterns, and is good.

## Starting quicker

| | Effect | Price |
|---|---|---|
| AOT cache (Java 25, and Spring supports it), before it CDS | 30 to 60% | One more step in the build |
| Fewer starters, lazy things | 10 to 30% | |
| Native with GraalVM | Below 0.1 s, little memory | Build for minutes, reflection must be announced, less top speed |

First ask if it matters. A service that starts once a day may need ten seconds.

## Garbage collection

| Situation | |
|---|---|
| Normal | G1, the default. Leave it alone |
| Large memory, pauses hurt | ZGC (generational) |
| Less than about 2 cores or 2 GB | The JVM then takes Serial by itself. Set G1 if you want it |

One number for the beginning: how much memory. All other switches only with a log (`-Xlog:gc*`) and a measurement.

## Pool of the database

Hikari: `cores x 2 + 1` at the **database**, divided by the number of copies. 10 is a good default. More is mostly slower. With virtual threads, 500 requests wait for 10 connections: so short transactions, and `connection-timeout` of 2 to 5 seconds.

## JPA, or SQL?

Writing with rules, loading single things: JPA. Lists, reports, numbers: SQL with `JdbcClient` or jOOQ. Both in one project is right. Migrations with Flyway or Liquibase, never `ddl-auto=update`.

## Upgrading

One step after the other: first Java, then the last small version of Spring Boot, then the next main version. OpenRewrite does the larger part by itself. Read the migration guide. Tests for the edges: JSON (Jackson 3 behaves differently), security, dates.

## Checked

Checked on 2027-01-01: [support of Java](https://www.oracle.com/java/technologies/java-se-support-roadmap.html), [Spring Boot](https://spring.io/projects/spring-boot), [migration to Spring Boot 4](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide), [virtual threads](https://openjdk.org/jeps/444), [without pinning](https://openjdk.org/jeps/491).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
