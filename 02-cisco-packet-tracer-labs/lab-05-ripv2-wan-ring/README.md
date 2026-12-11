# Lab 05 - RIPv2 WAN ring with VLSM and central DHCP

| File | Original name |
|---|---|
| `ripv2-wan-ring.pkt` | `WAN (Ring).pkt` |

Generated tables: [`topology.md`](topology.md). Redacted configs: [`configs/`](configs/).

## What it is

Four Cisco 2911 routers connected in a ring by /30 serial links, each with two LANs, all addressed from `192.168.10.0/24` using /27, /28 and /30 blocks. All four run RIPv2. A single DHCP server serves every LAN through `ip helper-address`. The file holds 8 switches, 16 PCs, a laptop and three servers.

| Device label | Hostname | LANs |
|---|---|---|
| Router5 | `majorwz1` | 192.168.10.0/27 (Gi0/0), 192.168.10.32/27 (Gi0/1) |
| Router6 | `majorwz2` | 192.168.10.64/27 (Gi0/0, DHCP server `.66`), 192.168.10.96/27 (Gi0/1) |
| Router8 | `majorwz3` | 192.168.10.144/28 (Gi0/0), 192.168.10.160/28 (Gi0/1, DNS server `.162`) |
| Router7 | `majorwz4` | 192.168.10.176/28 (Gi0/0, web server `.178`), 192.168.10.192/28 (Gi0/1) |

Ring links:

| Link | Subnet | Addresses |
|---|---|---|
| Router5 Se0/0/0 - Router6 Se0/0/0 | 192.168.10.128/30 | .129 / .130 |
| Router6 Se0/0/1 - Router8 Se0/0/1 | 192.168.10.16/30 | .18 / .17 |
| Router8 Se0/0/0 - Router7 Se0/0/0 | 192.168.10.48/30 | .50 / .49 |
| Router7 Se0/0/1 - Router5 Se0/0/1 | 192.168.10.80/30 | .82 / .81 |

## Key configuration (identical on all four routers)

```
router rip
 version 2
 no auto-summary
 network 192.168.10.0
```

Each LAN interface has `ip helper-address 192.168.10.66`. The DHCP server holds eight pools, one per LAN, each with the matching router interface as default gateway.

## Observations

**Consistent**

- The routers' RIP configuration is identical, and every ring link has matching /30 addresses on both ends.
- Each serial link has an explicit `clock rate 9600` on exactly one end.
- Every DHCP pool's default gateway equals the router interface on that LAN.
- The ring gives each router two possible paths to every other router (not tested).

**Worth checking**

1. **Overlapping address ranges.** Three serial /30s sit inside LAN /27 blocks: `192.168.10.16/30` inside `192.168.10.0/27`, `192.168.10.48/30` inside `192.168.10.32/27`, and `192.168.10.80/30` inside `192.168.10.64/27`. Router5 has `ip dhcp excluded-address` entries for the first two ranges (`.16 - .19` and `.48 - .51`), but it has no DHCP pool of its own (DHCP is on the server), and the server's pools still include all three ranges; `.80 - .83` has no exclusion at all. A cleaner plan would place the serial links in unused space, for example `192.168.10.208/30`, `.212/30`, `.216/30`, `.220/30`.
2. **No DNS handed out by DHCP.** Every server pool has DNS `0.0.0.0`, so clients get an address and gateway but no DNS server.
3. **DNS record points at a router.** The DNS server's record `major.local` resolves to `192.168.10.161`, which is Router8's Gi0/1 address (the DNS server itself is `.162`). The web server also has DNS enabled, with `major.org` -> `192.168.10.178`.
4. **Management:** enable password in clear text; line passwords only; no SSH.

## Not verified

RIP route propagation, failover when a ring link is removed, DHCP leases on each LAN and name resolution were not captured. `show ip route`, a ping across the ring and a failover test would turn this into a verified lab.
