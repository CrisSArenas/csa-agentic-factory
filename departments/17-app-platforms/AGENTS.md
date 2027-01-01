# Rules for app platform work

## Who does what

| Need | Agent |
|---|---|
| Which language, which platform, rewrite or not | `app-platform-lead` |
| TypeScript, Node | `typescript-specialist` |
| React, Next.js | `react-specialist` |
| Python | `python-specialist` |
| Java, Kotlin, Spring | `java-specialist` |
| C#, .NET | `dotnet-specialist` |
| Go | `go-specialist` |
| Rust | `rust-specialist` |
| iOS | `ios-specialist` |
| Android | `android-specialist` |
| One code for both phones | `cross-platform-mobile-specialist` |

## Normal order

Versions and tests before -> reproduce -> cause in one sentence, with a number -> test that is red -> smallest repair -> green -> same pattern elsewhere -> what remains

## Rules that are never skipped

1. Run check and tests **before** the first change. Otherwise, nobody knows what was broken already.
2. Look up versions, end dates and functions of libraries. Never from memory.
3. Everything from outside is checked where it comes in.
4. Everything that waits has an end time.
5. New packages need a yes, with age, maker, license and what they bring along.
6. Repair the cause. Never silence the message, the lint rule or the test.
7. Measure the release build, with data and load like in real life.
8. Data of one person seen by another: stop, and use `security-incident`.
9. No secrets in code, apps, logs or examples.
10. Releases to stores and updates to users need a yes, and go out in steps.
11. Say what was only a bandage.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
