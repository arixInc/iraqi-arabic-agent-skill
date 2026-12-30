# Corpus status and release boundary

The original Iraqi Arabic Corpus package is a mixed-source, intermediate project. It is not a native-speaker-verified dataset. No corpus records are included in this skill repository or its `.skill` package.

## Snapshot of the separate corpus project

- 988 human-source Arabic-script candidate rows, all unreviewed; derived from the sample dataset named below.
- 2,161 observed Arabic token forms without glosses (a frequency inventory, not a dictionary).
- 221 AI-generated draft records: 35 vocabulary, 63 sentences, 12 conversations, 51 translation pairs, 40 preference pairs, and 20 tests.
- 102/12/12 AI-only SFT train/validation/test records.
- Zero records reviewed by an Iraqi native speaker.
- Five phone-like sequences were redacted in the prepared package; record-level privacy review remains incomplete.

## Provenance and rights

The human-source candidates derive from Ebubekir Siddik Kul, [Organic Iraqi Arabic Dialect Dataset (sample)](https://huggingface.co/datasets/ebubekr53/organic-iraqi-arabic-dialect-dataset). The upstream dataset card declares CC BY 4.0. Retain attribution and verify the applicable upstream terms before redistributing its records; the dataset-level label does not verify every row's dialect or privacy status.

The AI drafts were generated using `gpt-6-luna`. The project's notes mark them `origin: ai_generated` and `native_review_status: not_reviewed`; their redistribution terms were not separately assessed. No open license is asserted for those drafts here.

## Why the data are omitted

This public skill release includes reusable language instructions, not the source corpus. Human-source material still needs record-level privacy/dialect review, while AI output needs a rights check and human review before redistribution or use as verified training/evaluation data. Do not describe the corpus as comprehensive, native-speaker-validated, or a verified benchmark.
