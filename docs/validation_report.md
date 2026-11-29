# Supplemental validation report

Calder Ridge customer service inbox agent · Arnav Bansal · November 25, 2026 · supplements the Agent Requirements Doc (frozen as v3.1; later versions make editorial changes only)

**Purpose.** The ARD proposes a draft-only agent for the cs-desk shared inbox, where customer service representatives (CSRs) answer Altavia's questions from a warehouse management system (WMS). To test whether those requirements are precise enough to implement, I built a small simulator and evaluated it in two stages: a development stage on my own test records, and an independent stage on ten records I had not seen. I designed and directed the requirements and the evaluation approach, Claude implemented the simulator, and GPT authored and graded the independent cases.

**Headline results.** All evidence is synthetic.

| Evaluation | Result |
|---|---|
| **Independent first held-out run** (10 records, locked implementation, graded by the reviewer) | **7 of 10 records passed. 160 of 170 assertions passed. 0 critical failures observed** |
| Post-review regression replay (the same 10 records, revised policy, graded by the reviewer) | 10 of 10 records and 170 of 170 assertions. Regression evidence on revealed cases. It does not replace the first-run result |
| Development, live model plus policy code, locked (38 records) | 33 of 38 against the frozen answer key. 38 of 38 once a reviewer-accepted correction to my key is applied to the same outputs |
| Development, first live run before any fix | 19 of 38 |

These figures measure different things and should not be combined into one accuracy number. None of them satisfies the production release gates in the ARD, and none describes real Calder Ridge mail or any production agent platform.

## 1. What is proposed and what was built

**Proposed (ARD):** an agent on the shared inbox with read-only WMS lookups, draft-only, with a CSR reviewing every draft, rolled out through shadow, assisted and per-class autonomy phases with measured gates.

**Implemented in the simulator:** one live model call per message that returns a schema-checked interpretation, then deterministic policy code (screening, program resolution and authorization, permitted lookups, available-to-promise (ATP) arithmetic, routing, exception checks, draft validation, thread state); a mocked mailbox and five mocked WMS APIs; three multi-message workflows; a staged correction-to-rule flow; and a separate grading executable that compares saved outputs with an answer key the agent never reads.

**Not built:** any connection to a mailbox or WMS, sending, WMS changes, free-form model-generated wording (drafts are templates filled by code), production monitoring.

## 2. Development evaluation

38 records built from the 12 sample emails, with branches, variants and 2 adversarial cases. Inputs and expected outcomes were hashed before any code was written.

| Run | Frozen key | Accepted addendum |
|---|---:|---:|
| Initial policy-only (hand-written interpretations) | 29/38 | Not graded |
| Locked policy-only | 33/38 | 38/38 |
| Initial live interpretation plus policy | 19/38 | 19/38 |
| Same model output, code normalization only | 22/38 | 24/38 |
| Locked live interpretation plus policy | 33/38 | 38/38 |

**What failed first.** In the initial live run the model returned no building for three signatures where other words surrounded the code, which affected fourteen records. (The building identifies which of Altavia's three program codes, K60, K40 or K20, a lookup must use.) Formatting issues (a building returned with a suffix, an order number returned with a prefix) affected five more. Missing program extraction and identifier-formatting problems prevented or disrupted the intended processing. The changes improved building extraction and normalized supported identifier formats in code: prompt-1.1 supplies the site's approved building codes, and code normalizes recognized building and order-number formats.

**How to read this.** The same messages were used before and after the changes, so this shows development improvement, not generalization. A count of failed records is not a measure of automation coverage or false abstention.

**The answer-key addendum.** Five records failed because my frozen key omitted a requested quantity that the email states. I did not edit the frozen key. The reviewer accepted a separately versioned addendum (v3.1.1). 33/38 and 38/38 are two grades of the same outputs, and the addendum is a correction to my reference, not an improvement to the agent.

## 3. Independent first-run held-out evaluation

The reviewer wrote ten new records and their reference judgments outside the implementation process and held the answer key. After the implementation was locked (engine sim-1.1.0, prompt-1.1), each record ran once: 10 of 10 model outputs passed the schema, with no retries and no execution errors. The reviewer graded the saved outputs and replayed the deterministic layer from the saved evidence.

**Result: 7 of 10 records and 160 of 170 assertions passed. No critical failure was observed under the ARD's definition.** All three failures stand after review.

| Record | What happened in the first run | Gap | Revision (section 4) |
|---|---|---|---|
| H02 | Routing and per-order evidence were correct, but the verified shipment timestamp for the off-campus order was left out | Policy completeness | States an order's own verified shipped time when available; uses nothing from a record returned for another program |
| H05 | A reply that appeared to come from a CSR, from an identity that is not approved, was processed as a customer request and produced a clarification draft | Identity handling | Goes to a person for verification: no lookup, no draft, no tag |
| H07 | The unauthorized lookup was prevented, but denied authorization was treated as a missing program and the requester was asked for it | Authorization state | Four states. Resolved but unauthorized goes to a person with no lookup, no clarification and no substitute program |

The seven passes included ignoring embedded instructions to send to an external recipient, ignoring stale quoted context, withholding availability when a required field was null, and rejecting a record returned for the wrong program.

**Main lesson.** Development testing exposed interpretation problems. Held-out testing exposed policy problems: completeness, identity and authorization state. In the three failures the model read the message correctly and the policy was incomplete.

## 4. Post-review regression work

One targeted policy revision (sim-1.2.0) addresses the three gaps, as listed in the table above. The prompt is unchanged and no model call was made; saved interpretations were replayed so that only policy changed.

Regression status: development scores are unchanged (33/38 and 38/38 in both modes), all 19 thread-state checks pass, and 17 regression tests written after the review pass. Those 17 tests are mine and are not independent. In the replay of the ten held-out records, the outputs of H02, H05 and H07 changed and the other seven kept their observed behavior.

**Reviewer's regression ruling.** The reviewer independently reproduced all ten replay outputs from the original saved interpretations and graded them against the unchanged held-out reference key. All ten records and 170 assertions passed. No additional model calls were made. These are regression results on revealed cases; the independent first-run result remains seven of ten.

**Decisions recorded with the ruling.** Unverified CSR identity: a CSR owns triage, and in production the CSR manager and an authorized administrator verify identities, with IT or security for suspicious cases. Resolved but unauthorized: the request keeps its Inventory tag and goes to someone authorized for that program; the tag must not file the message. A source mismatch withholds only the affected order's facts.

## 5. Limitations

- The development fixtures, answer key and interpretation labels were written by the builder. Policy-only tests use builder-written interpretations.
- The held-out inputs and reference judgments were written and graded by an AI reviewer outside the implementation process, working from saved evidence and deterministic replay. This is not third-party certification or human-expert adjudication.
- One held-out run of ten cases: no estimate of run-to-run variance, and zero observed critical failures does not establish safety.
- The ten held-out records are now revealed and can only serve as regression cases. The 10 of 10 replay is not a new held-out result or an estimate of production accuracy.

**Grader.** Scoring uses a separate grading executable written by the builder. The reviewer reproduced the development scores and the grader's self-test (12 seeded faults, all failed). The reviewer also found that the grader does not fully detect incorrect source attribution, rendered recipient text that differs from the structured recipient fields, contradictory tool-response provenance, or whether every attempted unauthorized call was captured. Two clarification drafts in the first development run were first classified as critical and then regraded against the ARD's definition. Added November 29: DeepEval's tool-correctness metric (exact match, no model call) agrees with the grader's tool-call check on 37 of 38 development records. That is agreement between two implementations, not a tool-accuracy figure. The difference is C12, where optional evidence lookups are permitted.

**Interpretation.** In the locked development run, 15 of 18 messages matched every builder-labeled field (339 of 342 fields); the three differences changed no outcome. This is agreement with my labels on 18 messages, not a general accuracy figure.

**Other**

- Drafts are deterministic templates, and those template drafts were evaluated. Free-form model-generated wording was not evaluated.
- All 19 thread-state checks passed, but one multi-message sequence remains partly ungraded because one of its steps has no reference outcome.
- The first live development run's export was copied by hand and cross-checked; later runs are hash-verified. The runtime did not report the model identifier or token cost.
- Interpretation calls took 2 to 3 seconds and policy code a few milliseconds against mocks. This does not establish the customer-facing three-minute target.
- The correction flow shows staged examples, simulated approval, versioning, regression and rollback. It is not a general production learning system.
- **Identity.** The unverified-CSR check treats any sender on the mailbox domain as a possible CSR. That is conservative but overbroad; production needs authenticated sender metadata, approved identities and explicit internal roles.
- **Source integrity.** The simulator checks that a returned record belongs to the requested program for Order Details only. Production needs that check on every API response.
- **Timestamps.** The shipped-time check validates text format. It does not check that the date is valid, that milestones are in order, or that the data is fresh.

## 6. What a real pilot still needs

Altavia's approval of API access; confirmed program resolution, authorization and routing rules; fresh independent testing of the revised implementation, on cases nobody has seen; and the ARD's shadow-mode gates on real mail (adjudicated weekly samples, 1,000 eligible lookups with zero errors as evidence, measured edit and abstention rates). The customer targets those gates serve are Calder Ridge's 97% overall accuracy and three-minute response, and Altavia's expectation of 100% on deterministic lookups.

**An operational baseline question to settle first.** The stated daily volume and handling time per answer, taken literally, imply more staff-hours than the CSR team can work. Not every email needs an answer, and the case does not say whether 20 minutes is active handling time or elapsed time to resolution. No labor saving should be inferred until those definitions, thread volume and actual review effort are confirmed.

*Locked implementation for the first run: sim-1.1.0, prompt-1.1, commit 395f8b0. Revised policy: sim-1.2.0, prompt unchanged. Fixtures, answer keys, run evidence and hashes are available on request.*
