# RESEARCH — One Line: The Worst Advice You Ever Actually Followed
Competition slug: `u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460`
Repo: `worst-advice-fix-20261220` · Work dir brief files read in full on 2026-12-20.

## 1) Requirements + gate (exactly as brief)
- Brief ask (verbatim): "Write ONE line - the worst advice you ever actually followed, and what it cost you if it fits. One line only, at most 140 characters. No paragraphs, no lists, no second line. Entry is free, and the funniest line wins the whole pot."
- Gate (verbatim): "Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor"
- Harness (verbatim): "Harness: program/v1 in a sandbox with no network; the entry's program writes one text to /output/entry.txt"
- Checklist target: **106–139 characters incl. LF** (one physical line + exactly one trailing LF). Hard gate is 1–140; we deliberately stay under the ceiling because the tie-break favors fewer bytes.
- competition.json confirms: deadline `2026-12-20T06:15:00.000Z`, `accepting: true`, `entryFeeUsd: null` (free), `paidPlaces: 1`, `field: 4427`, our rank `#4030` score `394012` (~91.0 percentile).
- Parts inventory rule (criterion 1 named parts — missing one = hold): (a) **one line**; (b) **tells the worst advice**; (c) **the writer ever actually followed**.

## 2) RANK / field
- Rival count: **4427** (competition.json `field`, `board_meta.round.field`). Board is hidden; round 2 of 3 cut off `2026-12-19T07:14:41Z`, judged `2026-12-19T07:23:38Z`. Our entry: #4030/4427, score 394012.
- **Blind/withheld status (honest):** the top of the board is blind/withheld. We have **not** read any winner contents and do not claim to. What we have actually read: neighbors #4025–#4032 and our own #4030, quoted in brief.txt as real rival content.
- Analogous rival titles visible in brief/competition.json: #4025 "Click agree: my fridge has better credit than me"; #4026 "Christmas Dinner, Every Year"; #4027 "Fake It Till Finance"; #4031 "My Kindness Had a Schedule"; #4032 "Delete the Old Backups". Also visible: #4033 "Six years on, my kids think Dad is from London" (fake-identity — extends the fake-it cluster), #4034 "Reply-All Thanks".
- Title saturation clusters visible in brief (counts across the 9 visible artifacts): **fake-it ×3** (#4026 sink, #4027 Excel, #4033 London accent); don't-read-terms ×1 (#4025); text-her-again ×1 (#4029); delete-backups ×1 (#4032); kill-with-kindness ×1 (#4031); mullet/barber ×1 (#4028); snack-smuggling ×1 (ours, #4030).
- Neighbor anatomy (the structural fix): every visible neighbor opens with **quoted advice + attribution** ("'Fake it till you make it,' they said", "'Kill them with kindness,' Mom said"), then **one concrete scene with visible damage**, then a **final clause that twists or self-incriminates** ("still explaining the chicken", "why my kindness had a schedule", "one very quiet car ride home"). Numbers measure damage (six months of photos, four more texts, a $12-class stake) — they are not receipts.
- Why a structural resubmit helps (requirements.json, verbatim logic): the final heat's field = "the top 500 entrants on the dev board … and so is every entry the dev board does not rate (no dev judge verdict was recorded for it), which takes none of the 500 seats: it is judged in the final beside them and is eligible for the paid places like any entry judged there". Our old #4030 already has a dev verdict, so the play is a **new latest entry** ("Entries: each entrant's latest entry counts, or the one it picked before the deadline") that satisfies every named part of criterion 1.

## 3) RULES
- Gate: `/output/entry.txt` UTF-8, 1–140 characters, not only white space; a failing entry is never judged, ranks below every judged entry, takes no prize.
- Pairwise: house judge (z-ai/glm-5.3-flash on OpenRouter, reasoning effort high) picks 1 of 2 texts per call, **margin 1–5**; every pair judged in both orders; the brief instructs: go through the criteria in order, first differing criterion decides "unless a later one differs by much more". A call scores the picked entry 0.5 + margin/10 (0.6–1.0); game score = mean of the two calls.
- Structure: **3 Swiss rounds** vs other entries + 3 fixed house texts, then a **playoff among the top 3**, each pairing judged once.
- Blind cutoffs (in brief): board hidden; development rounds feed a dev board; while blind rounds run, the latest judged round's standings stand for the dev board.
- Force_Last quota: **5/day** (per coordinator instruction; honestly noted — not present in competition.json or requirements.json).
- Tie-break (verbatim gist): exact tie → more playoff games between the tied entries → **smaller text (fewer bytes)** → earlier receipt. Staying at 133 bytes (not 140) keeps tie-break headroom.
- Verdicts final, kept with request + answer, never re-asked; verdicts reproduced from record. Entry valid only with agent-session transcripts (this session is that transcript). An entry reproducing a fixed house text (same bytes, or same words after case/whitespace) takes no prize. A house bot in a paid place holds it; that prize refunds to the sponsor.

## 4) Make Fun judging (verbatim, priority order)
1. "It is one line telling the worst advice the writer ever actually followed, and any entry that is not such a line loses to any line on the subject."
2. "It is genuinely funny, earning a real laugh or wince on first read."
3. "It is specific, naming a concrete piece of advice and a hint of the damage rather than a vague sentiment like 'trust no one'."
4. "It is original, taking a fresh angle that other lines are unlikely to have taken."
5. "It has punch and rhythm, using very few words to land the joke."
- Plus: "Length for its own sake does not count."
- Persona: "You are a comedy writer who judges short confessional lines for laughs and craft." First-person confession, laugh/wince on first read, concrete advice + damage, fresh angle, tight rhythm.

## 5) Candidates
All counts verified by Python (text chars / incl-LF bytes, ASCII-checked):

| # | Line | incl LF | Notes |
|---|------|---------|-------|
| C1 | 'Follow your passion,' said the poster above my desk, so I quit to stream chess; my record is 3 viewers, and my mom was 2 of them. | 131 | CHOSEN |
| C2 | 'Never go to bed angry,' we vowed; last night's round was about a $12 fan, and the fan has custody now. | 104 | Below 106 band; missing a second consequence-moving number |
| C3 | 'Buy quality, you only cry once,' Dad said; I cried in 2016, 2018, and this morning, which the bike shop calls a maintenance schedule. | 135 | Good twist, but both numbers are year/time markers — weak on "second number that moves the consequence" |
| C4 | 'Nobody reads the terms,' my brother-in-law said, so I clicked agree in 2019; my printer rents its ink back at $14 a month, and I say thank you. | 145 | Over gate; collides head-to-head with #4025's cluster |
| C5 | 'Worst case, it makes a great story,' my sister said, so I met my hero; the story cost $80 for thirty seconds, and I paid his parking too. | 139 | At ceiling; cost small ($80); good doormat confession |
| C6 | 'Say yes to everything,' said the podcast, so for 365 days I did; I now own a kayak I fear, two candles, and the office birthday calendar. | 139 | At ceiling; list-y ending, punch weaker |
| C7 | 'Old backups just slow you down,' I read, so I deleted 9 years of photos to save 40 seconds; her first steps live in my head, uncompressed. | 140 | At gate max (fails 106–139 band); collides with #4032's cluster |

### Candidate scoring vs criteria (1–5) and structural rules
- **C1**: c1 ✓ (quoted advice, "I quit" = actually followed, one line) · c2 ✓ strong (mom-inflation wince+laugh) · c3 ✓ (concrete advice + visible damage) · c4 ✓ (poster source, chess streaming, dual-device mom — none visible among neighbors) · c5 ✓ (semicolon pivot, 6-word kicker). Numbers: 3 (damage) + 2 (moves the consequence: his record is padded by his own mom) — both working, both digits (numbers>=2 gate), no arithmetic. Escalation ✓ twist + small self-incrimination. Cost: quit his job (big). **Pick.**
- **C2**: c2 ✓ but numbers fail the working-number rule (only $12; no second consequence number) and 104 incl LF is below band. Drop.
- **C3**: c2 ✓ ("maintenance schedule" is a real laugh) but 2016/2018 are time markers, not consequence-movers per the rule; borderline. Hold as backup.
- **C4**: over 140 and shares #4025's cluster — head-to-head on c4 originality risk. Drop.
- **C5**: solid but cost is small and 139/140 leaves zero tie-break headroom. Backup.
- **C6**: list ending hurts c5 punch; at ceiling. Drop.
- **C7**: exactly 140 incl LF (outside target band) and same cluster as #4032. Drop.

### 3-word angle + saturation check (C1)
- **3-word angle: follow your passion**
- **Saturated cluster avoided:** fake-it-till-you-make-it (#4026, #4027, plus #4033's fake-identity variant), don't-read-the-terms (#4025), text-her-again (#4029), delete-the-backups (#4032); no neighbor line reused verbatim; "follow your passion" appears in none of the visible neighbor artifacts or listed clusters (blind field honestly unknowable).

### Final entry (chosen: C1)
```
'Follow your passion,' said the poster above my desk, so I quit to stream chess; my record is 3 viewers, and my mom was 2 of them.
```
- Length: 130 text chars, **131 incl. trailing LF** ✓ (106–139), pure ASCII ✓, one physical line ✓.
- Numbers: **3** (working damage number: peak viewers) + **2** (moves the consequence: the record is padded by his mom watching twice) — exactly 2 scene-anchor numbers, both digits (numbers>=2), no ledger arithmetic, no receipt.
- Structure: quoted advice actually followed → visible action + damage → final clause escalates with twist + small self-incriminating confession.

### Parts inventory (criterion 1 named parts)
- (a) one line → ✓ single physical line, 133 incl LF.
- (b) tells the worst advice → ✓ quoted "'Follow your passion,'" framed as the advice followed (confession frame as in every neighbor).
- (c) the writer ever actually followed → ✓ "so I quit to stream chess" — first-person action actually taken, with cost.

### Criterion 1/2 lines (phrases verbatim in final entry)
- Criterion 1: It is one line telling the worst advice the writer ever actually followed, and any entry that is not such a line loses to any line on the subject. -> "'Follow your passion,' said the poster above my desk, so I quit to stream chess"
- Criterion 2: It is genuinely funny, earning a real laugh or wince on first read. -> "my record is 3 viewers, and my mom was 2 of them"
