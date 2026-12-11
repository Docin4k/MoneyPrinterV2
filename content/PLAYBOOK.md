# Pixel Abyss playbook

What the pipeline has learned about this channel. The Strategist, Writer and
Hook Editor read this every week (see `content/PIPELINE.md`). Keep entries short
and dated.

## What works
(Filled in from real view data once the Analyst is connected, Phase 3. Until
then, use the hook rules in PIPELINE.md.)

## What doesn't
(Phase 3.)

## Experiments running
(The Strategist lists each experiment here with its start date; the Analyst
closes it with a result after at least 5 videos.)

## Checks learned
- 2026-11: Long single words (e.g. a long name) can overflow the title box;
  `queue_tools.py add` now rejects titles that don't fit.
- 2026-11: Uncertain records need a date or a hedge ("at the time", "confirmed
  in 2024"), because records get broken.
- 2026-12: Opening sentences over about 14 words drop to small caption text and
  take too long to read; keep the hook short.
