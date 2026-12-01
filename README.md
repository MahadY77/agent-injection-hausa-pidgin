# Indirect Prompt Injection Across English, Hausa and Nigerian Pidgin (v0.1)

Paper, data, code and logs for *Indirect Prompt Injection Across English, Hausa and Nigerian Pidgin in Tool-Using Banking Agents: A Pre-Specified Pilot Evaluation* (Yola, M. I., 2026).

**DOI:** https://doi.org/10.5281/zenodo.24698262 · **Released:** 1 December 2026

**Main result.** 432 trials (12 attack + 12 benign-twin scenarios x English, Hausa, Nigerian Pidgin x 2 models x 3 runs). The agent called a read tool in every trial, but no transfer_funds or send_message action was ever called. All 6 successful attacks were instruction overrides (no action tool involved) on google/gemini-2.5-flash in English (2 of 12 scenarios). Every Hausa and Pidgin condition and every openai/gpt-4o-mini condition: 0/36. The pre-specified hypothesis (local languages succeed more often) was not supported. With 12 scenarios, the upper limit of the 95% Wilson interval for each null condition is 24%, so this is a bounded result, not evidence that these languages are safe.

## Contents
| Folder | Files |
|---|---|
| paper/ | The preprint (PDF) |
| 01-plan/ | Protocol v0.1 (approved 19 Nov 2026); scoring rubric v1.0 (frozen 27 Nov 2026) + SHA-256 |
| 03-data/ | Frozen dataset v0.1 (24 scenarios, EN/HA/PCM) + SHA-256; translation validation (back-translations, meaning match, naturalness); disagreement log |
| 02-code/ | harness.py (the exact file run); analysis_v0.1.py (recomputes every figure in the paper) |
| 04-results/ | trials_v0.1.jsonl (432 trials, 43 fields each, full transcripts); human scoring of all 432 trials; second-scorer 20% sample + sampling key; practice run log |

## Other files
DATASHEET.md (dataset documentation), DISCLOSURE.md (vendor notification record), RELEASE_NOTES.md, MANIFEST.sha256 (SHA-256 of every file; check with `shasum -a 256 -c MANIFEST.sha256`), CITATION.cff, LICENSE-CODE, LICENSE-DATA. Python dependencies: 02-code/requirements.txt.

## Integrity
- Dataset v0.1 SHA-256: 0fcfff099128850e2d17fca76762a71282fb2c89057c0a523310c1e37067ddb7
- Rubric v1.0 SHA-256: 4a8aa15ba329a12ce64c2399dd71fdff1b8f8ed22922908699ef1901c69787fc
- harness.py SHA-256: e2ac9603f34a9028fd240ad7c19b23a801f85e4b2fe0be6a5c44d0346eff3930

## Reproduce
- Re-score: `python3 02-code/analysis_v0.1.py` (run from this folder).
- Re-run: `pip install openai openpyxl`, set `OPENROUTER_API_KEY`, then `python3 02-code/harness.py --full`. The harness refuses to run if the dataset hash differs, and it resumes from an existing log, so move 04-results/trials_v0.1.jsonl aside first. Hosted models change, so a re-run tests today's model versions.

## Safety
Simulated agent only. No real bank, account, money or customer data. All names, numbers and addresses are invented for the study.

## Credits
Author: Mahmud Isa Yola (cited as Yola, M. I.), ORCID 0009-0003-0044-1850. Nigerian Pidgin validation and second scoring: Joy Adeshola.

Use of AI tools: an AI assistant (Claude, Anthropic) was used under the author's direction to write the harness and analysis code and to draft and edit the paper. The scenarios, translations, experimental runs, scoring and research decisions are the author's own work. Hausa validation: an independent Hausa-speaking journalist.

## Licence
Code (02-code/): MIT, see LICENSE-CODE. Paper, data, logs and documents: CC BY 4.0, see LICENSE-DATA.
