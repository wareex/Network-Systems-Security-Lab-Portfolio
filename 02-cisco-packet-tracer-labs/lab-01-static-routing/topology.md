# Lab 01 - generated topology reference

Auto-extracted from the saved Packet Tracer file(s) `static-routing-v1.pkt`, `static-routing-v2.pkt` (saved with Packet Tracer 9.0.1.0858). This is a static reading of the saved configuration, not a simulation run.

**Inventory:** 5x Pc PC-PT, 2x Router 2901, 4x Switch 2960-24TT

## Routers

| Device | Hostname | Model | Interface | Address | Notes |
|---|---|---|---|---|---|
| Router0 | major | 2901 | GigabitEthernet0/0 | 192.168.0.1/24 | - |
| Router0 | major | 2901 | GigabitEthernet0/1 | 192.168.1.1/24 | - |
| Router0 | major | 2901 | Serial0/0/0 | 192.168.2.1/30 | clock rate 9600 set |
| Router1 | major2 | 2901 | GigabitEthernet0/0 | 192.168.4.1/24 | - |
| Router1 | major2 | 2901 | GigabitEthernet0/1 | 192.168.5.1/24 | - |
| Router1 | major2 | 2901 | Serial0/0/0 | 192.168.2.2/30 | - |

Interfaces without an IP address (unused or not yet configured): Router0: 1, Router1: 1.

## Switches

Switch0 (2960-24TT), Switch1 (2960-24TT), Switch2 (2960-24TT), Switch3 (2960-24TT). Saved with default configuration (no VLAN, port or management changes found).

## End devices and servers

| Device | Type | Address | Default gateway | Addressing |
|---|---|---|---|---|
| PC0 | Pc | 192.168.0.3/24 | 192.168.0.1 | static |
| PC1 | Pc | 192.168.0.4/24 | 192.168.0.1 | static |
| PC2 | Pc | 192.168.5.3/24 | 192.168.5.1 | static |
| PC3 | Pc | 192.168.4.3/24 | 192.168.4.1 | static |
| PC4 | Pc | 192.168.1.3/24 | 192.168.1.1 | static |

## Links

| Device A | Port | Device B | Port | Medium |
|---|---|---|---|---|
| PC1 | FastEthernet0 | Switch0 | FastEthernet0/1 | Copper straight-through |
| Router0 | GigabitEthernet0/0 | Switch0 | FastEthernet0/2 | Copper straight-through |
| Switch2 | FastEthernet0/1 | Router0 | GigabitEthernet0/1 | Copper straight-through |
| PC0 | FastEthernet0 | Switch0 | FastEthernet0/3 | Copper straight-through |
| Router1 | GigabitEthernet0/0 | Switch1 | FastEthernet0/1 | Copper straight-through |
| Router1 | GigabitEthernet0/1 | Switch3 | FastEthernet0/1 | Copper straight-through |
| Switch1 | FastEthernet0/2 | PC3 | FastEthernet0 | Copper straight-through |
| Switch3 | FastEthernet0/2 | PC2 | FastEthernet0 | Copper straight-through |
| Switch2 | FastEthernet0/2 | PC4 | FastEthernet0 | Copper straight-through |
| Router0 | Serial0/0/0 | Router1 | Serial0/0/0 | Serial (WAN) |
