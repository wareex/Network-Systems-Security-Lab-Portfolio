# Corrections to the original notes

The files in `original-notes/` are unchanged. Correct values below were checked with `tools/subnet_check.py`.

| # | File | What the note says | Correct value | Why |
|---|---|---|---|---|
| 1 | `slash30-block-size.txt` | "C. 255 - 252 = 3", networks `.0 .3 .6` | Block size **4**; networks `.0 .4 .8 ...` | Block size is 256 - mask octet, not 255 - mask octet. Usable hosts (2) and subnet count (2^6) in the note are right |
| 2 | `subnettest.txt` (191.10.0.0/18, part E) | Valid hosts `191.10.1.0 - 191.10.62.254`, `191.10.65.0 - 191.10.126.254`, `191.10.129.0 - 191.10.190.254`, `191.10.193.0 - 191.10.254.254` | `191.10.0.1 - 191.10.63.254`, `191.10.64.1 - 191.10.127.254`, `191.10.128.1 - 191.10.191.254`, `191.10.192.1 - 191.10.255.254` | First host is network + 1 and last host is broadcast - 1; the note shifted the third octet. Parts A-D of the same example are correct |
| 3 | `subnettest.txt` (10.0.0.0/24, part C) | Network list reads `10.0.0.0, 10.0.0.1, 10.0.0.2 ... 10.0.1.0` | Network addresses are `10.0.0.0, 10.0.1.0, 10.0.2.0 ...` | Host addresses were mixed into the network list. Parts A, B, D and E are correct |
| 4 | `subnetEx.txt` (192.168.0.0/26 section) | Broadcasts `.31 .63 .95 ...`; valid hosts `.1-.30`, `.33-.62` ... | Broadcasts `.63 .127 .191 .255`; valid hosts `.1-.62`, `.65-.126`, `.129-.190`, `.193-.254` | Parts D and E were copied from the /27 example above it. Parts A-C are right, and the /26 is worked correctly in `subnettingKlass.txt` |
| 5 | `subnetEx.txt` (10.0.0.0/24 section) | Labelled "CLASS C"; networks `10.0.0.0, 10.0.0.0, 10.2.0.0 ...`; broadcasts `10.1.1.255 ...` | Class **A**; networks `10.0.0.0, 10.0.1.0, 10.0.2.0 ...`; broadcasts `10.0.0.255, 10.0.1.255 ...` | Wrong class label, and the lists step in the wrong octet. Part B (254 hosts) is right |
| 6 | `subnettingKlass.txt` (Class C examples) | Under Class C, lines repeat `10000001 ... = 129.0.0.0` through `10111111 = 191.0.0.0` | Class C starts `11000000 = 192`, `11000001 = 193` ... `11011111 = 223` | Class B example lines were pasted under Class C |

## Terminology notes (`subnettingKlass.txt`)

- "0. WILD CARD": `0.0.0.0` is the unspecified / "this network" address. A wildcard mask is a different concept.
- "Class E: Research": Class E (240-255) is reserved/experimental.
- "CGNAT": the diagram shown (one public IP -> router -> DHCP -> local address) describes ordinary home NAT. Carrier-grade NAT puts many customers behind shared public addresses at the ISP, typically using `100.64.0.0/10`.
