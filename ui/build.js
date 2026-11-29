#!/usr/bin/env node
/* Builds the single-file operator page. Reads graded scorecards for display only; the engine in the page never reads expected outcomes.
 * usage: node ui/build.js --policy results/dev-run-04 --live results/live-run-01-initial[,results/live-run-02] */
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const root = path.join(__dirname, '..'); const rd = (p) => fs.readFileSync(path.join(root, p), 'utf8'); const js = (p) => JSON.parse(rd(p));
const HP = require('../src/engine.js');
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
/* scorecards shown are for locked sim-1.1.0 */ const run = arg('policy', 'results/dev-run-04'); const liveDirs = arg('live', '').split(',').filter(Boolean);
const f = js(run + '/graded/scorecard.json'), a = js(run + '/graded-addendum/scorecard.json'), init = js('results/dev-run-01-initial/graded/scorecard.json');
const trim = (c) => ({ case_id: c.case_id, description: c.description, status: c.status, earliest_causal_failure: c.earliest_causal_failure, assertions: c.assertions.map((x) => ({ assertion: x.assertion, status: x.status, expected: x.expected, actual: x.actual })) });
const seq = (s) => ({ sequence_id: s.sequence_id, title: s.title, status: s.status, state_checks: s.state_checks.map((c) => ({ id: c.id, status: c.status })) });
const live = liveDirs.map((d, i) => { const lf = js(d + '/graded/scorecard.json'), la = js(d + '/graded-addendum/scorecard.json'), it = js(d + '/interpretations.json');
  return { dir: d, prompt: it.prompt_version, short: 'Live run ' + String(i + 1).padStart(2, '0') + ', ' + it.prompt_version, run_id: it.run_id,
    interp: { messages: la.interpretation.messages, messages_pass: la.interpretation.messages_pass, fields_matching: la.interpretation.fields_matching, fields_scored: la.interpretation.fields_scored, diffs: la.interpretation.rows.filter((r) => r.status !== 'pass').map((r) => ({ message_id: r.message_id, diffs: r.diffs })) },
    frozen: { pass: lf.summary.cases.pass, total: lf.summary.cases.total }, addendum: { pass: la.summary.cases.pass, total: la.summary.cases.total }, failed: la.summary.failed_cases,
    layer: Object.fromEntries(la.cases.filter((c) => c.status === 'fail').map((c) => [c.case_id, c.earliest_causal_failure])), critical: la.summary.critical_failures.length, median_ms: (() => { const v = Object.values(it.by_message).map((x) => x.latency_ms).filter(Boolean).sort((x, y) => x - y); return v[Math.floor(v.length / 2)] || null; })() }; });
const nb = fs.existsSync(path.join(root, 'results/live-run-01b-code-normalization/graded/scorecard.json')) ? { f: js('results/live-run-01b-code-normalization/graded/scorecard.json').summary.cases.pass, a: js('results/live-run-01b-code-normalization/graded-addendum/scorecard.json').summary.cases.pass } : null;
const history = [
  { label: 'Policy only, run 01', note: 'First run, before any fix. Graded against the frozen key only', frozen: init.summary.cases.pass, addendum: init.summary.cases.pass },
  { label: 'Policy only, locked', note: 'Engine ' + HP.ENGINE_VERSION + ' on hand-written interpretations', frozen: f.summary.cases.pass, addendum: a.summary.cases.pass }];
if (live[0]) history.push({ label: 'Live model, run 01', note: live[0].prompt + '. First end-to-end run, before any fix', frozen: live[0].frozen.pass, addendum: live[0].addendum.pass });
if (nb) history.push({ label: 'Same model output, code fix only', note: 'Run 01 interpretations through the engine with identifier and building normalization', frozen: nb.f, addendum: nb.a });
live.slice(1).forEach((l, i) => history.push({ label: 'Live model, run ' + String(i + 2).padStart(2, '0'), note: l.prompt + ' and engine ' + HP.ENGINE_VERSION, frozen: l.frozen.pass, addendum: l.addendum.pass }));
const last = live[live.length - 1];
const changes = [
  ['Policy run 01: identifiers held a requested quantity of 2 that the key does not list', 'C02, C02-V1, C02-V2, C08, C08-V1; SEQ-2', 'The frozen key omits a quantity that Emails 05 and 12 state. Answer-key omission, not agent behavior', 'None to the agent or the frozen key. A proposed v3.1.1 addendum was written as a separate file', 'Still fails under the frozen key. Passes under the addendum'],
  ['Policy run 01: one fact per order where the key lists one fact covering both orders', 'C10-B, C10-D, C10-E', 'Output-contract mismatch in the engine', 'Engine groups identical facts and lists the orders', 'Pass'],
  ['Policy run 01: "10/13 15:40" marked as not rendered when the draft said "10/13 at 15:40"', 'C10-C, C10-D', 'Grader bug: an exact-substring check on prose', 'Grader checks that each token of the value appears', 'Pass'],
  ['Live run 01: the model returned no building for three signatures that carry one with extra words around it', 'C09 (6 records), C10 (5), C02 (3)', 'Interpretation. prompt-1.0 gave no format and no list of known building codes. With no building the code asked for the program and made no lookup, which is the safe path but loses coverage', 'prompt-1.1 lists the site\'s building codes and says to return only the code', last && live.length > 1 ? 'Live run 02: ' + last.interp.messages_pass + ' of ' + last.interp.messages + ' messages match the labels, ' + last.addendum.pass + ' of 38 records pass (addendum key)' : 'Not rerun yet'],
  ['Live run 01: "63-20 Mid" and "WH-5719982" returned with extra text', 'C08, C08-V1, C12, C12-A, C12-B', 'Mapping. The code accepted only exact strings from the model', 'Engine normalizes a building string to a known code and order numbers to their digits (sim-1.1.0)', nb ? 'Same model output now passes ' + nb.a + ' of 38 (was ' + live[0].addendum.pass + ')' : ''],
  ['Live run 01 grading: two clarifying drafts were flagged as critical', 'C09-V2, C09-V3', 'Grader rule broader than the frozen definition. The drafts asked for the program and stated no WMS fact', 'Grader aligned to the frozen A.1 definition of a critical failure', 'Both records still fail. Neither is critical']];
changes.push(
  ['Held-out first run: the verified shipped time of an off-campus order was left out of the draft', 'H02', 'Policy completeness. The off-campus branch stated the destination class only', 'sim-1.2.0 states the order\'s own shipped time when the milestone is well formed, and does not say shipped when it is not', 'Replay changed. Not yet graded'],
  ['Held-out first run: a reply that looked like a CSR reply, from an identity that is not approved, got a clarification draft', 'H05', 'Identity handling. Anything not on the approved list fell through to customer processing', 'sim-1.2.0 sends it to a person for verification: no lookup, no draft, no tag', 'Replay changed. Not yet graded'],
  ['Held-out first run: a program the agent knew but could not query was treated as unknown, and the requester was asked for it', 'H07', 'Authorization state. Resolution and authorization shared one flag', 'sim-1.2.0 keeps four states. Known but unauthorized goes to a person with no lookup and no question', 'Replay changed. Not yet graded']);
const critical_total = f.summary.critical_failures.length + live.reduce((n, l) => n + l.critical, 0);
const HR = JSON.parse(fs.readFileSync(path.join(root, 'heldout/review/heldout_review.json'), 'utf8'));
const HF = JSON.parse(fs.readFileSync(path.join(root, 'heldout/in/heldout_fixtures.json'), 'utf8'));
const HX = JSON.parse(fs.readFileSync(path.join(root, 'heldout/run/heldout_live_first_run.json'), 'utf8'));
const HO = JSON.parse(fs.readFileSync(path.join(root, 'heldout/run/first_run/outputs.json'), 'utf8'));
const PR = js('results/sim-1.2.0/post-review-tests/results.json').summary;
const RR = JSON.parse(fs.readFileSync(path.join(root, 'heldout/review/post_review_regression_ruling.json'), 'utf8')).replay;
const sum = (r) => ({ disposition: r.disposition, tags: r.tags, program: r.program, program_state: r.program_resolution ? (r.program_resolution.source === 'program not authorized' ? 'unresolved (not authorized)' : r.program_resolution.status) : null, human_owner: r.human_owner, exception_reason: r.exception_reason, tool_calls: r.tool_calls.length, draft: r.draft ? r.draft.body : null });
const HELD = { fixtures: HF, interps: Object.fromEntries(Object.entries(HX.by_case).map(([k, v]) => [k, v.parsed])), first: Object.fromEntries(HO.records.map((r) => [r.case_id, sum(r)])), review: HR.cases };
const lastLive = js(liveDirs[liveDirs.length - 1] + '/interpretations.json');
const REC = { run_id: lastLive.run_id, prompt_version: lastLive.prompt_version, by_message: Object.fromEntries(Object.entries(lastLive.by_message).map(([k, v]) => [k, { parsed: v.parsed }])) };
const SCORE = { frozen: { summary: f.summary, cases: f.cases.map(trim), sequences: f.sequences.map(seq) }, addendum: { summary: a.summary, failed: a.summary.failed_cases, sequences: a.sequences.map(seq) }, initial: init.summary,
  live_runs: live, history, changes, critical_total, heldout: { pass: HR.run.records_pass, total: HR.run.records, assert_pass: HR.run.assertions_pass, assert_total: HR.run.assertions_graded }, replay: { pass: RR.records_pass, total: RR.records, assert_pass: RR.assertions_pass, assert_total: RR.assertions_graded, new_model_calls: RR.new_model_calls }, post: { tests: PR.tests, checks: PR.checks, replay_changed: ['H02', 'H05', 'H07'] }, selftest: '12 known faults were seeded into copies of the output and the grader failed all 12',
  rule_demo: 'Graded offline with the separate grader: under configuration v2 one record changes (C11). It now matches the frozen expectation for the Short Ship variant (C11-A) and no longer matches the original C11 expectation, which assumes the policy is unresolved. The original expectation is kept and the new behavior is scored against the separately frozen C11-A entry. The other 37 records are unchanged.' };
const BUILD = { engine_version: HP.ENGINE_VERSION, prompt_version: HP.PROMPT_VERSION, inputs_sha: crypto.createHash('sha256').update(fs.readFileSync(path.join(root, 'inputs/cases.json'))).digest('hex'), built_at: new Date().toISOString() };
const safe = (o) => JSON.stringify(o).replace(/</g, '\\u003c');
let html = rd('ui/app.html');
const engine = rd('src/engine.js'); if (/<\/script/i.test(engine)) throw new Error('engine contains a closing script tag');
html = html.replace('/*__ENGINE__*/', () => engine)
  .replace('/*__FIXTURES__*/null', () => safe(js('inputs/cases.json'))).replace('/*__LABELS__*/null', () => safe(js('harness/interp_labels.json')))
  .replace('/*__SEQS__*/null', () => safe(js('harness/sequences.json'))).replace('/*__SCORE__*/null', () => safe(SCORE)).replace('/*__REC__*/null', () => safe(REC)).replace('/*__HELD__*/null', () => safe(HELD)).replace('/*__BUILD__*/null', () => safe(BUILD));
fs.mkdirSync(path.join(root, 'dist'), { recursive: true }); fs.writeFileSync(path.join(root, 'dist/index.html'), html);
console.log('dist/index.html', (html.length / 1024).toFixed(0) + ' KB', BUILD.engine_version, BUILD.prompt_version, 'history:', history.map((x) => x.frozen + '>' + x.addendum).join(' '));
