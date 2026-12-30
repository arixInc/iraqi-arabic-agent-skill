# Iraqi Arabic Language Corpus

This is a mixed-source corpus release: human-authored source candidates are kept separate from AI-generated draft data. The human source is a published 1,000-row sample; its dataset-level dialect label is not treated as record-level proof. The AI data were produced with `gpt-6-luna` and have not been reviewed by Iraqi speakers.

## Contents and exact counts

- Human-source sentence candidates: 988
- Human-source observed token forms: 2161 (frequency inventory only; not a glossary)
- AI-generated vocabulary drafts: 35
- AI-generated sentences: 63
- AI-generated conversations: 12
- AI-generated fusha-to-Iraqi pairs: 51
- AI-generated preference pairs: 40
- AI-generated tests: 20
- Human-reviewed records: 0

AI data and human-source candidates are separate files. Every AI record carries `origin: ai_generated` and `native_review_status: not_reviewed`. The human source texts carry `origin: human_source` and are also unreviewed. The source-derived human text is not included in SFT splits. The SFT files are built only from AI-generated sentences, conversations, and translation pairs, and are labeled accordingly.

The data are not ready to be described as native-speaker verified. Counts remain far below the requested targets. Read `DATA_CARD.md`, `AI_GENERATION_REPORT.json`, and `sources/ATTRIBUTION.md` before use.
