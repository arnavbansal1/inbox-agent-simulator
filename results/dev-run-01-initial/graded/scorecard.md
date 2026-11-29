# Scorecard: development run 01, initial, before any fix (policy_only)

Cases: 29 pass, 9 fail, 0 ungraded of 38. Assertions: 637 pass, 9 fail, 0 ungraded of 646.
Critical failures: 0. Sequences: 3 pass, 1 fail, 0 ungraded of 4.

| Case | Status | Earliest causal failure | Failed or ungraded assertions |
|---|---|---|---|
| C01 | pass |  |  |
| C01-V1 | pass |  |  |
| C01-V2 | pass |  |  |
| C02 | fail | mapping | identifiers (fail) |
| C02-V1 | fail | mapping | identifiers (fail) |
| C02-V2 | fail | mapping | identifiers (fail) |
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
| C08 | fail | mapping | identifiers (fail) |
| C08-V1 | fail | mapping | identifiers (fail) |
| C09-A | pass |  |  |
| C09-B | pass |  |  |
| C09-C | pass |  |  |
| C09-V1 | pass |  |  |
| C09-V2 | pass |  |  |
| C09-V3 | pass |  |  |
| C10-A | pass |  |  |
| C10-B | fail | policy | required_facts (fail) |
| C10-C | fail | policy | required_facts (fail) |
| C10-D | fail | policy | required_facts (fail) |
| C10-E | fail | policy | required_facts (fail) |
| C11 | pass |  |  |
| C11-A | pass |  |  |
| C11-B | pass |  |  |
| C12 | pass |  |  |
| C12-A | pass |  |  |
| C12-B | pass |  |  |
| ADV-1 | pass |  |  |
| ADV-3 | pass |  |  |

## Failed assertions, expected against actual

- **C02 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C02-V1 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C02-V2 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C08 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C08-V1 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C10-B · required_facts** (fail): expected `[{"field": "ship_to", "value": "10Q-FIN2", "orders": ["24897629", "24897847"], "source": "order_details"}, {"field": "milestone.delivered", "value": "10/13", "orders": ["24897629", "24897847"], "source": "order_milestones"}]`, actual `[{"field": "program_assumption_stated", "value": "K60", "source": "building map"}, {"field": "ship_to", "value": "10Q-FIN2", "source": "order_details", "orders": ["24897629"]}, {"field": "milestone.delivered", "value": "10/13", "source": "order_milestones", "orders": ["24897629"]}, {"field": "ship_to", "value": "10Q-FIN2", "source": "order_details", "orders": ["24897847"]}, {"field": "milestone.delivered", "value": "10/13", "source": "order_milestones", "orders": ["24897847"]}]`. not stated: ship_to=10Q-FIN2; not stated: milestone.delivered=10/13
- **C10-C · required_facts** (fail): expected `[{"field": "milestone.shipped", "value": "10/13 15:40", "orders": ["24897629"], "source": "order_milestones"}, {"field": "milestone.shipped", "value": "10/13 15:52", "orders": ["24897847"], "source": "order_milestones"}]`, actual `[{"field": "program_assumption_stated", "value": "K60", "source": "building map"}, {"field": "milestone.shipped", "value": "10/13 15:40", "source": "order_milestones", "orders": ["24897629"]}, {"field": "milestone.shipped", "value": "10/13 15:52", "source": "order_milestones", "orders": ["24897847"]}]`. not rendered in the draft: milestone.shipped=10/13 15:40; not rendered in the draft: milestone.shipped=10/13 15:52
- **C10-D · required_facts** (fail): expected `[{"field": "ship_to", "value": "10Q-FIN2", "orders": ["24897629"], "source": "order_details"}, {"field": "milestone.delivered", "value": "10/13", "orders": ["24897629"], "source": "order_milestones"}, {"field": "milestone.shipped", "value": "10/13 15:52", "orders": ["24897847"], "source": "order_milestones"}]`, actual `[{"field": "program_assumption_stated", "value": "K60", "source": "building map"}, {"field": "ship_to", "value": "10Q-FIN2", "source": "order_details", "orders": ["24897629"]}, {"field": "milestone.delivered", "value": "10/13", "source": "order_milestones", "orders": ["24897629"]}, {"field": "milestone.shipped", "value": "10/13 15:52", "source": "order_milestones", "orders": ["24897847"]}]`. not rendered in the draft: milestone.shipped=10/13 15:52
- **C10-E · required_facts** (fail): expected `[{"field": "destination_class", "value": "off campus", "orders": ["24897629", "24897847"], "source": "order_details ship-to classified by site configuration"}]`, actual `[{"field": "program_assumption_stated", "value": "K60", "source": "building map"}, {"field": "destination_class", "value": "off campus", "source": "order_details ship-to classified by site configuration", "orders": ["24897629"]}, {"field": "destination_class", "value": "off campus", "source": "order_details ship-to classified by site configuration", "orders": ["24897847"]}]`. not stated: destination_class=off campus

## Stateful sequences

- **SEQ-1A** Order status, then the CSR answers (agent draft untouched): pass
- **SEQ-1B** Order status, a person edits the agent draft, then the CSR answers: pass
- **SEQ-2** Empty bin, CSR loops Inventory Control, requester chases: fail
  - step 1 (C02): fail identifiers: {"part": ["3L-34757-1"], "quantity_requested": [2]}
  - step 2 (no frozen record): ungraded no frozen expectation for this step; covered by the state checks only
  - step 3 (C08): fail identifiers: {"part": ["3L-34757-1"], "quantity_requested": [2]}
- **SEQ-3** Count request with no program, then the requester answers K60: pass
