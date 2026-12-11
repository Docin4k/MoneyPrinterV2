# Weekly script pipeline (Phase 1)

How the weekly scheduled session turns topic ideas into queued scripts with
nobody touching it. Each stage is an agent role with fixed inputs, decisions and
outputs. Channel-specific rules live in `content/WRITING_GUIDE.md`; lessons
learned live in `content/PLAYBOOK.md`.

```
Strategist -> Writer -> Hook Editor -> Fact Checker -> Visual QA -> queue + log
                 ^            |               | reject         | reject
                 +------------+---------------+----------------+   (max 2 rounds, then drop the topic)
```

## 1. Strategist
- **Receives:** `queue_tools.py topics`, `PLAYBOOK.md`, the writing guide.
- **Decides:** about 18 candidate topics (spares for drops). Roughly 10 of the
  final 14 use hook types the playbook marks as working; about 4 are
  **experiments** that change one thing (a new hook type, a new topic area)
  and say what they test in `experiment`.
- **Passes on:** topic briefs: topic, angle, planned `hook_type`, experiment.

## 2. Writer
- **Receives:** the briefs.
- **Decides:** six fact sentences, title, description, hashtags, scenes, stat,
  gauge, following the writing guide. Writes **three different opening
  sentences** per script.
- **Passes on:** drafts with three hook options each.

## 3. Hook Editor
A Short gets about one second before people swipe. There is no voice-over, so
the opening must work as text read in one glance: title box + first caption +
first scene.
- **Rules (enforced by `queue_tools.py add`):** the first sentence is at most
  14 words and fits in one caption box at full size; the title fits the title
  box.
- **Picks the best of the three openings** by these tests, in order:
  1. True and delivered: the video pays the hook off. No bait.
  2. One surprising idea, stated plainly, concrete (a number, a comparison, a name).
  3. Short: aim for 10 words or fewer.
  4. The title and the first sentence say different things (the title promises,
     the opening proves), and the stat bar adds a third thing.
  5. The first scene shows the subject straight away.
- **Keeps a reason to stay:** the second most surprising fact goes in sentence 4 or 5.
- **Labels** each script with `hook_type`:

| hook_type | Shape | Example |
|---|---|---|
| `impossible_number` | A number that sounds wrong | "A day on Venus lasts longer than its year." |
| `comparison` | X is bigger/older/faster than something familiar | "Sharks are older than trees." |
| `myth_bust` | What you believe is wrong | "Stars don't really twinkle." |
| `superlative` | The biggest/deepest/first | "The deepest fish ever filmed lives 8 km down." |
| `you_hook` | About the viewer | "You are moving 107,000 km/h right now." |
| `question` | A question the video answers | "Why is the night sky dark?" |
| `secret` | A hidden thing revealed | "There is ice hiding on the Moon." |
| `countdown` | A date or event to wait for | "An asteroid will pass inside our satellites in 2029." |

- **Passes on:** final drafts, each with one opening, `hook_type`, optional `experiment`.

## 4. Fact Checker
Runs as a **separate subagent** that sees only the final scripts (not the
reasoning behind them), so it judges the claims fresh.
- **Checks** every sentence, title, stat and gauge against reliable sources
  (NASA, NOAA, museums, universities, journals, encyclopedias) using web search.
- **Verdict per claim:** `pass`, `hedge` (true but needs "about", "may",
  "scientists think") or `cut` (wrong, disputed or unverifiable), with a source URL.
- **Veto:** any `cut` sends the script back to the Writer. After two failed
  rounds the topic is dropped and a spare from the Strategist replaces it.
- **Passes on:** verdicts and sources; sources are saved in the script's `sources`.

## 5. Visual QA
- **Runs** `python scripts/queue_tools.py add batch.json` (all format, title-fit
  and hook rules) and then `python scripts/queue_tools.py preview <first> <last> sheet.png`,
  and looks at the contact sheet.
- **Checks:** title, stat and caption are readable and inside their boxes; the
  opening frame shows the subject; scenes match their sentences and don't
  repeat dully; the gauge number matches a fact.
- **Rejects** a script back to the Writer with the reason (max two rounds).

## 6. Queue and log
- Commit only the new `content/queue` files plus updates to `PLAYBOOK.md` and
  `content/pipeline_log.md`, then push.
- Append a dated entry to `content/pipeline_log.md`: the 14 titles with
  `hook_type`, experiments, every rejection and its reason, dropped topics.

## Errors
- Fewer than 14 scripts pass: queue what passed; the existing backlog covers the gap.
- Web search unavailable: the Fact Checker only passes claims it is certain of
  from well-known references and marks the rest `cut`.
- A tool or render error: fix the script data and retry; never edit code under
  `src/` during the weekly run. Report the error in the summary.
- Never push anything that failed a check.

## Self-improvement
- Every rejection reason that could recur becomes a line under **Checks learned**
  in `PLAYBOOK.md`, which the Writer reads every week, so a mistake is caught
  before review the next time.
- Phase 3 (the Analyst, once YouTube stats are connected) fills in **What works**
  and **What doesn't** from real views, and the Strategist follows them.
