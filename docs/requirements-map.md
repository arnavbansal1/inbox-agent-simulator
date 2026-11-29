# How the simulator maps to the requirements doc

[Back to the README](../README.md)

The ARD has seven sections and three appendices. Each maps to simulator behavior or to documentation in this repo. Not every requirement is implemented; the last column says which.

| ARD section | What it requires | Where to see it | In the simulator |
|---|---|---|---|
| 1. Problem statement | An operational problem: a mechanic waits on a part while a small CSR team works a high-volume shared inbox | [The case in one minute](../README.md#the-case-in-one-minute) | Documentation only |
| 2. Goals, metrics, scope | Draft-only, availability and order status first. Out of scope, with reasons: sending, WMS changes, unsupported portals, delivery promises, autonomous exception resolution | Demo page, **Real, mocked and next** tab | Scope is enforced (no send or write path). The accuracy and response-time targets are not measured: there is no baseline or live mail |
| 3. Knowledge sources | Three sources with different authority: the email (claims), approved site knowledge (rules, building-to-program map, team lists), the live WMS (current facts) | `inputs/cases.json`; **How it works** tab | Site knowledge is a fixture file and the WMS is mocked. No real source is connected |
| 4. Tool calls | Five read-only lookups, each needing a key and a program. Mailbox actions by risk. No send | `src/engine.js`; tool calls per message in the **Operator** tab | Mocked lookups with permission checks. No mailbox integration |
| 5. Workflow | The six steps above, with their exits | The decision path at the top of the **Operator** tab | Implemented against mocks |
| 6. Monitoring and human intervention | A CSR reviews every draft. A person owns exceptions and is reached through a review queue. A correction becomes a rule only after owner approval and a regression rerun | **Corrections and rules** tab; `harness/sequences.json` | Partly simulated. The review queue is proposed, not built: the Operator tab is a demonstration view, not the CSR's production screen. Two staged corrections and a button stand in for the correction and approval flow, and approval activates the version before the rerun result. Gating activation on a passing rerun is not built. No monitoring runs |
| 7. Rollout | Four phases, with gates measured on real mail | [Path to production](production.md) | Documentation only |
| Appendix A. Eval cases | Twelve cases, one per sample email, each with a trigger, expected outputs, assertions and a human walkthrough | `answer_key/`, `grader/grade.py`, `results/`; **Evaluation** tab | Implemented as 38 graded records. The human walkthroughs were not performed by a domain expert |
| Appendix B. Kickoff questions | What I do not yet know: program resolution and authorization, the API contracts and data freshness, routing and the commitments a draft may make | [Open questions](production.md#open-questions-for-a-kickoff) | Documentation only |
| Appendix C. Platform mapping and reader's guide | How the design would map to a production agent platform. Nothing ran on one | **Real, mocked and next** tab | Documentation only |
