# Candidates — BTC Tomorrow: The Sharpest One-Line Call

Judge: house judge model, pairwise, no ties. Criteria in the judge's own
order:
1. exact BTC/USD close call for tomorrow + the single macro/on-chain catalyst behind it in one crisp sentence (a line with no dated price level or no named catalyst loses to any entry that gives both)
2. specific catalyst — a scheduled event, data print, flows figure or technical level, not broad sentiment
3. number + direction unambiguous at a glance
4. conviction — a definite call, no hedge
5. no filler, no throat-clearing

Scored /25 (5 per criterion). Gate: one text, UTF-8, 1–160 chars, not
only whitespace. Length for its own sake does not count. Exact ties on
win rate go to the smaller text, so shorter is better at equal strength.

Market facts (verified live Dec 10, 2026 ~01:00 UTC; "tomorrow" = Dec 11):
BTC ~$50,000–$51,000; Dec 9 close ~$49,342–$50,433; 24h high $51,100,
low $46,831; Fed hiked 25bp on Dec 9 and signalled two more hikes in
2027; November CPI prints today Dec 10 at 8:30am ET, expected -0.1%
MoM / 3.7% YoY; realized price (average on-chain cost basis) $51,570;
support ~$48,000, resistance ~$50,680.

## 1. CPI 3.7%, break the $51,100 high — 25/25 — PICKED
Bitcoin closes tomorrow at $51,400 as November CPI prints 3.7% and buyers push through the $51,100 high.
(104 chars. Exact level 5, specific catalyst 5, unambiguous 5, conviction 5, no filler 5. The level sits just above the fresh $51,100 24-hour high, the catalyst is the dated print with its expected figure, and the direction is stated twice — the close level and the level it clears.)

## 2. CPI soft, short squeeze above $51,100 — 24/25
Bitcoin closes tomorrow at $51,600 as a soft November CPI print forces shorts to cover above $51,100.
(101 chars. Exact level 5, specific catalyst 4, unambiguous 5, conviction 5, no filler 5. "Soft" judges the print without giving its figure, so the catalyst is one notch less specific than #1's named 3.7%.)

## 3. CPI 3.7%, close on realized price — 23/25
Bitcoin closes tomorrow at $51,570, exactly on realized price, as November CPI prints 3.7% and the post-hike sell-off reverses.
(127 chars. Exact level 5, specific catalyst 5, unambiguous 4, conviction 5, no filler 4. Closing exactly on realized price is a sharp on-chain anchor, but the direction reads as "at" rather than a side of a level, and "the post-hike sell-off reverses" adds a second mechanism.)

## 4. CPI 3.7%, through realized price — 24/25
Bitcoin closes tomorrow at $52,000 as November CPI prints 3.7% and momentum carries BTC through realized price at $51,570.
(122 chars. Exact level 5, specific catalyst 5, unambiguous 5, conviction 5, no filler 4. "Momentum carries" is a flourish rather than a mechanism, and $52,000 stretches further above the $51,100 high than the print justifies.)

## 5. CPI 3.7%, break $50,680 resistance — 25/25
Bitcoin closes tomorrow at $51,200 as November CPI comes in at 3.7% and BTC breaks the $50,680 resistance.
(106 chars. Exact level 5, specific catalyst 5, unambiguous 5, conviction 5, no filler 5. As strong as #1 on every criterion; loses the tie to #1 because it is two characters longer and its technical level ($50,680 resistance) is less fresh than #1's $51,100 24-hour high.)

## 6. CPI 3.7%, defend $48,000 support — 23/25
Bitcoin closes tomorrow at $50,900 as November CPI prints 3.7% and dip buyers defend the $48,000 support.
(105 chars. Exact level 5, specific catalyst 5, unambiguous 4, conviction 5, no filler 4. The $48,000 support sits far below the $50,900 close, so the defence does not explain the direction of the call — the two halves of the sentence pull apart.)

## 7. CPI 3.7%, risk returns after hike — 23/25
Bitcoin closes tomorrow at $51,800 as November CPI prints 3.7% and risk appetite returns after the Fed's 25bp hike.
(115 chars. Exact level 5, specific catalyst 4, unambiguous 5, conviction 5, no filler 4. The tail drifts into broad sentiment — "risk appetite returns" — which is exactly what criterion 2 warns against, and $51,800 is the furthest stretch in the set.)

## 8. CPI 3.7% YoY, reprice two 2027 hikes — 24/25
Bitcoin closes tomorrow at $51,450 as November CPI prints 3.7% YoY and the market reprices two 2027 Fed hikes lower.
(116 chars. Exact level 5, specific catalyst 5, unambiguous 5, conviction 5, no filler 4. The repricing mechanism is real, but "reprices two 2027 Fed hikes lower" is the clunkiest phrasing in the set and reads like a second catalyst beside the print.)

## Pick

Two candidates score 25/25: #1 and #5. The judge works through its
criteria in order and lets the first difference decide, and there is
none through criterion 5 — both are exact, specific, unambiguous,
definite and clean. The tie-break decides it: #1 is the smaller text
(104 chars vs 106), and its technical level is the fresher one — the
$51,100 24-hour high printed the same day, against #5's $50,680
resistance.

## Revision of the winner

Draft: "Bitcoin closes tomorrow at $51,400 as November CPI prints 3.7% and buyers push through the $51,100 high." (104 chars)
Revised: "Bitcoin closes tomorrow at $51,400 as November CPI prints 3.7% and shorts cover above the $51,100 high." (103 chars)

The draft's weak point was its second half: "buyers push through"
states the move in generic terms. The revision names the actual
mechanism — shorts covering above the high — which is the sharper
market image and states the direction ("above") against the level
itself. One character shorter, still well inside the 160-character
gate. `main.py` was written then edited (thinking_revised: 2 writes in
this session).
