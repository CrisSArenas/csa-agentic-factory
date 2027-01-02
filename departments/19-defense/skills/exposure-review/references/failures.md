# When the review goes wrong

| Sign | Cause | How to prove it | Repair |
|---|---|---|---|
| The list is short and everyone is happy | Only one source was used | Compare with the certificate logs. Names appear that no one mentioned | Use at least five sources |
| A closed system still answers | A second way: IPv6, another balancer, a CDN, an old address | Ask for the name from a phone: `nslookup NAME`, both kinds of address | Close each way, then test again |
| Customers call after closing | A connection that runs once a month | Look at the counters over one month end before closing | Open it again at once, write down who uses it, plan a better way |
| The same thing is open again next week | It is built by code, and the code was not changed | Search for it in Terraform or in the pipeline | Change it there. Add a rule that forbids it |
| The comparison shows 200 differences each month | Addresses that change by themselves | Look at the kind: most are balancers of the cloud | Write names instead of addresses into the table |
| "Unknown" is in 30 lines | No one dared to ask | Count them for the management | Two days of announcement, then closed |
| A stranger reports an opening before you | The review runs too seldom | Compare the date of the report with your last run | Every week for storage and databases, every month for the rest |
| The scan reached a system of another company | An old address was used | The owner of the address is someone else | Stop, tell them honestly, correct the list. Check the owner first next time |

## The trap: "it has a password"

A login page for administration that is open to everyone **looks** protected. But three things can go wrong, and only one of them is a weak password: a hole in the page itself, a password that was stolen elsewhere, and a default account that no one changed.

So "it has a login" is not a reason to stay open. The question is who needs to reach the login page at all. For administration, the answer is never "the whole internet".

## The trap: "it is only a test system"

Ask two things. Where does its data come from? Often it is a copy of the real database from last year. And what can it reach? Often it is in the same network as production, with the same passwords.

A test system with real data is a production system without protection.

## If you find signs of a stranger

An unknown account, files no one made, strange connections to the outside: stop here. Do not close, do not clean, do not restart. Save what you saw with the time, and call `soc-lead`. The skill `security-incident` takes over.
