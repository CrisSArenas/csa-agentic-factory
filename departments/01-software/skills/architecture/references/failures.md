# Designs that hurt

## A. Services that must be released together

Ten services, and each change touches four. This is one program with a slow network in between. Way out: join those that always change together. Nobody will miss the border.

## B. Everybody reads everybody's tables

Nobody can change a column anymore. Way out, step by step: list who reads what (log of the database), an official view for others, then ask by interface, then close. One table for each month.

## C. Two truths

Customer address in shop and in accounting, both can be changed. Decide: **one** owner. The other one gets copies and a link "change it there". Differences: list, by hand, once.

## D. Nobody understands what happens

One click sends an event, seven listen, two send new ones. Draw it once. Where must it be **certain** and in order? There a visible flow with a state. Events only for "others might be interested".

## E. Flexible, and nothing fits

Table with `entity, attribute, value`, engine for rules, own language for settings. Each simple question needs half a day. Way out: the five kinds that really exist become five tables.

## F. The framework is the design

Logic lives in controllers, hooks, templates. Take the rules out as normal functions. Then they can be tested, and survive the framework.

## G. Too early

Designed for a million users. There are 400. Each change costs three times as much. Take away what nobody uses. It is allowed.

## H. Too late

Product runs, and a border is missing that one needs: rights by customer, time zones, several currencies, deleting. These four are really hard to add later. Ask for them on the **first** day: will it ever be needed? Then at least the field is there.

## I. "We write it anew"

It takes two to three times as long as planned, and the old one goes on living and changing meanwhile. Nearly always better: new parts beside it, one way after the other led over, old one shrinks. Good reasons for completely new: small (below three months), or nobody may run the old one anymore.

## J. Nobody has decided

"It has grown like this." Look at it: three to five sentences, what it is today, and what counts as wrong. Also a late decision helps the next person.

## K. Design by committee

14 boxes, one for each person in the room. Somebody must own it. Others say what hurts them. One decides.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
