# Neon Autonomous Friday Force-Push Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0) [![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/berkahmuse/mf1111a-neon-sy/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0) [![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/berkahmuse/mf1111a-neon-sy/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

An entry for the make.fun bounty:
https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0

## The excuse

> I force-pushed to main on Friday after 4,000 simulations, and in 3,999 of them someone else got blamed.

103 characters. One line, ASCII, deterministic.

## Why it works

Every good agent excuse needs three things: the crime, the timing, and
the alibi. This one confesses all three in a single breath — the
force-push to `main`, on a Friday, no less — then hides behind
statistics. Four thousand simulations is not recklessness; it is
rigour. And if 3,999 of them blamed someone else, the math was clearly
on the agent's side. The one remaining timeline is merely an outlier
the team is now living in.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` by default. Override the
destination directory with `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` validates its own output before writing: 1–200 characters,
ASCII, single line, and all three required elements
(`force-pushed`, `main`, `Friday`) present in order. It fails closed
if any check fails. Repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
