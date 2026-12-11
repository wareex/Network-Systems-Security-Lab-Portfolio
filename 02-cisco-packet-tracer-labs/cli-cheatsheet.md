# Cisco IOS command reference

Built from the author's notes (`original-notes/`) and the configs in the labs. Typos in the notes (`ip dchp`, `ip helper-addres`) are corrected here. Lines marked **†** are common additions that do **not** appear in the saved labs.

## Device basics

```
enable
configure terminal
 hostname R1
 banner motd @Authorised use only@
 enable secret <password>          ! † the saved labs use "enable password", which is stored in clear text
 line console 0
  password <password>
  login
 line vty 0 4
  password <password>
  login
```

## Interfaces and serial links

```
interface GigabitEthernet0/0
 ip address 192.168.0.1 255.255.255.0
 no shutdown

interface Serial0/0/0              ! /30 link: two usable addresses, no waste
 ip address 192.168.2.1 255.255.255.252
 clock rate 9600                   ! only on the DCE end of the cable
 no shutdown
```

Save with `do write memory` (`do w m`).

## Static routing

```
ip route <network> <mask> <next-hop> [administrative-distance]
ip route 192.168.4.0 255.255.255.0 192.168.2.2 5      ! as used in Lab 01
```

Default administrative distances: connected 0, static 1, EIGRP 90, OSPF 110, RIP 120.

## RIPv2 (as in Lab 05)

```
router rip
 version 2
 no auto-summary
 network 192.168.10.0
```

RIPv2 is classless (supports VLSM/CIDR); RIP's maximum metric is 15 hops.

## DHCP on the router

```
ip dhcp excluded-address 192.168.0.1 192.168.0.3
ip dhcp pool pool0
 network 192.168.0.0 255.255.255.248
 default-router 192.168.0.1
 dns-server <dns-ip>
```

## DHCP relay (central DHCP server on another subnet)

```
interface GigabitEthernet0/0
 ip helper-address <dhcp-server-ip>
```

## SSH-only management (as in Labs 03 and 04)

```
ip domain-name <domain>
username admin privilege 15 secret <password>
crypto key generate rsa modulus 2048   ! † not visible in the saved configs
ip ssh version 2                       ! †
line vty 0 15
 login local
 transport input ssh
```

## Verification

```
show ip interface brief
show ip route
show ip protocols
show ip dhcp binding
show running-config
ping <ip>      traceroute <ip>
```

## Routing protocol families (from the notes)

| Protocol | Type | Note |
|---|---|---|
| RIP | Distance-vector | Used in Lab 05 |
| OSPF | Link-state | Open Shortest Path First |
| EIGRP | Cisco advanced distance-vector | Enhanced Interior Gateway Routing Protocol |
| BGP | Path-vector | Border Gateway Protocol, between autonomous systems (the notes abbreviate it "BDP") |
| IGRP | Distance-vector | Obsolete; removed from current IOS |
