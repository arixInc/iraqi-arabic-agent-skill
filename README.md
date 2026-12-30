# Iraqi Arabic Agent Skill and Corpus | مهارة ومدونة اللهجة العراقية

**Copyright © 2026 arixInc.**

## English

This repository contains a portable agent skill for writing, translating, editing, and reviewing Iraqi Arabic, plus the companion corpus project and its instructions.

### Contents

- Skill: `.agents/skills/iraqi-arabic/`
- Portable skill download: `iraqi-arabic.skill` (includes the prepared corpus snapshot under `references/corpus/`)
- Corpus files and instructions: `corpus/Iraqi-Arabic-Corpus/`
- Iraqi Arabic prompt instructions: `corpus/Iraqi-Arabic-Corpus/SYSTEM_PROMPT.txt`
- Original corpus archive: `corpus/Iraqi-Arabic-Corpus.zip`

The corpus is mixed-source and unfinished: it contains 988 unreviewed human-source candidates, 2,161 observed token forms, and 221 AI-generated draft records. No records have been reviewed by Iraqi native speakers. Treat all entries as candidates, not verified dialect examples or a benchmark.

When activated, the skill reads its bundled `SYSTEM_PROMPT.txt` and consults relevant corpus files as references. This supplies context to the agent; it does not train or fine-tune model weights.

### Install the skill

Download the repository ZIP, or clone the repository, then copy `.agents/skills/iraqi-arabic/` to the appropriate agent skill directory.

**Claude Code** (global):

```sh
mkdir -p ~/.claude/skills
cp -R .agents/skills/iraqi-arabic ~/.claude/skills/
```

Invoke with `/iraqi-arabic`.

**Codex** (global):

```sh
mkdir -p ~/.agents/skills
cp -R .agents/skills/iraqi-arabic ~/.agents/skills/
```

Invoke with `$iraqi-arabic` or select it through `/skills`.

**OpenCode** (global):

```sh
mkdir -p ~/.config/opencode/skills
cp -R .agents/skills/iraqi-arabic ~/.config/opencode/skills/
```

For project-level use, place the folder under `.agents/skills/` or `.opencode/skills/`. Invoke it by referring to `@iraqi-arabic`.

**Google Antigravity** (personal):

```sh
mkdir -p ~/.gemini/config/skills
cp -R .agents/skills/iraqi-arabic ~/.gemini/config/skills/
```

For a workspace, keep it under `.agents/skills/`. Invoke with `/iraqi-arabic`.

The standalone `iraqi-arabic.skill` archive and the skill folder above include the prepared corpus snapshot, so installing the skill folder brings those reference files with it.

The included corpus has its own data card and attribution notes. The repository's MIT license applies to the skill and original project documentation only, not corpus records; do not assume the AI-generated records are openly licensed.

## بالعراقي

هذا المستودع بيه مهارة قابلة للنقل لكتابة وترجمة وتحرير ومراجعة اللهجة العراقية، وياها مشروع الـ corpus وتعليماته.

### المحتويات

- المهارة: `.agents/skills/iraqi-arabic/`
- تحميل المهارة المحمولة: `iraqi-arabic.skill` (وتضم نسخة corpus المجهزة ضمن `references/corpus/`)
- ملفات الـ corpus والتعليمات: `corpus/Iraqi-Arabic-Corpus/`
- تعليمات اللهجة العراقية: `corpus/Iraqi-Arabic-Corpus/SYSTEM_PROMPT.txt`
- أرشيف الـ corpus الأصلي: `corpus/Iraqi-Arabic-Corpus.zip`

الـ corpus بعده غير مكتمل ومختلط المصادر: بيه 988 نص مرشح غير مدقق من مصدر بشري، و2,161 صيغة مفردة مرصودة، و221 سجل مسودة مولّد بالذكاء الاصطناعي. ماكو أي سجل مراجع من متحدث عراقي. اعتبرها كلها مواد مرشحة، مو أمثلة لهجية مؤكدة ولا benchmark مدقق.

من تتفعل المهارة، تقرأ `SYSTEM_PROMPT.txt` المرفق وتستعين بملفات الـcorpus ذات العلاقة كمراجع. هذا يزوّد الوكيل بسياق، مو تدريب أو fine-tuning لأوزان النموذج.

### تثبيت المهارة

نزّل ZIP مال المستودع أو استنسخه، وبعدها انسخ `.agents/skills/iraqi-arabic/` إلى مسار المهارات المناسب للوكيل.

**Claude Code** (للمستخدم كله):

```sh
mkdir -p ~/.claude/skills
cp -R .agents/skills/iraqi-arabic ~/.claude/skills/
```

استدعها بـ `/iraqi-arabic`.

**Codex** (للمستخدم كله):

```sh
mkdir -p ~/.agents/skills
cp -R .agents/skills/iraqi-arabic ~/.agents/skills/
```

استدعها بـ `$iraqi-arabic` أو اختَرها من `/skills`.

**OpenCode** (للمستخدم كله):

```sh
mkdir -p ~/.config/opencode/skills
cp -R .agents/skills/iraqi-arabic ~/.config/opencode/skills/
```

للتثبيت داخل مشروع، حطها ضمن `.agents/skills/` أو `.opencode/skills/`، واستدعها بذكر `@iraqi-arabic`.

**Google Antigravity** (تثبيت شخصي):

```sh
mkdir -p ~/.gemini/config/skills
cp -R .agents/skills/iraqi-arabic ~/.gemini/config/skills/
```

أما داخل مساحة عمل، خليها ضمن `.agents/skills/` واستدعها بـ `/iraqi-arabic`.

ملف `iraqi-arabic.skill` المستقل ومجلد المهارة يتضمنان نسخة corpus المجهزة؛ يعني من تثبّت مجلد المهارة تجي وياه ملفات المراجع.

ملفات الـ corpus بيها بطاقة بيانات وملاحظات إسناد خاصة بيها. ترخيص MIT بالمستودع يخص المهارة والوثائق الأصلية فقط، وما يشمل سجلات corpus؛ ولا تعتبر سجلات الذكاء الاصطناعي مرخصة مفتوحاً.
