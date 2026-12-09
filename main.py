#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short plan (746 characters) for making $1,000 in the first
week with an AI agent to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, deterministic:
run it twice and the two files are byte-identical.
"""

import os
from pathlib import Path

ENTRY = (
    "Open Google Maps and list 40 restaurants near you with no online menu. "
    "Do it in ten minutes. "
    "Your agent messages each owner \u2014 \"I rebuilt your menu as a mobile ordering page, "
    "here it is\" \u2014 with one sample page from a public menu, so the first reply sees "
    "proof, not a pitch. "
    "Charge $350 per restaurant: $175 deposit up front, $175 on delivery. "
    "Days 1-2: list and outreach. Day 3: first deposit lands. "
    "Days 3-6: deliver four menus, one a day. "
    "Five owners say yes; one goes quiet after paying the deposit, so you collect "
    "$1,575, not $1,750. "
    "Fees take about 13% ($205), leaving $1,370. "
    "Start-up cost: about $12 of agent credits, free hosting. "
    "No audience, no ads: the agent finds buyers, writes the pitch, builds the page, "
    "and checks every link first."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
