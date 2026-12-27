# Build log — Sorry I'm Late: the one-line excuse contest

Slug: u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72
Gate: /output/entry.txt UTF-8, 1–160 characters, not only whitespace.
Judge: funniest excuse for a late reply; genuine excuse first, fresh angle
(no dead phone / lost signal / known meme), single breath, lightly
plausible, screenshot-stealable.

Lessons applied (FOKUS MENANG): late-excuse is a strong category for us
(final 174/3,614). Formula locked 28 Dec: exact quote + witness proof +
exact time + named second actor + consequence that has ALREADY moved +
short close. Minimum 10 candidates, each scored explicitly against that
pattern (0–2 per element, 12 max), submit only the strongest. No banned
devices (paper-cup/Dana, sticky-note, thermos rival, replacement brochure,
revenge arithmetic, candle replacement, "one of us kept their word",
Marcus sleeps).

## Candidates scored (Quote / Witness / Time / Named / Moved / Close = total)

1. **12** (2/2/2/2/2/2) — "Sorry—I nodded at this at 7:18 so convincingly
   June said, 'Good, tell her yes'; she's already set you a plate. The nod
   was legally binding." (139 chars / 141 bytes) June witnesses the nod and
   quotes the reply back; plate already set; five-word close. Plausible,
   visual, stealable. **PICKED.**
2. **10** (2/1/2/2/2/1) — "Sorry—I read this at 8:17, said 'after coffee'
   out loud, and June heard a promise; she's already told Mum I'm coming.
   So, legally: yes." Witness hears only a fragment; close weaker.
3. **8** (2/0/2/2/1/1) — "Sorry, I sent 'yes!!' to my landlord at 11:12
   instead of you; Mr. Patel has already fixed my sink. You get a yes too."
   No witness; sink causality unexplained.
4. **10** (2/1/2/2/2/1) — "Sorry, I read this on the doorstep at 6:29, said
   'obviously yes' to nobody, and Mrs. Chen has already saved you a chair.
   Obviously yes." Sweet but softer laugh; close repeats the quote.
5. **9** (1/2/2/2/2/0) — "Sorry—I whispered 'yes' to your text in a meeting
   at 2:06; Ana, my boss, nodded and has already put me down to present
   Friday. Separate yes." Close flat; excuse doubles as a work problem.
6. **8** (2/0/2/2/2/0) — "Sorry—at 9:04 I typed 'yes, bring Leo' in my
   head, felt the relief of sending it, and Maya has already bought his
   ticket. Legally sent." No witness connects Maya's purchase to the nod.
7. **9** (2/1/2/2/2/0) — "Sorry—I recorded 'on my way' at 7:40, listened
   back for tone, hated it, and Dan left without me at 7:52. Polished
   version: on my way." Two times crowd one breath; close repeats quote.
8. **8** (2/1/2/2/1/0) — "Sorry—I opened this at 9:31, panicked at the blue
   ticks, and asked Sam to text you 'he's alive'; Sam sent flowers instead.
   Alive, and yes." Flowers causality arbitrary.
9. **9** (2/1/2/2/2/0) — "Sorry, I said 'five minutes' to the cat at 6:05;
   Biscuit sat on my phone, Leo assumed I'd agreed, and he's already
   outside. Coming down." Cute ceiling (~55% lesson); cat is the witness.
10. **7** (2/1/2/2/1/0) — "Sorry—at 8:44 I told Maya 'remind me to reply';
    her alarm rang during her wedding vows, and she still sent the
    screenshot. Yes, I'm in." Tall tale beats the plausibility wink.
11. **9** (2/1/2/2/2/0) — "Sorry—at 5:47 I told Leo 'after this episode,'
    he hid my phone as collateral, and he's already asleep on it. Yes,
    bring snacks." Phone-hostage is a known device; no exact reply quote.
12. **7** (2/0/2/2/2/0) — "Sorry, your message arrived mid-argument; I won
    at 10:03, told Priya 'told you so' in the shower, and she's already
    ordered for both of us. Yes." Witness incoherent (shower argument).

## Tests

- Ran twice to separate temp dirs with
  `MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py`: byte-identical outputs,
  139 chars / 141 bytes, one line, no trailing newline — gate passes.
- Negative tests on the guard: 161-char line, blank line, two-line text,
  and empty string all rejected; the real line accepted.
- Kit: downloaded to ~/workspace/makefun/kit/sorrylate-kit-20261228/,
  every file's sha256 verified against kit.json (all OK, including
  cli/makefun.mjs).
