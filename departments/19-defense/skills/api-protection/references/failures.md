# When limits hit the wrong ones

| Sign | Cause | How to prove it | Repair |
|---|---|---|---|
| A whole company gets 429 | Counted by address, and 400 people share one | The refused requests have different accounts | Count by account. Keep the address only for requests without a login |
| The limit is on, and the copying goes on | Many accounts, each below the limit | Accounts made in the same hour, same pattern, no orders | A limit for new accounts, and for everyone together on this route |
| The limit does nothing | A second way: old version, direct address of the server, another domain | Send the request past the gateway | Close the way, or count in the program |
| With three servers, people get three times as much | Each server counts alone | Send 300 requests and count the good ones | Count in one place |
| The phone app breaks after an error | It repeats at once, without a pause, all phones at the same time | The log shows waves with equal distance | Growing pauses with chance in the app. Until then a clear `Retry-After` |
| Payments happen twice | The caller repeated after a time limit | Two entries with the same order, seconds apart | A key for each request, stored with the answer |
| The signature of a webhook is always wrong | The framework parsed the body and wrote it again | Compare the length of both bodies | Use the raw bytes |
| The limit store is down, and nothing works | No decision for this case | Stop it in the test system | Decide for each route: open or closed |
| The bill of the AI provider tripled, no alarm | Requests were counted, not cost | Cost for each account on that day | A limit in money, for an account and for an hour |

## The trap: blocking addresses

It feels good, because the numbers fall at once. A few minutes later they come from elsewhere. And mobile networks put thousands of people behind one address. Use addresses to slow down, for minutes, never as the only answer.

## The trap: the secret in the app

"Only our app knows the key." Everything in an app can be read by anyone who has it. So the key says which app it claims to be, and nothing more. The protection must work even if the key is known to everyone.

## The trap: too polite

A page size that the caller may choose, without an upper end. Everything works for years, until someone asks for 1,000,000. Test it yourself: what does your interface answer to the largest number you can think of?

## When someone copies your data

First ask what hurts: load, or the data itself? Load is solved by limits. If the data is the product, think about what must be visible without a login at all. Legal steps are a matter for the owner and a lawyer. Blocking a real customer by mistake is worse than being copied for a day longer.
