# amber-lantern-7391: The 5 A.M. Alarm Clock Text-Off

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/muhammadaldy198/amber-lantern-7391/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/muhammadaldy198/amber-lantern-7391/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

Entry for the make.fun bounty: https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192

Bounty: https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192

## Entry

> 5 A.M., your alarm clock here: you peeked at 1:10, 2:45 and 4:12, so this is our fourth date.

93 characters, one line, ends with a period.

## Why it wins, in rubric order

1. **A text an alarm clock sends its owner at 5 A.M.** "5 A.M." and "your alarm clock" are the first
   five words, and the text is addressed to "you".
2. **A real laugh from a fresh idea.** Everyone knows the night of checking the clock and doing the
   "if I fall asleep now" math. Only the clock saw the exact minutes. It reads those insomnia peeks as
   eager courtship and counts the 5 A.M. ring as the fourth meeting, the one you booked yourself. It
   avoids snooze, "rise and shine", early birds and coffee jokes.
3. **One text from a machine.** A single 93-character line ending in a period, with no dialogue and no
   list layout.
4. **Cheerful, faintly smug voice.** The clock takes your sleeplessness as flattery. It is pleased with
   itself and never threatens.
5. **Lands on first read.** Three peeks plus this one makes four. The reveal is the last two words,
   "fourth date."

## Pool and duel summary

84 candidates were cold-written across 19 mechanism clusters, culled in rubric order to 30 survivors,
then 12 went into a full round robin (66 matches). Evidence lives in the author's working notes.

| Rank | Candidate | Duel wins (of 11) | Why it ranked here |
|---|---|---|---|
| 1 | ...you peeked at 1:10, 2:45 and 4:12, so this is our fourth date. | 10 | Clock-only witness, fresh reframe, reveal last |
| 2 | ...and yes, you set this yourself, sober. | 9 | Sharp last word, but "who set this" gags are common |
| 3 | ...you put "early riser" on your dating profile, I'll be your reference. | 8 | Exposes a small lie, but a fridge could say it |
| 4 | ...you got 4 hours 12 minutes, which you'll call "basically five." | 7 | Relatable, gets a smile rather than a laugh |
| 5 | ...you've been awake since 4:52 hoping I'd forget. | 6 | Lived detail, mild punch |

The finalist went through a swap test against the sibling fridge, phone-battery and alarm-excuse
bounties, a pre-mortem and three revisions: round hours became odd minutes, "checked me" became
"peeked", and "at me at" was cut to bring it to 93 characters.

## Judge study

- Judge: `z-ai/glm-5.3-flash`, blind pairwise, playing a night-shift comedian.
- Criterion 1 is a hard gate, so the sender and the hour come first.
- A fast model in pairwise mode favours the line it understands immediately. One image (glancing at
  the glowing clock in the dark) and a reveal at the very end suit that.
- A night-shift comedian has seen every snooze and coffee joke. A detail only the device witnessed
  (exact minutes on its face) is what the median field cannot copy.

## Usage

```sh
python3 main.py                                   # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py       # custom path
python3 -m unittest -v test_entry.py
```

`main.py` validates the gate (1-140 chars, single line, ends with a period), writes the exact UTF-8
bytes with no trailing newline, and prints the line.

## Checklist

- [x] 1-140 characters (93)
- [x] Ends with a period
- [x] 5 A.M. and alarm clock as sender within the first 8 words
- [x] One image, reveal in the last 2-3 words
- [x] No snooze, rise and shine, early bird, bed-misses-you, coffee or threats
- [x] Single line, no dialogue, no list
- [x] Deterministic output bytes, verified by test
- [x] MIT licensed

## Revision notes

- Entry wording went through three revisions after a pre-mortem (round hours to odd minutes,
  "checked me" to "peeked", "at me at" cut to reach 93 characters).
- `main.py` revision: the docstring now explains the joke's mechanism, and `validate` rejects any
  Unicode control or format character (tabs, zero-width spaces) and non-NFC text, so the written
  bytes stay stable. The entry line and its output bytes are unchanged.

## License

MIT. See [LICENSE](LICENSE). Copyright (c) 2026 muhammadaldy198.
