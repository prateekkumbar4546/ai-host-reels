# AI Host Reels: dry-run planner and cost calculator for AI-host video

A dry-run planner for testing AI-host short-form video batches before
you spend anything on generation.

## The problem

Testing which hook works means generating several clips with the same
AI host, and generation is billed per second. Without a plan it is
easy to overspend, use a duration or aspect ratio the model does not
accept, drift the host's look between clips, or discover the real
weekly bill only after the credits are gone.

This repo plans a batch of 8 reels first: one host, 8 distinct hook
archetypes, a prompt skeleton per clip, validation against the model
limits, and a per-clip / per-batch / per-week cost estimate. You
confirm the plan and the price, and only then generate, manually,
through a paid Higgsfield plan (Magi-2 via the Higgsfield MCP
connector in Claude; see [SETUP.md](SETUP.md)).

**Planner only.** Nothing in this repo logs in, signs up, spends
money, or generates video. Both scripts make no network calls and
need no API key. Python 3 standard library only, nothing to install.

## Quickstart (30 seconds, $0)

Clone this repository, then from its root:

```bash
cd ai-host-reels
python3 scripts/plan_batch.py --config configs/example-batch.json --check
python3 scripts/plan_batch.py --config configs/example-batch.json
python3 scripts/cost_estimate.py --config configs/fitness-coach-15s.json --batches-per-week 7 --rerun-buffer 0.25
```

The planner writes `out/batch-briefs.json` and `out/batch-briefs.md`:
the 8 briefs with a Magi-2 prompt skeleton for each clip.

## Example output

Real output of the first two commands above:

```text
CHECK PASSED: 8 reels, all durations 4-30s, aspect 9:16, 1-2 actions each, 1 camera move each.
DRY RUN, nothing generated, nothing spent (niche: AI tools for small business owners)
Host: Ava | Model: Magi-2 1080p 9:16, sound on

  Reel 1 [contrarian claim] (10s): Stop hiring a social media manager. This free AI workflow does the job.
  Reel 2 [number / result] (10s): I saved 11 hours a week with 3 AI tools. Here's exactly which ones.
  Reel 3 [mistake] (10s): The #1 mistake small businesses make with AI, and it's costing you customers.
  Reel 4 [question] (10s): What if your shop answered every customer in 10 seconds, even at 2am?
  Reel 5 [story] (10s): A bakery owner told me AI would never work for her. Then she tried this.
  Reel 6 [demo] (10s): Watch me turn one photo into a full product video in 30 seconds.
  Reel 7 [myth-bust] (10s): Myth: AI tools are only for tech companies. Wrong, here's the proof.
  Reel 8 [prediction] (10s): In 12 months, every small business will have an AI host. Here's how to be first.

Cost for 8 x 10s = 80s:
  API:      $6.40  ($0.08/sec)
  Web app:  200 credits (~$9.83 on Plus)

For other lengths (same 8-reel batch):
  8 x 10s: API $  6.40 | web   200 credits (~$9.83 on Plus)
  8 x 15s: API $  9.60 | web   300 credits (~$14.75 on Plus)
  8 x 30s: API $ 19.20 | web   600 credits (~$29.50 on Plus)

Wrote out/batch-briefs.json
Wrote out/batch-briefs.md
Next: connect Higgsfield to Claude (SETUP.md), then ask Claude for the cost and confirm before any generation.
```

## Features

- **Batch validation (`--check`)**: exactly 8 reels, all 8 hook
  archetypes present and distinct, durations within the Magi-2
  4-30s range, 9:16 aspect, 1-2 actions and exactly 1 camera move
  per clip, non-empty hook and host lines, host and niche set.
  It also warns when a host line is likely too long to speak in
  its clip, assuming 2.5 words per second (150 words per minute).
  That is a warning, not an error, since a fast delivery can be
  deliberate, but it should be a choice made before paying.
- **Prompt skeletons**: one Magi-2 prompt per clip (host, scene,
  spoken line, ordered actions, camera move, on-screen hook text),
  with an optional Soul character ID for a consistent host face.
- **Cost calculator** (`scripts/cost_estimate.py`), prices each clip
  from its own duration (mixed-length batches included), with an
  optional re-run buffer and weekly projection.
- **Four example configs** in different niches and formats (below),
  all passing `--check`.
- **Hook library** (`prompts/8-hooks.md`), the 8 archetypes with a
  fill-in template and worked examples.
- **Claude skill + setup guide** (`SKILL.md`, `SETUP.md`) for the
  manual generation step after planning.
- **Tests**: `python3 -m unittest discover -s tests -v` covers the
  cost math, every shipped config, and planner validation.

## Example configs

All four are placeholders with `soul_id: null`, copy one, swap in
your niche and host, and keep your real config out of version control
(`configs/*.local.json` is gitignored).

| Config | Niche | Format |
|---|---|---|
| `configs/example-batch.json` | AI tools for small business owners | 8 × 10s |
| `configs/fitness-coach-15s.json` | Beginner home fitness for busy adults | 8 × 15s |
| `configs/local-restaurant-30s.json` | A neighborhood restaurant introducing its menu | 8 × 30s |
| `configs/picture-card-language-15s.json` | Beginner language practice using picture cards | 8 × 15s |

```bash
python3 scripts/plan_batch.py --config configs/fitness-coach-15s.json --check
python3 scripts/plan_batch.py --config configs/local-restaurant-30s.json --check
python3 scripts/plan_batch.py --config configs/picture-card-language-15s.json --check
```

## Cost calculator

Worked example, the fitness config at one batch a day, with a 25%
buffer for clips that need a re-generation (a re-run is billed again):

```bash
python3 scripts/cost_estimate.py --config configs/fitness-coach-15s.json --batches-per-week 7 --rerun-buffer 0.25
```

```text
Cost estimate, example-fitness-coach-15s (beginner home fitness for busy adults)
Rates checked 2026-12-19: API $0.08/sec; web 2.5 credits/sec; Plus $59 / 1,200 credits (~$0.04917/credit).
Dry run, nothing generated, nothing spent.

Per clip:
  Reel 1: 15s | API $1.20 | web 37.5 credits (~$1.84 on Plus)
  Reel 2: 15s | API $1.20 | web 37.5 credits (~$1.84 on Plus)
  Reel 3: 15s | API $1.20 | web 37.5 credits (~$1.84 on Plus)
  Reel 4: 15s | API $1.20 | web 37.5 credits (~$1.84 on Plus)
  Reel 5: 15s | API $1.20 | web 37.5 credits (~$1.84 on Plus)
  Reel 6: 15s | API $1.20 | web 37.5 credits (~$1.84 on Plus)
  Reel 7: 15s | API $1.20 | web 37.5 credits (~$1.84 on Plus)
  Reel 8: 15s | API $1.20 | web 37.5 credits (~$1.84 on Plus)

Batch (8 clips): 120s | API $9.60 | web 300.0 credits (~$14.75 on Plus)
Batch + 25% re-run buffer: 150s | API $12.00 | web 375.0 credits (~$18.44 on Plus)
Weekly (7 batch(es)/week, buffer included): 1050s | API $84.00 | web 2625.0 credits (~$129.06 on Plus)

Re-check Higgsfield's pricing page before spending, rates and plan allowances change.
```

The math, step by step: 8 clips × 15s = 120s per batch. API track:
120s × $0.08/s = **$9.60**. Web track: 120s × 2.5 credits/s = **300
credits**, and at the Plus plan's $59 / 1,200 credits ≈ $0.04917 per
credit, that is ~**$14.75**. Add 25% for re-runs ($12.00 API), times
7 batches a week = **$84.00/week** on the API track.

## Pricing and platform constraints

Rates first verified 2026-12-02 and re-checked 2026-12-19 against
Higgsfield's published Magi-2 pricing. Prices and plan allowances
change, re-check before spending, and treat every figure here as a
dated assumption, not a quote.

| Topic | Facts (checked 2026-12-19) | Source |
|---|---|---|
| Cost | **Not free.** API $0.08/sec (10s = $0.80, 30s = $2.40). Web app 2.5 credits/sec (10s = 25 credits ≈ $1.23 on Plus $59/1,200 credits; 30s = 75 credits ≈ $3.69). Free plan has 0 credits and cannot generate. | [Higgsfield Magi-2 API reference](https://open.higgsfield.ai/models/sand/magi-2/text-to-video/api-reference), [Higgsfield: best ways to access Magi-2](https://higgsfield.ai/blog/best-ways-to-access-magi-2) |
| Concurrency | Credit-based Magi-2 runs **one job at a time** by default; higher concurrency only on Enterprise. What Claude does is **orchestrate/queue** the 8 jobs, they render sequentially, not in parallel. | [Higgsfield: best ways to access Magi-2](https://higgsfield.ai/blog/best-ways-to-access-magi-2) |
| Model | Magi-2 (Sand.ai) on Higgsfield: 4-30s, 1080p, 25fps, aspect ratios incl. 9:16, video + sound together. Soul characters are Higgsfield's recurring-face feature, one Soul ID per host keeps the face consistent. | [Higgsfield Magi-2 launch / access guide](https://higgsfield.ai/blog/best-ways-to-access-magi-2) |
| Trial / discounts | **Do not budget on promotional claims.** No generally available trial or discount was confirmed on Higgsfield's pricing pages. Higgsfield's MCP guide mentions a 3-day trial for *eligible new users* in Claude, eligibility is unconfirmed for any given account, so check your own. | [Higgsfield MCP guide](https://higgsfield.ai/blog/Generate-AI-Videos-From-Claude-with-Higgsfield-MCP) |
| Claude integration | MCP URL `https://mcp.higgsfield.ai/mcp`; Claude web/Desktop: Settings → Connectors → Add custom connector → sign in/authorise. No API key. Requires an active paid subscription; every generation deducts credits. | [Higgsfield help center](https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent), [Higgsfield MCP guide](https://higgsfield.ai/blog/Generate-AI-Videos-From-Claude-with-Higgsfield-MCP) |

Batch totals at those rates (web $ uses Plus, ~$0.04917/credit):

| Batch | API ($0.08/sec) | Web credits (2.5/sec) | Web $ on Plus |
|---|---|---|---|
| 8 × 10s | **$6.40** | **200** | ~$9.83 |
| 8 × 15s | **$9.60** | **300** | ~$14.75 |
| 8 × 30s | **$19.20** | **600** | ~$29.50 |

At one 8 × 10s batch a day that is $6.40/day on the API track
($44.80/week), or 200 credits/day on the web track, 1,400 credits a
week, more than the whole Plus monthly allowance of 1,200. Budget
for it as a recurring bill, not a free tool.

## After planning: generation (manual, paid)

1. Higgsfield account + paid plan, the free plan cannot generate.
2. Connect the Higgsfield MCP connector in Claude and test it
   ("What is my Higgsfield credit balance?").
3. Create a Soul host character per account; note the Soul ID.
4. Run the planner, confirm the cost, then generate from the briefs.
5. Post manually, auto-posting is not part of this project. Log
   results and score after 48-72 hours (saves + follows per 1,000
   views first), then double down on the winning hook.

Full steps: [SETUP.md](SETUP.md). The Claude-side workflow:
[SKILL.md](SKILL.md).

## Honest limitations

- **Planner only.** No generation, login, posting, or analytics in
  this repo. If you want video out, you need a paid Higgsfield plan
  and the manual steps in SETUP.md.
- **Generation is paid, per second, and re-runs cost again.** The
  cost figures are dated assumptions (checked 2026-12-19), not a
  quote; your plan's per-credit price may differ from Plus.
- **Sequential rendering.** On credit-based plans Magi-2 runs one
  job at a time by default, so a batch of 8 takes 8 renders' worth
  of wall-clock time.
- **Fixed batch shape.** The planner expects exactly 8 reels, one
  per hook archetype, all 9:16. Other counts or aspect ratios need
  code changes, not just config changes.
- **Example content is placeholder.** The niches, hooks, and hosts
  in `configs/` demonstrate the format. Claims in your own hooks
  (health, prices, results) are yours to verify before posting.
- **No quality guarantee.** A valid plan does not mean the generated
  clips will look or sound good; that depends on the model, the
  host references, and the prompts.

## Roadmap

- [ ] Config option for batch sizes other than 8, keeping archetype
      validation sensible for smaller batches.
- [x] A [tracking template](tracking-template.csv) with
      [scoring notes](SETUP.md#7-track-which-hook-won).
- [x] Planner warning when a host line is likely too long to speak
      within the clip duration.
- [ ] More example configs (other niches and durations) contributed
      with `--check` passing.
- [ ] Pricing re-checks with dated source updates as Higgsfield
      rates change.

## Files

| File | What it is |
|---|---|
| `scripts/plan_batch.py` | Dry-run planner: briefs + cost estimate, no network, no spend |
| `scripts/cost_estimate.py` | Per-clip / batch / weekly cost calculator from a config |
| `configs/*.json` | Example batch configs (placeholder niches) |
| `prompts/8-hooks.md` | 8 hook archetypes + fill-in template + worked examples |
| `SETUP.md` | Step-by-step: MCP connect, CLI alternative, Soul host, tracking |
| `SKILL.md` | Claude skill for the batch workflow |
| `tests/` | Unit tests for the cost math and config validation |
| `out/` | Planner output for the example batch |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for ground rules (planner
stays offline and free, pricing claims stay dated and sourced, no
secrets or real Soul IDs) and
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Issues labelled
`good first issue` are small and scoped.

## Citation

If you use this software, please cite it:

```bibtex
@software{aihostreels2026,
  author = {Kumbar, Prateek Kumar},
  title = {AI Host Reels},
  version = {0.1.0},
  year = {2026},
  url = {https://github.com/prateekkumbar4546/ai-host-reels}
}
```

## License

MIT, see [LICENSE](LICENSE).
