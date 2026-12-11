# Scope, method and limitations

## Sources

All material comes from the author's own lab work: seven Packet Tracer files (saved with 9.0.1.0858), handwritten text notes, nine Windows/VMware screenshots (six included), and one Nmap output file.

## How the documentation was produced

- **Packet Tracer labs:** the saved `.pkt` files were read statically (device inventory, interface addressing, running-configs, server services, cabling). The labs were **not** re-run in the simulator, so statements describe configuration, not tested behaviour.
- **Screenshots:** described only for what is visible in them. Settings that are not visible are listed as not shown.
- **Nmap:** the saved output was read as-is. Findings are labelled by how strongly the output supports them.
- **Notes:** original notes are kept verbatim in `original-notes/` folders, including their errors. Corrections are documented separately.
- **AI assistance:** the documentation was drafted with AI assistance (Claude) from the files in this repository. Configuration values quoted here come from the saved files.

## Redaction

Console, auxiliary and VTY passwords, enable passwords and user secrets are replaced with `<redacted>` in `configs/`. The `.pkt` files themselves still contain the original lab values. They are throwaway lab credentials and should not be reused anywhere.

## Known limitations

- Packet Tracer end-to-end behaviour (ping, traceroute, routing tables) is not captured.
- Lab 02 and Lab 03 are partly unfinished snapshots; Lab 04 has an addressing mismatch (details in each README).
- The Nmap result covers two TCP ports on one host.
- Dates come from file timestamps and on-screen clocks.
