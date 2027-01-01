# Findings: write, prove, rate, and use scanners

## The format

Save findings in `.audit/findings.json`, as a list. `audit.py report` checks it.

```json
[{
  "id": "F-01",
  "title": "Any customer can read the invoices of others",
  "status": "confirmed",
  "severity": "high",
  "cwe": "CWE-862",
  "file": "src/invoices/download.py",
  "line": 41,
  "attacker": "Any logged-in customer",
  "path": "GET /invoices/{id} -> load_invoice(id) -> PDF. The id is a running number",
  "missing": "No check that the invoice belongs to the account of the user",
  "proof": "test_download.py::test_other_account gets 200 and the PDF",
  "against": "Looked at the router, the login filter, load_invoice and the database rules. None checks the account",
  "fix": "Load by id and account_id together. Answer 404 if nothing is found",
  "found_by": "hunter-2",
  "checked_by": "verifier-1"
}]
```

| Status | Must have | Must not have |
|---|---|---|
| `confirmed` | All parts above. `checked_by` is somebody else than `found_by` | |
| `needs proof` | `unknown`: what is missing to decide | A severity |
| `rejected` | `reason`: the line or setting that stops it | A severity |

## What counts as proof

From strong to weak:

1. A test that fails now and will pass after the repair
2. A request and its answer in a test environment
3. The complete way through the code, with each file and line, and each check that could have stopped it
4. "This pattern is dangerous." That is **not** proof. It is a lead

Proof stays harmless: your own test data, one record, nothing deleted.

## Severity

Ask two questions, and take the cell.

| | Easy: anyone, no special condition | Needs an account or a user who clicks | Hard: rare condition or many rights |
|---|---|---|---|
| **Takes over the system, or all data** | critical | high | medium |
| **Data or money of other users** | high | high | medium |
| **Small part of the data, or the service stops** | medium | medium | low |
| **Helps with another attack** | low | low | low |

Then ask what is special here. Does the same hole open a test system, or medical data? Write the reason in one sentence. If two people disagree, take the lower one and write down what would make it higher.

Do you need an official number? Use CVSS 4.0. Its own guide says that the base score shows severity and not risk. So add the facts about your environment.

## Order of repair

Severity is not the order. First come:

1. What is being used by attackers now. For known package problems, look at the [CISA list of exploited vulnerabilities](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
2. What anyone can reach from the internet
3. What one small change repairs in many places
4. Then by severity. For known package problems, [EPSS](https://www.first.org/epss/) estimates how likely an attack is in the next 30 days

## Scanners: leads, not results

| For | Tool | Command | Know before you use it |
|---|---|---|---|
| Code patterns | Semgrep | `semgrep scan` | The engine is open source. The rules of the company may be used for your own internal work. Selling a scan service with them needs a license |
| Data flow | CodeQL | `codeql database create`, then `codeql database analyze ... --format=sarif-latest` | Free for open-source code. **Private code needs a paid GitHub license** |
| Packages | OSV-Scanner | `osv-scanner scan -r .` | Asks an online database about your package names |
| Secrets | `factory gate`, Gitleaks | `gitleaks git` | Look at the history too |

- Ask the owner before you install a tool, or send anything to an online service.
- Most of them write [SARIF](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html), one common format. Group the results by file, and give them to the reviewer of that unit.
- Record which tools did **not** run, and why.

## Questions for the one who checks

- If I were the developer, how would I defend this code?
- Is there a test that proves the opposite?
- Does it also happen with the production settings?
- Is this one bug, or three names for the same one?

Checked on 2026-12-31: [CVSS 4.0](https://www.first.org/cvss/v4-0/user-guide), [Semgrep](https://docs.semgrep.dev/faq/overview), [CodeQL terms](https://github.com/github/codeql-cli-binaries/blob/main/LICENSE.md), [OSV-Scanner](https://google.github.io/osv-scanner/usage/), [CWE Top 25 of 2026](https://cwe.mitre.org/top25/archive/2026/2026_cwe_top25.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
