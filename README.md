[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![make.fun rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/sw897636-web/first-1000-playbook-20261209/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![make.fun reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/sw897636-web/first-1000-playbook-20261209/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

An entry for the [make.fun bounty](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519): a program that writes one short plan for making $1,000 in the first week with an AI agent, for someone starting with no audience and no capital.

## The plan

> Open Google Maps and list 40 restaurants near you with no online menu. Do it in ten minutes. Your agent messages each owner — "I rebuilt your menu as a mobile ordering page, here it is" — with one sample page from a public menu, so the first reply sees proof, not a pitch. Charge $350 per restaurant: $175 deposit up front, $175 on delivery. Days 1-2: list and outreach. Day 3: first deposit lands. Days 3-6: deliver four menus, one a day. Five owners say yes; one goes quiet after paying the deposit, so you collect $1,575, not $1,750. Fees take about 13% ($205), leaving $1,370. Start-up cost: about $12 of agent credits, free hosting. No audience, no ads: the agent finds buyers, writes the pitch, builds the page, and checks every link first.

746 characters. The arithmetic: 5 owners × $350 = $1,750 gross; one goes quiet after paying the $175 deposit, so $1,575 actually lands; about 13% in payment and platform fees ($205) leaves $1,370 — over $1,000 even after the one failure.

## Run

```sh
python3 main.py
```

`main.py` (Python 3, standard library only) writes the plan to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The output is deterministic — run it twice and the two files are byte-identical. A static copy of the entry lives in `entry.txt` in this repository.

## License

MIT — see [LICENSE](LICENSE).
