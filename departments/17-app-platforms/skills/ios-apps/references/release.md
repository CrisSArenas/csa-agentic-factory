# Releasing

## Rules with a date

State of 2027-01-01, from [upcoming requirements](https://developer.apple.com/news/upcoming-requirements/). Look again before each release.

| Since | |
|---|---|
| 28 April 2026 | Uploads must be built with Xcode 26 or newer and the SDK for iOS 26 or newer |
| 9 September 2026 | Uploaded apps must target iOS 13 or newer |
| May 2024 | Reasons for certain interfaces in the privacy manifest, also for foreign SDKs |

Each year in spring, a newer SDK becomes the minimum. Plan it: build with the newest Xcode in autumn.

## Signing

Let Xcode do it ("automatic"), and in the pipeline with an App Store Connect key that may do **only** this, in the secret store. `fastlane match`, if the team is large. Certificates end after a year: date in the calendar.

| Message | Means |
|---|---|
| `No signing certificate found` | The private key lies on another computer |
| `Provisioning profile doesn't include the ... entitlement` | Function is not switched on for this app id |
| `Missing compliance` | Question about encryption. `ITSAppUsesNonExemptEncryption` in the settings |

## Before you send it in

- [ ] Version and build number raised
- [ ] Test account with data for the reviewer, **that works**. Server is reachable from the USA
- [ ] Note: what is new, how does one find it, why each permission
- [ ] Deleting the account is possible in the app, if one can make one there
- [ ] "Sign in with Apple" or an equal one, if there are logins of others
- [ ] Digital things are sold by the rules of the store. They differ by country, and change: read the current ones
- [ ] Privacy answers fit to what the app **and its SDKs** really send. Look with a proxy
- [ ] Tracking asks before (ATT)
- [ ] Pictures show the real app
- [ ] No text such as "beta", "coming soon", empty screens

## Refused?

Read the number of the rule. Mostly it is one of: 2.1 (crash, missing test account), 2.3 (description), 3.1 (payment), 4.2 (too little app), 4.8 (login), 5.1 (privacy). Answer politely, with a film of the way. If you think that they are wrong: appeal. Don't send the same build again without a word.

## After it is out

1. Staged release: 1, 2, 5, 10, 20, 50, 100% in seven days. It can be stopped, not taken back
2. Crashes, hangs, battery in the Organizer and with MetricKit, by version
3. Support and reviews of the first two days
4. Serious fault: switch off from the server, **then** repair, ask for a quick review

Each app version lives for years. Count which ones are still used, before the server drops something.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
