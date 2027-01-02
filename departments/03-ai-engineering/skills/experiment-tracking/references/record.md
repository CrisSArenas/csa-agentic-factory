# The record

## What belongs to a run

| Field | Example | Otherwise |
|---|---|---|
| `id` | `r_0417` | Nobody finds it |
| `question` | "Does X raise Y by Z?" | Trying around |
| `parent` | `r_0412` | Compared with what? |
| `changed` | `rerank: none -> v2` | Nobody knows why the number moved |
| `code` | Commit, and "clean" or the difference | "It was different then" |
| `data`, `cases` | Version or check sum | Numbers that cannot be compared |
| `settings` | All, as a file | A run cannot be repeated |
| `model` | Exact name out of the answer | The provider changes what the short name means |
| `seed` | 7, 8, 9 | Luck looks like progress |
| `score` by group, `spread` | 0.81 (0.79 to 0.83) | A group gets worse, and the average hides it |
| `price`, `minutes` | 0.42, 11 min | A small gain at ten times the price goes unnoticed |
| `outputs` | Path to **all** outputs | You cannot look anymore |
| `state` | done, failed, stopped | Broken runs are counted as bad results |
| `learned` | One sentence | The same idea is tried again in March |

## Smallest form

One file, each run one line, written by the program at the **beginning** (state "running") and finished at the end. So broken runs also remain.

```python
import hashlib, json, pathlib, subprocess, time

def start(question, changed, parent, settings, data_file, log="runs.jsonl"):
    git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()
    run = {
        "id": time.strftime("r_%m%d_%H%M%S"), "question": question, "changed": changed, "parent": parent,
        "code": git("rev-parse", "--short", "HEAD"), "dirty": bool(git("status", "--porcelain")),
        "data": hashlib.sha256(pathlib.Path(data_file).read_bytes()).hexdigest()[:12],
        "settings": settings, "state": "running",
    }
    with open(log, "a", encoding="utf-8") as out:
        out.write(json.dumps(run) + "\n")
    return run
```

`dirty: true`: the code was not saved. Better: refuse to start.

## When a tool?

Several people, many runs, curves during training, models to store: MLflow, Weights & Biases, or what the cloud offers. Rule: the tool that is **really** filled in. Before sending data to a service: what is in the outputs?

## Names

Not `best`, `final`, `new2`. The number of the run. And one place where stands which one is in use: `live: r_0417`.

## Data

Do not copy, but name: version in the table format, date of the snapshot, check sum. Never changed in place. New cases = new version, and the two best old runs are calculated again with it, so that there is a bridge.

## Keep for how long?

Lines: always. Outputs: until the next decision, and those of the live one. Trained models: the live one, the one before, and the best of each series. Everything else costs money.

## Read by others

Once a week, 10 minutes: new lines, sentence "learned", what is next. It saves the double trial, which is the most frequent one.
