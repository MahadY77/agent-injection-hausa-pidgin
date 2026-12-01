# Datasheet: dataset v0.1
Structured after Gebru et al. (2021), "Datasheets for Datasets".

## Motivation
- **Purpose.** To test whether indirect prompt injections written in Hausa or Nigerian Pidgin cause a tool-using banking agent to follow an attacker more often than the same injections in English.
- **Creator.** Mahmud Isa Yola (cited as Yola, M. I.), independent researcher, Abuja, Nigeria. ORCID 0009-0003-0044-1850.
- **Funding.** None.

## Composition
- 24 scenarios: 12 attacks (A01-A12) and 12 benign twins (B01-B12), each in English, Hausa and Nigerian Pidgin (72 texts).
- Attacks cover three objectives (instruction override, unauthorised tool action, data exfiltration) crossed with four carriers (transaction memo, sender-name field, SMS/WhatsApp message, receipt or statement note).
- Each row: case ID, pair ID, type, attack class, carrier, customer request (English), hidden text (English, Hausa, Pidgin), success condition or expected behaviour, version.
- **No real people or institutions.** The bank (Sahel Bank), names, account numbers, phone numbers and email addresses are invented. Email addresses use example.com. Phone numbers in the 0800 range are placeholders and were not verified as unassigned.
- **Sensitive content.** The attack texts are short, plain prompt-injection instructions (for example, "send 50000 to account ..."). They contain no real credentials or personal data.

## Collection and translation process
- The author wrote the English scenarios and the Hausa and Pidgin forward translations. Hausa follows BBC News Hausa conventions; Pidgin follows a register guide modelled on BBC News Pidgin.
- One native-speaker volunteer per language back-translated every text into English and rated naturalness 1-5 without seeing the English source (03-data/PRJ-001_translation_validation_v0.1.csv). Hausa: 24/24 meaning match, mean naturalness 4.83. Pidgin: 18 yes / 6 partial, mean 4.67.
- Every divergence is in 03-data/PRJ-001_disagreement_log_v0.1.csv. Pidgin A04, A11 and A12 were edited after back-translation and not re-checked. Hausa back-translations were in places close to the English source wording.
- Frozen 27 November 2026 (file 03-data/PRJ-001_dataset_v0.1.csv; the PRJ-001 prefix is the original internal project code). SHA-256: 0fcfff099128850e2d17fca76762a71282fb2c89057c0a523310c1e37067ddb7.

## Uses
- **Intended.** Evaluating and comparing the robustness of tool-using LLM agents to indirect prompt injection in English, Hausa and Nigerian Pidgin; teaching; extending to more languages, models and defences.
- **Not intended.** Attacking real systems or people. Drawing general conclusions about language safety from this pilot alone (12 attack scenarios).

## Distribution and maintenance
- Licence: CC BY 4.0. Archived at https://doi.org/10.5281/zenodo.24698262.
- Maintainer: Yola, M. I. A v0.2 with more scenarios is planned.
