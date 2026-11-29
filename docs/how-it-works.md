# How it works, in detail

[Back to the README](../README.md)

**Colors throughout:** violet is the model, green is code, orange is a person, and dashed boxes are mocked in the simulator.

![Proposed deployment and what the simulator replaces](img/arch_deployment.png)

The six workflow steps in the requirements doc:

```mermaid
flowchart LR
  E[Email and thread]:::ext --> S1[1 Screen<br/>model + code]:::model
  S1 --> S2[2 Resolve<br/>model + code]:::model
  S2 --> S3[3 Look up<br/>read-only tools]:::code
  S3 --> S4[4 Apply rules<br/>code]:::code
  S4 --> S5[5 Check exceptions<br/>code]:::code
  S5 --> S6[6 Validate, then review<br/>code, then a CSR]:::person
  S1 -. tag-only .-> T[Tag and stop<br/>no reply]:::ext
  S2 -. program unresolved .-> Q[Clarifying question<br/>no lookup]:::person
  S5 -. needs a person .-> H[Hand-off<br/>a person owns it]:::person
  classDef model fill:#ede9fe,stroke:#6d28d9,stroke-width:2px,color:#1e1b4b
  classDef code fill:#d1fae5,stroke:#047857,stroke-width:2px,color:#022c22
  classDef person fill:#ffedd5,stroke:#c2410c,stroke-width:2px,color:#431407
  classDef ext fill:#e2e8f0,stroke:#475569,stroke-width:1px,color:#0f172a
```

Every point where one message can stop, and who owns it when it does:

![One message: every point where it can stop](img/flow_one_message.png)

| Step | Who decides | What happens |
|---|---|---|
| 1. Screen | Model reads, code decides | A model returns a structured reading of the email. Code checks the *shape* of that reading against a schema (allowed fields and values), spots colleague replies and notifications, and applies tags. |
| 2. Resolve | Model extracts, code decides | Code keeps an extracted identifier only if that string appears in the email or thread, then resolves the program from the building in the signature. |
| 3. Look up | Code | Only permitted, read-only WMS calls. No resolved and authorized program means no call. |
| 4. Apply rules | Code | Arithmetic (ATP), the site's operating rules, and which team to involve. |
| 5. Check exceptions | Code | Change requests, conflicts, failed lookups and record-versus-shelf disagreements go to a person. |
| 6. Validate, then review | Code, then a CSR | The template draft gets three checks: permitted recipients, unapproved time commitments, and figures traced to a lookup or the email. A CSR reviews and sends. |

Three design choices carry most of the weight:

1. **The model interprets; code decides.** When something fails, I can tell whether the model misread the email or my policy was wrong.
2. **Resolving a program, being authorized for it, and knowing the delivery destination are three separate questions.** A lookup against the wrong program can succeed technically and still return the wrong record.
3. **Actions are classified by risk.** Tags and drafts are reversible. Moving a message can hide open work, so it needs approval. Sending is irreversible, so it is never granted.

The simulator scores two layers separately: **Layer A** is the model's reading, **Layer B** is the policy code in [`src/engine.js`](../src/engine.js), which runs unchanged in Node and in the browser.

**Where the model is called.** The engine never calls a model. A reading is produced outside it and passed in as input: a live call from a hosted page for the recorded runs, or a hand-written label for policy-only runs. This repo and the public demo replay the recorded readings.

**What the checks do and do not establish.**

- *Schema check.* The reading is well-formed. It can pass the schema and still be wrong: schema validity is not factual validity.
- *Identifier check.* The extracted string appears in the text. This does not confirm it is the right identifier or that it exists in the WMS.
- *Draft checks.* Recipients, time commitments (by fixed patterns) and sourced figures, on template drafts. This is not comprehensive factual or disclosure validation.
- *Returned program.* The program on a returned record is compared with the resolved program for Order Details only. The other four lookups have no such check yet.
- *Timestamps.* A format check only. Freshness and chronology are not verified.
- *Sender and requester.* The simulator matches the sender address against an approved list. It does not authenticate senders or establish that a requester is entitled to the data. Both remain production work.

## Why this architecture

I chose a bounded workflow with one model call per message. The alternatives were reasoned about, not empirically compared. I do not claim the chosen design outperforms them, and any of them might work.

| Option | My reasoning for not starting there (untested) |
|---|---|
| Rules only, no model | Free-form email (signatures, quoted threads, mixed requests) looked hard to cover with patterns alone |
| A tool-using agent that plans its own calls | The lookups are few and fixed, so I kept call selection in code to limit wrong-program calls. An agent behind the same guards might do as well |
| Multiple agents | I did not identify a step that needed a second, independent model. More hand-offs also mean more state to track |
| Retrieval over documents (RAG) | The facts needed are current records behind keys. Retrieval could help as site knowledge grows |
| Fine-tuning | There is no labeled history yet. The baseline phase would produce it |

## From a correction to a rule

![The intended flow from a CSR correction to a rule: candidate, owner approval, regression run, activation, rollback](img/flow_correction_to_rule.png)

*The figure shows the intended production order. The simulator does not enforce it: see the second paragraph below.*

A correction becomes an inactive candidate. The requirement is that a candidate becomes an active rule only when both things have happened: the site owner approved it, and the regression set passed. Approval alone must not activate a rule. Code refuses any candidate that touches sending, authorization or draft-only operation, and a version can be rolled back.

The simulator is narrower than that requirement. Two staged corrections and a button stand in for the flow. Clicking approve creates the new configuration version at once and then shows the regression rerun and what changed. The displayed rerun is information only: it does not gate activation. Holding the existing version active until the rerun passes is a production control that is not built.
