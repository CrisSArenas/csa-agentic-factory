# Example: a wave of stolen passwords

*The case is made up. The numbers add up.*

**Monday, 7:40:** a shop with 90,000 customers. "Our login is slow, and support has 30 calls: orders that nobody made."

## 1. What is happening?

| Since Sunday 22:00 | Number |
|---|---|
| Login tries | 412,000 |
| Different accounts | 388,000 |
| Of these, existing at the shop | 21,300 |
| Successful | 640 |

Many accounts, one try each, from 9,000 addresses. So no one is guessing. Someone has a list of stolen passwords from another website and tries which ones fit here. 640 of 21,300 is 3%.

## 2. Limit the harm

8:05: orders with a **new** delivery address need a confirmation by mail. This stops the damage without locking anyone out. 8:20: sessions of the 640 are ended, and they get a message with a clear text.

Of the 640 accounts, 37 had ordered something to a foreign address. 34 parcels were still in the warehouse. 3 were gone.

## 3. A wrong idea, given up

"We block the addresses!" The first 2,000 were blocked. The wave went on from others within four minutes, and 60 customers behind a mobile network could not get in any more. Taken back at 9:10.

What the tries had in common was something else: every one of them went **directly** to the login function, without loading the page before. And all passwords were right somewhere else.

## 4. What helped

| Step | When | Effect |
|---|---|---|
| The login needs a value from the page before | Monday 11:00 | Tries fall by 96% for some hours, then they adapt |
| Passwords are compared with a list of known stolen ones at login. If one is found: confirmation by mail | Tuesday | Successful strangers: from 3% to almost 0 |
| New device: a message, and a code for orders above 100 | Wednesday | 2 tries reported by customers |
| Passkeys offered after login | Two weeks later | 11% of active customers in three months |

The second step was the most important one. It works even if the tries look perfectly normal.

## 5. The door behind it

While looking, someone tried the recovery: the old app for phones had its own function, without any limit, and it said "address unknown". The whole list of customers could have been checked there. Closed on Tuesday. It was not part of the attack, and it would have been part of the next one.

## 6. Messages

640 people got the truth: "Someone signed in with your password, which was probably stolen from another website. We ended the session. Please choose a new one. Your payment data was not visible." 212 answered. Most of them said thank you.

## 7. Afterwards

Tests: 20 wrong passwords, a stolen one, a used link, an old session after the change, an unknown address, the old app. Alarm: share of failed logins above 30% for ten minutes. In March it rang again. This time support had no calls.
