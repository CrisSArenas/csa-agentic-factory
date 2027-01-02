# Example: accepting a customer portal from a supplier

*The case is made up. The numbers add up.*

**Situation:** an agency delivers a portal for 4,000 customers. The contract says: "The portal is developed according to the current state of security." The start is on Thursday.

## 1. The sentence in the contract cannot be wrong

So it also cannot be checked. On Monday the owner and the agency sit together for an hour and write what it means **here**. 22 lines. The agency says yes to all: "Of course."

## 2. First round

| State | Lines |
|---|---|
| Proven by a test the agency already had | 6 |
| Tried together, works, no test yet | 7 |
| Tried together, does not work | 5 |
| No one knows | 4 |
| **Sum** | **22** |

The five that do not work:

- The export of invoices contains all customers, if the filter is left out
- After a change of the password, the phone stays signed in
- The recovery says "address unknown"
- Debug is on, error pages show the query
- The backup has never been restored

## 3. A wrong idea, given up

"We go live on Thursday and repair the five by the end of the month. It is only a small risk, no one knows the address of the export."

Someone asked: how would we show that no one knows it? The address is in the code of the page, which every browser loads. And "small" was wrong too: 4,000 customers with address and sums. So each of the five was looked at alone, with one question: what happens if it is used on the first day?

Export, debug: not acceptable. Password, recovery, backup: acceptable for two weeks, with a name.

## 4. Until Thursday

| Day | Done |
|---|---|
| Tuesday | Export and debug repaired. Tests, each seen red first |
| Wednesday | Tests for the 7 lines that only worked. During this, one turned out to be empty: it asked for an invoice that did not exist for anyone |
| Wednesday evening | The 4 unknown ones: 3 work, 1 (limits) is open |

Proven on Thursday morning: 6 + 2 + 7 + 3 = 18. Open: password, recovery, backup, limits = 4. 18 + 4 = 22.

## 5. The page for the decision

"18 of 22 proven. Open with a date and a name: sessions after a change of password (Ana, 20 January), text of the recovery (Ana, 20 January), restore (Jo, tomorrow), limits (agency, 27 January). Not looked at: the phone app." Signed by the head of product. The start was on Thursday.

## 6. The gate

On 21 January the pipeline stopped a release: "sessions: accepted until 2027-01-20, now open". Ana had finished it two days before, and had forgotten the line. Ten minutes. The gate had done exactly what it was for.

**Half a year later** the agency rebuilt the export. The test for line 2 became red on a Tuesday afternoon, in a branch. No one outside ever heard of it.
