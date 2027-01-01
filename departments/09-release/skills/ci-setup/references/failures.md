# When CI gives trouble

## Green at home, red in CI

Compare in this order:

1. A forgotten file: `git status`, also ignored ones
2. Versions of language, tools, packages. Was `npm ci` used?
3. Capital letters in file names. Linux sees `User.js` and `user.js` as two files
4. Time zone and language. CI runs in UTC
5. Line endings, paths with `\`
6. Less memory and fewer processors
7. Order and side by side
8. Something that is running on your computer: database, sign-in, environment variable

Run it at home in the same container. If this is not possible, print the versions at the start of the run. **Never** print the whole environment: keys are in it.

## Red at home, green in CI

More dangerous. Does the check run at all? Look into the log: "0 tests found" is green in some tools. Look for `|| true`, `continue-on-error` and wrong folders. Then break something on purpose.

## By chance red

Do not start it again and go on. Save the log, name the cause: time, order, network, shared place, or a real mistake in the program. Meanwhile, out of the required list, with a name and a date. See `test-audit`.

## The main branch is red

1. Say who takes care of it.
2. Can it be repaired in 15 minutes? If not, take the change back.
3. Do not merge anything else until it is green.
4. Afterwards: why was the pull request green? Usually it was behind the main branch. Then require up-to-date branches, or use a merge queue.

## "Permission denied"

Do not give `write-all`. Read which right is missing, and give exactly this one, only to this job, for example `pull-requests: write`. For changes from forks the key stays read-only, and this is right. Split the work: the first workflow checks without rights, and the second one only takes its result.

## The secret is not there

| Cause | |
|---|---|
| Change comes from a fork | Intended. Skip this step there |
| Name has a typing error | An empty value, without an error |
| It belongs to an environment | The job has to name the `environment` |
| Created in another place | Repository, organization, or Dependabot |

Check with `test -n "$NAME" || { echo "NAME is missing"; exit 1; }`. Never print the value.

## A key was in the log

Replace it at once at the provider, and only then clean up. Hiding in the log does not help, if it was transformed or split. See `secret-sweep`.

## The service is down

CI of the provider stands still, and something urgent has to go out. Decide before what happens then: the same single command at home, two people look at the result, and it is written down. That is why step 2 exists.

## Nobody understands the file any more

600 lines of YAML with logic inside. Move logic into scripts of the project: these can be started at home and tested. The pipeline only says what runs when.

## The bill rises

Look at: combinations, runs without cancelling, night runs for dead projects, expensive machines, tests that hang until the time limit. Usually one of them is half of the bill.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
