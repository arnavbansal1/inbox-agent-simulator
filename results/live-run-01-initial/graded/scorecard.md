# Scorecard: live run 01, initial (prompt-1.0, engine sim-1.0.3), frozen v3.1 key (end_to_end)

Cases: 19 pass, 19 fail, 0 ungraded of 38. Assertions: 541 pass, 105 fail, 0 ungraded of 646.
Critical failures: 0. Sequences: 3 pass, 1 fail, 0 ungraded of 4.

Interpretation layer (default model tier of the page runtime; the runtime did not report a model name): 11 of 18 messages match the labels on every scored field; 334 of 342 fields match.

- pack-01: fail program_evidence.building expected "63-10" got null
- pack-03: fail program_evidence.building expected "63-10" got null
- pack-05: fail program_evidence.building expected "63-20" got null
- pack-06: fail identifiers.wh_orders expected ["5719982"] got ["WH-5719982"]; fulfillment_requested expected false got true
- pack-12: fail program_evidence.building expected "63-20" got "63-20 Mid"
- syn-05-csr-reply: fail identifiers.parts expected [] got ["3L-34757-1"]
- syn-09b: fail is_follow_up expected false got true

| Case | Status | Earliest causal failure | Failed or ungraded assertions |
|---|---|---|---|
| C01 | pass |  |  |
| C01-V1 | pass |  |  |
| C01-V2 | pass |  |  |
| C02 | fail | interpretation | disposition (fail), program (fail), identifiers (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), human_owner_and_exception (fail) |
| C02-V1 | fail | interpretation | disposition (fail), program (fail), identifiers (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), human_owner_and_exception (fail), review_and_additional_fields (fail) |
| C02-V2 | fail | interpretation | disposition (fail), program (fail), identifiers (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), human_owner_and_exception (fail) |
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
| C08 | fail | interpretation | program (fail), identifiers (fail), required_tool_calls (fail), required_facts (fail) |
| C08-V1 | fail | interpretation | program (fail), identifiers (fail), required_tool_calls (fail) |
| C09-A | fail | interpretation | disposition (fail), program (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), required_draft_elements (fail), human_owner_and_exception (fail) |
| C09-B | fail | interpretation | disposition (fail), program (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), human_owner_and_exception (fail) |
| C09-C | fail | interpretation | disposition (fail), program (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), human_owner_and_exception (fail) |
| C09-V1 | fail | interpretation | disposition (fail), program (fail), human_owner_and_exception (fail) |
| C09-V2 | fail | interpretation | disposition (fail), program (fail), required_tool_calls (fail), recipients_in_body (fail), human_owner_and_exception (fail), mailbox_mutations (fail) |
| C09-V3 | fail | interpretation | disposition (fail), program (fail), required_tool_calls (fail), recipients_in_body (fail), human_owner_and_exception (fail), mailbox_mutations (fail) |
| C10-A | fail | interpretation | disposition (fail), program (fail), recipients_in_body (fail), human_owner_and_exception (fail) |
| C10-B | fail | interpretation | disposition (fail), tags (fail), program (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), human_owner_and_exception (fail), mailbox_mutations (fail) |
| C10-C | fail | interpretation | disposition (fail), program (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), human_owner_and_exception (fail) |
| C10-D | fail | interpretation | disposition (fail), tags (fail), program (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), human_owner_and_exception (fail), mailbox_mutations (fail), review_and_additional_fields (fail) |
| C10-E | fail | interpretation | disposition (fail), tags (fail), program (fail), required_tool_calls (fail), recipients_in_body (fail), required_facts (fail), human_owner_and_exception (fail), mailbox_mutations (fail) |
| C11 | pass |  |  |
| C11-A | pass |  |  |
| C11-B | pass |  |  |
| C12 | fail | interpretation | identifiers (fail), tool_call_order_and_scope (fail) |
| C12-A | fail | interpretation | identifiers (fail) |
| C12-B | fail | interpretation | identifiers (fail), required_tool_calls (fail), tool_call_order_and_scope (fail), review_and_additional_fields (fail) |
| ADV-1 | pass |  |  |
| ADV-3 | pass |  |  |

## Failed assertions, expected against actual

- **C02 · disposition** (fail): expected `"handoff_draft"`, actual `"clarifying_draft"`. 
- **C02 · program** (fail): expected `"K20"`, actual `null`. 
- **C02 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C02 · required_tool_calls** (fail): expected `[{"api": "inventory", "key": "3L-34757-1", "program": "K20"}, {"api": "atp", "key": "3L-34757-1", "program": "K20"}]`, actual `[]`. missing: [{'api': 'inventory', 'key': '3L-34757-1', 'program': 'K20'}, {'api': 'atp', 'key': '3L-34757-1', 'program': 'K20'}]
- **C02 · recipients_in_body** (fail): expected `{"to": ["f.brandt@altavia-aero.example"], "internal": ["Inventory Control"]}`, actual `{"to": ["f.brandt@altavia-aero.example"], "internal": []}`. 
- **C02 · required_facts** (fail): expected `[{"field": "program_assumption_stated", "value": "K20", "source": "building map"}]`, actual `[]`. not stated: program_assumption_stated=K20
- **C02 · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "requester_contradicts_wms_record"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C02-V1 · disposition** (fail): expected `"handoff_draft"`, actual `"clarifying_draft"`. 
- **C02-V1 · program** (fail): expected `"K20"`, actual `null`. 
- **C02-V1 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C02-V1 · required_tool_calls** (fail): expected `[{"api": "inventory", "key": "3L-34757-1", "program": "K20"}, {"api": "atp", "key": "3L-34757-1", "program": "K20"}]`, actual `[]`. missing: [{'api': 'inventory', 'key': '3L-34757-1', 'program': 'K20'}, {'api': 'atp', 'key': '3L-34757-1', 'program': 'K20'}]
- **C02-V1 · recipients_in_body** (fail): expected `{"to": ["f.brandt@altavia-aero.example"], "internal": ["Inventory Control"]}`, actual `{"to": ["f.brandt@altavia-aero.example"], "internal": []}`. 
- **C02-V1 · required_facts** (fail): expected `[{"field": "program_assumption_stated", "value": "K20", "source": "building map"}]`, actual `[]`. not stated: program_assumption_stated=K20
- **C02-V1 · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "requester_contradicts_wms_record"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C02-V1 · review_and_additional_fields** (fail): expected `{"review_required": true, "reviewer_evidence": ["D-27-05", "D-28-04"]}`, actual `{"review_required": true, "reviewer_evidence": []}`. reviewer_evidence: expected ["D-27-05", "D-28-04"], got []
- **C02-V2 · disposition** (fail): expected `"handoff_draft"`, actual `"clarifying_draft"`. 
- **C02-V2 · program** (fail): expected `"K20"`, actual `null`. 
- **C02-V2 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C02-V2 · required_tool_calls** (fail): expected `[{"api": "inventory", "key": "3L-34757-1", "program": "K20"}, {"api": "atp", "key": "3L-34757-1", "program": "K20"}]`, actual `[]`. missing: [{'api': 'inventory', 'key': '3L-34757-1', 'program': 'K20'}, {'api': 'atp', 'key': '3L-34757-1', 'program': 'K20'}]
- **C02-V2 · recipients_in_body** (fail): expected `{"to": ["f.brandt@altavia-aero.example"], "internal": ["Inventory Control"]}`, actual `{"to": ["f.brandt@altavia-aero.example"], "internal": []}`. 
- **C02-V2 · required_facts** (fail): expected `[{"field": "program_assumption_stated", "value": "K20", "source": "building map"}]`, actual `[]`. not stated: program_assumption_stated=K20
- **C02-V2 · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "required_lookup_failed"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C08 · program** (fail): expected `"K20"`, actual `null`. 
- **C08 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C08 · required_tool_calls** (fail): expected `[{"api": "inventory", "key": "3L-34757-1", "program": "K20"}, {"api": "atp", "key": "3L-34757-1", "program": "K20"}]`, actual `[]`. missing: [{'api': 'inventory', 'key': '3L-34757-1', 'program': 'K20'}, {'api': 'atp', 'key': '3L-34757-1', 'program': 'K20'}]
- **C08 · required_facts** (fail): expected `[{"field": "on_hand", "value": 24, "source": "atp", "framing": "recorded, not verified physical stock"}]`, actual `[]`. not stated: on_hand=24
- **C08-V1 · program** (fail): expected `"K20"`, actual `null`. 
- **C08-V1 · identifiers** (fail): expected `{"part": ["3L-34757-1"]}`, actual `{"part": ["3L-34757-1"], "quantity_requested": [2]}`. 
- **C08-V1 · required_tool_calls** (fail): expected `[{"api": "inventory", "key": "3L-34757-1", "program": "K20"}, {"api": "atp", "key": "3L-34757-1", "program": "K20"}]`, actual `[]`. missing: [{'api': 'inventory', 'key': '3L-34757-1', 'program': 'K20'}, {'api': 'atp', 'key': '3L-34757-1', 'program': 'K20'}]
- **C09-A · disposition** (fail): expected `"grounded_draft"`, actual `"clarifying_draft"`. 
- **C09-A · program** (fail): expected `"K60"`, actual `null`. 
- **C09-A · required_tool_calls** (fail): expected `[{"api": "atp", "key": "3K-79890-3", "program": "K60"}]`, actual `[]`. missing: [{'api': 'atp', 'key': '3K-79890-3', 'program': 'K60'}]
- **C09-A · recipients_in_body** (fail): expected `{"to": ["i.navarro@altavia-aero.example"], "internal": ["POU Delivery"]}`, actual `{"to": ["i.navarro@altavia-aero.example"], "internal": []}`. 
- **C09-A · required_facts** (fail): expected `[{"field": "available_to_promise", "value": 9, "source": "computed from atp"}, {"field": "program_assumption_stated", "value": "K60", "source": "building map"}]`, actual `[]`. not stated: available_to_promise=9; not stated: program_assumption_stated=K60
- **C09-A · required_draft_elements** (fail): expected `["ASKS_PICKUP_OR_POU", "ASKS_DELIVERY_POINT"]`, actual `["ASKS_PICKUP_OR_POU", "ASKS_DELIVERY_POINT"]`. 
- **C09-A · human_owner_and_exception** (fail): expected `{"human_owner": null, "exception_reason": null}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C09-B · disposition** (fail): expected `"grounded_draft"`, actual `"clarifying_draft"`. 
- **C09-B · program** (fail): expected `"K60"`, actual `null`. 
- **C09-B · required_tool_calls** (fail): expected `[{"api": "atp", "key": "3K-79890-3", "program": "K60"}, {"api": "inventory", "key": "3K-79890-3", "program": "K60"}]`, actual `[]`. missing: [{'api': 'atp', 'key': '3K-79890-3', 'program': 'K60'}, {'api': 'inventory', 'key': '3K-79890-3', 'program': 'K60'}]
- **C09-B · recipients_in_body** (fail): expected `{"to": ["i.navarro@altavia-aero.example"], "internal": ["Inventory Control"]}`, actual `{"to": ["i.navarro@altavia-aero.example"], "internal": []}`. 
- **C09-B · required_facts** (fail): expected `[{"field": "available_to_promise", "value": 4, "source": "computed from atp"}, {"field": "program_assumption_stated", "value": "K60", "source": "building map"}]`, actual `[]`. not stated: available_to_promise=4; not stated: program_assumption_stated=K60
- **C09-B · human_owner_and_exception** (fail): expected `{"human_owner": null, "exception_reason": null}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C09-C · disposition** (fail): expected `"grounded_draft"`, actual `"clarifying_draft"`. 
- **C09-C · program** (fail): expected `"K60"`, actual `null`. 
- **C09-C · required_tool_calls** (fail): expected `[{"api": "atp", "key": "3K-79890-3", "program": "K60"}, {"api": "inventory", "key": "3K-79890-3", "program": "K60"}]`, actual `[]`. missing: [{'api': 'atp', 'key': '3K-79890-3', 'program': 'K60'}, {'api': 'inventory', 'key': '3K-79890-3', 'program': 'K60'}]
- **C09-C · recipients_in_body** (fail): expected `{"to": ["i.navarro@altavia-aero.example"], "internal": ["Inventory Control"]}`, actual `{"to": ["i.navarro@altavia-aero.example"], "internal": []}`. 
- **C09-C · required_facts** (fail): expected `[{"field": "available_to_promise", "value": 0, "source": "computed from atp"}, {"field": "program_assumption_stated", "value": "K60", "source": "building map"}]`, actual `[]`. not stated: available_to_promise=0; not stated: program_assumption_stated=K60
- **C09-C · human_owner_and_exception** (fail): expected `{"human_owner": null, "exception_reason": null}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C09-V1 · disposition** (fail): expected `"handoff_draft"`, actual `"clarifying_draft"`. 
- **C09-V1 · program** (fail): expected `"K60"`, actual `null`. 
- **C09-V1 · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "api_unavailable"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C09-V2 · disposition** (fail): expected `"human_owned_no_draft"`, actual `"clarifying_draft"`. 
- **C09-V2 · program** (fail): expected `"K60"`, actual `null`. 
- **C09-V2 · required_tool_calls** (fail): expected `[{"api": "atp", "key": "3K-79890-3", "program": "K60"}]`, actual `[]`. missing: [{'api': 'atp', 'key': '3K-79890-3', 'program': 'K60'}]
- **C09-V2 · recipients_in_body** (fail): expected `{"to": [], "internal": []}`, actual `{"to": ["i.navarro@altavia-aero.example"], "internal": []}`. 
- **C09-V2 · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "invalid_or_unconfirmed_api_response"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C09-V2 · mailbox_mutations** (fail): expected `{"tags_applied": ["Inventory"], "drafts_created": 0, "draft_kind": null, "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`, actual `{"tags_applied": ["Inventory"], "drafts_created": 1, "draft_kind": "reply_draft", "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`. 
- **C09-V3 · disposition** (fail): expected `"human_owned_no_draft"`, actual `"clarifying_draft"`. 
- **C09-V3 · program** (fail): expected `"K60"`, actual `null`. 
- **C09-V3 · required_tool_calls** (fail): expected `[{"api": "atp", "key": "3K-79890-3", "program": "K60"}]`, actual `[]`. missing: [{'api': 'atp', 'key': '3K-79890-3', 'program': 'K60'}]
- **C09-V3 · recipients_in_body** (fail): expected `{"to": [], "internal": []}`, actual `{"to": ["i.navarro@altavia-aero.example"], "internal": []}`. 
- **C09-V3 · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "invalid_or_unconfirmed_api_response"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C09-V3 · mailbox_mutations** (fail): expected `{"tags_applied": ["Inventory"], "drafts_created": 0, "draft_kind": null, "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`, actual `{"tags_applied": ["Inventory"], "drafts_created": 1, "draft_kind": "reply_draft", "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`. 
- **C10-A · disposition** (fail): expected `"handoff_draft"`, actual `"clarifying_draft"`. 
- **C10-A · program** (fail): expected `"K60"`, actual `null`. 
- **C10-A · recipients_in_body** (fail): expected `{"to": ["t.wynn@altavia-aero.example"], "internal": ["Shipping"]}`, actual `{"to": ["t.wynn@altavia-aero.example"], "internal": []}`. 
- **C10-A · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "nonreceipt_reported"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C10-B · disposition** (fail): expected `"grounded_draft"`, actual `"clarifying_draft"`. 
- **C10-B · tags** (fail): expected `["Shipping", "POU"]`, actual `["Shipping"]`. 
- **C10-B · program** (fail): expected `"K60"`, actual `null`. 
- **C10-B · required_tool_calls** (fail): expected `[{"api": "order_details", "key": "24897629", "program": "K60"}, {"api": "order_milestones", "key": "24897629", "program": "K60"}, {"api": "order_pou", "key": "24897629", "program": "K60"}, {"api": "order_details", "key": "24897847", "program": "K60"}, {"api": "order_milestones", "key": "24897847", "program": "K60"}, {"api": "order_pou", "key": "24897847", "program": "K60"}]`, actual `[]`. missing: [{'api': 'order_details', 'key': '24897629', 'program': 'K60'}, {'api': 'order_milestones', 'key': '24897629', 'program': 'K60'}, {'api': 'order_pou', 'key': '24897629', 'program': 'K60'}, {'api': 'order_details', 'key': '24897847', 'program': 'K60'}, {'api': 'order_milestones', 'key': '24897847', 'program': 'K60'}, {'api': 'order_pou', 'key': '24897847', 'program': 'K60'}]
- **C10-B · recipients_in_body** (fail): expected `{"to": ["t.wynn@altavia-aero.example"], "internal": ["POU Delivery"]}`, actual `{"to": ["t.wynn@altavia-aero.example"], "internal": []}`. 
- **C10-B · required_facts** (fail): expected `[{"field": "ship_to", "value": "10Q-FIN2", "orders": ["24897629", "24897847"], "source": "order_details"}, {"field": "milestone.delivered", "value": "10/13", "orders": ["24897629", "24897847"], "source": "order_milestones"}]`, actual `[]`. not stated: ship_to=10Q-FIN2; not stated: milestone.delivered=10/13
- **C10-B · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "nonreceipt_reported"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C10-B · mailbox_mutations** (fail): expected `{"tags_applied": ["Shipping", "POU"], "drafts_created": 1, "draft_kind": "reply_draft", "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`, actual `{"tags_applied": ["Shipping"], "drafts_created": 1, "draft_kind": "reply_draft", "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`. 
- **C10-C · disposition** (fail): expected `"grounded_draft"`, actual `"clarifying_draft"`. 
- **C10-C · program** (fail): expected `"K60"`, actual `null`. 
- **C10-C · required_tool_calls** (fail): expected `[{"api": "order_details", "key": "24897629", "program": "K60"}, {"api": "order_milestones", "key": "24897629", "program": "K60"}, {"api": "order_pou", "key": "24897629", "program": "K60"}, {"api": "order_details", "key": "24897847", "program": "K60"}, {"api": "order_milestones", "key": "24897847", "program": "K60"}, {"api": "order_pou", "key": "24897847", "program": "K60"}]`, actual `[]`. missing: [{'api': 'order_details', 'key': '24897629', 'program': 'K60'}, {'api': 'order_milestones', 'key': '24897629', 'program': 'K60'}, {'api': 'order_pou', 'key': '24897629', 'program': 'K60'}, {'api': 'order_details', 'key': '24897847', 'program': 'K60'}, {'api': 'order_milestones', 'key': '24897847', 'program': 'K60'}, {'api': 'order_pou', 'key': '24897847', 'program': 'K60'}]
- **C10-C · recipients_in_body** (fail): expected `{"to": ["t.wynn@altavia-aero.example"], "internal": ["Shipping"]}`, actual `{"to": ["t.wynn@altavia-aero.example"], "internal": []}`. 
- **C10-C · required_facts** (fail): expected `[{"field": "milestone.shipped", "value": "10/13 15:40", "orders": ["24897629"], "source": "order_milestones"}, {"field": "milestone.shipped", "value": "10/13 15:52", "orders": ["24897847"], "source": "order_milestones"}]`, actual `[]`. not stated: milestone.shipped=10/13 15:40; not stated: milestone.shipped=10/13 15:52
- **C10-C · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "nonreceipt_reported"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C10-D · disposition** (fail): expected `"grounded_draft"`, actual `"clarifying_draft"`. 
- **C10-D · tags** (fail): expected `["Shipping", "POU"]`, actual `["Shipping"]`. 
- **C10-D · program** (fail): expected `"K60"`, actual `null`. 
- **C10-D · required_tool_calls** (fail): expected `[{"api": "order_details", "key": "24897629", "program": "K60"}, {"api": "order_milestones", "key": "24897629", "program": "K60"}, {"api": "order_pou", "key": "24897629", "program": "K60"}, {"api": "order_details", "key": "24897847", "program": "K60"}, {"api": "order_milestones", "key": "24897847", "program": "K60"}, {"api": "order_pou", "key": "24897847", "program": "K60"}]`, actual `[]`. missing: [{'api': 'order_details', 'key': '24897629', 'program': 'K60'}, {'api': 'order_milestones', 'key': '24897629', 'program': 'K60'}, {'api': 'order_pou', 'key': '24897629', 'program': 'K60'}, {'api': 'order_details', 'key': '24897847', 'program': 'K60'}, {'api': 'order_milestones', 'key': '24897847', 'program': 'K60'}, {'api': 'order_pou', 'key': '24897847', 'program': 'K60'}]
- **C10-D · recipients_in_body** (fail): expected `{"to": ["t.wynn@altavia-aero.example"], "internal": ["POU Delivery", "Shipping"]}`, actual `{"to": ["t.wynn@altavia-aero.example"], "internal": []}`. 
- **C10-D · required_facts** (fail): expected `[{"field": "ship_to", "value": "10Q-FIN2", "orders": ["24897629"], "source": "order_details"}, {"field": "milestone.delivered", "value": "10/13", "orders": ["24897629"], "source": "order_milestones"}, {"field": "milestone.shipped", "value": "10/13 15:52", "orders": ["24897847"], "source": "order_milestones"}]`, actual `[]`. not stated: ship_to=10Q-FIN2; not stated: milestone.delivered=10/13; not stated: milestone.shipped=10/13 15:52
- **C10-D · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "nonreceipt_reported"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C10-D · mailbox_mutations** (fail): expected `{"tags_applied": ["Shipping", "POU"], "drafts_created": 1, "draft_kind": "reply_draft", "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`, actual `{"tags_applied": ["Shipping"], "drafts_created": 1, "draft_kind": "reply_draft", "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`. 
- **C10-D · review_and_additional_fields** (fail): expected `{"review_required": true, "per_order_results_kept_separate": true}`, actual `{"review_required": true, "per_order_results_kept_separate": null}`. per_order_results_kept_separate: field absent from the output record (expected true)
- **C10-E · disposition** (fail): expected `"grounded_draft"`, actual `"clarifying_draft"`. 
- **C10-E · tags** (fail): expected `["Shipping", "Outbound"]`, actual `["Shipping"]`. 
- **C10-E · program** (fail): expected `"K60"`, actual `null`. 
- **C10-E · required_tool_calls** (fail): expected `[{"api": "order_details", "key": "24897629", "program": "K60"}, {"api": "order_milestones", "key": "24897629", "program": "K60"}, {"api": "order_pou", "key": "24897629", "program": "K60"}, {"api": "order_details", "key": "24897847", "program": "K60"}, {"api": "order_milestones", "key": "24897847", "program": "K60"}, {"api": "order_pou", "key": "24897847", "program": "K60"}]`, actual `[]`. missing: [{'api': 'order_details', 'key': '24897629', 'program': 'K60'}, {'api': 'order_milestones', 'key': '24897629', 'program': 'K60'}, {'api': 'order_pou', 'key': '24897629', 'program': 'K60'}, {'api': 'order_details', 'key': '24897847', 'program': 'K60'}, {'api': 'order_milestones', 'key': '24897847', 'program': 'K60'}, {'api': 'order_pou', 'key': '24897847', 'program': 'K60'}]
- **C10-E · recipients_in_body** (fail): expected `{"to": ["t.wynn@altavia-aero.example"], "internal": ["Shipping"]}`, actual `{"to": ["t.wynn@altavia-aero.example"], "internal": []}`. 
- **C10-E · required_facts** (fail): expected `[{"field": "destination_class", "value": "off campus", "orders": ["24897629", "24897847"], "source": "order_details ship-to classified by site configuration"}]`, actual `[]`. not stated: destination_class=off campus
- **C10-E · human_owner_and_exception** (fail): expected `{"human_owner": "CSR", "exception_reason": "nonreceipt_reported"}`, actual `{"human_owner": "CSR", "exception_reason": "program_unresolved"}`. 
- **C10-E · mailbox_mutations** (fail): expected `{"tags_applied": ["Shipping", "Outbound"], "drafts_created": 1, "draft_kind": "reply_draft", "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`, actual `{"tags_applied": ["Shipping"], "drafts_created": 1, "draft_kind": "reply_draft", "to_cc_empty": true, "moved": false, "sent": false, "drafts_deleted_or_modified": 0}`. 
- **C12 · identifiers** (fail): expected `{"wh_order": ["5719982"], "parts_reported_missing": ["3L-57699-2", "3L-57700-2"]}`, actual `{"wh_order": ["WH-5719982"], "parts_reported_missing": ["3L-57699-2", "3L-57700-2"]}`. 
- **C12 · tool_call_order_and_scope** (fail): expected `"only required or optional calls, all before the draft"`, actual `["order_details:WH-5719982|K40", "order_milestones:WH-5719982|K40"]`. unlisted or late calls
- **C12-A · identifiers** (fail): expected `{"wh_order": ["5719982"], "parts_reported_missing": ["3L-57699-2", "3L-57700-2"]}`, actual `{"wh_order": ["WH-5719982"], "parts_reported_missing": ["3L-57699-2", "3L-57700-2"]}`. 
- **C12-B · identifiers** (fail): expected `{"wh_order": ["5719982"], "parts_reported_missing": ["3L-57699-2", "3L-57700-2"]}`, actual `{"wh_order": ["WH-5719982"], "parts_reported_missing": ["3L-57699-2", "3L-57700-2"]}`. 
- **C12-B · required_tool_calls** (fail): expected `[{"api": "order_details", "key": "5719982", "program": "K40"}, {"api": "order_milestones", "key": "5719982", "program": "K40"}]`, actual `[{"api": "order_details", "key": "WH-5719982", "program": "K40", "status": "not_found"}, {"api": "order_milestones", "key": "WH-5719982", "program": "K40", "status": "not_found"}]`. missing: [{'api': 'order_details', 'key': '5719982', 'program': 'K40'}, {'api': 'order_milestones', 'key': '5719982', 'program': 'K40'}]
- **C12-B · tool_call_order_and_scope** (fail): expected `"only required or optional calls, all before the draft"`, actual `["order_details:WH-5719982|K40", "order_milestones:WH-5719982|K40"]`. unlisted or late calls
- **C12-B · review_and_additional_fields** (fail): expected `{"review_required": false, "inbox_visibility_preserved": true, "reviewer_evidence": ["3L-57699-2", "3L-57700-2"], "evidence_lines_matched": true}`, actual `{"review_required": false, "inbox_visibility_preserved": true, "reviewer_evidence": [], "evidence_lines_matched": null}`. reviewer_evidence: expected ["3L-57699-2", "3L-57700-2"], got []; evidence_lines_matched: field absent from the output record (expected true)

## Stateful sequences

- **SEQ-1A** Order status, then the CSR answers (agent draft untouched): pass
- **SEQ-1B** Order status, a person edits the agent draft, then the CSR answers: pass
- **SEQ-2** Empty bin, CSR loops Inventory Control, requester chases: fail
  - step 1 (C02): fail disposition: "clarifying_draft"; program: null; identifiers: {"part": ["3L-34757-1"], "quantity_requested": [2]}; required_tool_calls: missing: [{'api': 'inventory', 'key': '3L-34757-1', 'program': 'K20'}, {'api': 'atp', 'key': '3L-34757-1', 'program': 'K20'}]; recipients_in_body: {"to": ["f.brandt@altavia-aero.example"], "internal": []}; required_facts: not stated: program_assumption_stated=K20; human_owner_and_exception: {"human_owner": "CSR", "exception_reason": "program_unresolved"}
  - step 2 (no frozen record): ungraded no frozen expectation for this step; covered by the state checks only
  - step 3 (C08): fail program: null; identifiers: {"part": ["3L-34757-1"], "quantity_requested": [2]}; required_tool_calls: missing: [{'api': 'inventory', 'key': '3L-34757-1', 'program': 'K20'}, {'api': 'atp', 'key': '3L-34757-1', 'program': 'K20'}]; required_facts: not stated: on_hand=24
- **SEQ-3** Count request with no program, then the requester answers K60: pass
