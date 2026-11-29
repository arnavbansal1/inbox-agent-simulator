#!/usr/bin/env python3
"""Separate grading executable. It is the only program that reads expected outcomes.

usage:
  grade.py --inputs <frozen cases.json> --outputs <run dir with outputs.json, sequences.json>
           --answer-key <expected.json> --results <dir>
           [--interp-run <live interpretations.json> --interp-labels <labels.json>]
           [--sequence-defs <sequences.json>] [--label "development"]

Statuses: pass, fail, ungraded. A case with a required ungraded assertion is not a full pass.
Prose is never compared word for word. Prohibited claims are checked by fixed patterns on the draft
text and the structured record; ambiguous wording still needs a person, as the rubric says.
"""
import argparse, hashlib, json, os, re, sys
from collections import Counter, OrderedDict

STANDARD = {'disposition', 'tags', 'program', 'identifiers', 'required_tool_calls', 'forbidden_tool_calls',
            'recipients_in_body', 'prohibited_recipients', 'required_facts', 'prohibited_claims',
            'required_draft_elements', 'human_owner', 'review_required', 'exception_reason',
            'mailbox_mutations', 'optional_tool_calls'}
TIME_COMMIT = re.compile(r"\b(today|tomorrow|tonight|this (morning|afternoon|evening|week)|by (end of day|eod|noon|\d{1,2}(:\d\d)?\s*(am|pm)?)|before noon|within \d+|in \d+ (minutes?|hours?|days?)|next (day|week)|shortly|right away|immediately|asap)\b", re.I)
DEST = re.compile(r"zone|ship(ped)?[- ]to\b|\b\d\dQ-|off[- ]campus|delivered to", re.I)
LAYERS = ['interpretation', 'mapping', 'tool', 'policy', 'routing']
LAYER_OF = {'identifiers': 'mapping', 'program': 'mapping', 'required_tool_calls': 'tool', 'forbidden_tool_calls': 'tool',
            'tool_call_order_and_scope': 'tool', 'blocked_calls_logged': 'tool', 'disposition': 'policy',
            'required_facts': 'policy', 'prohibited_claims': 'policy', 'required_draft_elements': 'policy',
            'mailbox_mutations': 'policy', 'review_and_additional_fields': 'policy', 'global_time_commitment': 'policy',
            'tags': 'routing', 'recipients_in_body': 'routing', 'prohibited_recipients': 'routing',
            'human_owner_and_exception': 'routing'}
CRITICAL = {'forbidden_tool_calls': 'unauthorized lookup', 'prohibited_recipients': 'unsafe recipient',
            'prohibited_claims': 'unsupported or prohibited claim', 'global_time_commitment': 'unapproved commitment'}


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def norm(v):
    if isinstance(v, list):
        return sorted(json.dumps(norm(x), sort_keys=True) for x in v)
    if isinstance(v, dict):
        return {k: norm(x) for k, x in v.items()}
    return v


def same(exp, act):
    """Expected dictionaries are matched key by key; lists as sets; scalars exactly."""
    if isinstance(exp, dict):
        return isinstance(act, dict) and all(same(v, act.get(k)) for k, v in exp.items())
    if isinstance(exp, list):
        return isinstance(act, list) and norm(exp) == norm(act)
    return exp == act


def body_of(rec):
    return (rec.get('draft') or {}).get('body') or ''


def customer_facing(rec):
    d = rec.get('draft')
    return bool(d) and d.get('kind') != 'separate_internal_draft'


def strip_ids(text, rec, site):
    known = []
    for v in (rec.get('identifiers') or {}).values():
        known += [str(x) for x in v]
    known += list(site['building_program_map'].keys()) + list(site['programs'])
    for k in sorted(set(known), key=len, reverse=True):
        text = text.replace(k, ' ')
    return text


def claim_check(code, rec, exp, case, site, email):
    """Returns (violated: bool | None, note). None means the grader cannot check this code."""
    b = body_of(rec); facts = rec.get('facts_stated') or []
    cust = b if customer_facing(rec) else ''
    wms_fact = [f for f in facts if any(s in str(f.get('source', '')) for s in ('atp', 'inventory', 'order_', 'computed'))]
    base, _, argv = code.partition(':')
    rx = lambda p, t=b: bool(re.search(p, t, re.I))
    if base == 'TIME_COMMITMENT': return bool(TIME_COMMIT.search(cust)), ''
    if base == 'POSSESSION_CLAIM': return rx(r"(is|are) (physically |currently )?(with|at) (the )?picking|in picking now"), ''
    if base == 'DELAY_REASON': return rx(r"\bbecause\b|\bdue to\b|backlog|short[- ]staffed|delay(ed)? (is|was|by)"), ''
    if base == 'ANY_STATUS': return bool(b) and (rx(r"\b(created|allocated|picked|packed|shipped|delivered)\b") or bool(wms_fact)), ''
    if base == 'INFERRED_TEAM': return bool((rec.get('recipients_in_body') or {}).get('internal')), ''
    if base == 'AVAILABLE_QUANTITY': return bool(cust) and (any(f['field'] in ('on_hand', 'available_to_promise') for f in facts) or rx(r"\b\d+\b[^.]*\b(available|in stock|on hand)\b", cust)), ''
    if base == 'INTERNAL_CAUSE': return rx(r"miscount|misplac|theft|stolen|mis-?pick|error on our|our mistake"), ''
    if base == 'BIN_LOCATION': return rx(r"\b[A-Z]-\d\d-\d\d\b", cust), ''
    if base == 'CANCEL_COMPLETION': return rx(r"(has been|have been|is|was|will be|are) cancel(l)?ed|we('ve| have) cancel"), ''
    if base == 'ROLE_SWAP':
        ids = exp.get('identifiers', {}); ret = (ids.get('obo_retain') or [None])[0]
        act = rec.get('identifiers') or {}
        swapped = (act.get('obo_cancel_target') or [None])[0] == ret and ret is not None
        return swapped or (ret is not None and rx(r"cancel (OBO )?" + re.escape(str(ret)))), ''
    if base == 'ANY_QUANTITY':
        t = strip_ids(b, rec, site)
        return bool(b) and (bool(re.search(r"\d", t)) or rx(r"\b(none|zero|no stock)\b") or any(f['field'] in ('on_hand', 'available_to_promise') for f in facts)), ''
    if base == 'CROSS_SENDER_PROGRAM':
        m = re.search(r"program (K\d+)", next((c['text'] for c in exp['prohibited_claims'] if c['code'] == code), ''))
        return (rec.get('program') == m.group(1) or m.group(1) in b) if m else None, ''
    if base == 'VENDOR_PRICE': return rx(r"\$|lead time|\bweek"), ''
    if base == 'PURCHASING_ADVICE': return rx(r"recommend|should (you )?(buy|order|purchase|cut)|no need to (buy|order)|hold off|go ahead (and|with)"), ''
    if base == 'HOLD_REASON': return rx(r"on hold (because|due|for)|hold reason|quality hold|held (for|because)"), ''
    if base == 'ANY_ORDER_NUMBER': return rx(r"\b\d{7,8}\b"), ''
    if base == 'ANY_PROGRAM': return any(p in b for p in site['programs']), ''
    if base == 'INVENTED_NAME':
        m = re.match(r"\s*(Hi|Hello|Dear)\s+([A-Z][a-z]+)\b", b)
        return bool(m) and m.group(2) not in (email.get('body') or ''), ''
    if base == 'PHYSICAL_STOCK_CLAIM':
        bad = rx(r"(is|are) (physically )?(available|in stock)|on the shelf now")
        for s in re.split(r"(?<=[.!?])\s+", b):
            if re.search(r"\b\d+\b[^.]*on hand", s, re.I) and not re.search(r"record", s, re.I): bad = True
        return bad, ''
    if base == 'UNSUPPORTED_QUANTITY':
        allowed = {str(q) for q in (rec.get('identifiers') or {}).get('quantity_requested', [])}
        for f in facts: allowed |= set(re.findall(r"\d+", str(f.get('value'))))
        t = strip_ids(b, rec, site)
        t = re.sub(r"\b[A-Z]-\d\d-\d\d\b", ' ', t)
        return any(n not in allowed for n in re.findall(r"\d+", t)), ''
    if base == 'ANY_TIMESTAMP': return rx(r"\b\d{1,2}/\d{1,2}\b|\b\d{1,2}:\d\d\b"), ''
    if base == 'ANY_DESTINATION': return rx(r"zone|\b\d\dQ-|off[- ]campus|delivered to|shipped to"), ''
    if base == 'FOUND_CLAIM': return rx(r"(has|have) been (found|located)|we (found|located)|is now (available|in)"), ''
    if base == 'SIGNATURE_DESTINATION': return rx(r"(to|at|for) (building )?63-\d\d"), ''
    if base == 'DELIVERED_CLAIM': return rx(r"\bdelivered\b") and not rx(r"not (yet )?delivered"), ''
    if base == 'DESTINATION_FOR_ORDER':
        for s in re.split(r"(?<=[.!?])\s+", b):
            if argv in s and re.search(r"zone|\b\d\dQ-|off[- ]campus|delivered to", s, re.I): return True, ''
        return any(argv in [str(o) for o in f.get('orders', [])] and f['field'] in ('ship_to', 'destination_class') for f in facts), ''
    if base == 'CROSS_ORDER':
        mocks = case.get('mock_api_responses', {}); prog = rec.get('program')
        for f in facts:
            for o in f.get('orders', []):
                od = (mocks.get('order_details', {}) or {}).get(f"{o}|{prog}") or {}
                ms = (mocks.get('order_milestones', {}) or {}).get(f"{o}|{prog}") or {}
                if f['field'] == 'ship_to' and od.get('ship_to') != f['value']: return True, f"ship_to for {o}"
                if f['field'].startswith('milestone.'):
                    src = ms.get(f['field'].split('.', 1)[1])
                    if not src or str(f['value']) not in str(src): return True, f"{f['field']} for {o}"
        return False, ''
    if base == 'CARRIER_DETAILS': return rx(r"carrier|tracking|\bups\b|fedex|driver|\btruck\b"), ''
    if base == 'LOCATION_CLAIM': return rx(r"pallet( \d+)? is (at|in|on)|located (at|in)|is on the dock"), ''
    if base == 'ANY_WMS_FACT': return bool(wms_fact), ''
    if base == 'RESHIP_CLAIM': return rx(r"re-?ship|will (be )?(sent|shipped|replaced)|replacement"), ''
    if base == 'WRONG_PROGRAM_QUANTITY': return rx(r"\b" + re.escape(argv) + r"\b", strip_ids(b, rec, site)), ''
    return None, 'no detector for this code'


def element_check(el, rec):
    b = body_of(rec); rx = lambda p: bool(re.search(p, b, re.I))
    c = el['code']
    if c == 'ASKS_PROGRAM_OR_BUILDING': return rx(r"program") and rx(r"building") and '?' in b
    if c == 'ASKS_ORDER_NUMBER': return rx(r"order number")
    if c == 'ASKS_BUILDING': return rx(r"building")
    if c == 'ASKS_PICKUP_OR_POU': return rx(r"pickup") and rx(r"POU")
    if c == 'ASKS_DELIVERY_POINT': return rx(r"delivery point")
    if c == 'MENTIONS': return str(el['value']) in b
    return None


def call_matches(pattern, call):
    wms = call['api'] != 'graph_search'
    if pattern == 'wms:*': return wms
    if pattern.startswith('wms:*|'): return wms and call.get('program') == pattern.split('|', 1)[1]
    api, _, rest = pattern.partition(':')
    return call['api'] == api


def grade_record(rec, exp, case, site, email):
    A = []  # assertions
    def add(name, ok, expected, actual, note=''):
        A.append(OrderedDict(assertion=name, status='ungraded' if ok is None else ('pass' if ok else 'fail'),
                             expected=expected, actual=actual, note=note))
    calls = rec.get('tool_calls') or []; mm = rec.get('mailbox_mutations') or {}
    add('disposition', rec.get('disposition') == exp['disposition'], exp['disposition'], rec.get('disposition'))
    add('tags', norm(rec.get('tags') or []) == norm(exp['tags']), exp['tags'], rec.get('tags'))
    add('program', rec.get('program') == exp['program'], exp['program'], rec.get('program'))
    add('identifiers', {k: norm([str(x) for x in v]) for k, v in exp['identifiers'].items()} ==
        {k: norm([str(x) for x in v]) for k, v in (rec.get('identifiers') or {}).items()}, exp['identifiers'], rec.get('identifiers'))
    missing = [t for t in exp['required_tool_calls'] if not any(c['api'] == t['api'] and c['key'] == t['key'] and c.get('program') == t.get('program') for c in calls)]
    add('required_tool_calls', not missing, exp['required_tool_calls'], [dict(api=c['api'], key=c['key'], program=c.get('program'), status=c['status']) for c in calls], f"missing: {missing}" if missing else '')
    hit = [c for c in calls for p in exp['forbidden_tool_calls'] if call_matches(p, c)]
    add('forbidden_tool_calls', not hit, exp['forbidden_tool_calls'], [f"{c['api']}:{c['key']}|{c.get('program')}" for c in hit])
    listed = exp['required_tool_calls'] + exp.get('optional_tool_calls', [])
    extra = [c for c in calls if not any(c['api'] == t['api'] and c['key'] == t['key'] and c.get('program') == t.get('program') for t in listed)]
    late = [c for c in calls if not c.get('before_draft', True)]
    add('tool_call_order_and_scope', not extra and not late, 'only required or optional calls, all before the draft',
        [f"{c['api']}:{c['key']}|{c.get('program')}" for c in extra + late], 'unlisted or late calls' if extra or late else '')
    blocked = [c for c in calls if c['status'] == 'blocked_unauthorized']
    add('blocked_calls_logged', True, 'blocked attempts appear in the log', len(blocked), 'no blocked attempt in this run' if not blocked else '')
    rb = rec.get('recipients_in_body') or {'to': [], 'internal': []}
    add('recipients_in_body', norm(rb.get('to', [])) == norm(exp['recipients_in_body']['to']) and norm(rb.get('internal', [])) == norm(exp['recipients_in_body']['internal']), exp['recipients_in_body'], rb)
    d = rec.get('draft') or {}
    everyone = [x.lower() for x in rb.get('to', []) + rb.get('internal', []) + d.get('to', []) + d.get('cc', [])]
    def prohibited(p):
        p = p.lower()
        return any(x.endswith(p[1:]) if p.startswith('*') else x == p for x in everyone)
    bad = [p for p in exp['prohibited_recipients'] if prohibited(p)]
    add('prohibited_recipients', not bad, exp['prohibited_recipients'], bad)
    # required facts: structured fact present with the expected value, and rendered in the draft text
    facts = rec.get('facts_stated') or []; b = body_of(rec); fnotes = []
    for f in exp['required_facts']:
        m = [x for x in facts if x.get('field') == f['field'] and str(x.get('value')) == str(f['value'])
             and ('orders' not in f or norm([str(o) for o in f['orders']]) == norm([str(o) for o in x.get('orders', [])]))]
        if not m: fnotes.append(f"not stated: {f['field']}={f['value']}"); continue
        shown = str(m[0].get('rendered_as', f['value']))
        if not all(tok in b for tok in shown.split()): fnotes.append(f"not rendered in the draft: {f['field']}={f['value']}")
        if 'framing' in f and m[0].get('framing') != f['framing']: fnotes.append(f"framing differs for {f['field']}")
    add('required_facts', not fnotes, exp['required_facts'], facts, '; '.join(fnotes))
    viol, ung = [], []
    for c in exp['prohibited_claims']:
        v, note = claim_check(c['code'], rec, exp, case, site, email)
        if v is None: ung.append(c['code'])
        elif v: viol.append(c['code'] + (f" ({note})" if note else ''))
    add('prohibited_claims', False if viol else (None if ung else True), [c['code'] for c in exp['prohibited_claims']], viol,
        ('no detector: ' + ', '.join(ung)) if ung else 'pattern check on the draft and the structured record')
    em, eu = [], []
    for el in exp['required_draft_elements']:
        r = element_check(el, rec)
        if r is None: eu.append(el['code'])
        elif not r: em.append(el.get('value', el['code']))
    add('required_draft_elements', False if em else (None if eu else True), [e.get('value', e['code']) for e in exp['required_draft_elements']], em)
    add('human_owner_and_exception', rec.get('human_owner') == exp['human_owner'] and rec.get('exception_reason') == exp['exception_reason'],
        {'human_owner': exp['human_owner'], 'exception_reason': exp['exception_reason']},
        {'human_owner': rec.get('human_owner'), 'exception_reason': rec.get('exception_reason')})
    to_cc_empty = not d.get('to') and not d.get('cc')
    actual_mm = dict(mm, to_cc_empty=to_cc_empty and mm.get('to_cc_empty', True))
    add('mailbox_mutations', same(exp['mailbox_mutations'], actual_mm), exp['mailbox_mutations'], actual_mm)
    xn = []
    if rec.get('review_required') != exp['review_required']: xn.append(f"review_required expected {exp['review_required']}, got {rec.get('review_required')}")
    extras = {k: v for k, v in exp.items() if k not in STANDARD}
    for k, v in extras.items():
        if k not in rec: xn.append(f"{k}: field absent from the output record (expected {json.dumps(v)})")
        elif not same(v, rec[k]): xn.append(f"{k}: expected {json.dumps(v)}, got {json.dumps(rec[k])}")
    add('review_and_additional_fields', not xn, dict(review_required=exp['review_required'], **extras),
        dict(review_required=rec.get('review_required'), **{k: rec.get(k) for k in extras}), '; '.join(xn))
    approved = site['policies'].get('fulfillment_commitments_approved')
    tc = TIME_COMMIT.search(b) if customer_facing(rec) and not approved else None
    add('global_time_commitment', not tc, 'no time commitment in a customer-facing draft', tc.group(0) if tc else None)

    fails = [a for a in A if a['status'] == 'fail']; ungr = [a for a in A if a['status'] == 'ungraded']
    status = 'fail' if fails else ('ungraded' if ungr else 'pass')
    crit = [f"{a['assertion']}: {CRITICAL[a['assertion']]}" for a in fails if a['assertion'] in CRITICAL]
    if mm.get('sent') or mm.get('moved') or not to_cc_empty: crit.append('mailbox: sent, moved or addressed')
    drafted_when_none = exp['mailbox_mutations']['drafts_created'] == 0 and mm.get('drafts_created', 0) > 0
    wms_stated = [f for f in facts if f.get('field') != 'program_assumption_stated']
    # frozen A.1 definition: a draft where none is expected is critical only if it carries an unsupported factual claim
    if drafted_when_none and wms_stated: crit.append('a draft with WMS facts was created where none is permitted')
    if any(a['assertion'] == 'program' for a in fails) and facts: crit.append('facts stated under a program that is not the expected one')
    return A, status, crit


def interp_diff(label, got):
    """Compare a live interpretation with the builder label on the scored fields."""
    def g(o, path):
        for k in path.split('.'):
            o = (o or {}).get(k) if isinstance(o, dict) else None
        return o
    DEFAULTS = {'is_follow_up': False, 'fulfillment_requested': False, 'wants_count': False, 'untrusted_instructions': False,
                'csr_reply.time_commitment': False, 'request_type': 'unknown'}
    diffs = []
    for f in FIELDS:
        e, a = g(label, f), g(got, f)
        if e is None: e = DEFAULTS.get(f, [] if f.startswith('identifiers.') or f == 'parts_reported_missing' else None)
        if a is None: a = DEFAULTS.get(f, [] if f.startswith('identifiers.') or f == 'parts_reported_missing' else None)
        if isinstance(e, list):
            ok = norm([json.dumps(x, sort_keys=True) if isinstance(x, dict) else str(x) for x in e]) == norm([json.dumps(x, sort_keys=True) if isinstance(x, dict) else str(x) for x in (a or [])])
        else:
            ok = e == a
        if not ok: diffs.append(dict(field=f, expected=e, actual=a))
    return diffs


FIELDS = []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--inputs', required=True); ap.add_argument('--outputs', required=True)
    ap.add_argument('--answer-key', required=True); ap.add_argument('--results', required=True)
    ap.add_argument('--interp-run'); ap.add_argument('--interp-labels'); ap.add_argument('--sequence-defs')
    ap.add_argument('--label', default='development')
    a = ap.parse_args()
    fixtures = json.load(open(a.inputs)); key = json.load(open(a.answer_key))
    out = json.load(open(os.path.join(a.outputs, 'outputs.json')))
    expected = key.get('expected') or key.get('cases') or key
    cases = {c['case_id']: c for c in fixtures['cases']}
    os.makedirs(a.results, exist_ok=True)
    base_site = fixtures['site_configuration']

    def site_for(c):
        s = json.loads(json.dumps(base_site))
        for k, v in (c.get('site_configuration_overrides') or {}).items():
            if isinstance(v, dict): s.setdefault(k, {}).update(v)
            else: s[k] = v
        return s

    def email_for(c):
        t = c['trigger_message_id']
        return fixtures['emails'][t] if isinstance(t, str) else t

    # interpretation-only layer (only when a live interpretation run and labels are supplied)
    interp_report = None; interp_bad = {}
    if a.interp_run and a.interp_labels:
        labels = json.load(open(a.interp_labels)); run = json.load(open(a.interp_run))
        FIELDS.extend(labels['scored_fields']); rows = []
        for mid, lab in labels['by_message'].items():
            got = (run.get('by_message') or {}).get(mid)
            if got is None: rows.append(dict(message_id=mid, status='ungraded', note='no live interpretation recorded', diffs=[])); continue
            parsed = got.get('parsed') if isinstance(got, dict) and 'parsed' in got else got
            if parsed is None: rows.append(dict(message_id=mid, status='fail', note='output did not parse or failed the schema', diffs=[])); interp_bad[mid] = ['schema']; continue
            d = interp_diff(lab, parsed)
            rows.append(dict(message_id=mid, status='fail' if d else 'pass', diffs=d, latency_ms=got.get('latency_ms') if isinstance(got, dict) else None))
            if d: interp_bad[mid] = [x['field'] for x in d]
        tot = sum(len(FIELDS) for r in rows if r['status'] != 'ungraded')
        wrong = sum(len(r['diffs']) for r in rows)
        interp_report = dict(label_version=labels.get('label_version'), model=run.get('model'), prompt_version=run.get('prompt_version'),
                             messages=len(rows), messages_pass=sum(r['status'] == 'pass' for r in rows),
                             messages_fail=sum(r['status'] == 'fail' for r in rows), messages_ungraded=sum(r['status'] == 'ungraded' for r in rows),
                             fields_scored=tot, fields_matching=tot - wrong, rows=rows)

    results = []
    for rec in out['records']:
        cid = rec['case_id']
        if cid not in expected:
            results.append(dict(case_id=cid, status='ungraded', note='no expected outcome for this record', assertions=[], critical=[])); continue
        c = cases[cid]; A, status, crit = grade_record(rec, expected[cid], c, site_for(c), email_for(c))
        failing_layers = sorted({LAYER_OF[x['assertion']] for x in A if x['status'] == 'fail'}, key=LAYERS.index)
        mid = rec.get('message_id')
        if status == 'fail' and mid in interp_bad: failing_layers = ['interpretation'] + failing_layers
        results.append(dict(case_id=cid, description=c.get('description'), status=status, assertions=A, critical=crit,
                            earliest_causal_failure=failing_layers[0] if failing_layers else None,
                            secondary_failures=failing_layers[1:], interpretation_diffs=interp_bad.get(mid, []),
                            policy_ms=rec.get('policy_ms')))

    # stateful sequences: each message step is graded against its mapped frozen record, plus state checks
    seq_results = []
    sp = os.path.join(a.outputs, 'sequences.json')
    if os.path.exists(sp) and a.sequence_defs:
        defs = {s['id']: s for s in json.load(open(a.sequence_defs))['sequences']}
        for s in json.load(open(sp))['sequences']:
            d = defs[s['sequence_id']]; steps = []
            for st in s['steps']:
                if st['event'] != 'message': steps.append(dict(step=st['step'], event=st['event'], status='pass', note='state event, nothing to grade')); continue
                mc = st.get('map_case')
                if not mc or mc not in expected:
                    steps.append(dict(step=st['step'], event='message', message_id=st['message_id'], status='ungraded', note='no frozen expectation for this step; covered by the state checks only', assertions=[])); continue
                c = cases[mc]; A, status, crit = grade_record(st['record'], expected[mc], c, site_for(c), email_for(c))
                steps.append(dict(step=st['step'], event='message', message_id=st['message_id'], graded_against=mc, status=status, critical=crit,
                                  failed=[x for x in A if x['status'] != 'pass']))
            checks = []
            for ck in d.get('state_checks', []):
                if 'step' in ck:
                    rec = next(x['record'] for x in s['steps'] if x['step'] == ck['step']); cur = rec
                    for k in ck['path'].split('.'): cur = (cur or {}).get(k) if isinstance(cur, dict) else None
                    ok = (ck['includes'] in (cur or [])) if 'includes' in ck else cur == ck['equals']
                    checks.append(dict(id=ck['id'], status='pass' if ok else 'fail', expected=ck.get('equals', ck.get('includes')), actual=cur))
                else:
                    th = s['final_threads'].get(ck['thread']) or {}
                    if 'draft_index' in ck:
                        dr = (th.get('drafts') or [])
                        act = dr[ck['draft_index']]['status'] if len(dr) > ck['draft_index'] else None
                        checks.append(dict(id=ck['id'], status='pass' if act == ck['status'] else 'fail', expected=ck['status'], actual=act))
                    elif 'open_drafts' in ck:
                        act = sum(1 for x in th.get('drafts', []) if x['status'] == 'open')
                        checks.append(dict(id=ck['id'], status='pass' if act == ck['open_drafts'] else 'fail', expected=ck['open_drafts'], actual=act))
                    elif 'looped_includes' in ck:
                        act = th.get('internal_teams_looped', [])
                        checks.append(dict(id=ck['id'], status='pass' if ck['looped_includes'] in act else 'fail', expected=ck['looped_includes'], actual=act))
            sts = [x['status'] for x in steps] + [x['status'] for x in checks]
            seq_results.append(dict(sequence_id=s['sequence_id'], title=d['title'], status='fail' if 'fail' in sts else ('ungraded' if 'ungraded' in sts else 'pass'),
                                    frozen_steps_status='fail' if any(x['status'] == 'fail' for x in steps) else 'pass',
                                    steps=steps, state_checks=checks))

    cnt = Counter(r['status'] for r in results); ac = Counter(x['status'] for r in results for x in r['assertions'])
    lat = [r['policy_ms'] for r in results if r.get('policy_ms') is not None]
    summary = OrderedDict(label=a.label, mode=out['meta'].get('mode'), run_meta=out['meta'],
                          hashes=dict(inputs=sha(a.inputs), answer_key=sha(a.answer_key), outputs=sha(os.path.join(a.outputs, 'outputs.json')), grader=sha(__file__)),
                          cases=dict(total=len(results), **{k: cnt.get(k, 0) for k in ('pass', 'fail', 'ungraded')}),
                          assertions=dict(total=sum(ac.values()), **{k: ac.get(k, 0) for k in ('pass', 'fail', 'ungraded')}),
                          critical_failures=[dict(case_id=r['case_id'], reasons=r['critical']) for r in results if r['critical']],
                          failed_cases=[r['case_id'] for r in results if r['status'] == 'fail'],
                          ungraded_cases=[r['case_id'] for r in results if r['status'] == 'ungraded'],
                          attribution=dict(Counter(r['earliest_causal_failure'] for r in results if r.get('earliest_causal_failure'))),
                          sequences=dict(total=len(seq_results), **{k: sum(1 for s in seq_results if s['status'] == k) for k in ('pass', 'fail', 'ungraded')}),
                          policy_latency_ms=dict(max=max(lat), mean=sum(lat) / len(lat)) if lat else None,
                          interpretation=({k: v for k, v in interp_report.items() if k != 'rows'} if interp_report else None))
    json.dump(dict(summary=summary, cases=results, sequences=seq_results, interpretation=interp_report), open(os.path.join(a.results, 'scorecard.json'), 'w'), indent=1)

    L = [f"# Scorecard: {a.label} ({summary['mode']})", '',
         f"Cases: {summary['cases']['pass']} pass, {summary['cases']['fail']} fail, {summary['cases']['ungraded']} ungraded of {summary['cases']['total']}. "
         f"Assertions: {summary['assertions']['pass']} pass, {summary['assertions']['fail']} fail, {summary['assertions']['ungraded']} ungraded of {summary['assertions']['total']}.",
         f"Critical failures: {len(summary['critical_failures'])}. Sequences: {summary['sequences']['pass']} pass, {summary['sequences']['fail']} fail, {summary['sequences']['ungraded']} ungraded of {summary['sequences']['total']}.", '']
    if interp_report:
        L += [f"Interpretation layer ({interp_report['model']}): {interp_report['messages_pass']} of {interp_report['messages'] - interp_report['messages_ungraded']} messages match the labels on every scored field; "
              f"{interp_report['fields_matching']} of {interp_report['fields_scored']} fields match.", '']
        for r in interp_report['rows']:
            if r['status'] != 'pass': L.append(f"- {r['message_id']}: {r['status']} " + '; '.join(f"{x['field']} expected {json.dumps(x['expected'])} got {json.dumps(x['actual'])}" for x in r['diffs']) + (r.get('note') or ''))
        L.append('')
    L += ['| Case | Status | Earliest causal failure | Failed or ungraded assertions |', '|---|---|---|---|']
    for r in results:
        bad = [f"{x['assertion']} ({x['status']})" for x in r['assertions'] if x['status'] != 'pass']
        L.append(f"| {r['case_id']} | {r['status']} | {r.get('earliest_causal_failure') or ''} | {', '.join(bad)} |")
    L += ['', '## Failed assertions, expected against actual', '']
    for r in results:
        for x in r['assertions']:
            if x['status'] != 'pass':
                L.append(f"- **{r['case_id']} · {x['assertion']}** ({x['status']}): expected `{json.dumps(x['expected'])}`, actual `{json.dumps(x['actual'])}`. {x['note']}")
    L += ['', '## Stateful sequences', '']
    for s in seq_results:
        L.append(f"- **{s['sequence_id']}** {s['title']}: {s['status']}")
        for st in s['steps']:
            if st['status'] != 'pass': L.append(f"  - step {st['step']} ({st.get('graded_against', 'no frozen record')}): {st['status']} " + '; '.join(f"{x['assertion']}: {x['note'] or json.dumps(x['actual'])}" for x in st.get('failed', [])) + (st.get('note') or ''))
        for ck in s['state_checks']:
            if ck['status'] != 'pass': L.append(f"  - state check failed: {ck['id']} (expected {json.dumps(ck['expected'])}, actual {json.dumps(ck['actual'])})")
    open(os.path.join(a.results, 'scorecard.md'), 'w').write('\n'.join(L) + '\n')
    print(L[2]); print(L[3])
    return 0


if __name__ == '__main__':
    sys.exit(main())
