# Where forgotten things are found

Each source knows something the others do not. Five of them together find nearly everything. Write beside each line which source it came from, because that shows you which source to trust next time.

## The sources

| Source | What it knows | How to ask |
|---|---|---|
| DNS zones | Names you gave yourself | Export each zone from the provider. Ask the registrar for **all** domains, also parked ones |
| Public certificate logs | Every name that ever got a public certificate | Search for your domain at [crt.sh](https://crt.sh) |
| Cloud lists | Addresses, balancers, storage, functions | One query for each account and region, see below |
| Bills and credit cards | Services no one in IT knows | Ask accounting for a year of software and hosting |
| Firewalls and balancers | What is passed on to the inside | Export rules with their counters |
| Code and pipelines | Names of systems in settings | Search for `https://` and for your own domains |
| People | "The thing for the trade fair in 2023" | Ask in each team for one name of an old project |

## Cloud, read-only

```
aws ec2 describe-network-interfaces --query "NetworkInterfaces[?Association.PublicIp].[Association.PublicIp,Description]" --output table
aws elbv2 describe-load-balancers --query "LoadBalancers[?Scheme=='internet-facing'].[DNSName,Type]" --output table
aws s3control get-public-access-block --account-id ACCOUNT
az network public-ip list --query "[].{ip:ipAddress,name:name,group:resourceGroup}" -o table
gcloud compute addresses list --filter="status=IN_USE AND addressType=EXTERNAL"
gcloud run services list --format="table(metadata.name,status.url)"
```

Repeat them for **every** region and account. Most forgotten machines are in a region no one uses any more.

## Things that are easily missed

- **Old domains.** If you let one expire, someone else can buy it and receive its mail.
- **Names that point to nothing.** A name that leads to a service you gave up can be taken over by a stranger. Delete the name first, then the service.
- **Preview and test pages.** They often have real data and no login.
- **Storage.** A public bucket does not appear in any list of servers.
- **IPv6.** A machine can be closed for IPv4 and open for IPv6.
- **Mail senders, forms and chats** at other companies, under your name.
- **Equipment in offices:** cameras, printers, door systems, a router of a supplier with its own line.

## What to write for each thing

Address, kind, owner, reason, since when, login, data. If you do not know the owner, write "unknown" and the name of the person who will find out, with a date.

## Official pages

Checked on 2027-01-01: [Attack surface analysis](https://cheatsheetseries.owasp.org/cheatsheets/Attack_Surface_Analysis_Cheat_Sheet.html) by OWASP describes how to map and watch what strangers can reach. [API9:2023](https://owasp.org/API-Security/editions/2023/en/0xa9-improper-inventory-management/) explains why old and unlisted interfaces are a risk of their own. The commands of the cloud providers change, so look at their pages on the day.
