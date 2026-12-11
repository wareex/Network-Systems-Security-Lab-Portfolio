# Lab 05 - generated topology reference

Auto-extracted from the saved Packet Tracer file(s) `ripv2-wan-ring.pkt` (saved with Packet Tracer 9.0.1.0858). This is a static reading of the saved configuration, not a simulation run.

**Inventory:** 1x Laptop Laptop-PT, 16x Pc PC-PT, 4x Router 2911, 3x Server Server-PT, 8x Switch 2960-24TT

## Routers

| Device | Hostname | Model | Interface | Address | Notes |
|---|---|---|---|---|---|
| Router5 | majorwz1 | 2911 | GigabitEthernet0/0 | 192.168.10.1/27 | DHCP relay to 192.168.10.66 |
| Router5 | majorwz1 | 2911 | GigabitEthernet0/1 | 192.168.10.33/27 | DHCP relay to 192.168.10.66 |
| Router5 | majorwz1 | 2911 | Serial0/0/0 | 192.168.10.129/30 | clock rate 9600 set |
| Router5 | majorwz1 | 2911 | Serial0/0/1 | 192.168.10.81/30 | clock rate 9600 set |
| Router6 | majorwz2 | 2911 | GigabitEthernet0/0 | 192.168.10.65/27 | DHCP relay to 192.168.10.66 |
| Router6 | majorwz2 | 2911 | GigabitEthernet0/1 | 192.168.10.97/27 | DHCP relay to 192.168.10.66 |
| Router6 | majorwz2 | 2911 | Serial0/0/0 | 192.168.10.130/30 | - |
| Router6 | majorwz2 | 2911 | Serial0/0/1 | 192.168.10.18/30 | - |
| Router7 | majorwz4 | 2911 | GigabitEthernet0/0 | 192.168.10.177/28 | DHCP relay to 192.168.10.66 |
| Router7 | majorwz4 | 2911 | GigabitEthernet0/1 | 192.168.10.193/28 | DHCP relay to 192.168.10.66 |
| Router7 | majorwz4 | 2911 | Serial0/0/0 | 192.168.10.49/30 | clock rate 9600 set |
| Router7 | majorwz4 | 2911 | Serial0/0/1 | 192.168.10.82/30 | - |
| Router8 | majorwz3 | 2911 | GigabitEthernet0/0 | 192.168.10.145/28 | DHCP relay to 192.168.10.66 |
| Router8 | majorwz3 | 2911 | GigabitEthernet0/1 | 192.168.10.161/28 | DHCP relay to 192.168.10.66 |
| Router8 | majorwz3 | 2911 | Serial0/0/0 | 192.168.10.50/30 | - |
| Router8 | majorwz3 | 2911 | Serial0/0/1 | 192.168.10.17/30 | clock rate 9600 set |

Interfaces without an IP address (unused or not yet configured): Router5: 1, Router6: 1, Router7: 1, Router8: 1.

## Switches

Switch5 (2960-24TT), Switch6 (2960-24TT), Switch7 (2960-24TT), Switch8 (2960-24TT), Switch9 (2960-24TT), Switch10 (2960-24TT), Switch11 (2960-24TT), Switch12 (2960-24TT). Saved with default configuration (no VLAN, port or management changes found).

## End devices and servers

| Device | Type | Address | Default gateway | Addressing |
|---|---|---|---|---|
| DHCP/27 | Server | 192.168.10.66/27 | 192.168.10.65 | static |
| DNS | Server | 192.168.10.162/28 | 192.168.10.161 | static |
| Laptop0 | Laptop | - | - | DHCP client |
| PC0 | Pc | - | - | DHCP client |
| PC1 | Pc | - | - | DHCP client |
| PC2 | Pc | - | - | DHCP client |
| PC3 | Pc | - | - | DHCP client |
| PC4 | Pc | - | - | DHCP client |
| PC5 | Pc | - | - | DHCP client |
| PC6 | Pc | - | - | DHCP client |
| PC7 | Pc | - | - | DHCP client |
| PC8 | Pc | - | - | DHCP client |
| PC9 | Pc | - | - | DHCP client |
| PC10 | Pc | - | - | DHCP client |
| PC11 | Pc | - | - | DHCP client |
| PC12 | Pc | - | - | DHCP client |
| PC13 | Pc | - | - | DHCP client |
| PC14 | Pc | - | - | DHCP client |
| PC15 | Pc | - | - | DHCP client |
| WEB SERVER | Server | 192.168.10.178/28 | 192.168.10.177 | static |

## Server services (as saved)

**DHCP/27**
- DHCP pool `serverPool1a`: 192.168.10.0/27, range 192.168.10.2 - 192.168.10.31, gateway 192.168.10.1, DNS 0.0.0.0
- DHCP pool `serverPool1b`: 192.168.10.32/27, range 192.168.10.34 - 192.168.10.63, gateway 192.168.10.33, DNS 0.0.0.0
- DHCP pool `serverPool2b`: 192.168.10.96/27, range 192.168.10.98 - 192.168.10.127, gateway 192.168.10.97, DNS 0.0.0.0
- DHCP pool `serverPool`: 192.168.10.64/27, range 192.168.10.67 - 192.168.10.95, gateway 192.168.10.65, DNS 0.0.0.0
- DHCP pool `serverPool3b`: 192.168.10.160/28, range 192.168.10.163 - 192.168.10.175, gateway 192.168.10.161, DNS 0.0.0.0
- DHCP pool `serverPool3a`: 192.168.10.144/28, range 192.168.10.146 - 192.168.10.158, gateway 192.168.10.145, DNS 0.0.0.0
- DHCP pool `serverPool4b`: 192.168.10.192/28, range 192.168.10.194 - 192.168.10.206, gateway 192.168.10.193, DNS 0.0.0.0
- DHCP pool `serverPool4a`: 192.168.10.176/28, range 192.168.10.179 - 192.168.10.191, gateway 192.168.10.177, DNS 0.0.0.0

**DNS**
- DNS service on, records: `major.local` A -> 192.168.10.161

**WEB SERVER**
- DNS service on, records: `major.org` A -> 192.168.10.178
- HTTP service on

## Links

| Device A | Port | Device B | Port | Medium |
|---|---|---|---|---|
| PC1 | FastEthernet0 | Switch5 | FastEthernet0/2 | Copper straight-through |
| PC0 | FastEthernet0 | Switch5 | FastEthernet0/3 | Copper straight-through |
| Switch6 | FastEthernet0/2 | PC2 | FastEthernet0 | Copper straight-through |
| Switch6 | FastEthernet0/3 | PC3 | FastEthernet0 | Copper straight-through |
| Switch6 | FastEthernet0/4 | Laptop0 | FastEthernet0 | Copper straight-through |
| DHCP/27 | FastEthernet0 | Switch8 | FastEthernet0/2 | Copper straight-through |
| Switch8 | FastEthernet0/3 | PC7 | FastEthernet0 | Copper straight-through |
| Switch8 | FastEthernet0/4 | PC4 | FastEthernet0 | Copper straight-through |
| PC5 | FastEthernet0 | Switch7 | FastEthernet0/2 | Copper straight-through |
| Switch11 | FastEthernet0/2 | PC9 | FastEthernet0 | Copper straight-through |
| Switch7 | FastEthernet0/4 | PC6 | FastEthernet0 | Copper straight-through |
| PC8 | FastEthernet0 | Switch11 | FastEthernet0/3 | Copper straight-through |
| Switch12 | FastEthernet0/3 | PC10 | FastEthernet0 | Copper straight-through |
| PC12 | FastEthernet0 | Switch10 | FastEthernet0/2 | Copper straight-through |
| Switch10 | FastEthernet0/3 | PC13 | FastEthernet0 | Copper straight-through |
| WEB SERVER | FastEthernet0 | Switch9 | FastEthernet0/2 | Copper straight-through |
| Switch9 | FastEthernet0/3 | PC15 | FastEthernet0 | Copper straight-through |
| Switch9 | FastEthernet0/4 | PC14 | FastEthernet0 | Copper straight-through |
| Switch5 | FastEthernet0/1 | Router5 | GigabitEthernet0/0 | Copper straight-through |
| Switch6 | FastEthernet0/1 | Router5 | GigabitEthernet0/1 | Copper straight-through |
| Switch8 | FastEthernet0/1 | Router6 | GigabitEthernet0/0 | Copper straight-through |
| Router6 | GigabitEthernet0/1 | Switch7 | FastEthernet0/1 | Copper straight-through |
| Router8 | GigabitEthernet0/1 | Switch12 | FastEthernet0/1 | Copper straight-through |
| Switch9 | FastEthernet0/1 | Router7 | GigabitEthernet0/0 | Copper straight-through |
| Router7 | GigabitEthernet0/1 | Switch10 | FastEthernet0/1 | Copper straight-through |
| Router5 | Serial0/0/0 | Router6 | Serial0/0/0 | Serial (WAN) |
| Router8 | Serial0/0/1 | Router6 | Serial0/0/1 | Serial (WAN) |
| Switch12 | FastEthernet0/4 | PC11 | FastEthernet0 | Copper straight-through |
| DNS | FastEthernet0 | Switch12 | FastEthernet0/2 | Copper straight-through |
| Router8 | GigabitEthernet0/0 | Switch11 | FastEthernet0/1 | Copper straight-through |
| Router7 | Serial0/0/0 | Router8 | Serial0/0/0 | Serial (WAN) |
| Router5 | Serial0/0/1 | Router7 | Serial0/0/1 | Serial (WAN) |
