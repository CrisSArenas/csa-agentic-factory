# Network failures: sign, cause, proof, repair

Commands for each system are in [commands.md](commands.md).

## A. Names (DNS)

| Answer | Meaning | Next |
|---|---|---|
| `NXDOMAIN` | This name does not exist, says a server that should know | Typing error, missing record, or a wrong search ending |
| `NOERROR` without an address | The name exists, but not with this type | Asked for AAAA and only A exists, or the other way round |
| `SERVFAIL` | The server could not find out | The servers behind it are down, or the signature (DNSSEC) is wrong |
| `REFUSED` | The server does not want to answer you | Wrong server, or you are not in its allowed list |
| No answer | The question or the answer was lost | Port 53 is blocked, or the wrong server address |

### It works here and not there

- **Prove:** ask the same name at three servers: the one of the system, the one responsible for the zone, and a public one.
- **Different on purpose?** Many companies give inside and outside different answers. Then the question is why this machine asks the wrong server. With VPN this is the usual case.
- **Different by age?** An old answer is kept until its time (TTL) ends. This is also true for "does not exist". Creating a record does not help at once when someone asked for it a minute before.

### The signature is wrong (DNSSEC)

- **Sign:** `SERVFAIL`, but with checking switched off the answer comes.
- **Repair:** at the owner of the zone: an old key or a missing step after a change of provider. Do not switch off checking for everybody.

### Only large answers fail

- **Cause:** port 53 is open for UDP but not for TCP. Large answers need TCP, and every complete DNS server must support it.

## B. The connection is refused

Somebody said no, so the way to the host works.

1. Does the service run? `ss -ltnp` on the server.
2. On which address does it listen? `127.0.0.1:5432` accepts only the machine itself. `0.0.0.0` or `[::]` accepts from outside.
3. Right port? In containers, also the published one.
4. Is the waiting line full? On Linux, rising `ListenOverflows` mean that the program accepts too slowly. Look at the program, not at the network.
5. Does a firewall refuse actively? Compare the time: an answer faster than the way to the server came from something nearer.

## C. The connection times out

Nobody answered. Test in this order:

| Question | How to prove it |
|---|---|
| Is the address right? | Compare with the real address of the server |
| Which way does my machine choose? | `ip route get ADDRESS`. Wrong exit: VPN, a second network card, overlapping networks |
| Does the first packet arrive? | Capture on the server |
| Does the answer leave? | The same capture. If the answer leaves by another card, the firewall in between has never seen this connection and drops it |
| Is a cloud rule missing? | There are usually two places: at the machine and at the subnet. Some remember connections, and others need a rule for the way back too |

On Linux a program waits about two minutes before it gives up, because it tries six times. So "it hangs for two minutes" is often a dropped first packet.

## D. It connects, and then hangs

### Large packets do not pass (MTU)

- **Sign:** login works, and the first large page or file hangs. `curl` stops after the encryption begins. Often through VPN, tunnels or a new provider.
- **Cause:** somewhere on the way the limit is smaller, and the message "too large" is blocked by a firewall that drops all ICMP.
- **Prove:** send test packets that may not be cut. 1472 bytes of data plus 28 bytes of headers are 1500. If 1472 fails and 1372 works, the limit is in between.
- **Repair:** allow the ICMP messages that are needed (type 3 code 4 for IPv4, type 2 "packet too big" for IPv6). For tunnels, set the right MTU or limit the segment size (MSS) at the tunnel.
- **Never:** block all ICMP for IPv6. It needs these messages, and every link must carry at least 1280 bytes.

### It ends after some minutes without traffic

- **Cause:** a firewall, address translation or load balancer forgets quiet connections.
- **Prove:** the time until it breaks is always the same, for example 300 or 350 seconds.
- **Repair:** keep-alive in the program, more often than that time. Or a longer time at the device.

## E. Encryption fails (TLS)

| Message | Cause | Repair |
|---|---|---|
| Expired | Nobody renewed it, or the service was not loaded again after renewal | Renew, reload, and automate. Public certificates may now last 200 days at most, 100 from March 2027, and 47 from March 2029. Renewing by hand will stop working |
| Unable to get local issuer | The server does not send the certificate in the middle of the chain. Browsers often repair it, and programs don't | Send the full chain from the server |
| Name does not match | The certificate is for another name, or the client did not send the name (SNI) | Use the right name, not the address |
| Self-signed, only in the company | A company proxy opens the traffic | Install the company certificate in the **program**. Java, Python and Node often have their own list |
| No shared version or cipher | One side is very old | Update the old side. Do not weaken the new one |
| Everything "expired" at once | The clock of the client is wrong | Repair the time |

## F. The proxy answers, and the server does not

| Code | Meaning | Look at |
|---|---|---|
| 502 | The server behind it gave a wrong answer | Did it crash? Is it HTTP against HTTPS? Was the connection closed early? |
| 503 | Not ready or too busy | Health checks: does the check itself ask the right path? |
| 504 | No answer in time | Slow query, or traffic dropped between proxy and server |

**Random 502 under load:** often the server closes quiet connections earlier than the proxy. Set the keep-alive time of the server longer than that of the proxy.

## G. Only sometimes

Look for the rhythm first.

| Rhythm | Typical cause |
|---|---|
| Every second or third try | One of several servers or addresses is bad. Test each address alone |
| Only under load | A full table or not enough ports |
| Always after the same quiet time | A device forgets the connection (part D) |
| Every day at the same time | Backup, renewal of addresses or a scheduled job |
| Only large files | MTU (part D) |
| Only some users | Different DNS answer, or overlapping home network with the VPN |

### Full tables and ports

- **Connection table on a Linux firewall:** compare `nf_conntrack_count` with `nf_conntrack_max`. If full, new connections are dropped and old ones work.
- **Outgoing ports:** Linux uses 32768 to 60999 by default, Windows 49152 to 65535. A program that opens a new connection for each request uses them up, because closed ones stay blocked for a while. Reuse connections. Do not only add ports.

## H. It is slow

First find out which part is slow. `curl` can show the time of each step:

| Large step | Look at |
|---|---|
| Name | DNS server, or a search list that asks five wrong names first |
| Connect | Distance, or a lost first packet: exactly 1 or 3 seconds more is a retry |
| Encryption | Distance, or a busy server |
| First byte | The application, not the network |
| The rest | Bandwidth, loss or a small window on long distances |

If the first byte is the slow part, stop looking at the network. Give the numbers to the owner of the application.

## I. IPv6

- **Sign:** some programs wait 20 seconds or more, and browsers are quick. Browsers try both ways almost at once, and use the first one that works. So they hide the problem.
- **Prove:** test with IPv6 only, and with IPv4 only.
- **Repair:** repair the IPv6 route, or remove the AAAA record until it works. Switching IPv6 off on all machines only moves the problem.

## Checked

2026-12-31: [PMTUD](https://www.rfc-editor.org/rfc/rfc1191) and [for IPv6](https://www.rfc-editor.org/rfc/rfc8201), [DNS negative answers](https://www.rfc-editor.org/rfc/rfc2308), [DNS over TCP](https://www.rfc-editor.org/rfc/rfc7766), [TCP](https://www.rfc-editor.org/rfc/rfc9293), [Linux TCP settings](https://docs.kernel.org/networking/ip-sysctl.html), [connection table](https://docs.kernel.org/networking/nf_conntrack-sysctl.html), [Windows ports](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/default-dynamic-port-range-tcpip-chang), [HTTP codes](https://www.rfc-editor.org/rfc/rfc9110), [two address families](https://www.rfc-editor.org/rfc/rfc8305), [certificate lifetimes](https://github.com/cabforum/servercert/blob/main/docs/BR.md).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
