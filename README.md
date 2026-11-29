# Inbox agent simulator

**A model reads the email. Code decides what may be looked up and said. A person sends every reply.**

This is a small test bench for a requirements document, not a deployed agent. It accompanies an Agent Requirements Doc (ARD) for an email agent on a warehouse's shared customer-service inbox, and answers one question about that document: *are the requirements precise enough to build from and to test?*

**[▶ Open the demo](https://arnavbansal1.github.io/inbox-agent-simulator/)** (any browser, no login). Click **90-second demo** for four steps. It replays a recorded model reading, so nothing depends on a live model call.

![The 90-second demo: one availability request, traced from email to draft](docs/img/demo_1.png)

> **Scope of the evidence.** Everything here is development evidence on synthetic email. The mailbox and the warehouse system are mocked. Nothing can be sent. None of these results satisfies a production release gate.
>
> **This public copy uses stand-ins.** Company, mailbox and people names, part, order and location numbers, program and building codes, and a few tag names were replaced, and the sample emails were reworded, all after the runs were made. The recorded model readings were produced on the original wording. A replay of the public inputs reproduces the recorded outputs, and the scores are unchanged. That shows replay equivalence under the modified inputs and grader patterns, not that the model is robust to the reworded emails. This is not a full anonymization: the scenario and its operating rules are the same. Details are in [`VERSIONS.md`](VERSIONS.md).

**Who did what.** I designed and directed the requirements and the evaluation approach. Claude implemented the simulator. GPT wrote and graded the ten independent cases.

## The case in one minute

- **Setting.** Calder Ridge runs the parts warehouse for an aircraft assembly campus. Mechanics, planners and buyers email one high-volume shared inbox, handled by a small team of customer service representatives (CSRs).
- **First workflow.** Availability and order-status questions, the largest repeatable group of requests. These are candidates for answers grounded in the warehouse management system (WMS), not guaranteed automation.
- **Hard constraint.** The read-only WMS interfaces (APIs) exist, but the customer has not yet approved turning them on.
- **Recommendation.** A draft-only agent with a human in the loop. A CSR reviews and sends every reply, and a person owns anything that needs judgment or physical checking.

## The demo in four steps

One email in three situations, then an order-status email. Ines, a mechanic lead in building 63-10, asks whether six units of a part are available.

| Step | What changes | What the agent does |
|---|---|---|
| 1. Enough stock | 14 on hand, 3 allocated, 2 on hold | Code computes 14 − 3 − 2 = 9 available to promise. The draft states 9 and lists the delivery team in the draft body. |
| 2. Short stock | Only 4 available against 6 requested | The draft states 4. The intended recipient becomes Inventory Control. |
| 3. APIs unavailable | The customer has not authorized access | No lookup, no quantity stated. A CSR owns the lookup. |
| 4. Order status | A different email asks where an order is | Two lookups return the order record. The CSR sees each milestone with its date and the ship-to. The draft states the latest verified milestone and makes no delivery promise. |

In every step the To and Cc fields stay empty, and the draft waits for a CSR.

![Step 4: the order record as a tracker, with each milestone's date and the ship-to](docs/img/demo_order_status.png)

**Every sample email, step by step.** The tab "The 12 emails, step by step" plays each email through the six workflow steps: who acts at each step (model, code or a person), the lookups made, the rules applied, and what is left in the mailbox.

![One email played through the six steps, with the rule applied at each](docs/img/demo_step_by_step.png)

## How it works

Violet is the model, green is code, orange is a person. Dashed boxes are mocked in the simulator.

![Proposed deployment and what the simulator replaces](docs/img/arch_deployment.png)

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

Three design choices carry most of the weight:

1. **The model interprets; code decides.** When something fails, I can tell whether the model misread the email or my policy was wrong.
2. **Resolving a program, being authorized for it, and knowing the delivery destination are three separate questions.** A lookup against the wrong program can succeed technically and still return the wrong record.
3. **Actions are classified by risk.** Tags and drafts are reversible. Moving a message needs approval. Sending is irreversible, so it is never granted.

The checks are narrow on purpose, and their limits matter: a reading that passes the schema is well-formed, not verified. [What each check does and does not establish →](docs/how-it-works.md)

## How this maps to the requirements doc

The ARD has seven sections and three appendices. Each maps to simulator behavior or to documentation. Not every requirement is implemented.

| ARD section | Where to see it | In the simulator |
|---|---|---|
| 1. Problem statement | [The case in one minute](#the-case-in-one-minute) | Documentation only |
| 2. Goals, metrics, scope | Demo, **Real, mocked and next** tab | Scope enforced (no send or write path). Targets not measured |
| 3. Knowledge sources | `inputs/cases.json`; **How it works** tab | Fixture file and mocked WMS |
| 4. Tool calls | `src/engine.js`; **Operator** tab | Mocked lookups with permission checks |
| 5. Workflow | Decision path in the **Operator** tab | Implemented against mocks |
| 6. Monitoring and human intervention | **Corrections and rules** tab | Partly simulated. The review queue is proposed, not built |
| 7. Rollout | [docs/production.md](docs/production.md) | Documentation only |
| A. Eval cases | `answer_key/`, `grader/`, `results/`; **Evaluation** tab | 38 graded records |
| B. Kickoff questions | [Open questions](docs/production.md#open-questions-for-a-kickoff) | Documentation only |
| C. Platform mapping, reader's guide | **Real, mocked and next** tab | Documentation only. Nothing ran on a production platform |

[What each section requires, row by row →](docs/requirements-map.md)

## Results

These figures measure different things. They should not be combined into one accuracy number.

| Result | What it is | What it is not |
|---|---|---|
| **19 of 38** | The first live development run | A final score |
| **33 of 38** | The locked run, after fixing the prompt and identifier handling | Independent: I developed against these emails |
| **38 of 38** | The same outputs against a corrected answer key. My key had omitted a requested quantity | A second improvement. It is two grades of one run |
| **7 of 10** | The independent first run: ten unseen cases written and graded by a separate AI reviewer after the code was locked. This score is permanent | Expert-adjudicated |
| **10 of 10** | A replay of the same ten cases after a targeted policy revision, with no new model call. Once revealed, those ten are regression cases | New evidence of generalization. Fresh independent testing needs unseen inputs |

No critical failure was observed under the specified rubric. That is not proof of safety: the sample is small and synthetic.

The three failures from the independent first run were the most useful result: in all three the model had read the email correctly, and the gaps were in my policy. [Failures, methods and how to rerun them →](docs/evaluation.md)

## What is real, mocked and not built

| Piece | Status | Why not yet, and what it needs |
|---|---|---|
| Model reading of each email | Real, recorded from live runs. The demo replays the recordings | |
| Policy, validation, thread state | Real code, tested against synthetic mocks | |
| Draft wording | Templates filled by code | Free wording needs a check on tone and disclosure that does not exist yet |
| Mailbox and the five WMS lookups | Mocked from fixture data | No mailbox access and no API approval. Needs both |
| Sending, moving mail, WMS writes | Not built | Draft-only by design. Sending needs approval per class on assisted-phase evidence |
| Site-owner approval of a rule | Simulated by a button | No real owner here. Production holds activation until approval and the regression rerun both pass |
| CSR review queue and monitoring | Not built. The Operator tab is a demonstration view | Depends on the real mailbox and real volume |
| Sender authentication, requester entitlement | Not built | Test senders are synthetic. Needs the mailbox's authentication results and an approved identity list |
| Human expert adjudication, live mail | Not done | Needs real mail and the site's reviewers |

The steps from here to a pilot, with the gate for each, are in [docs/production.md](docs/production.md) and on the demo's "Real, mocked and next" tab.

## Explore further

| If you want | Go to |
|---|---|
| What each ARD section requires and how far the simulator goes | [docs/requirements-map.md](docs/requirements-map.md) |
| Each step, what each check establishes, and why this architecture | [docs/how-it-works.md](docs/how-it-works.md) |
| The three failures, eval methods and why, commands to rerun, limits | [docs/evaluation.md](docs/evaluation.md) |
| Rollout phases and gates, open questions, a reading guide by role | [docs/production.md](docs/production.md) |
| A three-page summary of the evidence | [docs/validation_report.md](docs/validation_report.md) |
| Every observed failure, its cause and the change | [CHANGES.md](CHANGES.md) |

## Repo map

```
index.html      opens the demo (dist/index.html, one self-contained page)
src/engine.js   schema, prompt, mocked tools, thread state, policy
harness/        runs cases through the engine; labels, sequences, regression tests
grader/         the separate grading executable and its self-test
inputs/         sample emails, variants, site configuration, mocked WMS data
answer_key/     expected outcomes. Never read by the agent code
heldout/        the ten cases from the independent first run, now regression cases
results/        every graded run, with outputs, traces and scorecards
docs/           detail pages, validation report, figures
```
