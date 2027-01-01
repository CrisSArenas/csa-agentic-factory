# When it gets difficult

## The automatic check finds 900 problems

Nearly always few causes. Group by component and by rule: 600 of them may be the same gray in the footer. Repair the shared component, and run it again. Then look at the order: who is shut out?

## The design has too little contrast

Do not argue about taste. Show numbers, and offer two or three neighboring colors that fulfil the limit. `contrast.py` calculates them. Often it is enough to use the brand color for surfaces and large text, and a darker shade for small text.

## "The focus ring is ugly"

Design it, and do not delete it. With `:focus-visible` it appears with the keyboard, and usually not with a mouse click. So both sides get what they want.

## A foreign part is the problem

Map, payment, chat, cookie banner. What you can do:

1. Look for settings and newer versions.
2. Report it to the provider, with the rule and the way to repeat it.
3. Offer another way: address as text beside the map, mail beside the chat.
4. For a new purchase: ask for the report about accessibility, and try it yourself.

For your user it does not matter who built the part.

## Overlays promise everything

A script that makes a page "accessible at once" does not repair a missing keyboard way, and it sometimes disturbs real screen readers. Spend the money for repairs.

## Contradicting results

NVDA says something else than VoiceOver. First check if your code follows the standard. If so, test the most common combinations of your users, and note the difference. Do not build tricks for a single program if they damage the others.

## The product is old and large

Nobody repairs 300 pages at once. This order works:

1. New things are built correctly, from today on.
2. The shared components.
3. The three to five most important tasks.
4. What users report.
5. The rest when it is touched anyway.

Publish openly what does not work yet, and how people can get help. In some places the law demands such a statement.

## Law

In many countries there are duties, for authorities and also for many companies. In the European Union, the rules of the European Accessibility Act have applied since 28 June 2025 for many products and services. What applies to you is a question for lawyers. Your part: an honest list with rule numbers.

## "For whom are we doing this?"

For people with a disability, and also with a broken arm, in bright sun, with a baby on the arm, with a slow connection, or at the age of 75. But you do not need the last argument. That somebody can order something is enough.

## Nobody has experience with screen readers

An hour of practice is enough for the main tasks. For more, invite people who use one each day, and pay them. Five of them find things in one afternoon that no tool sees. Do not let them test what the automatic check already finds.

## It gets worse again

Then it depends on one person. Put the automatic check into CI, use tested components, and add one line to the review: "Did somebody do this with the keyboard?"

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
