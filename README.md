# Network & Systems Security Lab Portfolio

Practice-lab work in IP addressing, Cisco routing, Windows Server / Active Directory and basic vulnerability assessment, by **Wareez Abidemi Busari** ([@wareex](https://github.com/wareex)). Files are dated August - December 2026.

> **Scope.** Everything here comes from virtual or simulated lab environments (Cisco Packet Tracer, VMware). Nothing is production work. Each section says what the saved files show and what they do not. Skills that are *not* evidenced here are listed in [`docs/evidence-matrix.md`](docs/evidence-matrix.md) rather than implied.

## Contents

| Folder | What is in it | Evidence type |
|---|---|---|
| [`01-ip-addressing-and-subnetting/`](01-ip-addressing-and-subnetting/) | Hand-worked subnetting notes (/18 to /30), a verified Python checker with tests, and a list of corrections to the original notes | Notes + code |
| [`02-cisco-packet-tracer-labs/`](02-cisco-packet-tracer-labs/) | Five Packet Tracer labs (static routing, VLSM snapshot, DHCP relay + DNS + web, multi-LAN router DHCP, RIPv2 WAN ring) with `.pkt` files, redacted configs and topology tables | `.pkt` files + configs |
| [`03-windows-server-ad-gpo-lab/`](03-windows-server-ad-gpo-lab/) | Windows Server domain `major.local` with AD DS, DHCP, DNS, an OU tree and Group Policy objects; domain-joined Windows 10 client | Screenshots |
| [`04-vulnerability-assessment-nmap/`](04-vulnerability-assessment-nmap/) | One Nmap `--script vuln` scan of a lab VM, with an analysed findings summary | Raw scan output |
| [`docs/`](docs/) | Evidence matrix, scope and limitations, and a map from original file names to repo paths | Documentation |

## Opening the Packet Tracer labs

The `.pkt` files were saved with **Cisco Packet Tracer 9.0.1.0858**; open them with that version or newer. Each lab folder has:

- `README.md` - purpose, addressing, key configuration and observations
- `topology.md` - device, address, link and server-service tables extracted from the saved file
- `configs/` - router running-configs with passwords and secrets redacted

## Subnetting checker

```bash
cd 01-ip-addressing-and-subnetting/tools
python3 subnet_check.py 192.168.0.0/26
python3 -m unittest -v test_subnet_check
```

Python 3.8+ with the standard library only.

## How to read this repository

- **Observed** means it is visible in a saved file or screenshot. **Not verified** means it was not re-run or is not visible.
- The Packet Tracer documentation is a static reading of the saved files. Ping, traceroute and `show ip route` output was not captured, so end-to-end connectivity is not claimed.
- Several saved files are work-in-progress snapshots. Where a file's name does not match its contents, or addressing is inconsistent, the lab README says so.
- Lab passwords are throwaway values and are redacted in the documentation. See [`docs/scope-and-limitations.md`](docs/scope-and-limitations.md).

## Licence

Released under the MIT licence (see [`LICENSE`](LICENSE)).
