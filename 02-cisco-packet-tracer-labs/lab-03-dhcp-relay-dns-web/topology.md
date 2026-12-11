# Lab 03 - generated topology reference

Auto-extracted from the saved Packet Tracer file(s) `dhcp-relay-dns-web.pkt` (saved with Packet Tracer 9.0.1.0858). This is a static reading of the saved configuration, not a simulation run.

**Inventory:** 8x Pc PC-PT, 2x Router 2901, 3x Server Server-PT, 4x Switch 2960-24TT

## Routers

| Device | Hostname | Model | Interface | Address | Notes |
|---|---|---|---|---|---|
| Router0 | NSS | 2901 | GigabitEthernet0/0 | 192.168.0.1/26 | DHCP relay to 192.168.0.3 |
| Router0 | NSS | 2901 | GigabitEthernet0/1 | 192.168.0.65/26 | DHCP relay to 192.168.0.3 |

Interfaces without an IP address (unused or not yet configured): Router0: 2, Router1: 4.

## Switches

Switch0 (2960-24TT), Switch1 (2960-24TT), Switch2 (2960-24TT), Switch3 (2960-24TT). Saved with default configuration (no VLAN, port or management changes found).

## End devices and servers

| Device | Type | Address | Default gateway | Addressing |
|---|---|---|---|---|
| DHCP SERVER | Server | 192.168.0.3/26 | 192.168.0.1 | static |
| DNS Server | Server | 192.168.0.2/26 | 192.168.0.1 | static |
| PC0 | Pc | - | - | DHCP client |
| PC1 | Pc | - | - | DHCP client |
| PC2 | Pc | - | - | DHCP client |
| PC3 | Pc | - | - | not configured |
| PC4 | Pc | - | - | not configured |
| PC5 | Pc | - | - | not configured |
| PC6 | Pc | - | - | not configured |
| PC7 | Pc | - | - | not configured |
| Web SERVER | Server | 192.168.0.67/26 | 192.168.0.65 | static |

## Server services (as saved)

**DHCP SERVER**
- DHCP pool `serverPool`: 192.168.0.0/26, range 192.168.0.5 - 192.168.0.63, gateway 192.168.0.1, DNS 192.168.0.2
- DHCP pool `serverPool1`: 192.168.0.64/26, range 192.168.0.66 - 192.168.0.124, gateway 192.168.0.65, DNS 192.168.0.2

**DNS Server**
- DNS service on, records: `chisco.com` A -> 192.168.0.67, `nss` A -> 192.168.0.1

**Web SERVER**
- HTTP service on

## Links

| Device A | Port | Device B | Port | Medium |
|---|---|---|---|---|
| PC0 | FastEthernet0 | Switch0 | FastEthernet0/1 | Copper straight-through |
| Switch0 | FastEthernet0/2 | Router0 | GigabitEthernet0/0 | Copper straight-through |
| Switch0 | FastEthernet0/3 | PC1 | FastEthernet0 | Copper straight-through |
| Router0 | GigabitEthernet0/1 | Switch1 | FastEthernet0/1 | Copper straight-through |
| Switch1 | FastEthernet0/2 | PC2 | FastEthernet0 | Copper straight-through |
| Switch1 | FastEthernet0/3 | PC3 | FastEthernet0 | Copper straight-through |
| DNS Server | FastEthernet0 | Switch0 | FastEthernet0/4 | Copper straight-through |
| DHCP SERVER | FastEthernet0 | Switch0 | FastEthernet0/5 | Copper straight-through |
| Switch1 | FastEthernet0/4 | Web SERVER | FastEthernet0 | Copper straight-through |
| Router1 | Serial0/0/0 | Router0 | Serial0/0/0 | Serial (WAN) |
| Switch3 | FastEthernet0/1 | Router1 | GigabitEthernet0/0 | Copper straight-through |
| Switch2 | FastEthernet0/1 | Router1 | GigabitEthernet0/1 | Copper straight-through |
| PC5 | FastEthernet0 | Switch2 | FastEthernet0/2 | Copper straight-through |
| Switch2 | FastEthernet0/3 | PC4 | FastEthernet0 | Copper straight-through |
| Switch3 | FastEthernet0/2 | PC6 | FastEthernet0 | Copper straight-through |
| Switch3 | FastEthernet0/3 | PC7 | FastEthernet0 | Copper straight-through |
