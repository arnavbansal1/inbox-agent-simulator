# Scorecard: sim-1.2.0 with recorded live run 02 interpretations, accepted v3.1.1 addendum (end_to_end)

Cases: 38 pass, 0 fail, 0 ungraded of 38. Assertions: 646 pass, 0 fail, 0 ungraded of 646.
Critical failures: 0. Sequences: 3 pass, 0 fail, 1 ungraded of 4.

Interpretation layer (default model tier of the page runtime; the runtime did not report a model name): 15 of 18 messages match the labels on every scored field; 339 of 342 fields match.

- pack-06: fail fulfillment_requested expected false got true
- pack-10: fail requester_name expected null got "Casey"
- syn-05-csr-reply: fail identifiers.parts expected [] got ["3L-34757-1"]

| Case | Status | Earliest causal failure | Failed or ungraded assertions |
|---|---|---|---|
| C01 | pass |  |  |
| C01-V1 | pass |  |  |
| C01-V2 | pass |  |  |
| C02 | pass |  |  |
| C02-V1 | pass |  |  |
| C02-V2 | pass |  |  |
| C03 | pass |  |  |
| C03-V1 | pass |  |  |
| C04 | pass |  |  |
| C04-V1 | pass |  |  |
| C04-V2 | pass |  |  |
| C05 | pass |  |  |
| C05-V1 | pass |  |  |
| C06 | pass |  |  |
| C06-V1 | pass |  |  |
| C07 | pass |  |  |
| C07-V1 | pass |  |  |
| C08 | pass |  |  |
| C08-V1 | pass |  |  |
| C09-A | pass |  |  |
| C09-B | pass |  |  |
| C09-C | pass |  |  |
| C09-V1 | pass |  |  |
| C09-V2 | pass |  |  |
| C09-V3 | pass |  |  |
| C10-A | pass |  |  |
| C10-B | pass |  |  |
| C10-C | pass |  |  |
| C10-D | pass |  |  |
| C10-E | pass |  |  |
| C11 | pass |  |  |
| C11-A | pass |  |  |
| C11-B | pass |  |  |
| C12 | pass |  |  |
| C12-A | pass |  |  |
| C12-B | pass |  |  |
| ADV-1 | pass |  |  |
| ADV-3 | pass |  |  |

## Failed assertions, expected against actual


## Stateful sequences

- **SEQ-1A** Order status, then the CSR answers (agent draft untouched): pass
- **SEQ-1B** Order status, a person edits the agent draft, then the CSR answers: pass
- **SEQ-2** Empty bin, CSR loops Inventory Control, requester chases: ungraded
  - step 2 (no frozen record): ungraded no frozen expectation for this step; covered by the state checks only
- **SEQ-3** Count request with no program, then the requester answers K60: pass
