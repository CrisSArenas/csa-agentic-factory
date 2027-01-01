# Releasing on Google Play

## Deadlines

State of 2027-01-01. Look at the pages before you plan.

| Since | |
|---|---|
| 31 August 2026 | New apps and updates must target Android 16 (API 36). Watches and cars: 35 |
| The same | Existing apps must target at least 35, or new users with newer phones do not find them |
| In force | With native code (NDK, also in SDKs): support for **16 KB** memory pages, for apps that target Android 15 or newer |
| 30 September 2026 and after | Verification of developers begins, in some countries first. It also counts for apps **outside** of Play on certified phones |

Each August, the target rises by one. Plan it for May: read the list of behavior changes for this version, and test them one by one.

## 16 KB

`zipalign -c -P 16 -v 4 app.apk`, or the APK Analyzer: it shows which `.so` are not aligned. Mostly it is an SDK. Newer version, or replace it. Own code: NDK r28 or newer does it by itself. Test on an emulator with 16 KB.

## Signing

Play App Signing: Google keeps the real key, and you have an **upload key**. Lost? It can be changed. Without Play App Signing, a lost key means: new app, no users. In the pipeline: key and password in the secret store.

Apps outside of Play: same signature for each update.

## Before sending

- [ ] `versionCode` raised, built as an App Bundle, R8 on, mapping file is uploaded
- [ ] The **release** build was tested on an old and a new phone
- [ ] Update over the old version tested, with data in it
- [ ] Data safety form fits to what the app and its SDKs really send
- [ ] Each sensitive permission has a reason, and the declaration is filled in (place in the background, all files, SMS, exact alarms)
- [ ] Deleting the account is possible in the app **and** on a web page
- [ ] Test access for the reviewers, with data
- [ ] Pre-launch report was read

New personal developer accounts need a closed test with several people for two weeks. Plan it.

## Refused?

Mostly: permission without a need, data form does not fit, login is missing for the reviewer, pictures or text promise too much, background place. The mail names the rule and mostly the version. Repair exactly this, in **all** tracks: an old version in the test track can hold up everything.

## Out

1. Steps: 1% for a day, 5, 20, 50, 100. Can be stopped. Going back is not possible: only a new version with a higher number
2. Android vitals: crash, ANR, by phone and version. Above the limits (1.09% and 0.47%, or 8% on one model) Play shows the app less, or with a warning
3. Large fault: stop, switch off from the server, repair, 1% again
4. In-app updates for important things

## Checked

Checked on 2027-01-01: [target version](https://developer.android.com/google/play/requirements/target-sdk), [16 KB](https://developer.android.com/guide/practices/page-sizes), [vitals](https://developer.android.com/topic/performance/vitals), [verification](https://developer.android.com/developer-verification).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
