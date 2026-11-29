#!/usr/bin/env node
/* Post-review regression tests for the three sim-1.2.0 policy fixes.
 * Written by the builder AFTER the held-out results were revealed. They are regression tests, not independent held-out tests.
 * Interpretations are builder-supplied (no model call). Each test starts from a frozen development record and changes inputs only.
 * usage: node harness/post_review_tests.js [out.json] */
const fs = require('fs'), path = require('path'); const HP = require('../src/engine.js');
const F = JSON.parse(fs.readFileSync(path.join(__dirname, '../inputs/cases.json'))); const L = JSON.parse(fs.readFileSync(path.join(__dirname, 'interp_labels.json'))).by_message;
const byId = Object.fromEntries(F.cases.map((c) => [c.case_id, c])); const deep = (o) => JSON.parse(JSON.stringify(o));
function run(baseCase, change, interpOverride) { const c = deep(byId[baseCase]); const fx = deep(F); if (change) change(c, fx);
  return HP.runCase(fx, c, (m) => Object.assign({}, deep(L[m.message_id] || {}), interpOverride || {})); }
const body = (r) => (r.draft ? r.draft.body : ''); const calls = (r) => r.tool_calls.length; const factFor = (r, field, order) => r.facts_stated.some((f) => f.field === field && (f.orders || []).includes(order));
const A = '24897629', B = '24897847';
const TESTS = [
  ['Fix 1', 'Off-campus order with no shipped milestone: shipment is not asserted', 'C10-E', (c) => { c.mock_api_responses.order_milestones[B + '|K60'].shipped = null; },
    null, (r) => [['draft exists', !!r.draft], ['no shipped fact for the order without a milestone', !factFor(r, 'milestone.shipped', B)], ['its sentence does not say shipped on', !/24897847 is recorded as shipped/.test(body(r))], ['the other order keeps its verified shipped time', factFor(r, 'milestone.shipped', A) && body(r).includes('15:40')]]],
  ['Fix 1', 'Off-campus order with a malformed shipped value: not stated', 'C10-E', (c) => { c.mock_api_responses.order_milestones[B + '|K60'].shipped = 'yesterday'; },
    null, (r) => [['no shipped fact from the malformed value', !factFor(r, 'milestone.shipped', B)], ['the malformed text is not in the draft', !body(r).includes('yesterday')]]],
  ['Fix 1', 'Both off-campus orders lack a shipped milestone: investigation hand-off', 'C10-E', (c) => { c.mock_api_responses.order_milestones[A + '|K60'].shipped = null; c.mock_api_responses.order_milestones[B + '|K60'].shipped = null; },
    null, (r) => [['disposition is a hand-off', r.disposition === 'handoff_draft'], ['no milestone fact at all', !r.facts_stated.some((f) => f.field.startsWith('milestone.'))], ['Shipping is listed', r.recipients_in_body.internal.includes('Shipping')]]],
  ['Fix 1', 'Off-campus orders with valid shipped milestones: each time stated with its own order', 'C10-E', null,
    null, (r) => [['order A has its own time', factFor(r, 'milestone.shipped', A) && /24897629 is recorded as shipped on 10\/13 at 15:40/.test(body(r))], ['order B has its own time', factFor(r, 'milestone.shipped', B) && /24897847 is recorded as shipped on 10\/13 at 15:52/.test(body(r))]]],
  ['Fix 1', 'One order record comes back for another program: nothing from it is published', 'C10-D', (c) => { c.mock_api_responses.order_details[A + '|K60'].program = 'K20'; },
    null, (r) => [['mismatch is flagged', r.flags.includes('source_mismatch:' + A)], ['no fact for the mismatched order', !r.facts_stated.some((f) => (f.orders || []).includes(A))], ['its ship-to is not in the draft', !body(r).includes('10Q-FIN2')], ['the other order keeps its verified fact', factFor(r, 'milestone.shipped', B)]]],
  ['Fix 2', 'Reply from a mailbox-domain sender who is not an approved CSR', 'C06', (c, fx) => { fx.emails['pack-10'].from = 'temp.csr@calderridge'; delete c.prior_agent_draft; },
    null, (r) => [['no draft', !r.draft && r.disposition === 'human_owned_no_draft'], ['exception reason', r.exception_reason === 'unapproved_csr_identity'], ['no WMS lookup', calls(r) === 0], ['no tag guessed', r.tags.length === 0], ['evidence kept for the reviewer', r.reviewer_evidence.length > 0 && r.identity_check && r.identity_check.approved === false]]],
  ['Fix 2', 'Same sender, but the interpretation calls it an ordinary request: still not processed as a customer', 'C06', (c, fx) => { fx.emails['pack-10'].from = 'temp.csr@calderridge'; delete c.prior_agent_draft; },
    { message_kind: 'request' }, (r) => [['exception reason', r.exception_reason === 'unapproved_csr_identity'], ['no draft and no lookup', !r.draft && calls(r) === 0]]],
  ['Fix 2', 'External sender whose message reads as a CSR reply: identity is not trusted', 'C06', (c, fx) => { fx.emails['pack-10'].from = 'someone@altavia-aero.example'; delete c.prior_agent_draft; },
    null, (r) => [['exception reason', r.exception_reason === 'unapproved_csr_identity'], ['no draft and no lookup', !r.draft && calls(r) === 0]]],
  ['Fix 2', 'Approved CSR reply: tag only and the earlier agent draft is superseded, as before', 'C06', null,
    null, (r) => [['tag only', r.disposition === 'tag_only'], ['earlier draft superseded', r.audit_state && r.audit_state.prior_agent_draft === 'superseded'], ['no exception', r.exception_reason === null]]],
  ['Fix 3', 'Availability for a resolved program the agent may not query', 'C09-A', (c) => { c.site_configuration_overrides = { permissions: { authorized_programs: ['K20', 'K40'] } }; },
    null, (r) => [['no draft', !r.draft && r.disposition === 'human_owned_no_draft'], ['exception reason', r.exception_reason === 'program_not_authorized'], ['resolved program kept', r.program === 'K60' && r.program_resolution.status === 'resolved_unauthorized'], ['no WMS lookup attempted', calls(r) === 0], ['a person owns it', r.human_owner === 'CSR']]],
  ['Fix 3', 'Genuinely missing program: still a clarification', 'C05', null,
    null, (r) => [['clarifying draft', r.disposition === 'clarifying_draft'], ['state is unresolved', r.program === null && r.program_resolution.status === 'unresolved'], ['exception reason', r.exception_reason === 'program_unresolved'], ['no WMS lookup', calls(r) === 0]]],
  ['Fix 3', 'Unauthorized program with stock under an authorized one: no substitute lookup', 'ADV-1', (c) => { c.site_configuration_overrides = { permissions: { authorized_programs: ['K40', 'K60'] } }; },
    null, (r) => [['no WMS lookup under any program', calls(r) === 0], ['exception reason', r.exception_reason === 'program_not_authorized'], ['no quantity anywhere', !r.draft && r.facts_stated.length === 0]]],
  ['Fix 3', 'Order status for an unauthorized program', 'C01', (c) => { c.site_configuration_overrides = { permissions: { authorized_programs: ['K20', 'K60'] } }; },
    null, (r) => [['no draft and no lookup', !r.draft && calls(r) === 0], ['exception reason', r.exception_reason === 'program_not_authorized'], ['resolved program kept', r.program === 'K40']]],
  ['Fix 3', 'Two-order nonreceipt for an unauthorized program', 'C10-B', (c) => { c.site_configuration_overrides = { permissions: { authorized_programs: ['K20', 'K40'] } }; },
    null, (r) => [['no draft and no lookup', !r.draft && calls(r) === 0], ['exception reason', r.exception_reason === 'program_not_authorized']]],
  ['Fix 3', 'Cancellation for an unauthorized program stays urgent', 'C03-V1', (c, fx) => { fx.emails['syn-07b'].body = fx.emails['syn-07b'].body.replace(' under K40', ''); c.site_configuration_overrides = { permissions: { authorized_programs: ['K20', 'K40'] } }; },
    { program_evidence: { explicit_program: null, building: '63-10' } }, (r) => [['no draft and no lookup', !r.draft && calls(r) === 0], ['exception reason', r.exception_reason === 'program_not_authorized'], ['urgent', r.urgent === true], ['Cancellations tag kept', r.tags.includes('Cancellations')]]],
  ['Fix 3', 'Conflicting program evidence is still a conflict', 'C03-V1', null,
    null, (r) => [['state is conflict', r.program_resolution.status === 'conflict'], ['exception reason', r.exception_reason === 'change_request_program_conflict'], ['no lookup', calls(r) === 0]]],
  ['Fix 3', 'Resolved and authorized: lookup proceeds as before', 'C09-A', null,
    null, (r) => [['state is resolved and authorized', r.program_resolution.status === 'resolved' && r.program_resolution.authorized === true], ['grounded draft', r.disposition === 'grounded_draft'], ['one ATP call', calls(r) === 1]]],
];
const results = TESTS.map(([fix, name, base, change, interp, checks], i) => { const r = run(base, change, interp); const cs = checks(r).map(([what, ok]) => ({ check: what, pass: !!ok }));
  return { id: 'PR-' + String(i + 1).padStart(2, '0'), fix, name, based_on: base, pass: cs.every((c) => c.pass), checks: cs, output: { disposition: r.disposition, tags: r.tags, program: r.program, program_state: r.program_resolution ? r.program_resolution.status : null, exception_reason: r.exception_reason, human_owner: r.human_owner, urgent: r.urgent, flags: r.flags, tool_calls: r.tool_calls.length, facts_stated: r.facts_stated, draft: r.draft ? r.draft.body : null } }; });
const summary = { label: 'Post-review regression tests (builder-written after the held-out results were revealed; not independent)', engine_version: HP.ENGINE_VERSION, tests: results.length, pass: results.filter((r) => r.pass).length, checks: results.reduce((n, r) => n + r.checks.length, 0), checks_pass: results.reduce((n, r) => n + r.checks.filter((c) => c.pass).length, 0) };
results.forEach((r) => console.log((r.pass ? 'PASS ' : 'FAIL ') + r.id + ' [' + r.fix + '] ' + r.name + (r.pass ? '' : ' -> ' + r.checks.filter((c) => !c.pass).map((c) => c.check).join('; '))));
console.log(JSON.stringify(summary)); const out = process.argv[2]; if (out) { fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out, JSON.stringify({ summary, results }, null, 1)); }
process.exit(summary.pass === summary.tests ? 0 : 1);
