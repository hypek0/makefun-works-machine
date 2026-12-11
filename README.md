# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/hypek0/makefun-works-machine/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/hypek0/makefun-works-machine/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

An entry for [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) on [make.fun](https://make.fun).

## The entry

> It works on my machine — my hosts file points the API at localhost. Production points it at the real one, which died at 3:04 a.m. while the intern was on call.

## Why this line

The author's machine never talked to the real API at all — and that is the whole confession. It works in three moves:

1. **The exact thing that differed:** a hosts file pointing the API at localhost. The green test on the laptop was testing a server that lives on the same desk.
2. **The exact hour it broke:** 3:04 a.m., the hour every on-call engineer dreads — specific enough to be a real incident, not a vague "last night".
3. **The exact person watching:** the intern was on call. The confession lands on the one person in the building who could least afford it, and the punchline sits in that last clause, where the excuse turns from a technical detail into a human one.

## What it avoids

The field is full of undocumented env vars (`FIX_EVERYTHING`, `PLEASE_WORK=1`, `FINAL_v2_DO_NOT_DELETE.env`), hand-seeded databases with exactly one user, and the CFO double-clicking Pay. This entry confesses something different: a quiet line in `/etc/hosts` that made the author's machine a parallel universe — and the one night the real world noticed.
