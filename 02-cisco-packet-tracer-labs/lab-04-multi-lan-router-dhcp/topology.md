# Lab 04 - generated topology reference

Auto-extracted from the saved Packet Tracer file(s) `multi-lan-router-dhcp.pkt` (saved with Packet Tracer 9.0.1.0858). This is a static reading of the saved configuration, not a simulation run.

**Inventory:** 15x Pc PC-PT, 1x Router 2911, 2x Server Server-PT, 3x Switch 2950-24

## Routers

| Device | Hostname | Model | Interface | Address | Notes |
|---|---|---|---|---|---|
| Router0 | Major | 2911 | GigabitEthernet0/0 | 172.16.0.1/18 | - |
| Router0 | Major | 2911 | GigabitEthernet0/1 | 172.16.64.1/18 | - |
| Router0 | Major | 2911 | GigabitEthernet0/2 | 172.16.128.1/18 | - |

## Switches

Switch1 (2950-24), Switch2 (2950-24), Switch3 (2950-24). Saved with default configuration (no VLAN, port or management changes found).

## End devices and servers

| Device | Type | Address | Default gateway | Addressing |
|---|---|---|---|---|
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
| Server0 | Server | 172.16.128.2/18 | 172.16.128.1 | static |
| Server1 | Server | - | - | not configured |

## Server services (as saved)

**Server0**
- DHCP pool `serverPool`: 172.16.128.0/18, range 172.16.128.0 - 172.16.129.255, gateway 0.0.0.0, DNS 0.0.0.0
- DHCP pool `pool2`: 172.16.128.0/18, range 172.16.128.0 - 172.16.130.0, gateway 172.16.128.1, DNS 172.16.0.10
- HTTP service on

**Server1**
- DNS service on, no records
- HTTP service on

## Links

| Device A | Port | Device B | Port | Medium |
|---|---|---|---|---|
| Switch1 | FastEthernet0/1 | PC3 | FastEthernet0 | Copper straight-through |
| Switch1 | FastEthernet0/2 | PC1 | FastEthernet0 | Copper straight-through |
| PC0 | FastEthernet0 | Switch1 | FastEthernet0/3 | Copper straight-through |
| PC10 | FastEthernet0 | Switch3 | FastEthernet0/1 | Copper straight-through |
| PC11 | FastEthernet0 | Switch3 | FastEthernet0/2 | Copper straight-through |
| PC12 | FastEthernet0 | Switch3 | FastEthernet0/3 | Copper straight-through |
| Switch3 | FastEthernet0/4 | PC13 | FastEthernet0 | Copper straight-through |
| PC14 | FastEthernet0 | Switch3 | FastEthernet0/5 | Copper straight-through |
| PC5 | FastEthernet0 | Switch2 | FastEthernet0/1 | Copper straight-through |
| PC6 | FastEthernet0 | Switch2 | FastEthernet0/2 | Copper straight-through |
| PC7 | FastEthernet0 | Switch2 | FastEthernet0/3 | Copper straight-through |
| PC8 | FastEthernet0 | Switch2 | FastEthernet0/4 | Copper straight-through |
| PC9 | FastEthernet0 | Switch2 | FastEthernet0/5 | Copper straight-through |
| Server0 | FastEthernet0 | Switch1 | FastEthernet0/4 | Copper straight-through |
| Switch1 | FastEthernet0/5 | Router0 | GigabitEthernet0/0 | Copper straight-through |
| Switch3 | FastEthernet0/6 | Router0 | GigabitEthernet0/1 | Copper straight-through |
| PC2 | FastEthernet0 | Switch1 | FastEthernet0/7 | Copper straight-through |
| PC4 | FastEthernet0 | Switch1 | FastEthernet0/6 | Copper straight-through |
| Switch2 | FastEthernet0/6 | Router0 | GigabitEthernet0/2 | Copper straight-through |
| Server1 | FastEthernet0 | Switch1 | FastEthernet0/8 | Copper straight-through |
