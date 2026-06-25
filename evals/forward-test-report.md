# Forward Test Report

Date: 2026-06-26

## Scope

This forward test checked whether Serenity Research Skill is usable on realistic prompts, not only whether scripts pass.

Test surfaces:

1. Local response files for all deterministic eval cases.
2. Two independent sub-agent forward tests:
   - Sivers Semiconductors CPO/silicon-photonics single-company challenge.
   - Robotics supply-chain theme scan.
3. Scorecard script execution with a realistic Sivers input.

## Results

| Test | Result | Notes |
|---|---|---|
| `python scripts/run_evals.py --response-dir evals/responses` | Pass | All 4 response files satisfied required terms and avoided forbidden terms after one correction. |
| Sivers CPO challenge | Pass | The output correctly located Sivers at the InP DFB/CW laser array / external light source layer and separated reference-design evidence from production-order evidence. |
| Robotics theme scan | Pass | The output ranked actuator/motion hardware, force/tactile sensing, precision transmission, and manufacturing/test ahead of OEM and AI-model hype. |
| Scorecard script | Pass | The Sivers sample scored 55/100, `Worth tracking`, with no evidence cap and visible risk penalties. |
| Invalid score input | Pass | Out-of-range ratings now return a clean `Invalid scorecard` message instead of a traceback. |

## Issues Found And Fixed

1. `scorecard_usage.md` used a forbidden trading-adjacent phrase. Replaced it with neutral research-priority language.
2. The scorecard example originally claimed a higher priority than the script produced. Adjusted the sample inputs and text so they align.
3. `serenity_scorecard.py` used a non-ASCII separator in evidence notes that rendered poorly in Windows terminal output. Replaced it with ASCII ` - `.
4. Out-of-range score inputs produced a traceback. Added a clean `Invalid scorecard` error.

## Product Findings

What worked:

- The output contract successfully forces layer ranking, missing proof, failure conditions, and next checks.
- The CPO playbook gives enough vocabulary to avoid calling every photonics company a CPO core supplier.
- The robotics playbook pushes the answer toward actuator, sensing, and manufacturing constraints rather than OEM hype.
- The score caps are useful, but the user still needs to choose ratings carefully.

Remaining limitations:

- Deterministic evals check structure, not factual correctness.
- Real research quality still depends on the host agent's web/search/filing tools.
- The A-share response is marked as an initial pass because it does not inspect 25+ sources.
- Scorecard weights and penalties are heuristic; they should be tuned after more real examples.

## Verdict

The Skill is usable for research-priority work and thesis stress testing. It is not a fully automated stock picker. The next improvement should be stronger factual evals with saved source lists and human-graded outputs.


