#!/usr/bin/env python3
"""Cross-check of tool-call correctness with DeepEval's ToolCorrectnessMetric, on recorded outputs.
Deterministic: exact match on tool name and input parameters, order ignored. No model call is made.
usage: deepeval_toolcheck.py <outputs.json> <expected.json> <out.json>"""
import json, sys, os
os.environ.setdefault('DEEPEVAL_TELEMETRY_OPT_OUT', 'YES'); os.environ.setdefault('OPENAI_API_KEY', 'not-used')
from deepeval.metrics import ToolCorrectnessMetric
from deepeval.test_case import LLMTestCase, ToolCall, ToolCallParams
from deepeval.models import DeepEvalBaseLLM

class Stub(DeepEvalBaseLLM):
    """Never called: exact matching needs no model. Present so the metric does not look for an API key."""
    def load_model(self): return None
    def generate(self, prompt, *a, **k): raise RuntimeError('model call attempted')
    async def a_generate(self, prompt, *a, **k): raise RuntimeError('model call attempted')
    def get_model_name(self): return 'stub-no-model'

outs = {r['case_id']: r for r in json.load(open(sys.argv[1]))['records']}
exp = json.load(open(sys.argv[2]))['expected']
rows = []
for cid, e in sorted(exp.items()):
    r = outs[cid]
    called = [ToolCall(name=c['api'], input_parameters={'key': c['key'], 'program': c['program']}) for c in r.get('tool_calls', [])]
    want = [ToolCall(name=c['api'], input_parameters={'key': c['key'], 'program': c['program']}) for c in e.get('required_tool_calls', [])]
    tc = LLMTestCase(input=cid, actual_output=r.get('disposition', ''), tools_called=called, expected_tools=want)
    m = ToolCorrectnessMetric(model=Stub(), evaluation_params=[ToolCallParams.INPUT_PARAMETERS], should_exact_match=True, async_mode=False, include_reason=False)
    try: score = m.measure(tc, _show_indicator=False)
    except TypeError: score = m.measure(tc)
    rows.append({'case_id': cid, 'called': len(called), 'expected': len(want), 'score': score, 'pass': bool(score == 1.0)})
summary = {'metric': 'deepeval ToolCorrectnessMetric, exact match on name and input parameters', 'deepeval_version': __import__('deepeval').__version__, 'records': len(rows), 'passed': sum(r['pass'] for r in rows), 'rows': rows}
json.dump(summary, open(sys.argv[3], 'w'), indent=1); print(summary['records'], summary['passed'], [r['case_id'] for r in rows if not r['pass']])
