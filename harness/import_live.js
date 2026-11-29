#!/usr/bin/env node
/* Turns stored live-interpretation documents (one JSON object per line, as exported from the page's database)
 * into the interpretation file the harness reads. Raw model text is kept unchanged.
 * usage: node harness/import_live.js <docs.jsonl> <run_id> <out.json> */
const fs = require('fs'); const [, , src, runId, out] = process.argv;
const docs = fs.readFileSync(src, 'utf8').split('\n').filter((l) => l.trim().startsWith('{')).map((l) => JSON.parse(l)).map((d) => d.data || d).filter((d) => d.run_id === runId && d.message_id);
const by = {}; docs.forEach((d) => { by[d.message_id] = { raw: d.raw, parsed: d.schema_ok ? d.parsed : null, schema_ok: d.schema_ok, errors: d.errors, latency_ms: d.latency_ms, at: d.at }; });
const first = docs[0] || {};
fs.writeFileSync(out, JSON.stringify({ run_id: runId, source: 'live model via the published simulator page', model: first.model_applied || 'default model tier of the page (not reported by the runtime)', prompt_version: first.prompt_version, engine_version_in_page: first.engine_version, by_message: by }, null, 1));
console.log(Object.keys(by).length + ' interpretations -> ' + out);
