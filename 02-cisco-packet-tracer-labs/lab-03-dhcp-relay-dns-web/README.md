# Lab 03 - DHCP relay, DNS and web servers

| File | Original name |
|---|---|
| `dhcp-relay-dns-web.pkt` | `klz.pkt` |

Generated tables: [`topology.md`](topology.md). Redacted configs: [`configs/`](configs/).

## What it is

A site built around Router0 (hostname `NSS`, a 2901) with two /26 LANs carved from `192.168.0.0/24`:

| LAN | Router interface | Hosts |
|---|---|---|
| 192.168.0.0/26 | Gi0/0 `192.168.0.1` | DNS server `.2`, DHCP server `.3`, PC0, PC1 (DHCP clients) |
| 192.168.0.64/26 | Gi0/1 `192.168.0.65` | Web server `.67`, PC2, PC3 |

Both router LAN interfaces carry `ip helper-address 192.168.0.3`, so clients on either LAN can get addresses from the single DHCP server.

## Services as saved

- **DHCP server (`192.168.0.3`):** pool `serverPool` for `192.168.0.0/26` (range .5 - .63, gateway .1, DNS .2) and pool `serverPool1` for `192.168.0.64/26` (range .66 - .124, gateway .65, DNS .2).
- **DNS server (`192.168.0.2`):** A records `chisco.com` -> `192.168.0.67` (web server) and `nss` -> `192.168.0.1` (router).
- **Web server (`192.168.0.67`):** HTTP enabled.

## Router management

Hostname `NSS`, domain name `NSS.local`, a local privileged user, banner, and VTY lines set to `login local` with `transport input ssh`.

## Observations

- **Relay appears to have been exercised:** the DHCP server's lease table holds three leases, including one from the second pool (`192.168.0.66`), which is consistent with a client on the second LAN being served through the relay.
- **Second site is cabled but not configured:** Router1 (hostname `Router`), two switches and four more PCs are connected through a serial link, but Router0's serial interfaces and all of Router1's interfaces have no IP address, and those PCs have no addressing. Nothing beyond Router0's two LANs is functional in this snapshot.
- **Possible address conflict:** the web server's static `192.168.0.67` sits inside `serverPool1`'s range (.66 - .124) with no reservation or exclusion.
- **Hardening gaps:** the enable password is stored in clear text (no `service password-encryption`, no `enable secret`); RSA key generation and `ip ssh version 2` are not visible in the saved configuration.

## Not verified

Lease assignment, name resolution (`chisco.com`) and web access from a client were not captured.
