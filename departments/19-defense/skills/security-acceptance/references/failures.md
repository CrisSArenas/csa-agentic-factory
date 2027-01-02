# The gate is green, and something happened

| Sign | Cause | How to prove it | Repair |
|---|---|---|---|
| A foreign record was visible, and line 1 is green | The test checks one kind of record, and the hole is in another | List all kinds, compare with the test | Let the test go through **all** routes with a number, from the list of the framework |
| The test is always green | It was never red | Switch the protection off: still green | Repair the test, then look at all others written on the same day |
| The test passes, because the user does not exist | 404 comes for another reason | The right user gets 404 too | Each test has a pair: the right person gets it, the wrong one does not |
| The proof "tried on 3 March" is two years old | No end for proofs | `acceptance_check.py` with the field `valid_days` | 90 days for restores, 365 for the rest |
| The list and the product differ | The list lives in a document | Compare three lines with the code | Into the repository, next to the code |
| A release went out with an open line | The gate only warns | The pipeline shows yellow | Make it required. An exception needs a name |
| The supplier proves everything with screenshots | No one can repeat it | Ask for the command | Proof is what **you** can run |
| 60 lines are "partly" | The sentences are too large | "Logs are complete": what would be missing? | Cut them, and remove those that stop nothing |

## What to do on the evening before a launch

The gate is red, and everyone wants to go live. Do not discuss the gate. Discuss the line:

| Question | If the answer is |
|---|---|
| What happens if this is used on the first day? | Money or foreign data is lost: the line stays, or the function is switched off |
| Can we start without this function? | Often yes. An export can come a week later |
| Who accepts it, until when? | A name and a date go into the file, and the gate is green for the right reason |

Write down the decision in the file itself. A sentence in a chat is gone in March, when someone asks why.

## The trap: the test that tests the test

```python
def test_foreign_invoice():
    response = client.get("/invoices/999999")     # does not exist for anyone
    assert response.status_code == 404
```

This is green in an application without any protection. The right form needs two people and **one** record:

```python
def test_foreign_invoice(alice, bob):
    invoice = make_invoice(owner=alice)
    assert client.as_(alice).get(f"/invoices/{invoice.id}").status_code == 200
    assert client.as_(bob).get(f"/invoices/{invoice.id}").status_code == 404
```

## The trap: accepted forever

"Accepted by management" without a date is the most comfortable sentence in security. Give every accepted risk an end, at most a year. When the date comes, the gate becomes red, and someone must decide again. That is not a mistake of the gate. That is its purpose.

## The trap: green means secure

The list says that known promises hold. It says nothing about what no one thought of. So write at the top of the page: "These 22 lines are proven. Not looked at: the old phone app, load, employees with bad intentions." Who reads only green will be surprised one day.
