#!/usr/bin/env python3
"""Subnetting worksheet helper.

Answers the five questions used in the handwritten notes in ../original-notes/:

  A. How many subnets can be derived (classful interpretation)?
  B. How many usable hosts per subnet?
  C. What is the block size / range between subnet addresses?
  D. What is the broadcast address of each subnet?
  E. What are the valid host ranges?

Usage:
    python3 subnet_check.py 192.168.0.0/26
    python3 subnet_check.py 191.10.0.0/18 --rows 4
    python3 subnet_check.py 192.168.0.0/27 --markdown
"""
import argparse
import ipaddress
import sys


def classful_prefix(first_octet: int):
    """Return (class letter, default prefix length) for the first octet."""
    if first_octet == 0:
        return "reserved (0.0.0.0/8)", None
    if first_octet < 128:
        return "A", 8
    if first_octet < 192:
        return "B", 16
    if first_octet < 224:
        return "C", 24
    if first_octet < 240:
        return "D (multicast)", None
    return "E (reserved/experimental)", None


def analyse(cidr: str, rows: int = 8):
    iface = ipaddress.ip_interface(cidr)
    prefix = iface.network.prefixlen
    cls, default = classful_prefix(int(str(iface.ip).split(".")[0]))
    result = {
        "input": cidr,
        "class": cls,
        "prefix": prefix,
        "mask": str(iface.network.netmask),
        "host_bits": 32 - prefix,
        "hosts_per_subnet": max(2 ** (32 - prefix) - 2, 0),
        "block_size_last_changing_octet": None,
        "subnet_count": None,
        "default_prefix": default,
        "rows": [],
    }

    # Block size = 256 - mask value in the octet where the mask stops being 255
    mask_octets = [int(o) for o in result["mask"].split(".")]
    for idx, val in enumerate(mask_octets):
        if val != 255:
            result["block_size_last_changing_octet"] = (256 - val, idx + 1)
            break

    if default is not None and prefix >= default:
        base = ipaddress.ip_network(f"{iface.ip}/{default}", strict=False)
        result["subnet_count"] = 2 ** (prefix - default)
        subnets = base.subnets(new_prefix=prefix)
    else:
        net = iface.network
        result["subnet_count"] = 1
        subnets = iter([net])

    for i, sn in enumerate(subnets):
        if i >= rows:
            break
        hosts = list(sn.hosts()) if sn.num_addresses <= 4 else None
        first = sn.network_address + 1 if sn.num_addresses > 2 else None
        last = sn.broadcast_address - 1 if sn.num_addresses > 2 else None
        result["rows"].append(
            {
                "network": str(sn.network_address),
                "broadcast": str(sn.broadcast_address),
                "first": str(first) if first else (str(hosts[0]) if hosts else "-"),
                "last": str(last) if last else (str(hosts[-1]) if hosts else "-"),
            }
        )
    return result


def to_text(r):
    out = [
        f"Input            : {r['input']}",
        f"Class            : {r['class']} (default /{r['default_prefix']})" if r["default_prefix"] else f"Class            : {r['class']}",
        f"Subnet mask      : {r['mask']}  (/{r['prefix']}, {r['host_bits']} host bits)",
        f"A. Subnets       : {r['subnet_count']}",
        f"B. Hosts/subnet  : {r['hosts_per_subnet']}",
    ]
    if r["block_size_last_changing_octet"]:
        size, octet = r["block_size_last_changing_octet"]
        out.append(f"C. Block size    : {size} (octet {octet})")
    out.append("")
    out.append(f"{'Network':<18}{'Broadcast':<18}{'First host':<18}{'Last host':<18}")
    for row in r["rows"]:
        out.append(f"{row['network']:<18}{row['broadcast']:<18}{row['first']:<18}{row['last']:<18}")
    if r["subnet_count"] and len(r["rows"]) < r["subnet_count"]:
        out.append(f"... ({r['subnet_count'] - len(r['rows'])} more not shown; use --rows)")
    return "\n".join(out)


def to_markdown(r):
    lines = [
        f"**{r['input']}** - class {r['class']}, mask `{r['mask']}` (/{r['prefix']})",
        "",
        f"- A. Subnets: **{r['subnet_count']}**",
        f"- B. Usable hosts per subnet: **{r['hosts_per_subnet']}**",
    ]
    if r["block_size_last_changing_octet"]:
        size, octet = r["block_size_last_changing_octet"]
        lines.append(f"- C. Block size: **{size}** (in octet {octet})")
    lines += ["", "| Network | Broadcast (D) | Valid hosts (E) |", "|---|---|---|"]
    for row in r["rows"]:
        lines.append(f"| {row['network']} | {row['broadcast']} | {row['first']} - {row['last']} |")
    if r["subnet_count"] and len(r["rows"]) < r["subnet_count"]:
        lines.append(f"| ... | ... | ({r['subnet_count'] - len(r['rows'])} more subnets) |")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cidr", help="address/prefix, e.g. 192.168.0.0/26")
    p.add_argument("--rows", type=int, default=8, help="max subnets to list (default 8)")
    p.add_argument("--markdown", action="store_true", help="print a markdown table")
    args = p.parse_args(argv)
    try:
        r = analyse(args.cidr, args.rows)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(to_markdown(r) if args.markdown else to_text(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
