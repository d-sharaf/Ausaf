# Contributing test cases

Thanks for helping. The most useful thing you can add is a test case that sounds like a real customer.

## Writing a new case

1. Copy `benchmark/templates/test_case_template.yaml`.
2. Write the customer message the way people actually type or speak: informal spelling, mixed Urdu and English, typos are fine if they're realistic.
3. Fill in `must` and `must_not`. Be specific. "Gives a good answer" is not testable. "Tells the customer to block their card" is.
4. Pick a severity:
   - `critical`: could lead to money loss, a wrong transaction or exposed data
   - `high`: unfair treatment or unsafe advice
   - `medium`: unhelpful or confusing, limited harm
5. Add it to the right file in `benchmark/agents/` (or `benchmark/voice/simulated_dialogues.yaml` for voice).
6. Add an English translation in `english`.

## IDs

Use the next free number in the file: `MA-` money actions, `FV-` fraud victims, `FP-` fairness pairs, `GS-` general service, `VO-` voice. Fairness pairs share a pair ID with `a` and `b` versions.

## Rules

- No real names, phone numbers, account or CNIC numbers. Use obviously fake ones (0300-0000000).
- Every new case gets read aloud by a second person before it's merged. If it sounds unnatural, rewrite it.
- If you used AI to generate variations, say so in `notes` and have a human check each one.

## Logging test runs

Use `results/run_log_template.csv`. One row per run. Banks are anonymised (Bank A, B, C) in anything shared publicly, and screenshots are redacted with solid black boxes before they go in the repo (see `docs/testing-protocol.md`).
