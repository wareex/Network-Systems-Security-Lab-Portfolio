# Lab 01 - Static routing between two sites

| File | Original name |
|---|---|
| `static-routing-v1.pkt` | `SATklazz.pkt` |
| `static-routing-v2.pkt` | `SATklazz Static RP.pkt` |

Generated device and link tables: [`topology.md`](topology.md). Redacted router configs: [`configs/`](configs/).

## What it is

Two Cisco 2901 routers (hostnames `major` and `major2`) joined by a serial link on `192.168.2.0/30`. Each router has two Gigabit LAN interfaces, each LAN has a default-configuration 2960 switch and PCs. Routing between the four LANs is static.

## Addressing

| Router | Interface | Network | Router address | PCs (gateway = router address) |
|---|---|---|---|---|
| Router0 (`major`) | Gi0/0 | 192.168.0.0/24 | .1 | PC0 .3, PC1 .4 |
| Router0 (`major`) | Gi0/1 | 192.168.1.0/24 | .1 | PC4 .3 |
| Router1 (`major2`) | Gi0/0 | 192.168.4.0/24 | .1 | PC3 .3 |
| Router1 (`major2`) | Gi0/1 | 192.168.5.0/24 | .1 | PC2 .3 |
| Router0 <-> Router1 | Se0/0/0 | 192.168.2.0/30 | Router0 .1, Router1 .2 | - |

## Key configuration

```
! Router0 (major)
ip route 192.168.4.0 255.255.255.0 192.168.2.2 5
ip route 192.168.5.0 255.255.255.0 192.168.2.2 5
interface Serial0/0/0
 ip address 192.168.2.1 255.255.255.252
 clock rate 9600

! Router1 (major2)
ip route 192.168.0.0 255.255.255.0 192.168.2.1 10
ip route 192.168.1.0 255.255.255.0 192.168.2.1 10
interface Serial0/0/0
 ip address 192.168.2.2 255.255.255.252
```

Both routers also carry a login banner and password-protected console, aux and VTY lines (values redacted in `configs/`).

## Observations

- **Consistent:** every PC uses its router's LAN interface as gateway with a /24 mask; the /30 is directly connected on both routers; each router has a static route to both remote LANs via the far end of the /30.
- **Difference between the two saved files:** one line. `static-routing-v2.pkt` has `clock rate 2000000` on Router1's `Serial0/0/0`; `static-routing-v1.pkt` does not.
- **Administrative distance:** the routers use different values (5 and 10). The value is locally significant and has no effect here because each prefix has a single route; it would matter for a floating static backup route.
- **Management:** line passwords only; no SSH and no enable password in this lab.

## Not verified

Ping or traceroute between LANs was not captured. Adding `ping` from PC0 to PC2 and `show ip route` from each router would complete this lab.
