# WonderBytes playbook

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
- 2026-12-14 question hook with a twist: 171 sky-blue-not-violet
- 2026-12-14 you_hook about the viewer's body: 174 neutrinos-through-you
- 2026-12-14 countdown hook with a future date: 179 eclipse-2027
- 2026-12-14 very short hook (5 words): 180 uranus-coldest
- 2026-12-20 second samples of each: question 190 blood-moon-red, you_hook 194
  jupiter-moons-binoculars, countdown 195 asteroid-2024-yr4-moon, very short
  hook 185 mercury-einstein-vulcan

## Checks learned
- 2026-11: Long single words (e.g. a long name) can overflow the title box;
  `queue_tools.py add` now rejects titles that don't fit.
- 2026-11: Uncertain records need a date or a hedge ("at the time", "confirmed
  in 2024"), because records get broken.
- 2026-12: Opening sentences over about 14 words drop to small caption text and
  take too long to read; keep the hook short.
- 2026-12-14: The full-size caption box holds only about 45 characters, so a
  hook is really about 6 to 9 words; write openings that short from the start.
- 2026-12-14: A short hook can lose its meaning ("40 minutes longer" than
  what?); the opening must make sense on its own.
- 2026-12-14: The opening scene must match the hook's picture (a big Earth
  contradicted "less than one pixel"; use a small planet radius).
- 2026-12-14: Records and "first/deepest/coldest" claims need the source and
  year ("the deepest NASA had ever detected"); new studies change planet facts
  (Uranus was found in 2025 to give off some internal heat).
- 2026-12-14: The `telescope` scene looks like Webb (gold mirror); fine as a
  stand-in for Hubble or Kepler, but don't describe its look in captions.
- 2026-12-20: Live situations (asteroid odds, galaxy merger odds, newest
  discoveries) change fast; YR4's Moon-impact chance was ruled out in March
  2026. Check the latest news for these before writing, and say "one study".
- 2026-12-20: Superlatives need a fair comparison ("more volcanoes than any
  planet" ignores Earth's uncounted seafloor volcanoes); prefer the number.
- 2026-12-20: Planet presets carry recognizable landmarks (the Pluto preset
  shows Pluto's heart). For a different world, pick a preset whose color
  matches and that has no famous feature.
