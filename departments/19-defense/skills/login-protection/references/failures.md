# When login, sessions or recovery fail

| Sign | Cause | How to prove it | Repair |
|---|---|---|---|
| Thousands of failed logins from many addresses, each account once or twice | Stolen passwords from elsewhere are being tried | Share of successful ones among them, by country and device | Compare with known stolen ones, ask more from new devices, second factor. Blocking addresses alone does not help |
| "I did not order that" | An account was taken over | Login from a new device before the order, mail address changed | End sessions, recovery with the old address, `soc-lead`. Look for the same device elsewhere |
| After changing the password, the stranger is still in | Old sessions live on | Two browsers, change in one, try the other | End all other sessions on each change |
| Customers are locked out, and no one tried a wrong password | Someone locks accounts on purpose | Failed tries for one account from a strange source | Slow down instead of locking, count by source too |
| People are signed out all the time | A time limit without activity of 15 minutes for a shop | Ask how long a normal visit takes | Longer, and ask again only for dangerous things |
| The link for recovery "does not work" | A program in the mail opened it first and used it up | The log shows a visit within a second | The link opens a page, and only the button uses it |
| Two accounts for one person | Login with Google, and before that with a password | The same address twice | Connect them only after the person has confirmed both |
| The page is fast for unknown addresses and slow for known ones | The password is only checked if the account exists | Measure 50 times each | Always do the same work |
| Signing in with a provider fails for some | The return address differs by one sign | The message names it | Exact addresses, one for each environment |

## The trap: "we have a second factor"

Ask three questions. Is it **demanded**, or only offered? Does recovery go around it? Does the old app, or the interface for partners, go around it? In most products one of the three answers is yes, and attackers find it faster than the developers.

## The trap: a captcha as the answer

A captcha stops simple programs and annoys everyone. It does not help against stolen passwords that are right. Use it as one of several signs, after some failed tries, and not for every login. Think of people who cannot see or hear it.

## The trap: the person without a phone

Someone loses the phone with the second factor. If there is no good way back, support will invent one, under pressure, on a Saturday. So plan it: backup codes that are shown once, a second passkey, or a check that takes two days and sends messages to all known addresses. Slow is fine here. A stranger hates to wait.

## When accounts were taken over

Count them, end their sessions, keep the evidence, tell the people what happened and what they should do. Call `soc-lead`, and the person for data protection. Do not write "your password was weak" if the cause was your recovery.
