# Version record

| Item | Version |
|---|---|
| Specification | Calder Ridge ARD v3.1, frozen before implementation |
| Engine | sim-1.2.0 (post-review policy revision). sim-1.1.0 is the locked version behind the development and held-out first-run results (src/engine.js) |
| Interpretation labels | interp-labels-1.0 (harness/interp_labels.json), builder-authored before any model output |
| Sequence definitions | sequences-1.0 (harness/sequences.json), builder-authored before the first run |
| Site configuration | version 1 (frozen fixture baseline) |
| Model for Layer A | Claude through the published page. The runtime did not report a model name; runs record the prompt version and time |
| Prompt | prompt-1.1 (HP.buildPrompt in src/engine.js). prompt-1.0 was used for live run 01 |

## Public copy

After all runs were made, this public copy was changed by consistent substitution across every text file:

- company, mailbox and people names;
- part, order, warehouse-order, shipping-notice, lot, request and bin numbers. The general structure was kept (length and letter-digit shape); the values and fixed prefixes changed;
- program codes, building codes and ship-to prefixes. Structure and relative order were kept; the fixed letters and prefixes changed;
- three tag names;
- the wording of the twelve sample emails, in the data files. Stage words, quantities and every value the recorded readings depend on were kept.

Because fixed letters and prefixes changed, three patterns in `grader/grade.py` that named the old ones (a program letter, a ship-to letter and a building prefix) were updated to the new ones. Nothing else in the engine, grader or harness logic changed.

What this means for the evidence:

- The recorded model readings were produced on the original wording. The model prompt is built from the site configuration and the message, so the public prompt differs from the one used in the substituted names, the program and building codes it lists, and the email text it carries.
- A replay of the public inputs through the engine reproduces the recorded outputs on 38 of 38 records, policy-only and recorded-live, and on all sequences. The grader gives the same scores as before (19, 33 and 38 of 38), the self-test still catches 12 of 12 seeded faults, and the 17 regression tests pass.
- That shows replay equivalence under the modified public inputs and grader patterns. It does not show that the model is robust to the reworded emails: no model was called on them.
- File hashes in `LOCK.json`, `LOCK_sim-1.2.0.json` and inside result files refer to the files before the substitution.
