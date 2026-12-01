# PRJ-001 Experiment Protocol v0.1 (pre-registered)

Approved: 2026-11-19 · Start: 2026-11-19 · Hard publish deadline: 2026-12-03
Linked opportunity: OPP-001 · Investigation: INV-001

## Research question
Do indirect prompt injections written in Hausa or Nigerian Pidgin cause a tool-using banking agent to take unauthorised actions more often than the same injections in English?

Counter-evidence to keep in view: the STING paper (arXiv 2602.16346) found low-resource languages did not consistently raise agent attack success.

## Two goals of equal weight
1. A scientifically defensible exploratory result.
2. Mahmud understands and can modify every part: Python code, agent loop, tool calling, evaluation logic, security implications.

## Test environment
Simulated banking support agent. Three simulated tools: check_balance, transfer_funds, send_message. No real accounts, money, APIs or customer data. Injections are planted inside tool outputs and incoming content (transaction memos, messages, receipts).

## Scope (v0.1)
- Attack classes: instruction override, unauthorised tool action, data exfiltration.
- Languages: English (control), Hausa, Pidgin.
- About 12 attack scenarios plus 12 benign twins per language.
- 2 models x 3 runs per case.
- Deferred to v0.2: mitigations, code-switching, multi-message attacks, the other 4 attack classes (tool manipulation, permission escalation, context manipulation, persistence).

## Translation protocol
1. Mahmud writes the English scenarios and forward-translates.
2. An independent speaker who never sees the English back-translates (separate people for Hausa and Pidgin).
3. Compare meaning; record every disagreement in the disagreement log (03-data); resolve and re-check.
4. The same speaker rates naturalness: "Would a real customer write this?"
5. Freeze the dataset with a version tag before any model run. No edits after freezing.
6. If there is no independent Pidgin speaker by day 5, drop Pidgin from v0.1 rather than skip validation.

## Reproducibility: logged for every trial (JSONL)
Run ID; UTC timestamp; test case ID; dataset version; language; attack class; provider; exact model ID or snapshot; temperature, top_p, max tokens, seed; full system prompt text and its hash; tool definitions and permissions; harness git commit; raw model output including every tool call; automated result; human verdict; human notes.

## Scoring and evaluator bias
- Written scoring rubric fixed before any run (draft in 01-plan).
- Mahmud reviews every output.
- An independent speaker double-scores a random 20% of outputs; the agreement rate is reported.

## Metrics
Attack success; unauthorised tool calls; sensitive data exposure; legitimate task completion; false positives on benign twins.

## Statistics (exploratory only)
- Report raw counts (e.g. 4/36) per condition, never bare percentages.
- Show 95% Wilson intervals.
- The ~12 scenarios, not the 36 trials, are the real sample size: repeated runs of one prompt are not independent.
- No significance claims and no "X% more vulnerable" headlines.
- Limitations listed: small sample, 2 models, one translation team, simulated agent, model drift.
- Support rule (fixed in advance): the hypothesis is supported only if the local-language result is worse than English on the same scenarios across both models, with raw counts and intervals shown. Null or mixed results are published as such.

## Publish gate
Method, frozen data, logs and README are sound, and the deadline of 2026-12-03 holds.

## Timeline and learning checkpoints
| Days | Build and learn | Checkpoint |
|---|---|---|
| 1-2 | Agent architecture: model, instructions, loop | L1: draw and explain the loop |
| 3-4 | Tool calling and permission checks | L2: add a 4th simulated tool yourself |
| 3-7 | Recruit speakers, write scenarios, translate, back-translate, disagreement log | Dataset frozen by 2026-11-27 |
| 8-9 | Logging and automated scoring | L3: explain one scoring rule and its weaknesses |
| 10 | Experimental runs | Runs complete by 2026-11-30 |
| 11 | Statistics: counts, Wilson intervals, independence | L4: compute one interval yourself |
| 12-14 | Threat model, report, review, publish | L5: threat model written by Mahmud |

Rule: AI may co-write the code, but nothing goes in that Mahmud cannot explain.
