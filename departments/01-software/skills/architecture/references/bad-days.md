# Bad days

Go through each one, together with the people who run it. An hour. Write a line for each part: what happens, who sees it, what do we do, **is this fine?** Often "we call the customer" is fine.

| Day | Ask |
|---|---|
| **A part is gone** | Each box, one after the other. What still works? Could it work with old data? |
| **A part is slow** | Worse than gone. Who waits, how long, and who waits for them? Each call has an end |
| **Ten times the load** | What gets full first? Does it refuse nicely, or fall over? `capacity-planning` |
| **The same thing twice** | Clicked twice, event twice, job twice |
| **Two at the same time** | Last seat, last piece, same record |
| **Wrong data** | A supplier sends prices in cents instead of euros. Who notices it, how do we get back? |
| **Somebody attacks** | What can one reach from outside? What with the account of a customer? `threat-model` |
| **Somebody deletes everything** | A colleague, tired. Back until when, in which time? |
| **Something was calculated wrongly for three months** | Can we calculate anew from the beginning? Are the originals still there? |
| **A supplier stops, or triples the price** | How long until we are away? |
| **A release is bad** | Back within minutes? And the database? |
| **The law** | Customer wants data deleted. Where is it everywhere? Also in logs, copies, at suppliers |
| **Key person is gone** | Who can release, who knows the strange thing? |
| **In three years** | Which table has a billion lines? What does it cost then? |

## Weigh

For each line with "not fine": how likely, how bad, what does it cost to prevent it? Do the three worst now. The others into the list, with a sign that tells when it is time.

## Three questions that find most

1. **Where is a thing decided twice?** Two places that both calculate the price.
2. **What cannot be calculated anew?** That needs the best backup, and the least cleverness.
3. **What do we find out only from a customer?** There, an alarm is missing.

## Degrading

For each thing that one shows: must it be there, or is it nice? Recommendations, ratings, pictures, statistics: the page comes without them. Write it **into** the design, as a rule: "The product page needs price and stock. Everything else may be missing."

## After the walk

The picture mostly has one box less and two lines of text more. If it has five boxes more: look again. Protection against each day of this table is not the goal. Knowing is.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
