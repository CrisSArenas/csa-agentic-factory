# The runbook for the night

A template. Each step has: time, what, who, how do I see that it is right, and how do I go back.

## Two weeks before

| | Ready? |
|---|---|
| Trial move twice, with a clock. Times are in the plan | yes / no |
| TTL of the names to 300 | yes / no |
| Partners told: new addresses for their firewalls, certificates, time | yes / no |
| Users told: when, what, whom to call | yes / no |
| No other changes from now on. In nothing that touches it | yes / no |
| Numbers from before are stored: answer time, errors, load, rows, sums | yes / no |
| Accounts of **all** helpers tried in the new place | yes / no |
| Backup of the old one, and a restore was tried | yes / no |
| Who decides? Who stands in for them? | name, name |

## The night

| Time | Step | Who | Right, if | Back |
|---|---|---|---|---|
| 22:00 | Call is open. All there? Go or not? | Lead | All say yes | Nothing has happened |
| 22:10 | Page "we are moving" | A | Visible from outside | Away again |
| 22:15 | Stop writing: programs off, jobs off, queues empty | B | Number of open connections = 0 | On again |
| 22:30 | Last changes are copied | C | Delay 0, then stop copying | Start the old one again |
| 22:50 | Compare: rows and sums of the 10 most important tables | C | Equal | Start the old one again |
| 23:10 | Start in the new place, **without** the outside | B | Health, log without errors | Start the old one again |
| 23:30 | Ten tests by people who know the program | D | List is green | Start the old one again, decide at 23:45 |
| 0:15 | **Point of return: go on, or back?** | Lead | | The old one is still untouched |
| 0:20 | Names to the new place | A | Answers from five resolvers | TTL 300: back after 5 minutes |
| 0:30 | Page away. Jobs on | B | First real request | From here on, data arise in the new place |
| 0:30 to 2:00 | Look: errors, speed, queue, mail, printing | All | Like before | Back only until the first real order, then repair forward |
| 2:00 | Close. Who is there at 7:00? | Lead | List of open points is written | see above |

## Two rules

1. **After the point of return, going back costs data**, if the new place has accepted some. So before: decide if they will be copied back, or if it will only go forward. Write it down.
2. The lead asks, decides and writes the times. And types nothing.

## The morning

- 7:00: two people of each application are there, **before** the first users
- One place for reports. Everything gets a number
- 10:00, 14:00, 17:00: short look at numbers and list
- What comes after days: month end, backup, weekly jobs, the partner who comes only on Thursdays. Put them into the calendar

## Compare

```sql
SELECT COUNT(*), SUM(amount), MIN(created_at), MAX(created_at), SUM(CASE WHEN note IS NULL THEN 1 ELSE 0 END) FROM orders;
```

The same question on both sides. Plus ten records by hand, with special letters, very old ones, and one with empty fields.

## The end

| Day | |
|---|---|
| 1 | Old one: only reading, or off the network |
| 14 | Log of the old one: who still asks? |
| 30 | Switched off. Date for deleting is announced |
| 60 | Last backup, checked. Deleted. Contract ended. Accounts, names, rules, certificates removed |
