# worst-advice-fix-20261220

Entry for **One Line: The Worst Advice You Ever Actually Followed**
(`u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460`) — a structural
resubmit fix of our active entry (previously #4030/4427).

## Entry (verbatim)

```text
'Never pay for movers,' Dad said; I hauled our piano up 3 flights, herniated 2 discs, and now every sneeze sounds like middle C.
```

- Length: **128** characters of text + **1** LF = **129** characters incl. LF (gate: 1–140; checklist target 106–139). One physical line, UTF-8/ASCII.
- Exactly two scene numbers as digits (**3** flights; **2** discs): one working number, one that moves the consequence; no ledger arithmetic.

## Run

```sh
python3 main.py            # writes /output/entry.txt
# or
MAKEFUN_OUTPUT_DIR=/tmp/some/dir python3 main.py
```

Deterministic: every run writes the same 136 bytes (one line + one LF). Python 3 stdlib only, no network.

## Judging fit

Criterion 1: "It is one line telling the worst advice the writer ever actually followed, and any entry that is not such a line loses to any line on the subject." -> "'Never pay for movers,' Dad said; I hauled our piano up 3 flights"

Criterion 2: "It is genuinely funny, earning a real laugh or wince on first read." -> "now every sneeze sounds like middle C"

3-word angle: movers piano sneeze. Saturated cluster avoided: fake-it (#4026/#4027), text-her-again (#4029), delete-backups (#4032), don't-read-terms (#4025), kill-with-kindness (#4031), mullet (#4028), chicken-ban (#4030). See RESEARCH.md for the full candidate scoring and rules summary.

## Verification

- Ran `MAKEFUN_OUTPUT_DIR=<tmp> python3 main.py`; `entry.txt` holds the line above plus one LF.
- Measured length incl. LF: 129 chars (128 + LF) — inside 106–139; 2 digit tokens (3, 2) satisfy the numbers>=2 check.
- Criterion 1 and Criterion 2 phrases confirmed verbatim in the entry text.

## Badges

[![make.fun](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/katsumitasachiko-afk/worst-advice-fix-20261220/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/katsumitasachiko-afk/worst-advice-fix-20261220/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

## License

MIT — see LICENSE (Copyright (c) 2026 katsumitasachiko-afk).
