# When training does not help

| Sign | Mostly | Do |
|---|---|---|
| Not better than the prompt | Baseline was good, data thin, prompt at use differs from that at training | Read mistakes. Perhaps stop |
| Good in the test, bad in life | Nearly equal ones in both piles, life has other inputs | Split by customer or time, 100 from the log |
| Never stops, writes questions | End sign missing, loss on everything, wrong template | Look at one example as raw signs |
| Always the same answer | One class is too frequent, rate too high | Balance, lower |
| Repeats itself | Too many passes, short data | Earlier state |
| Knows everything and invents | Trained on facts. It learns the **tone** of certainty | Facts by search, examples with "I do not know" |
| Became rude, or careless with safety | Even harmless training can weaken it | Cases for it, before and after. Mix in examples |
| Forgot other languages | Only trained in one | Mix in, smaller rank, fewer passes |
| Good, and after quantizing bad | | Measure after each step |
| Different at the server | Other template, other settings | Same input, compare the signs |

## Worse with more data

The new half is worse. Train only with the old half: better? Then read the new one. 500 good ones beat 5,000 mixed ones.

## Experts do not agree

With 75% agreement between people, no model reaches 90%. Write the rule, label anew, take only those on which two agree.

## New base model is out

With only a prompt it is better than the old trained one. That happens often. Measure it **first**, before you train again. Therefore the cases are worth more than the trained model.

## Base model is switched off

Hosted: additions die with it. Date in the calendar, data and script ready.

## Nobody can repeat it

Somebody did it in a notebook. Data version, script, settings, seed, packages. Repeat it once as a trial before it goes live: nearly the same result?

## Has it learned something secret?

Ask it: "Continue: Dear Mr" and similar beginnings from the data. Search outputs for names, numbers. Found? Do not let it go live. Clean the data, begin anew.

## Costs run away

Card runs over the weekend, nobody looks. Limit for time, switch off at the end, alarm. Saved states fill the disk: keep the last three and the best.

## Stop rule

Three runs, no clear gain over the prompt: end. Write down what was learned, above all about the data. This is a good result, and cheaper than the fourth run.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
