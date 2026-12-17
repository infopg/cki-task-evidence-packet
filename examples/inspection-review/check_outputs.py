#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Ludovic X LIU
"""Exercise or check the two synthetic inspection evidence packets."""

import argparse
from pathlib import Path


def packet_section(markdown, title):
    """Return one section of the published reference packet."""
    separator = f"\n## {title}\n"
    _, found, rest = markdown.partition(separator)
    if not found:
        raise ValueError(f"Missing reference section {title}")
    return rest.split("\n## ", 1)[0].strip()


def check_packet(packet, revised=False):
    """Check the required claim, source, and decision markers."""
    required = [
        "C1.", "C2.", "C3.", "A-03", "B-02",
        "Evidence of independent verification is pending.", "Release approval is pending.",
    ]
    required.extend(["D-02", "1.6 MΩ"] if revised else ["1.8 MΩ", "Unresolved conflict"])
    missing = [marker for marker in required if marker not in packet]
    if missing:
        raise ValueError(f"Missing packet markers {missing}")
    if not revised and "D-02" in packet:
        raise ValueError("The initial packet contains a correction supplied in the second turn.")


def write_fixture(output):
    reference = Path(__file__).with_name("packet.md").read_text(encoding="utf-8")
    initial = packet_section(reference, "Initial packet (v0)")
    revised = packet_section(reference, "Revised packet (v1)")
    check_packet(initial)
    check_packet(revised, revised=True)
    output.mkdir()
    (output / "packet-v0.md").write_text(initial + "\n", encoding="utf-8")
    (output / "packet-v1.md").write_text(revised + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    fixture = modes.add_parser("fixture", help="Write the two checked reference packets")
    fixture.add_argument("--output", required=True, type=Path, help="New directory for the fixture packets")
    check = modes.add_parser("check", help="Check an initial and revised packet")
    check.add_argument("initial", type=Path)
    check.add_argument("revised", type=Path)
    args = parser.parse_args()
    try:
        if args.mode == "fixture":
            write_fixture(args.output)
            print(f"Wrote checked reference packets to {args.output}.")
        else:
            check_packet(args.initial.read_text(encoding="utf-8"))
            check_packet(args.revised.read_text(encoding="utf-8"), revised=True)
            print("PASS. Both packets contain the expected claim, source, and decision markers.")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Inspection packet check failed: {error}\n")


if __name__ == "__main__":
    main()
