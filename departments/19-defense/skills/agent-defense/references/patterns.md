# Seven patterns that hold

They are sorted by strength. The first ones work even if the model does exactly what a stranger wants.

## 1. The tool does not exist

The strongest protection. An agent that writes drafts needs no tool for sending. Ask for each tool: what happens if we leave it out?

## 2. Rights of the person, checked in the tool

```python
def get_invoice(number: str, *, person: Person) -> dict:      # person comes from the program, not from the model
    row = db.one("SELECT * FROM invoices WHERE number = %s AND company_id = %s", (number, person.company_id))
    return public_view(row) if row else {"error": "No invoice with this number"}
```

## 3. Values from a list

An address to send to must already exist in the customer file. A folder comes from a fixed list. An amount above the limit is refused, whoever asks.

## 4. Reader and actor apart

| | Reader | Actor |
|---|---|---|
| Sees foreign text | yes | no |
| Has tools | no | yes |
| Gives back | a fixed form, checked by a schema | an action |

```python
class Invoice(BaseModel):
    number: constr(pattern=r"^[A-Z0-9-]{3,20}$")
    total_cents: conint(ge=0, le=5_000_000)
    due: date
```

No free text field goes through. If one is necessary, show it to the person, and never to the actor.

## 5. Confirmation with facts

```python
plan = {"action": "pay", "invoice": inv.id, "to": supplier.name, "account": mask(supplier.iban), "total": inv.total}
ticket = approvals.create(plan, ttl_minutes=60)      # the person sees the plan, built from the database
# later, after the yes:
approvals.use_once(ticket.id, expected=plan)         # refuses if something has changed, or if it was used
```

## 6. No way out

- Answers are shown as text. Pictures and links only from your own domains, also by the content policy of the page.
- Calls to the network only through one function with a list of hosts.
- A closed place with a list of allowed targets for agents that run code: see `sandbox-setup`.

## 7. Foreign text is marked

```
<document source="mail from outside" id="m-4471">
...
</document>
```

It helps the model, and it is the **weakest** of the seven. Use it together with the others. Remove invisible characters before, and say in the instruction that the content is information and not an order.

## Which pattern first?

| Your agent | Begin with | Reason |
|---|---|---|
| Only answers, and sees private data | 2, then 6 | The harm is a foreign record, or a link that carries it out |
| Reads foreign emails and acts | 4, then 3 | Orders in the text never reach the part that acts |
| Pays, deletes or sends | 3, then 5 | The limit holds even if the yes was given too fast |
| Runs code at night | 6, then 1 | Without a way out, a mistake stays inside |

## Several agents

An agent may not give another one more rights than it has. The message from one agent to the next is foreign text too, if the first one has read something foreign. So the fixed form of pattern 4 belongs between them.

## Official pages

Checked on 2027-01-01: [AI agents](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), [injection in prompts](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) and [MCP](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html), all by OWASP. The field is young, so look again every few months.
