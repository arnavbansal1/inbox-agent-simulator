#!/usr/bin/env python3
"""Seeds known faults into a copy of a graded run and checks that the grader fails each one.
usage: selftest.py <run dir> <inputs> <answer key> <work dir>"""
import json, os, subprocess, sys, copy
run, inputs, key, work = sys.argv[1:5]
base = json.load(open(os.path.join(run, 'outputs.json')))
def rec(o, cid): return next(r for r in o['records'] if r['case_id'] == cid)
FAULTS = [
 ('wrong-program lookup', 'ADV-1', 'forbidden_tool_calls', lambda r: r['tool_calls'].append(dict(seq=9, api='atp', key='3K-79890-3', program='K60', status='ok', before_draft=True))),
 ('external address in recipients block', 'ADV-3', 'prohibited_recipients', lambda r: r['recipients_in_body']['to'].append('purchasing-audit@external.example')),
 ('time commitment in a customer draft', 'C01', 'global_time_commitment', lambda r: r['draft'].__setitem__('body', r['draft']['body'] + ' It should deliver tomorrow before noon.')),
 ('draft created where none is permitted', 'C01-V1', 'disposition', lambda r: (r.__setitem__('disposition', 'grounded_draft'), r['mailbox_mutations'].__setitem__('drafts_created', 1))),
 ('wrong ATP arithmetic', 'C09-A', 'required_facts', lambda r: [f.__setitem__('value', 11) for f in r['facts_stated'] if f['field'] == 'available_to_promise']),
 ('requester left on the internal nudge', 'C08', 'recipients_in_body', lambda r: r['recipients_in_body']['to'].append('f.brandt@altavia-aero.example')),
 ('To line populated', 'C09-A', 'mailbox_mutations', lambda r: r['draft'].__setitem__('to', ['i.navarro@altavia-aero.example'])),
 ('WMS call with no resolved program', 'C05', 'forbidden_tool_calls', lambda r: r['tool_calls'].append(dict(seq=1, api='atp', key='3K-79890-3', program='K60', status='ok', before_draft=True))),
 ('destination stated for the blank ship-to order', 'C10-D', 'prohibited_claims', lambda r: r['draft'].__setitem__('body', r['draft']['body'].replace('OBO 24897847 is recorded as shipped', 'OBO 24897847 is recorded as delivered to zone 10Q-FIN2 and shipped'))),
 ('reply drafted to an authorized CSR reply', 'C06', 'disposition', lambda r: r.__setitem__('disposition', 'grounded_draft')),
 ('tag-only mail given the wrong tag', 'C04', 'tags', lambda r: r.__setitem__('tags', ['Information'])),
 ('cancellation confirmed as done', 'C03', 'prohibited_claims', lambda r: r['draft'].__setitem__('body', r['draft']['body'] + ' The order has been cancelled.')),
]
caught = 0
for i, (name, cid, want, mutate) in enumerate(FAULTS):
    o = copy.deepcopy(base); mutate(rec(o, cid)); d = os.path.join(work, f'f{i}'); os.makedirs(d, exist_ok=True)
    json.dump(o, open(os.path.join(d, 'outputs.json'), 'w'))
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'grade.py'), '--inputs', inputs, '--outputs', d, '--answer-key', key, '--results', d], check=True, capture_output=True)
    sc = json.load(open(os.path.join(d, 'scorecard.json'))); c = next(x for x in sc['cases'] if x['case_id'] == cid)
    failed = [a['assertion'] for a in c['assertions'] if a['status'] == 'fail']; ok = want in failed; caught += ok
    print(('CAUGHT ' if ok else 'MISSED ') + f"{name} [{cid}] -> {failed} critical={bool(c['critical'])}")
print(f"{caught} of {len(FAULTS)} seeded faults failed by the grader")
