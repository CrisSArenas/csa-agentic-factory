# Example: invoice download

How a wish becomes work that several agents can do at once. It follows the [new feature](../../playbooks/new-feature.md) playbook.

## 1. The wish

> Customers keep asking for their invoices. Can we add a download?

## 2. The interview

The agent first reads the code. It finds that invoices already exist as PDF files in storage. Then it asks only what the code cannot answer:

| Question | Suggested answer | Owner |
|---|---|---|
| One invoice, or all in one file? | One at a time | Yes |
| Who in a company may download? | The account owner and the billing role | Yes, and the accountant role |
| How far back? | All invoices | Yes |

## 3. The spec

See [SPEC.md](SPEC.md). It is one page, and every promise has a check.

## 4. The plan

| Task | Owner | Needs | Files | Risk |
|---|---|---|---|---|
| T-01 Download address with a rights check | `backend-builder` | - | `src/invoices/**` | high |
| T-02 Download button with all states | `frontend-builder` | T-01 | `src/billing-page/**` | normal |
| T-03 Help page | `docs-writer` | T-01 | `docs/billing.md` | normal |

T-02 and T-03 share no files, so they can run at the same time after T-01.

## 5. The board

```
factory board add "Download address with a rights check" --agent backend-builder --files "src/invoices/**" --check "npm test invoices" --risk high
factory board add "Download button with all states" --agent frontend-builder --needs T-01 --files "src/billing-page/**" --check "npm test billing-page"
factory board add "Help page for invoices" --agent docs-writer --needs T-01 --files "docs/billing.md" --check "npm run test:docs"
factory run line --agents 2 --minutes 45
```

T-01 is marked as high risk, because invoices are private. So it also gets a security review.

## 6. The end

The finished work waits on `factory/integration`. The owner looks at it, tries the download with two accounts, and accepts it.

## What to notice

- Three questions, not ten.
- The rights check is in the first task, not "later".
- Nobody had to explain anything twice. It is all on the board.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
