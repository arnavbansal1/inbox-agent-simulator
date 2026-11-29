# Evaluation, in detail

[Back to the README](../README.md)

The headline results are in the README. This page covers the failures, the methods and how to rerun them.

## What the independent run found

**The three failures from the independent first run were the most useful result.** In all three the model had read the email correctly; the gaps were in my policy.

| Case | What went wrong | What changed |
|---|---|---|
| H02 | A verified shipment timestamp was left out of the draft | The off-campus branch now states the verified shipped time |
| H05 | An unverified sender who looked like a CSR was treated as a customer | An unapproved internal-looking identity goes to a person |
| H07 | A program that was known but not authorized was treated as missing information | Resolution and authorization are now separate states |

![How the evidence is produced: frozen inputs, a separate grader, an answer key the agent never reads](img/eval_evidence.png)

The full record of failures, causes and changes is in [`CHANGES.md`](../CHANGES.md). A three-page summary is in [`docs/validation_report.md`](validation_report.md).

![The evaluation tab: each score with what it does and does not show](img/evaluation.png)

## Methods: what I used, and why

| Method | Why this one | Result |
|---|---|---|
| Expected outcomes frozen before any code | So the key cannot drift toward what the code happens to do | 38 records from 12 emails and their variants |
| Deterministic assertions on structured output | They suit exact checks: tags, tool calls, recipients and stated values | 646 assertions on the development set |
| A separate grading executable | The agent code never reads the answer key | `grader/grade.py` |
| Grader self-test | A grader that passes everything proves nothing | 12 of 12 seeded faults caught; four blind spots documented |
| Thread-state checks | Single-message scoring cannot see thread behavior: a colleague already replied, a draft was edited, a trigger fired twice | 19 of 19 checks, against synthetic mocks with in-memory state. Not a test of production mailbox concurrency |
| Independent cases after the lock | Development scores only show improvement on known cases | 7 of 10 on the first run. Now revealed, the ten serve as regression cases |
| Regression tests after the revision | A fix should not break what passed | 17 tests, 54 checks, all pass |
| DeepEval tool-correctness cross-check | A second implementation of the tool-call check, run offline with exact matching and no model call | Agrees with the grader on 37 of 38 records. The difference is one case where optional evidence lookups are permitted. This is agreement between two implementations, not a tool-accuracy figure. |

**Not used, and why.** Ragas and other retrieval metrics: there is no retrieval pipeline here, the facts come from keyed lookups. Calibrated semantic judges: not used here. They can assess relevance, completeness and clarity, even when drafts are templates, and belong in the next round next to human adjudication. Human expert adjudication: proposed for live mail, not available for this exercise.

## Run it yourself

Requirements: Node 18 or later and Python 3.9 or later. Nothing to install for the core commands.

```bash
# 1. Run the recorded live interpretations through the policy code
node harness/run.js --interp results/live-run-02/interpretations.json --mode end_to_end --out /tmp/run

# 2. Grade against the frozen key (33 of 38) and the corrected key (38 of 38)
python3 grader/grade.py --inputs inputs/cases.json --outputs /tmp/run \
    --answer-key answer_key/expected_v3.1_frozen.json --results /tmp/graded-frozen \
    --sequence-defs harness/sequences.json
python3 grader/grade.py --inputs inputs/cases.json --outputs /tmp/run \
    --answer-key answer_key/expected_v3.1.1_addendum.json --results /tmp/graded-addendum \
    --sequence-defs harness/sequences.json

# 3. Check that the grader catches seeded faults (12 of 12)
python3 grader/selftest.py results/dev-run-04/run inputs/cases.json \
    answer_key/expected_v3.1.1_addendum.json /tmp/selftest

# 4. Regression tests written after the independent run (17 of 17)
node harness/post_review_tests.js

# 5. Rebuild the demo page
node ui/build.js --policy results/dev-run-04 --live results/live-run-01-initial,results/live-run-02
```

Optional: `pip install deepeval`, then `python3 harness/deepeval_toolcheck.py <outputs.json> <expected.json> <out.json>` for the tool-call cross-check. A fresh model reading needs a hosted page with model access; this repo replays recorded readings.

## Limits

- Synthetic email, small samples. One person directed the agent, the development fixtures and the development key.
- The independent review was AI-assisted, not adjudicated by a domain expert.
- The template drafts were evaluated with deterministic checks. Comprehensive semantic quality and free-form generation were not evaluated. Returned-program validation covers Order Details only, timestamps get a format check only, and sender identity and requester entitlement are not established.
- Thread behavior is shown against synthetic mocks, not a real mailbox.
- The page runtime did not report which model answered; runs record the prompt version and time.
