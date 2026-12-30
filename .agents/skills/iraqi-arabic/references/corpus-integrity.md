# Corpus integrity and provenance

Read this file whenever the task uses corpus examples, creates training/evaluation material, or makes claims about this project's sources, quality, or licensing.

## Project snapshot

The companion Iraqi Arabic Corpus project is an intermediate, mixed-source package—not a verified benchmark. Its recorded contents include 988 unreviewed human-source Arabic-script candidates, an inventory of 2,161 observed token forms without glosses, and 221 AI-generated draft records: 35 vocabulary entries, 63 sentences, 12 conversations, 51 translation pairs, 40 preference pairs, and 20 tests. No record has been reviewed by an Iraqi native speaker. The generated SFT splits (102 train, 12 validation, 12 test) use AI-generated items only.

The human-source candidates derive from Ebubekir Siddik Kul, *Organic Iraqi Arabic Dialect Dataset (sample)*: https://huggingface.co/datasets/ebubekr53/organic-iraqi-arabic-dialect-dataset. Its dataset card declares CC BY 4.0. That license declaration does not establish the dialect identity or privacy suitability of each row. Five phone-like sequences were redacted in the prepared package, but record-level privacy and dialect review remain incomplete.

The AI drafts were generated with `gpt-6-luna`, are marked `origin: ai_generated` and `native_review_status: not_reviewed`, and have no independently assessed redistribution license in the project notes. Do not assign or imply an open license for them without checking the applicable service terms and rights first.

## Safe handling rules

- Treat human-source rows as review candidates, not as verified examples or representative coverage of Iraq.
- Treat AI-generated entries as unverified suggestions. Check grammar, naturalness, meaning, answer keys, regional attribution, and rights before reuse.
- Preserve provenance and review status on every record. Never merge sources without retaining origin metadata.
- Before any further external redistribution, perform privacy and licensing review and retain required attribution. The bundled release is a prepared snapshot, not a record-level privacy or rights clearance; do not add the unsanitized upstream CSV or unredacted phone-like sequences.
- Do not claim that the project is native-speaker validated, comprehensive, or suitable as a verified evaluation set.
- The portable `iraqi-arabic` skill includes a copy of the prepared corpus under `references/corpus/`. This bundled snapshot does not grant new rights, verify records, or replace the repository's `CORPUS_STATUS.md`; synchronize it with the repository source when preparing future releases.
