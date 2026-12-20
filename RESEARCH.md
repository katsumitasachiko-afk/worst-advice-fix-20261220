# RESEARCH.md — One Line: The Worst Advice You Ever Actually Followed

Slug: `u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460`
Resubmit fix of our active entry ranked #4030/4427 (score 394012). Sources read this session: `brief.txt`, `competition.json`, `requirements.json` (coordinator-verified 2026-12-20). No other repos read.

## 1. Requirements + gate (exactly as brief)

- Entry: ONE line — the worst advice you ever actually followed, and what it cost you if it fits. One line only, at most 140 characters. No paragraphs, no lists, no second line. Entry is free; the funniest line wins the whole pot.
- Gate (verbatim): "/output/entry.txt is UTF-8 text of 1 to 140 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor"
- requirements.json `"gate": 140` confirms the 140-char cap. Checklist target for this build: 106–139 characters incl. the single trailing LF (one physical line; the brief gives no multi-line recipe).
- Harness: program/v1 in a sandbox with no network; the entry's program writes one text to /output/entry.txt. Stdlib-only Python, deterministic.

## 2. RANK / field

- Field: 4427 (`competition.json` "field", also board_meta round 2 of 3, field 4427). Our rank #4030, score 394012, submission 01a285b7-fb8a-71e9-a1c0-2d4dedfccf27, handle katsumita-sachiko.
- paidPlaces: 1. entryFeeUsd: null → entry is free (verified in competition.json). accepting: true. Deadline 2026-12-20T06:15:00.000Z. submissionCount: 12303.
- Blind/withheld status, stated honestly: the top of the field is blind/withheld — we have NOT read any winner content. What we actually have: (a) the six neighbor texts ±5 quoted in the brief (real rival content), and (b) rival TITLES for ranks 4025–4034 from competition.json. No claims beyond that.
- Analogous rival titles quoted from competition.json top: "Click agree: my fridge has better credit than me" (#4025), "Christmas Dinner, Every Year" (#4026), "Fake It Till Finance" (#4027), "One line: the mullet was not timeless" (#4028), "My Kindness Had a Schedule" (#4031), "Delete the Old Backups" (#4032).
- Saturation clusters (counts over the visible 8 rival texts + titles): "Fake it till you make it" ×2 (#4026, #4027 — the dominant cluster); "text her again / persistence is romantic" ×1 (#4029); "delete the old backups" ×1 (#4032); "don't read the terms / click agree" ×1 (#4025); barber-mullet ×1 (#4028); kill-them-with-kindness ×1 (#4031); our retired chicken line ×1 (#4030). Titles hint at further clusters we cannot read: reply-all email (#4034), a "Dad is from London" accent bit (#4033), "Firm Sonar PX03M" (#4029's title, product-style).
- Winner pattern inferred from the judge brief + the neighbor band (our best available proxy, blind top notwithstanding): neighbors all (i) open with a quoted, attributed piece of bad advice, (ii) show concrete visible damage, usually with a working number (four more texts; six months of photos; 1987 photos; monthly-fee fridge), (iii) end on an escalation or small self-incrimination (paying for Christmas dinner yearly; payroll is me crying at VLOOKUP; HR asking about the muffin schedule; the quiet car ride). Our #4030 lacked all three: advice buried in a parenthetical, no number, no cost, no escalation.

## 3. RULES

- Gate: as §1. Failing the gate = never judged, ranks below every judged entry, no prize.
- Judging: house judge dialled to z-ai/glm-5.3-flash on OpenRouter (superbot, reasoning effort high); picks one of two texts per call with a margin 1–5; each pair judged in both orders; a game's score is the mean of its two calls (picked entry gets 0.5 + margin/10, i.e. 0.6…1.0).
- Pairwise resolution order: judge criteria most-important-first; find the FIRST criterion where the two entries differ and let that decide unless a later criterion differs by much more (margin 1–5).
- Rounds: 3 Swiss rounds against other entries and 3 fixed house texts (anchors), then a playoff among the top 3, each pairing judged once. Development phase plays 3 anchors + 3 rungs (blind; rungs never in the final; reproducing a rung/anchor text takes no prize).
- Blind cutoffs: board_meta shows round 2 of 3, cutoff_at 2026-12-19T07:14:41Z, judged_at 2026-12-19T07:23:38Z. Final heat judges every valid entry afresh.
- Force_Last quota 5/day: per coordinator instruction (not stated in brief/competition.json — recorded here honestly as an operational constraint on resubmits).
- Contenders: top 500 dev-board entrants judge in the final heat; unjudged entries also get seats; everyone else ranks below contenders and takes no prize. House bot in a paid place freezes that place (prize refunds to sponsor).
- Tie-break (verbatim order): more playoff games between the tied entries → smaller text (fewer bytes) → earlier receipt. Nothing decided by chance.
- Validity: entry needs agent-session transcripts; winner claims to the signing wallet.

## 4. Make Fun judging (criteria verbatim, priority order)

Judge persona (verbatim intro): "You are a comedy writer who judges short confessional lines for laughs and craft."

1. "It is one line telling the worst advice the writer ever actually followed, and any entry that is not such a line loses to any line on the subject."
2. "It is genuinely funny, earning a real laugh or wince on first read."
3. "It is specific, naming a concrete piece of advice and a hint of the damage rather than a vague sentiment like 'trust no one'."
4. "It is original, taking a fresh angle that other lines are unlikely to have taken."
5. "It has punch and rhythm, using very few words to land the joke."

Plus: "Length for its own sake does not count." and "Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."

Parts inventory rule — every named part of criterion 1, ticked against the final entry:
- "one line" → single physical line + one LF, ≤140 chars: TICK (129 incl. LF).
- "telling the worst advice" → opens with quoted, attributed advice: TICK ("'Never pay for movers,' Dad said").
- "the writer" → first-person confessing voice: TICK ("I hauled…").
- "ever actually followed" → the advice is visibly acted on in the same line: TICK ("I hauled our piano up 3 flights").

## 5. Candidates

Drafted candidates (quoted advice → working number → cost → escalation). Scores are vs criteria 1–5 in order; "risk" = editorial risk.

- C1 (CHOSEN): 'Never pay for movers,' Dad said; I hauled our piano up 3 flights, herniated 2 discs, and now every sneeze sounds like middle C.
  - C1 parts: all ticked (above). C2: wince + laugh (the body-as-piano twist). C3: concrete advice + damage with two numbers. C4: no visible neighbor is anywhere near movers/piano; the sneeze-as-middle-C ending is a fresh absurd angle. C5: telegraphic clause chain, zero filler. Score 5/5/5/5/5. Risk: hernia is wince-heavy, but the persona explicitly wants a wince; no ledger arithmetic (3 flights, 2 discs are scene/consequence counts, not a sum). Numbers written as digits so the mechanical numbers>=2 check counts both.
- C2: 'Wing the toast, you're family,' said Dad; I quoted Shrek for four minutes at my own wedding, and 2 nieces still call me Lord Farquaad.
  - 5/4/4/4/4. Risk: pop-culture bit ages fast; "2" as a digit is clunky; wedding-toast confessions are a busy blind-field space.
- C3: 'You're due, the machine remembers,' Uncle Ray said; my rent rode a slot for six hours and my landlord now grades my excuses.
  - 5/4/3/4/4. Risk: gambling-lines are common; the working number is only a time marker ("six hours"), which the checklist says does not count.
- C4: 'Succulents thrive on neglect,' the tag said; I drowned 12 in a month, and the thirteenth only lives out of spite.
  - 5/3/4/4/3. Risk: low stakes, no real damage; "the tag" is a weak advice source next to a human quoter.
- C5: 'Never admit you're lost, just drive,' said Dad; nine hours later my mom still calls Ohio 'the kidnapping.'
  - 5/4/3/4/4. Risk: single number, and it is a time marker; second required number missing → fails the two-number checklist.
- C6: 'Put it in rice,' said the group chat; two days later my phone still died, and the rice jar wears a funeral ribbon.
  - 5/3/3/4/3. Risk: rice-bite is a known internet bit; damage is one dead phone, small; time-marker number only.
- C7: 'Play hard to get,' my friend said; I ignored Maya for three weeks, she married my roommate, and my best-man toast wished them luck.
  - 5/4/4/3/4. Risk: texting/dating cluster is saturated (#4029); cruelty adjacent; second number missing.
- C8: 'It fits if you don't sit down,' said the saleswoman; I wore painted-on jeans to a four-hour sermon, and my kneecaps still hold a grudge.
  - 5/3/3/4/4. Risk: single time-marker number; "hold a grudge" is a stock personification.

3-word angle of the chosen line: "movers piano sneeze" (advice=mover fees, action=hauling a piano, twist=sneeze sounds middle C).
Saturated cluster avoided: "Fake it till you make it" (×2: #4026, #4027), "text her again" (#4029), "delete the old backups" (#4032), "don't read the terms / click agree" (#4025), kill-with-kindness (#4031), barber mullet (#4028), and our retired cousin-chicken bit (#4030). "Never pay for movers" appears in none of the visible rival content.

### Chosen line (final)

'Never pay for movers,' Dad said; I hauled our piano up 3 flights, herniated 2 discs, and now every sneeze sounds like middle C.

- 3-word angle: movers piano sneeze
- Saturated cluster avoided: fake-it (#4026/#4027), text-her-again (#4029), delete-backups (#4032), don't-read-terms (#4025), kill-with-kindness (#4031), mullet (#4028), chicken-ban (#4030)
- Length: 128 characters of text + 1 LF = 129 incl. LF (target 106–139). Exactly two scene numbers (3 flights; 2 discs) — one working (the haul), one moving the consequence (the injury count); no ledger arithmetic, no receipt/invoice.
- Final clause escalates with a twist and a small self-incrimination (the damage is self-inflicted to dodge a mover fee); visible action and damage on the page; no mapping step, no moral tacked on.

Criterion 1: "It is one line telling the worst advice the writer ever actually followed, and any entry that is not such a line loses to any line on the subject." -> "'Never pay for movers,' Dad said; I hauled our piano up 3 flights"
Criterion 2: "It is genuinely funny, earning a real laugh or wince on first read." -> "now every sneeze sounds like middle C"

Checklist vs the chosen line: quoted advice actually followed ✓; working number (3 flights) + consequence number (2 discs) ✓, ≤2 scene numbers, no arithmetic ✓; final clause escalates (body becomes the piano) ✓; visible action/damage (hauled, herniated) ✓; small self-incrimination over money (persona rewards the laugh, not the ledger) ✓; one concrete consequence, no mapping step ✓; length 129 incl. LF ✓.
