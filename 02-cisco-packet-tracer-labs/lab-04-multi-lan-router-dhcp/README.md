# Lab 04 - Multi-LAN router with DHCP pools

| File | Original name |
|---|---|
| `multi-lan-router-dhcp.pkt` | `exercise.pkt` |

Generated tables: [`topology.md`](topology.md). Redacted config: [`configs/`](configs/).

## What it is

One Cisco 2911 (hostname `Major`) serving three LANs, each a /18 taken from `172.16.0.0/16`:

| LAN | Router interface | Switch | Devices |
|---|---|---|---|
| 172.16.0.0/18 | Gi0/0 `172.16.0.1` | Switch1 | PC0-PC4, Server0, Server1 |
| 172.16.64.0/18 | Gi0/1 `172.16.64.1` | Switch3 | PC10-PC14 |
| 172.16.128.0/18 | Gi0/2 `172.16.128.1` | Switch2 | PC5-PC9 |

The fourth /18 (`172.16.192.0/18`) is unused.

## Key configuration

```
ip dhcp pool pool0
 network 172.16.0.0 255.255.192.0
 default-router 172.16.0.1
 dns-server 172.16.0.10
ip dhcp pool pool1
 network 172.16.64.0 255.255.192.0
 default-router 172.16.64.1
 dns-server 172.16.0.10
ip dhcp pool pool2
 network 172.16.128.0 255.255.192.0
 default-router 172.16.128.1
ip domain-name major.local
username admin privilege 15 secret <redacted>
line vty 0 4
 login local
 transport input ssh
```

All 15 PCs are DHCP clients.

## Observations

- **Server0 is on the wrong LAN for its address.** It is configured as `172.16.128.2/18` with gateway `172.16.128.1` (the Gi0/2 LAN) but is cabled to Switch1, which uplinks to Gi0/0 (`172.16.0.0/18`).
- **Server0 also runs DHCP pools** (`serverPool` and `pool2`) for `172.16.128.0/18`, duplicating the router's `pool2`.
- **DNS server address not present:** pools 0 and 1 hand out DNS `172.16.0.10`, but no device in the file has that address (Server1 has DNS enabled with no records and no address configured). `pool2` hands out no DNS server.
- **No `ip dhcp excluded-address` entries**, so gateway and server addresses are not protected from being leased.
- **Management:** SSH-only VTY with a local user, as in Lab 03; the enable password is stored in clear text and key generation is not visible in the saved config.

## Not verified

Lease assignment per LAN and cross-LAN connectivity were not captured.
