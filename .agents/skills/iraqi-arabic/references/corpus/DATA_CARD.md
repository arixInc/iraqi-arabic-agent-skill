# Data card

## Identity and scope

**Name:** Iraqi Arabic Language Corpus

This release combines one human-authored source sample with clearly separated AI-generated drafts. It is a usable intermediate corpus package, not a fully validated dataset. No Iraqi native-speaker review was performed.

## Human source

The bundled human-source text derives from [Organic Iraqi Arabic Dialect Dataset (sample)](https://huggingface.co/datasets/ebubekr53/organic-iraqi-arabic-dialect-dataset) by Ebubekir Siddik Kul. The Hugging Face card declares CC BY 4.0 and says the content consists of spontaneous user text. This project does not independently verify the collection method or every record's dialect. The published sample contains malformed, isolated, formal, mixed, and likely non-Iraqi material.

The derived sentence file contains 988 Arabic-script candidates after whitespace normalization and replacement of five phone-like sequences with `[محذوف]`. Twelve rows with no Arabic script were excluded. All retained rows are `candidate_unreviewed`. The original unsanitized CSV is not bundled.

The observed-form vocabulary inventory contains 2161 forms and frequencies extracted from the candidates. It contains no generated meanings or regional claims.

## AI-generated drafts

The AI model used was `gpt-6-luna`. It generated 221 rows across vocabulary, sentences, conversations, translation pairs, preference pairs, and tests. Every row is tagged `origin: ai_generated`, with `native_review_status: not_reviewed` and null dialect confidence. AI-generated vocabulary entries are suggestions, not confirmed lexicographic attestations. The generated test answers and explanations have not been independently verified. Redistribution terms for the AI output were not separately assessed.

## Training files

The SFT splits contain AI-generated source records only: 102 train, 12 validation, and 12 test examples. Splits use a deterministic source-ID hash. Human-source candidates are excluded because they have not passed dialect and privacy review. These splits are not a substitute for an independently collected human test set.

## Counts and gaps

The project has 0 human-reviewed records. It does not reach the requested targets of 10,000 annotated lexical entries, 20,000 approved sentences, 2,000 conversations, 10,000 human-verified parallel pairs, 5,000 preference pairs, or 5,000 verified tests.

## Recommended use

Use the human source only as a review queue. Treat the AI data as candidate training material that needs native-speaker editing, especially regional attribution, lexical definitions, translation naturalness, and test answer correctness. Do not report the corpus as human-verified or as an exhaustive representation of Iraqi Arabic.
