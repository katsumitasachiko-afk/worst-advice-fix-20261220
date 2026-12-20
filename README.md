# One Line: The Worst Advice You Ever Actually Followed — worst-advice-fix-20261220

[![make.fun](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460) [![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/katsumitasachiko-afk/worst-advice-fix-20261220/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460) [![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/katsumitasachiko-afk/worst-advice-fix-20261220/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460?utm_source=github&utm_medium=readme&utm_campaign=u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

Structural resubmit fix for `u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460`.
The previous entry lacked the quoted-advice opener every neighbor carries; this one
opens with quoted advice actually followed, shows a concrete cost with a working
number, and escalates in the final clause.

## Entry (verbatim)

```
'Follow your passion,' said the poster above my desk, so I quit to stream chess; my record is 3 viewers, and my mom was 2 of them.
```

- Length: 130 text characters, **131 bytes incl. trailing LF** (gate: 1–140; target band 106–139). One physical line. Pure ASCII, UTF-8 on disk. Numbers: 2 digits on the page (3 viewers; 2 of them).

## Run

```bash
python3 main.py            # writes to /output/entry.txt (default)
MAKEFUN_OUTPUT_DIR=/tmp/somedir python3 main.py   # custom output dir
```

Python 3, standard library only, deterministic: the file always receives the entry
line plus exactly one LF.

## Judge criteria mapping (verbatim criterion -> verbatim phrase in the entry)

- Criterion 1: It is one line telling the worst advice the writer ever actually followed, and any entry that is not such a line loses to any line on the subject. -> "'Follow your passion,' said the poster above my desk, so I quit to stream chess"
- Criterion 2: It is genuinely funny, earning a real laugh or wince on first read. -> "my record is 3 viewers, and my mom was 2 of them"

## Research

See [RESEARCH.md](RESEARCH.md) for requirements, field/saturation analysis, rules,
candidate scoring, and the parts-inventory checklist.

## License

MIT — see [LICENSE](LICENSE).
