# 02 - Cisco Packet Tracer labs

Seven saved Packet Tracer files, organised into five labs and one scratch topology (Lab 01 holds two saved versions). All files were saved with Packet Tracer 9.0.1.0858.

| Lab | Topic | Routers | Routing | Status of the saved file |
|---|---|---|---|---|
| [01 - Static routing](lab-01-static-routing/) | Two sites joined by a /30 serial link | 2 x 2901 | Static, explicit administrative distance | Configuration is internally consistent; two saved versions |
| [02 - Static routing, VLSM snapshot](lab-02-static-routing-vlsm-snapshot/) | Lab 01 with one router re-addressed into /26s | 2 x 2901 | Static (no dynamic protocol configured) | Partly updated; not a complete lab |
| [03 - DHCP relay, DNS, web](lab-03-dhcp-relay-dns-web/) | Central DHCP and DNS servers, relay, SSH-only VTY | 1 configured + 1 unconfigured 2901 | None configured | First site configured; second site cabled but unconfigured |
| [04 - Multi-LAN router DHCP](lab-04-multi-lan-router-dhcp/) | Three /18 LANs from `172.16.0.0/16`, DHCP pools on the router | 1 x 2911 | Connected only | Configured; one server addressing mismatch |
| [05 - RIPv2 WAN ring](lab-05-ripv2-wan-ring/) | Four routers in a ring, VLSM, central DHCP via relay | 4 x 2911 | RIPv2 | Configured; addressing plan has overlapping ranges |
| [Scratch topology](scratch-topology/) | Unconfigured layout | 2 x 2901 | - | Layout only |

Also in this folder:

- [`cli-cheatsheet.md`](cli-cheatsheet.md) - command reference built from the notes and the saved configs
- [`original-notes/`](original-notes/) - the notes as written

## Conventions

- `topology.md` in each lab is generated from the saved file; `configs/` holds redacted running-configs.
- Switches in every lab are in their default configuration (no VLANs, port settings or management addresses were changed).
- Connectivity tests were not captured, so none is claimed. Each README lists the evidence that would complete it.
