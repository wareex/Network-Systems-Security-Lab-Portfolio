# Evidence matrix

What this repository does and does not demonstrate. "Where" points to the folder holding the evidence.

## Demonstrated, with the evidence and its limits

| Capability | Where | What the files show | Not shown / caveat |
|---|---|---|---|
| IPv4 classes, CIDR, fixed-length subnetting | `01-*` | Hand-worked answers for /18, /24, /26, /27, /28 and /30, plus a tested checker | A few handwritten answers are wrong; they are listed in `corrections-to-notes.md` |
| VLSM address planning | Lab 05 | /27, /28 and /30 blocks used inside `192.168.10.0/24` | The plan has overlapping ranges (serial /30s inside LAN /27s); see the Lab 05 README |
| Basic Cisco IOS configuration | Labs 01-05 | Hostnames, banners, line passwords, interface addressing, `clock rate` on serial links | - |
| Static routing | Lab 01 (and 02) | Static routes with explicit administrative distance in both directions between two routers | No ping or `show ip route` output captured |
| RIPv2 | Lab 05 | `router rip`, `version 2`, `no auto-summary`, `network 192.168.10.0` on four routers joined in a ring | No convergence or routing-table output captured |
| DHCP: router pools, server pools, relay | Labs 03, 04, 05; Windows lab | `ip dhcp pool`, `ip helper-address` to a central server, server pools per LAN, a Windows DHCP scope | Lease evidence only partial (Lab 03 lease table) |
| DNS and web services (simulated) | Labs 03, 05 | A records and HTTP enabled on Packet Tracer servers | No name-resolution test captured |
| Router remote-access setup | Labs 03, 04 | Local admin user, `login local`, `transport input ssh`, domain name | RSA key generation and `ip ssh version 2` are not visible in the saved configs; the enable password is stored in clear text |
| Windows Server roles | Windows lab | AD DS, DHCP, DNS and File/Storage roles in Server Manager | One event and one service are flagged on the server at capture time (not investigated) |
| Active Directory OU design | Windows lab | Domain `major.local` with four top-level OUs and department OUs underneath | - |
| Group Policy | Windows lab | Nine GPOs listed by name; scope, links and security filtering for one | GPO *settings* are not visible; no `gpresult` or GPO report |
| Domain-joined client | Windows lab | Windows 10 VM `MAJOR001.major.local`; a mapped network drive `Staff ID (B:)` | The screenshots do not show which policy created the mapped drive |
| Multi-VM virtual lab | Windows lab | VMware tabs for Kali, a Windows Server VM and a Windows 10 VM | VMware network settings are not included |
| Nmap NSE vulnerability scan | `04-*` | One `--script vuln` scan of ports 22 and 80 on a lab VM, analysed with confidence levels | Single scan; no host discovery, version/OS detection or full-port scan; findings not manually verified |

## Not covered by this repository

No evidence for the following is included here, so none of it is claimed:

- Linux server administration and hardening (ufw, fail2ban, auditd, SSH key hardening, Lynis)
- Windows hardening beyond the Group Policy names above (Defender, UAC, BitLocker, audit policies, disabling legacy protocols)
- Cisco VLANs, ACLs, NAT, OSPF/EIGRP, switch security
- MikroTik RouterOS, wireless access points, physical cabling and field installation
- Firewalls and IDS/IPS
- Writing a formal vulnerability-assessment report, and any exploitation or manual verification of findings

Items can move from this list to the table above once real material (configs, screenshots, reports) is added.
