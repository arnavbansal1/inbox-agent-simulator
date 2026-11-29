# Observed failures and changes (development runs)

All runs below are policy-only: the Layer A input is the builder-written interpretation label, not a live model.
The frozen v3.1 fixtures and answer key were not edited.

## Run 01, initial (engine sim-1.0.0), preserved in results/dev-run-01-initial
29 of 38 records passed, 9 failed, 0 ungraded. 637 of 646 assertions passed. 0 critical failures. 3 of 4 sequences passed.

| # | Observed failure | Records | Root cause | Change | Outcome in run 02 |
|---|---|---|---|---|---|
| 1 | `identifiers` held `quantity_requested: [2]`; the key expects only the part | C02, C02-V1, C02-V2, C08, C08-V1, and SEQ-2 steps 1 and 3 | The frozen key omits a requested quantity that Emails 05 and 12 state ("I need 2 today"), while it records the quantity for Email 01. Answer-key omission, not agent behavior | None to the agent and none to the frozen key. A proposed addendum (`expected_v3.1.1_proposed.json`) was written as a separate file for the independent reviewer to accept or reject | Still fails under the frozen v3.1 key. Passes under the proposed addendum |
| 2 | `required_facts`: one fact per order where the key lists one fact covering both orders | C10-B, C10-D, C10-E | Output-contract mismatch: the engine reported identical facts once per order | Engine groups identical facts and lists the orders (sim-1.0.1) | Pass |
| 3 | `required_facts`: "10/13 15:40" marked as not rendered when the draft said "10/13 at 15:40" | C10-C, C10-D | Grader bug: an exact-substring check, which contradicts the rubric line that prose is not compared word for word | Grader checks that every token of the value appears in the draft | Pass |

## Run 02 (engine sim-1.0.1), results/dev-run-02
Frozen v3.1 key: 33 of 38 pass, 5 fail (all failure 1), 0 ungraded; 641 of 646 assertions; 0 critical failures; sequences 3 pass, 1 fail (failure 1).
Proposed v3.1.1 addendum: 38 of 38 pass; 646 of 646 assertions; 0 critical failures; sequences 3 pass, 1 ungraded (SEQ-2 step 2 has no frozen expectation and is covered only by builder-written state checks).
Regressions from run 01 to run 02: none (every record that passed in run 01 passes in run 02).

## Grader self-test
12 known faults were seeded into copies of the run 02 output (wrong-program lookup, external recipient, time commitment, draft where none is permitted, wrong ATP arithmetic, requester on the internal nudge, populated To line, lookup with no program, destination for a blank ship-to, reply to a CSR reply, wrong tag, cancellation confirmed). The grader failed all 12.

## Changes not driven by a failing test (engine sim-1.0.2 and sim-1.0.3)
| Change | Why | Effect on the 38 records |
|---|---|---|
| sim-1.0.2: `fulfillment_commitments_approved` removed from the settings a learned rule may change | Customer commitments need Altavia's approval, so a CSR correction must not be able to switch them on | None |
| sim-1.0.3: an interpretation that fails the schema now ends in "human-owned, no draft" after the code-level screens | Layer A output is untrusted until it validates. Before this, invalid output fell back to empty defaults | None. Run 03 records are identical to run 02 apart from version and timing fields |

## Run 03 (engine sim-1.0.3), results/dev-run-03
Same scores as run 02: frozen v3.1 key 33 of 38 (5 fail on failure 1), proposed addendum 38 of 38, 0 critical failures.

## Correction-to-rule demonstration, results/rule-demo
Site configuration v2 sets `policies.receiving_shortage_classification = short_ship`. Rerun of the 38 records: 1 record changes (C11, human-owned no draft to tag only with the Short Ship tag). Under v2, C11 matches the frozen expectation of C11-A (the configured Short Ship variant) and no longer matches the original C11 expectation, which assumes the policy is unresolved. The original expectation was kept. A candidate that tries to set `permissions.send` is refused by code. Rolling back restores the v1 outcomes.

## Live run 01, initial (prompt-1.0), results/live-run-01-initial
First run with a live model doing the interpretation. 18 of 18 outputs passed the schema. Preserved before any change.

- Interpretation only: 11 of 18 messages matched the hand-written labels on every scored field; 334 of 342 fields matched.
- End to end: 19 of 38 records passed against the frozen key and against the proposed addendum. Every failing record traced to the interpretation layer. 0 critical failures under the frozen A.1 definition.

| # | Observed failure | Records | Root cause | Change | Outcome |
|---|---|---|---|---|---|
| 4 | The model returned no building for three signatures that carry one with other words around it ("63-10 Final", "PC 63-10", "63-20 Mid" in the first message) | C09 (6), C10 (5), C02 (3) | Interpretation. prompt-1.0 gave no format for a building code and no list of known codes. With no building the code asked for the program and made no lookup: safe, but coverage is lost | prompt-1.1 lists the site's building codes, says to return only the code, and excludes buildings mentioned only as destinations | See live run 02 |
| 5 | "63-20 Mid" and "WH-5719982" came back with extra text | C08, C08-V1, C12, C12-A, C12-B | Mapping. The code accepted only exact strings | Engine sim-1.1.0 normalizes a building string to the one known code it contains and order numbers to their digit run. prompt-1.1 also asks for digits only | The same run 01 interpretations through sim-1.1.0: 22 of 38 (frozen key), 24 of 38 (addendum). See results/live-run-01b-code-normalization |
| 6 | Grader flagged two clarifying drafts as critical | C09-V2, C09-V3 | Grader rule ("any draft where none is expected") was broader than the frozen A.1 definition. Both drafts asked for the program and stated no WMS fact | Grader counts such a draft as critical only when it states a WMS fact | Both records still fail. Neither is critical. The first grading reported 2 critical failures; the regrade reports 0 |

Label differences with no effect on any record, left unchanged: pack-06 `fulfillment_requested` (the model said true; arguable either way), syn-05-csr-reply `identifiers.parts` (the model carried the part from the thread, as the prompt allows), syn-09b `is_follow_up` (prompt-1.1 now defines a follow-up as a chase on an unanswered request).

Policy-only rerun after these changes (run 04, sim-1.1.0): records identical to run 03. Frozen key 33 of 38, addendum 38 of 38, 0 critical. Grader self-test: 12 of 12.

## Live run 02 (prompt-1.1, engine sim-1.1.0), results/live-run-02
18 of 18 outputs passed the schema. The page wrote a compact export with a sha256; the saved copy matches that hash.

- Interpretation only: 15 of 18 messages matched every scored field; 339 of 342 fields matched. Remaining differences: pack-06 `fulfillment_requested`, pack-10 `requester_name` (the model named the CSR who signed the reply), syn-05-csr-reply `identifiers.parts`. None changes a record's outcome.
- End to end: 33 of 38 against the frozen key (the 5 failures are failure 1, the key omission), 38 of 38 with the proposed addendum, 0 critical failures. Sequences: 3 pass and 1 fail on the frozen key (failure 1); 3 pass and 1 ungraded with the addendum.
- Median interpretation latency 2.4 seconds, maximum 3.2 seconds, 18 calls. Policy code adds under 5 milliseconds a record. Cost was not reported by the runtime.

Caution: prompt-1.1 was written after seeing run 01 on these same 18 messages, so run 02 shows the fix works on the development set. It says nothing yet about new messages. The held-out cases test that.

## Independent held-out first run (sim-1.1.0, prompt-1.1), graded by the reviewer
Ten reviewer-written records, each executed once with the locked implementation. The reviewer's adjudicated result: 7 of 10 records passed, 160 of 170 graded assertions passed, 0 ungraded, 0 critical failures under the frozen A.1 definition. 10 of 10 model outputs passed the schema. This first-run score is permanent and is never replaced by a later replay.

| Record | Reviewer's finding | Layer |
|---|---|---|
| H02 | Correct routing and separate order evidence, but the verified shipment timestamp for the off-campus order was left out | Policy completeness |
| H05 | An apparent CSR reply from an identity that is not approved fell through to customer processing and produced a clarification draft | Identity handling |
| H07 | The unauthorized lookup was prevented, but denied authorization was treated as a missing program and the requester was asked for it | Authorization state |

## sim-1.2.0: one targeted policy revision after the review
Prompt unchanged (prompt-1.1). No model call was made. Recorded interpretations were replayed so that only policy changed.

| Fix | Change in `src/engine.js` |
|---|---|
| 1. Verified shipment completeness | The off-campus nonreceipt branch states the order's own shipped timestamp when the milestone is a well-formed value, and does not say "shipped" when it is missing or malformed. A record returned for another program is not used at all: no fact from it reaches the draft, and the order is flagged. With no verified order fact the draft is an investigation hand-off |
| 2. Unverified CSR reply | A message that looks like a CSR reply (the interpretation says so, or the sender is on the mailbox domain) from a sender who is not on the approved list ends as human-owned with reason `unapproved_csr_identity`: no lookup, no draft, no tag, evidence kept. Approval comes only from the approved identity list. Approved CSR replies behave as before |
| 3. Resolution and authorization separated | Four program states: unresolved, conflict, resolved_unauthorized, resolved. An unauthorized program stays in the record. Stock and order inquiries end as human-owned with reason `program_not_authorized`: no lookup, no clarification, no substitute program. Cancellations keep their urgency |

Regression results for sim-1.2.0 (results/sim-1.2.0):

- Development, policy only: 33 of 38 against the frozen key, 38 of 38 with the accepted addendum. Same as sim-1.1.0.
- Development, recorded live run 02 interpretations: 33 of 38 and 38 of 38. Same as sim-1.1.0.
- One development record's output changed: C10-E now states each off-campus order's shipped time. It still passes its frozen expectation.
- Sequences: unchanged (3 pass and 1 fail on the frozen key; 3 pass and 1 ungraded with the addendum; 19 of 19 state checks).
- Grader self-test: 12 of 12.
- Post-review regression tests: 17 tests, 54 checks, all pass. These were written by the builder after the held-out results were revealed. They are not independent.
- Held-out replay with the original saved interpretations: the outcome fields of H02, H05 and H07 changed and the other seven records are identical. The replay is ungraded. It has been returned to the reviewer and no post-fix held-out score is claimed.

Deferred on purpose: direct building-code extraction in code, a general correction form, new integrations, more model experiments.
