# Path to production and reading guide

[Back to the README](../README.md)

## Path to production

| Phase | What runs | Gate to move on |
|---|---|---|
| 0. Shadow, APIs off (2+ weeks) | Triage and routing only, with no customer-facing output | Routing and triage at or above 97%, zero tag-only draft violations, a baseline on the same rubric, and API authorization |
| 1. Shadow, APIs on (about 2 weeks) | Drafts seen only by the project team | 97% overall and on routing, 1,000 eligible lookups with zero errors (evidence, not proof), zero critical failures, latency target met |
| 2. Assisted (4+ weeks) | Drafts in front of CSRs | At least 1,000 drafts over at least 4 weeks, material edits at or below 3%, false abstention at or below 10%. Necessary, not sufficient |
| 3. Autonomy per approved class | Auto-send for approved classes only | Continuous monitoring with a 5% audit floor. A critical failure returns that class to assisted |

![Rollout: autonomy is earned one class at a time](img/rollout.png)

The earliest first auto-send is about eight weeks from kickoff. That is an earliest conditional estimate, not a commitment.

Around those phases: an architecture and security review before any real connection; versioned prompts, rules and configuration; the regression set, which now includes the ten revealed cases, run on every change; fresh unseen cases before any new independence claim; user acceptance testing with CSRs; change approval and rollback for each release; a weekly sample of real mail adjudicated on the same rubric.

## Open questions for a kickoff

In three groups: how programs are resolved and who is authorized for which; the API contracts, including data freshness and whether interim access is allowed; routing, escalation and which commitments a draft may make.

## Where to look, by role

**Engineering.** `src/engine.js` holds the schema, the prompt, the mocked tools, thread state and the policy. Model output is treated as untrusted input: an invalid reading ends in "human-owned, no draft", and a valid one is still only well-formed, not verified. In the simulated mailbox, a second message on a thread does not overwrite a draft marked as edited by a person. That is demonstrated against synthetic mocks, not production mailbox concurrency. A learned rule can change classification and routing but is refused by code if it touches sending, authorization or draft-only operation. Each failing record names its earliest failing layer.

**Operations and the customer.** Under the proposed design, the customer sees only text a CSR approved; the simulator has no send path. The ARD proposes a review queue that shows a CSR the original message, the draft, the reason, the evidence and a named owner. That queue is not built. The Operator tab is a simulated view for demonstration. Drafts make no delivery promise, because none of the lookups establishes one. At ten times the volume, review time becomes the constraint to measure, at an assumed two minutes per draft.

**Product.** The scope was chosen by asking where the output can be verified. Autonomy is earned per class of email, on evidence, and filing a message and sending a reply are approved separately. The open questions are stated as questions, not assumed away.
