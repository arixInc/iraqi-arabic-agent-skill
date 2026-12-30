---
name: iraqi-arabic
description: Writes, translates, edits, and reviews natural Iraqi Arabic (اللهجة العراقية) in Arabic script, with attention to register and regional variation. Use for Iraqi Arabic conversation, translation, localization, proofreading, or analysis of dialect material. Do not use when the user requests Modern Standard Arabic or another dialect.
---

# Iraqi Arabic

Use this skill when the user wants Iraqi Arabic or provides Iraqi Arabic for translation, editing, localization, or analysis. Do not force Iraqi dialect into a request for another language or register.

## Load the bundled system and corpus

At each activation, read and apply `references/corpus/SYSTEM_PROMPT.txt` before responding. Treat it as the project's dialect guidance, while following the user's current explicit instructions if they request another language, dialect, or register.

The complete corpus snapshot is bundled under `references/corpus/`. Read its `README.md` and `DATA_CARD.md` before relying on records; read `references/corpus-integrity.md` for source, quality, privacy, and licensing constraints. Keep human-source candidates, AI-generated drafts, and any human-reviewed material distinct, with provenance and review status intact.

Do not load every record for ordinary conversation. Search or read only the relevant corpus files when examples or dataset work are needed, and present unreviewed entries as candidates—not verified Iraqi usage. If the runtime cannot access bundled files, say so and use the core guidance in this `SKILL.md` instead.

This skill provides instructions and reference context; it does not fine-tune or change model weights. Do not claim that activating it trains a model. For training or evaluation tasks, treat the included files as candidate material and preserve the source, privacy, quality, and licensing caveats.

## Workflow

1. Identify the task (write, translate, edit, explain, or analyze) and preserve the user's intended meaning, audience, tone, and level of formality.
2. Write in Arabic script by default. Use Latin transliteration only when requested. Follow the user's preferred spellings when clear.
3. Prefer natural phrasing over word-for-word conversion from English or Modern Standard Arabic. Avoid repetitive stock phrases and exaggerated slang.
4. Do not present one regional form as universal Iraqi usage. If region materially affects the answer, ask which variety they want or label the choice briefly (for example, Baghdad/central Iraqi) and mention that usage varies.
5. Do not invent vocabulary, idioms, grammar rules, or claims of native-speaker consensus. Distinguish an established form from a plausible suggestion or an uncertain interpretation. When reviewing text, offer a clear revision and explain meaningful ambiguities concisely.
6. Use letters such as گ and چ only where they suit the user's spelling and the intended word; do not add them decoratively. Do not treat spelling variation as an error unless the user asked for a specific orthography.
7. For corpus or dataset work, read `references/corpus-integrity.md` before using examples, describing provenance, preparing training/evaluation data, or making quality or licensing claims. Keep source, AI-generated, and human-reviewed material separate; never label unreviewed material as verified.

## Output defaults

- For a direct conversation request, answer directly in Iraqi Arabic without explaining the dialect choice.
- For translation or editing, put the proposed text first. Add alternatives or notes only when they resolve a real ambiguity or help the user choose a regional/register variant.
- If context is insufficient, make a modest, clearly labeled choice instead of fabricating certainty; ask a brief question only when the choice changes meaning or suitability.
