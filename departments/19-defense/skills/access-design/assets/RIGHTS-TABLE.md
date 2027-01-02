# Rights: NAME OF THE APPLICATION

Signed by: NAME, ROLE, DATE. Empty means **no**.

| Thing, action | Visitor | Customer | Team admin | Support | Program |
|---|---|---|---|---|---|
| Invoice, read | no | own company | own company | with reason, 1 hour | no |
| Invoice, change | no | no | until sent | no | no |
| ... | no | no | no | no | no |

**Whose is it?** The owner of each thing and the column that says so:

| Thing | Belongs to | Column |
|---|---|---|
| Invoice | Company | `invoices.company_id` |
| ... | ... | ... |

**Where is it decided?** One place: FILE OR DATABASE RULE

**Special cases:** deputies, people who leave, deleted accounts, links that are shared, exports, files

**Questions that are open:** QUESTION, who answers, until when
