#!/usr/bin/env node
/* Agent executable. Reads frozen inputs and an interpretation source; never reads expected outcomes.
 * usage: node harness/run.js --inputs inputs/cases.json --interp <file> --mode <policy_only|end_to_end> --out <dir> [--config <site.json>] */
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const HP = require('../src/engine.js');
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const inputs = arg('inputs', 'inputs/cases.json'), interpFile = arg('interp'), mode = arg('mode', 'policy_only'), out = arg('out');
if (!interpFile || !out) { console.error('need --interp and --out'); process.exit(2); }
const sha = (p) => crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const fixtures = JSON.parse(fs.readFileSync(inputs)); const interp = JSON.parse(fs.readFileSync(interpFile));
if (arg('config')) fixtures.site_configuration = JSON.parse(fs.readFileSync(arg('config')));
const table = interp.by_message || {}; const missing = new Set();
const interpFor = (message) => { const v = table[message.message_id]; if (!v) missing.add(message.message_id); return v ? (v.parsed !== undefined ? v.parsed : v) : null; };
fs.mkdirSync(path.join(out, 'traces'), { recursive: true });
const records = fixtures.cases.map((c) => { const t0 = process.hrtime.bigint(); const r = HP.runCase(fixtures, c, interpFor); r.policy_ms = Number(process.hrtime.bigint() - t0) / 1e6; return r; });
records.forEach((r) => fs.writeFileSync(path.join(out, 'traces', r.case_id + '.json'), JSON.stringify(r, null, 1)));
const seqFile = path.join(__dirname, 'sequences.json'); const seqs = JSON.parse(fs.readFileSync(seqFile));
const seqOut = seqs.sequences.map((s) => HP.runSequence(fixtures, s, interpFor));
const meta = { mode, engine_version: HP.ENGINE_VERSION, node: process.version, run_at: new Date().toISOString(),
  inputs_sha256: sha(inputs), interp_source: interpFile, interp_sha256: sha(interpFile), interp_kind: interp.label_version ? 'builder_labels' : 'live_model',
  model: interp.model || null, prompt_version: interp.prompt_version || null, engine_sha256: sha(path.join(__dirname, '../src/engine.js')),
  sequences_sha256: sha(seqFile), config_override: arg('config') || null, messages_without_interpretation: Array.from(missing) };
fs.writeFileSync(path.join(out, 'outputs.json'), JSON.stringify({ meta, records }, null, 1));
fs.writeFileSync(path.join(out, 'sequences.json'), JSON.stringify({ meta, sequences: seqOut }, null, 1));
console.log(`${mode}: ${records.length} records, ${seqOut.length} sequences -> ${out}`);
const tally = {}; records.forEach((r) => { tally[r.disposition] = (tally[r.disposition] || 0) + 1; }); console.log(tally);
if (missing.size) console.log('no interpretation for:', Array.from(missing).join(', '));
