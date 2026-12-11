# Lab 02 - Static routing, VLSM re-addressing snapshot

| File | Original name |
|---|---|
| `static-routing-vlsm-snapshot.pkt` | `Dynamic RP.pkt` |

Generated tables: [`topology.md`](topology.md). Redacted configs: [`configs/`](configs/).

## What it is

The file is named "Dynamic RP", but **no dynamic routing protocol is configured in it**: there is no `router rip`, only static routes. Compared with Lab 01 version 1, the router configurations differ in exactly two lines, both Router0's LAN addresses:

| Interface | Lab 01 (v1) | This file |
|---|---|---|
| Router0 Gi0/0 | 192.168.0.1/24 | 192.168.0.1/**26** |
| Router0 Gi0/1 | 192.168.1.1/24 | **192.168.0.65/26** |

The two /26 networks are the first two blocks of `192.168.0.0/24` (`192.168.0.0/26` and `192.168.0.64/26`), the same split worked by hand in the subnetting notes.

## Observations

The change was applied to Router0 only, so the rest of the file is still the Lab 01 design:

- PC0 and PC1 keep a /24 mask against a /26 router interface.
- PC4 still has `192.168.1.3` with gateway `192.168.1.1`, an address that no longer exists on Router0.
- Router1's static routes still point at `192.168.0.0/24` and `192.168.1.0/24`.

This reads as an unfinished step toward a VLSM and dynamic-routing exercise. The completed dynamic-routing work is in [Lab 05](../lab-05-ripv2-wan-ring/). This file is kept as a record of the intermediate step and is **not** a working lab as saved.

## To finish it

Update the PC addresses, masks and gateways to the new /26 blocks, replace the Router1 static routes with the new prefixes (or switch both routers to RIPv2 as in Lab 05), then capture `ping` and `show ip route` output.
