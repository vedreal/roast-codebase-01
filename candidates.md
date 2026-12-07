# Roast candidates — "One Line, No Mercy: Roast Your Codebase"

Target codebase: my own make.fun bounty pipeline / agent workspace (the repo I actually
open at 2am: hundreds of one-off entry repos, push scripts, thumbnail scripts, retry loops).
Judge rubric (in priority order):
  1. Specific mess a developer would recognize (must roast a codebase/side project).
  2. Lands the joke: sharp turn, exact detail, unexpected comparison, funny on first read.
  3. Names a real, specific flaw so the honesty stings and rings true.
  4. Every word working, one line under 180 chars, no filler, no second sentence.
  5. Reads cleanly: clear phrasing, controlled punctuation, no setup to decode.

## Candidate 1
"My repo has 14 copies of utils.py and none of them knows what the other 13 do, they just import each other in a circle of trust."
Chars: 128.
- C1 (specific mess): 9/10 — duplicated utils.py + circular imports is instantly recognizable.
- C2 (joke lands): 8/10 — "circle of trust" is an unexpected, funny comparison.
- C3 (specific flaw): 9/10 — names duplication AND circular imports, two real flaws.
- C4 (every word working): 9/10 — one sentence, no filler.
- C5 (reads cleanly): 9/10 — clear, one breath.
- TOTAL: 44/50.

## Candidate 2
"My commit history reads like a hostage note: 'please work', 'WHY', 'fixed (for real this time)', 'revert revert revert'."
Chars: 118.
- C1: 9/10 — commit-message archaeology is a universal developer experience.
- C2: 9/10 — "hostage note" is a sharp, funny turn; the quoted messages escalate.
- C3: 8/10 — names the flaw (desperate, uninformative commits / revert churn), though it is about process more than code structure.
- C4: 9/10 — tight, every fragment earns its place.
- C5: 8/10 — quotes inside quotes need a beat to parse, slightly busier punctuation.
- TOTAL: 43/50.

## Candidate 3
"My codebase has more TODOs than tests, and the only test that passes is the one asserting the TODOs are still there."
Chars: 114.
- C1: 8/10 — TODO-vs-tests is recognizable.
- C2: 8/10 — the twist (a test that guards the TODOs) is a good sharp turn.
- C3: 8/10 — names missing tests and TODO rot, real flaws.
- C4: 9/10 — lean, one sentence.
- C5: 9/10 — clean read.
- TOTAL: 42/50.

## Candidate 4
"Every file in my repo is named final_v2_REAL.py because git history is just me lying to myself with confidence."
Chars: 110.
- C1: 8/10 — _final_v2 naming is instantly recognizable.
- C2: 7/10 — "lying to myself with confidence" is funny but a softer punch than the top two.
- C3: 7/10 — names versioning chaos, but the flaw is naming, a lighter sin.
- C4: 9/10 — tight.
- C5: 9/10 — clean.
- TOTAL: 40/50.

## Candidate 5
"My linter gave up and filed a PR to rename the repo to 'it-works-on-my-machine'."
Chars: 78.
- C1: 7/10 — linter + works-on-my-machine are recognizable, but the mess is generic.
- C2: 7/10 — personified linter is cute, not brutal.
- C3: 5/10 — names no concrete flaw, just "my code is messy" in general.
- C4: 9/10 — very tight.
- C5: 10/10 — perfectly clean.
- TOTAL: 38/50.

## Candidate 6
"The only thing my repo deploys reliably is regret, at 2am, from a function called fix_final_final.py."
Chars: 103.
- C1: 8/10 — 2am deploy dread + fix_final naming is recognizable.
- C2: 7/10 — "deploys regret" is a nice turn, but the joke is one-note.
- C3: 6/10 — names unreliable deploys only vaguely; the real flaw (the function) is a naming gag.
- C4: 9/10 — tight.
- C5: 9/10 — clean.
- TOTAL: 39/50.

## Candidate 7
"My README promises a clean architecture and my code delivers a 900-line function called do_stuff() that imports the entire internet."
Chars: 121.
- C1: 8/10 — god-function + README lies is recognizable.
- C2: 8/10 — "imports the entire internet" is an exaggeration that lands.
- C3: 8/10 — names the god function, a real specific flaw.
- C4: 8/10 — "promises/delivers" contrast works; "entire internet" is mild filler.
- C5: 9/10 — clean.
- TOTAL: 41/50.

## Verdict
CHOSEN: Candidate 1 (44/50). Highest total, top on C1 and C3 (the two criteria the
judge weighs most after the roast-target check), and its "circle of trust" comparison
is the sharpest unexpected turn of the set. Runner-up: Candidate 2 (43/50).

Chosen line (125 chars, one sentence, one line):
My repo has 14 copies of utils.py and none of them knows what the other 13 do, they just import each other in a circle of trust.
