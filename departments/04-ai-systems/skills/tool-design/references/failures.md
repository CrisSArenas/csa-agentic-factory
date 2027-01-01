# When tools are used wrongly

Count over 200 runs: calls, errors, repeats, tokens for each tool. Then read the worst.

| Sign | Cause | Remedy |
|---|---|---|
| Wrong tool | Texts similar, "when not" is missing | Say it at **both**. Or join |
| Never used | Does not know that it exists, name strange | Name, first sentence. Or delete |
| Asked for, but it exists already in the window | Result was not recognizable | Say what it contains |
| Invented ids | Result before did not give any | Ids, "comes from" |
| Wrong form of a date, phone | Free text | `format`, example, accept several |
| Optional ones filled with nonsense | "flag", unclear | Away, or good default |
| Same call again | Empty answer, unclear error | Say why it is empty, and what now |
| 15 calls one after the other | Only one thing each | Accept a list |
| Window is full | Raw results | Shorter, page, file |
| Says "sent", was only stored | Answer "OK" | Say what was **not** done |
| Works, but 40 s | Foreign service | Limit, start and check |
| Uses `run_sql` for everything | Most powerful one wins | Away, as soon as good ones exist |

## Is it the text, or the model?

Give name, description and job to a colleague. Which would they take, with which values? If they hesitate: text.

## Improve with the agent itself

Give another model the trace and the description: "Where was this tool used wrongly? What in the text led to it?" Mostly good proposals. Measure them on cases that were **not** shown to it.

## Too many

Above about 20 to 30, or above some thousand tokens of descriptions: search for tools by need, one "use when" line always visible, groups for each kind of job. First delete.

## Too few, too strong

One `execute(action, params)` for everything. Nobody can limit it, name of each action hides in free text, and the log says "execute". Cut it up at least by level: reading, changing, dangerous.

## Errors that lead astray

"Permission denied": it tries other ways, sometimes creative ones. Better: "You may not do that here. Only a person of the finance team can. Tell the user." A clear end.

## Changed

Parameter renamed: old prompts, old examples, running conversations break. New beside old. And each change of a description is a change of behavior: cases again.

## Foreign tools

Their descriptions go into your window. They can contain orders, and can change tomorrow. `mcp-audit`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
