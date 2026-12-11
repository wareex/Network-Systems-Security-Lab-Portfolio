# Windows Server, Active Directory and Group Policy lab

Evidence: six screenshots from a VMware lab, captured 10 December 2026 (VM clocks). The VMware tabs visible in the screenshots are `Kali Os`, `Server 19` and `Win 10`.

## Environment as shown

| Item | Detail |
|---|---|
| Domain | `major.local` |
| Domain controller | `SERVER007` (`server007.major.local`), global catalog, `Default-First-Site` |
| Server roles | AD DS, DHCP, DNS, File and Storage Services (Server Manager: "Roles: 4") |
| Client | Windows 10 VM `MAJOR001.major.local`, 2 virtual processors, 2 GB RAM, 35 GB virtual disk |

## What each screenshot shows

| Screenshot | Shows | Does not show |
|---|---|---|
| [`01-server-manager-roles.png`](screenshots/01-server-manager-roles.png) | Server Manager dashboard with the four roles. The Local Server and All Servers tiles each show one flagged event and one flagged service | What the flagged event and service are |
| [`02-ad-users-and-computers-ou-structure.png`](screenshots/02-ad-users-and-computers-ou-structure.png) | The OU tree of `major.local` (below) and `SERVER007` under Domain Controllers | Users, groups, delegation settings |
| [`03-group-policy-management-gpo-list.png`](screenshots/03-group-policy-management-gpo-list.png) | GPOs in the domain and the scope tab of `Account Lockout Duration` | The settings inside any GPO |
| [`04-dhcp-console-scope-192-168-1-0.png`](screenshots/04-dhcp-console-scope-192-168-1-0.png) | DHCP console: IPv4 scope `192.168.1.0` named `ServerPool`, status Active | Address range, lease time, scope options |
| [`05-windows-10-client-about-domain-joined.png`](screenshots/05-windows-10-client-about-domain-joined.png) | Windows 10 "About" page with full device name `MAJOR001.major.local` (domain-joined) | Which user is signed in |
| [`06-windows-10-client-mapped-network-drive.png`](screenshots/06-windows-10-client-mapped-network-drive.png) | A mapped network drive `Staff ID (B:)` (49.3 GB total, 38.7 GB free) | How the drive was mapped |

## OU structure (screenshot 02)

```
major.local
|-- Domain Controllers
|-- MAJOR KWARA
|   `-- ADMIN
|-- Major_Abeokuta
|   |-- ACCOUNTING
|   |-- ADMIN
|   |-- FRONTDESK
|   `-- Third Party
|-- Major_Ibadan
|   |-- ACCOUNTING, ADMIN, FRONTDESK
`-- Major_Lagos
    |-- ACCOUNTING, ADMIN, FRONTDESK
```

The tree also shows the built-in Builtin, Computers, ForeignSecurityPrincipals, Managed Service Accounts and Users containers.

## Group Policy objects (screenshot 03)

Nine GPOs are listed under the domain:

`Account Lockout Duration`, `Default Domain Policy`, `Deploy App to Endpoint`, `Disallow user to install APP`, `Do not display Last Username`, `Enforce Password Aging`, `Folder Mapping`, `Password without Complexity`, `Users Uniform Wallpaper Background`.

For the selected GPO, `Account Lockout Duration`: it is linked to `major.local` and to an entry named `COMPUTERS` (both enabled, neither enforced), security filtering is `Authenticated Users`, and there is no WMI filter. `Deploy App to Endpoint` also appears as a link under the `MAJOR KWARA` and `Major_Lagos` OUs.

The GPO names are recorded as saved. Their settings are not visible in these screenshots, so this repository does not describe what any of them configures.

## Notes on interpretation

- The mapped drive in screenshot 06 is consistent with the `Folder Mapping` GPO, but nothing in the screenshots shows that the GPO created it.
- The DHCP scope is `192.168.1.0`; no client address is visible, so which clients use it is not shown.

## Evidence that would strengthen this lab

- An HTML export of each GPO (Group Policy Management > Save Report) showing its settings
- `gpresult /r` from `MAJOR001`
- DHCP scope range and options; DNS zone records
- The same screenshots without the VM identifiers in screenshot 05 (Device ID and Product ID)
