# Corpus status and release boundary

The repository includes the mixed-source corpus files under `corpus/Iraqi-Arabic-Corpus/` and the original archive at `corpus/Iraqi-Arabic-Corpus.zip`. The portable `iraqi-arabic.skill` package now bundles a prepared corpus snapshot under `references/corpus/`, and reads the bundled `SYSTEM_PROMPT.txt` when activated. This provides reference context; it does not fine-tune model weights. The corpus itself is an intermediate project, not a native-speaker-verified dataset.

## Snapshot

- 988 human-source Arabic-script candidate rows, all unreviewed.
- 2,161 observed Arabic token forms without glosses (a frequency inventory, not a dictionary).
- 221 AI-generated draft records: 35 vocabulary, 63 sentences, 12 conversations, 51 translation pairs, 40 preference pairs, and 20 tests.
- 102/12/12 AI-only SFT train/validation/test records.
- Zero records reviewed by an Iraqi native speaker.
- Five phone-like sequences were redacted in the prepared package; record-level privacy review remains incomplete.

## Provenance and rights

The human-source candidates derive from Ebubekir Siddik Kul, [Organic Iraqi Arabic Dialect Dataset (sample)](https://huggingface.co/datasets/ebubekr53/organic-iraqi-arabic-dialect-dataset). The upstream dataset card declares CC BY 4.0. Retain attribution and verify applicable upstream terms when redistributing its records; the dataset-level label does not verify every row's dialect or privacy status.

The AI drafts were generated using `gpt-6-luna`. The project's notes mark them `origin: ai_generated` and `native_review_status: not_reviewed`; their redistribution terms were not separately assessed. No open license is asserted for those drafts. The root MIT license does not apply to the corpus records; consult the data card and attribution file in the corpus folder.

## Limitations

Treat the human-source material as a review queue and the AI data as unverified suggestions. Do not report the corpus as comprehensive, native-speaker-validated, or a verified evaluation set. The included records need dialect, privacy, quality, and rights review before being used as authoritative training/evaluation data or redistributed under a new license.
