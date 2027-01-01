# Checking a new package

Checked on 2027-01-01: [npm settings](https://docs.npmjs.com/cli/v12/using-npm/config), [npm approve-scripts](https://docs.npmjs.com/cli/v12/commands/npm-approve-scripts), [OSV](https://osv.dev/).

## Look without installing

```
npm view NAME name version repository.url maintainers time.modified scripts dependencies
npm pack NAME@1.2.3 && tar -tzf NAME-1.2.3.tgz          # what is really in it
pip download --no-deps --no-binary :none: NAME==1.2.3 -d /tmp/look   # can run build code: closed place
curl -s https://pypi.org/pypi/NAME/json | python -m json.tool | less
```

## Name

- From the documentation of the maker, copied
- Turned letters, hyphen or not, `-js`, `python-` in front, singular or plural
- Own company name in front (`@firm/...`): does it exist on the public source too? Then somebody could plant one there. Reserve the name, and bind the prefix to your own source
- A name that a model proposed: does it exist? Since when? Three weeks old, and "popular"? No

## Health

| Look | Good | Careful |
|---|---|---|
| Last release | Within a year, or really finished | Years, open security reports |
| Maker | Several, known | New owner since last month |
| Use | Many **other** packages use it | Only downloads: can be made |
| Size | Does one thing | 180 packages come along |
| Origin | Built visibly in a pipeline, with proof of origin | Package contains more than the source |
| Security address | There, answers | |
| License | Fits | None: you may not use it |

## Scripts when installing

npm: list of allowed ones in `package.json` (`allowScripts`), managed with `npm approve-scripts`. Look up whether your version blocks others by itself, otherwise `ignore-scripts=true`. pnpm, Yarn, Bun have similar lists. Python: source packages run code when built, `--only-binary :all:` avoids it.

## Waiting time

Hijacked versions are mostly found within hours to days. So take nothing that is younger than some days:

```
# .npmrc
min-release-age=7
save-exact=true
```

Others: `minimumReleaseAge` in pnpm and Renovate, `exclude-newer` in uv. Exception for an urgent repair: on purpose, by name.

## Order of sources

If internal and public names are mixed: one source in front that decides. Not two sources, of which "the newer version wins".

## Answer on one line

```
table-stream-parse 3.1.0: needed for uploads, maker known since 2016, 2 parts below it, no scripts,
MIT, looked at 4 May by Ana. Alternative: 60 own lines, no streaming.
```

This line goes into the commit. In two years somebody asks "what do we need that for?", and the answer stands there.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
