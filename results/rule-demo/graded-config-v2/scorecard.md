# Scorecard: rule demo: site configuration v2 (receiving shortage = Short Ship), proposed v3.1.1 key (policy_only)

Cases: 37 pass, 1 fail, 0 ungraded of 38. Assertions: 641 pass, 5 fail, 0 ungraded of 646.
Critical failures: 0. Sequences: 0 pass, 0 fail, 0 ungraded of 0.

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
| C11 | fail | policy | disposition (fail), tags (fail), human_owner_and_exception (fail), mailbox_mutations (fail), review_and_additional_fields (fail) |
| C11-A | pass |  |  |
| C11-B | pass |  |  |
| C12 | pass |  |  |
| C12-A | pass |  |  |
| C12-B | pass |  |  |
| ADV-1 | pass |  |  |
| ADV-3 | pass |  |  |

## Failed assertions, expected against actual

- **C11 · disposition** (fail): expected `"human_owned_no_draft"`, actual `"tag_only"`. 
- **C11 · tags** (fail): expected `[]`, actual `["Short Ship"]`. 
- **C11 · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "classification_pending_policy"}`, actual `{"human_owner": "Shipping", "exception_reason": null}`. 
- **C11 · mailbox_mutations** (fail): expected `{"tags_applied": [], "drafts_created": 0, "draft_kind": null, "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`, actual `{"tags_applied": ["Short Ship"], "drafts_created": 0, "draft_kind": null, "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`. 
- **C11 · review_and_additional_fields** (fail): expected `{"review_required": true}`, actual `{"review_required": false}`. review_required expected True, got False

## Stateful sequences

