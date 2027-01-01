# Firewall decisions

## Where should the rule live?

| Place | Good for | Know |
|---|---|---|
| Between zones, on the firewall | Large borders: users to servers, company to internet | Does not see traffic inside a zone |
| On each machine (security group, host firewall) | Exact: only the shop may reach the database | Many rules. Only with names and code |
| On the subnet (network ACL) | A coarse extra wall: this subnet never talks to that one | In AWS it does not remember connections. So the answers need a rule too |
| In the application or proxy | By person, page, method | Does not protect the machine itself |

Two layers are good: a few coarse rules at the border, and exact ones at the machine. Five layers with the same rule are five places to forget.

## In the cloud

- Refer to **groups**, and not to addresses: "group `shop-db` allows 5432 from group `shop-web`". Then it grows and shrinks by itself.
- Nobody uses the default group.
- No administration open to `0.0.0.0/0`. For access, use the session service of the cloud, or an access by identity (`vpn-zero-trust`).
- Changes only by code. A rule that reports each open group to the world, each day.

## Outgoing traffic

Most networks are open to the outside, and that is how attackers talk home. Steps, from easy to strict:

1. Servers in the data zone: nothing to the internet. At all.
2. Other servers: only through a proxy or a list of names (updates, payment provider).
3. Everything else: log it, and look at the ten largest and the ten strangest targets each week.
4. DNS only to your own servers. Otherwise, data leaves as names.

Filtering by address is hard for services in large clouds: their addresses change each day. Use names with a proxy, or the lists that the provider offers.

## Deny: drop or reject?

| | Drop, without an answer | Reject, with an answer |
|---|---|---|
| From the internet | Yes | |
| Inside | | Yes. Programs see the error at once, and nobody waits two minutes |

## Order

1. Access for administration, exact, so that you never lock yourself out
2. Denials that always hold: known bad addresses, zone A never to zone B
3. Frequent and exact permissions
4. Wider ones
5. Deny all, with log

Most firewalls take the **first** rule that fits. Security groups in AWS have no order: all permissions add up, and there is no denial. Network ACLs take the lowest number.

## Which kind of firewall?

| Kind | Sees | Take it for |
|---|---|---|
| By address and port, with memory | Connections | Between most zones |
| By application and user ("next generation") | Also the kind of traffic, and the person | Users to the internet, large borders |
| For web applications (WAF) | Single web requests | In front of public websites. It gives time until the hole in the program is repaired. It does not repair it |

Opening encrypted traffic to look inside: possible for the devices of the company. It breaks some apps, it is a legal question (banks, health, private use), and the firewall itself becomes a very attractive target. Decide it with the people for law and for staff.

## How long does a rule live?

| Kind | End |
|---|---|
| Test, project, external company | A date. The firewall or a script switches it off |
| Operation | Checked each year by the owner. No answer: switched off after a warning |
| Emergency at night | 7 days. Then a proper request |

## Checked

Checked on 2027-01-01: [security groups in AWS](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html), [network ACLs in AWS](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html), [firewall guide of NIST, SP 800-41](https://csrc.nist.gov/pubs/sp/800/41/r1/final). The numbers of days are common practice, and no rule.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
