# Example: a coupon for each order

*Made up, to show the way. The shop, the code and the numbers are invented.*

## The order

"Customers can enter one coupon for each order. It takes a fixed amount off." The change has 64 lines in three files. The author writes: "Tested, works."

## The important lines

```python
def apply_coupon(order_id, code):
    order = db.get_order(order_id)
    coupon = db.find_coupon(code)
    if order.coupon_id:                       # line 38
        raise AlreadyUsed()
    order.total = order.total - coupon.amount # line 41
    order.coupon_id = coupon.id
    db.save(order)
```

## Walking through with a value

Order of 80.00, coupon of 20.00. Result 60.00. This is right.

Now the unpleasant values:

| Try | Result | Judgment |
|---|---|---|
| Unknown code | `coupon` is empty, line 41 crashes with an internal error | Must fix: the customer sees a broken page |
| Coupon of 100.00 on an order of 80.00 | Total is -20.00 | Must fix: we would owe money |
| Two calls at the same time | See below | |
| Coupon that ended yesterday | Accepted | Must fix: the field `ends_at` exists and is not read |
| Order of somebody else | Accepted | Must fix: the customer is never compared |

**Two calls at the same time.** First thought: "the coupon counts twice." Followed by hand: both calls read 80.00, both calculate 60.00, and both save 60.00. The total is still right. The thought was wrong, and it does not go into the review as a problem. With two **different** coupons of 20.00 and 10.00, the last one wins, and the other one is marked as used in a second table. So it is real, but it is a different problem, and smaller.

This is the reason for the rule "prove each problem".

## Running

The checks: 212 passed. Looking at the new test: it uses a valid coupon on a large order, and nothing else. Deleting line 38 as a trial: all 213 tests still pass. So the most important rule, "one coupon", is not protected.

*(212 before the change, 213 with the new one.)*

## The report

```
Verdict:     not ready         Commit: 71c03de
Goal:        one coupon for each order, fixed amount off
Must fix:    1. coupons.py:36  an order of another customer is accepted
             2. coupons.py:41  the total can become negative (80 - 100 = -20)
             3. coupons.py:37  an unknown code gives an internal error
             4. coupons.py:37  ends_at is not checked
Should fix:  5. no test fails without line 38
             6. two different coupons at the same time: one is lost but used up
Questions:   7. does the coupon also count for shipping costs?
Good:        amounts are decimals, never floats
Ran:         all tests, five cases by hand
Not checked: the page in the browser
```

## What happened then

The author moved the rules into one place, loaded the order together with the customer, and limited the discount to the total. Four tests were added. Question 7 went to the owner: "No, only goods." That was one more line, and it would otherwise have come back as a complaint.

Second look: only the new lines and the callers. Verdict for commit `b8e1f02`: ready. Browser still not checked, and the author did that before the release.

## What can be learned

- "Tested, works" meant one case.
- The worst problem was in a line that looked harmless: loading the order.
- Following the code by hand removed one wrong finding before it cost trust.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
