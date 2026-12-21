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
- 2026-12-14 question hook: 087 bluefin-tuna-warm
- 2026-12-14 very short hook (4 words): 096 remora-suction-disc
- 2026-12-14 famous person named in the hook: 093 endurance-found
- 2026-12-20 question hook (2nd sample): 110 sawfish-saw
- 2026-12-20 very short hook (2nd sample): 100 mudskipper-walks
- 2026-12-20 famous person (2nd sample): 107 cousteau-aqualung

## Checks learned
- 2026-11: Long single words (e.g. a long name) can overflow the title box;
  `queue_tools.py add` now rejects titles that don't fit.
- 2026-11: Uncertain records need a date or a hedge ("at the time", "confirmed
  in 2024"), because records get broken.
- 2026-12: Opening sentences over about 14 words drop to small caption text and
  take too long to read; keep the hook short.
- 2026-12-14: The full-size caption box holds only about 45 characters, so a
  hook is really about 6 to 9 words; write openings that short from the start.
- 2026-12-14: Opening lines tend to overstate ("exactly", "bites holes",
  "outstretch"); the fact checker softened 5 of 14. Write the hook as precisely
  as the facts under it.
- 2026-12-14: Records based on one old specimen (lion's mane 37 m, giant sea
  spiders) need "one found in the 1800s" or "the biggest" wording.
- 2026-12-14: Expeditions can have more than one crew; name the exact group
  ("all 28 men of the Endurance crew").
- 2026-12-14: There are no scenes for seabirds, sea spiders or seadragons yet;
  their videos use the nearest scene. Don't describe what's on screen in the captions.
- 2026-12-20: The shark scene is a great white. Don't use it for other sharks or
  shark-like animals (megamouth, sawfish); a sawfish script that says "rays, not
  sharks" must not show a shark.
- 2026-12-20: Conservation status changes; check the latest IUCN assessment
  (all five sawfish became Critically Endangered in 2023).
- 2026-12-20: Record holders can be a related species (the 2021 heaviest bony fish
  was a bump-head sunfish, not Mola mola); name the exact species or use the genus.
- 2026-12-20: "At once" and "first" are risky in hooks (walrus clams per meal,
  Cousteau helped invent *modern* scuba); check them before writing the hook.
