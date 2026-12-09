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
    "Today, give your agent one task: find 60 restaurants near you on Google Maps "
    "that have customer menu photos but no online menu, plus an email or Instagram for each. "
    "It turns each set of photos into a mobile menu page (tap-to-call, WhatsApp ordering, "
    "table QR code) on free hosting. Days 1-2: it emails every owner their live link: "
    "\"I built this from your menu photos. It's yours for $350: $175 now, $175 when it's final.\" "
    "For Instagram-only owners it drafts the DM; you paste it. Expect about 8% to say yes: 5 owners. "
    "Day 3: first deposit. Days 3-6: the agent applies each owner's edits, one menu a day; "
    "you check each page before sending. One owner pays the deposit, then goes quiet: "
    "4 x $350 + $175 = $1,575. Card fees (~3%, $50) and $15 of agent credits leave $1,510. "
    "Only 4 yes and one ghost? $1,225 in, ~$1,170 net: still over $1,000. Day 7: collect final payments."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
