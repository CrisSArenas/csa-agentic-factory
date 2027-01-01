# Harmless tests

Each one through the real entrance, with two invented users. Expect what **shall** be, and not only "no error".

| Hole | Test | Right is |
|---|---|---|
| Others' records | User B asks for the record of A | 404, **and** the record is unchanged, and nothing of A is in the answer |
| Rights | Normal user calls the address for administrators, each method | 403, state unchanged |
| SQL | `O'Brien` is found. `' OR '1'='1` finds nothing | Same number of rows as expected |
| Script in a page | Name `<b id=bluebird>` | Appears as text, `querySelector('#bluebird')` is empty |
| Command | File name `a;touch bluebird.txt` | File `bluebird.txt` does not exist |
| Path | `../../marker.txt` (own mark outside) | 400, content does not appear |
| Request into the own network | Address of an own test server on `127.0.0.1` | Server got no call. Also after a redirect |
| Upload | Small file that grows large when unpacked (limit +1) | Refused, memory stays |
| Two at once | 20 redeem the same voucher | Exactly one wins |
| Login | 30 wrong attempts | Slowed down, real user can still get in |
| Session | Password changed | Old session no longer valid |

## Example

```python
def test_user_cannot_read_invoice_of_another(client, ana, ben, invoice_of_ana):
    answer = client.get(f"/api/invoices/{invoice_of_ana.id}/pdf", auth=ben)
    assert answer.status_code == 404
    assert invoice_of_ana.number not in answer.text

def test_owner_can_still_read_it(client, ana, invoice_of_ana):
    assert client.get(f"/api/invoices/{invoice_of_ana.id}/pdf", auth=ana).status_code == 200
```

Always the pair: the stranger gets nothing, **and** the owner still gets it. Otherwise `return 404` for all would be green.

## Four outputs

```
git stash push -- src/invoices.py      # or: git revert -n, old version
pytest tests/security/test_invoices.py   -> 1 failed, 1 passed
git stash pop
pytest tests/security/test_invoices.py   -> 2 passed
```

Keep the message of the red one: does it fail because of the **hole** (200 instead of 404), or because of a typing error?

## Collection

Own folder `tests/security/`, runs each time. Name describes the rule, and not the number of the report. Number as a comment, when it is public.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
