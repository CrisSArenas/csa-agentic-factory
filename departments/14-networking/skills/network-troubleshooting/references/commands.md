# Commands for each system

They only read, unless it says otherwise. Replace `NAME`, `ADDRESS` and `PORT`.

## Names

| Question | Linux, Mac | Windows (PowerShell) |
|---|---|---|
| What does my system get? | `getent hosts NAME` (Linux), `dscacheutil -q host -a name NAME` (Mac) | `Resolve-DnsName NAME` |
| What does this server say? | `dig NAME @SERVER` | `Resolve-DnsName NAME -Server SERVER -DnsOnly` |
| Who is responsible, step by step? | `dig +trace NAME` | not built in |
| Is the signature the problem? | `dig +cd NAME` | `Resolve-DnsName NAME -DnssecCd` |
| Does TCP work? | `dig +tcp NAME` | `Resolve-DnsName NAME -TcpOnly` |
| Which servers do I use? | `resolvectl status` (Linux), `scutil --dns` (Mac) | `Get-DnsClientServerAddress` |

`dig` does not read the hosts file. Your programs do. When they disagree, look there.

## Way and port

| Question | Linux | Mac | Windows |
|---|---|---|---|
| Which way is used? | `ip route get ADDRESS` | `route -n get ADDRESS` | `Test-NetConnection ADDRESS -DiagnoseRouting` |
| Is the port open? | `nc -vz NAME PORT` | `nc -vz NAME PORT` | `Test-NetConnection NAME -Port PORT` |
| Steps on the way | `mtr -rwc 50 NAME` | `traceroute NAME` | `Test-NetConnection NAME -TraceRoute` |
| The same way as web traffic | `sudo traceroute -T -p 443 NAME` | `sudo traceroute -P tcp -p 443 NAME` | not built in |
| Who listens here? | `ss -ltnp` | `lsof -nP -iTCP -sTCP:LISTEN` | `Get-NetTCPConnection -State Listen` |
| Open connections | `ss -tan state established` | `netstat -an -p tcp` | `Get-NetTCPConnection -State Established` |

## Largest packet

| Linux | Mac | Windows |
|---|---|---|
| `ping -M do -s 1472 ADDRESS` | `ping -D -s 1472 ADDRESS` | `ping -f -l 1472 ADDRESS` |

1472 + 8 (ICMP) + 20 (IPv4) = 1500. Go down in steps until it passes. On Linux, `-D` means something else: it prints the time.

## Encryption

```
openssl s_client -connect NAME:443 -servername NAME -showcerts -verify_return_error </dev/null
```

- `-servername` sends the name. Without it you may see the wrong certificate.
- `-showcerts` shows what the server **sends**. That is how you find a missing part of the chain.

## Web, with the time of each step

```
curl -sS -o /dev/null -w 'name %{time_namelookup}\nconnect %{time_connect}\nencryption %{time_appconnect}\nfirst byte %{time_starttransfer}\ntotal %{time_total}\ncode %{http_code}\n' https://NAME/
```

Each time counts from the **start**. So encryption alone is `time_appconnect` minus `time_connect`.

| Want | Use |
|---|---|
| Test one server behind a load balancer | `curl --resolve NAME:443:ADDRESS https://NAME/` |
| Only IPv4, or only IPv6 | `curl -4`, `curl -6` |
| Without a proxy | `curl --noproxy '*'` |

On Windows use `curl.exe`, because in old PowerShell versions `curl` is another command. Write `NUL` in place of `/dev/null`.

## Capture (ask first)

| System | Command |
|---|---|
| Linux, Mac | `sudo tcpdump -ni any -c 200 -w case.pcap 'host ADDRESS and port PORT'` (on a Mac, name the interface) |
| Windows | `pktmon filter add -i ADDRESS -p PORT`, then `pktmon start --capture`, later `pktmon stop` and `pktmon etl2pcap PktMon.etl` |

- Always with a filter and an end. A full disk is the next incident.
- The file can contain passwords and private data. Store it safely, share it only with those who need it, and delete it.

## Linux counters

```
nstat -az | grep -E 'ListenOverflows|ListenDrops|RetransSegs'
sysctl net.netfilter.nf_conntrack_count net.netfilter.nf_conntrack_max
ip -s link show DEVICE
```

One number says little. Look twice, with some time between them. The question is if it **rises**.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
