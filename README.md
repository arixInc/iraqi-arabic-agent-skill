# Iraqi Arabic Agent Skill / مهارة اللهجة العراقية

A portable [Agent Skills](https://agentskills.io) skill for writing, translating, editing, and reviewing Iraqi Arabic while respecting register and regional variation. It uses the standard directory format: `.agents/skills/iraqi-arabic/SKILL.md`.

This repository contains the skill instructions and a short provenance note only. It does **not** include the corpus rows or training files.

## Install

Download this repository as a ZIP from GitHub, or clone it, then copy `.agents/skills/iraqi-arabic/` into a skill directory supported by your agent.

### Claude Code (if “Cloud Code” meant Claude Code)

```sh
mkdir -p ~/.claude/skills
cp -R .agents/skills/iraqi-arabic ~/.claude/skills/
```

Use `/iraqi-arabic` in Claude Code.

### Codex

```sh
mkdir -p ~/.agents/skills
cp -R .agents/skills/iraqi-arabic ~/.agents/skills/
```

Codex discovers user skills under `~/.agents/skills/`. You can also put the folder under `.agents/skills/` in a repository. Mention `$iraqi-arabic` or choose it through `/skills`.

### OpenCode

For a global installation, either use the shared Agent Skills location or OpenCode's native location:

```sh
mkdir -p ~/.config/opencode/skills
cp -R .agents/skills/iraqi-arabic ~/.config/opencode/skills/
```

For a project install, keep it under `.agents/skills/` (supported compatibility path) or `.opencode/skills/`. Invoke it by referring to `@iraqi-arabic`.

### Google Antigravity

The repository's `.agents/skills/` path is the shareable workspace location. To install it personally in Antigravity:

```sh
mkdir -p ~/.gemini/config/skills
cp -R .agents/skills/iraqi-arabic ~/.gemini/config/skills/
```

Invoke it with `/iraqi-arabic`. The personal cross-tool path `~/.agents/skills/` is also supported.

### Other Agent Skills-compatible agents

Use the agent's documented skills directory and copy the complete `iraqi-arabic/` folder, preserving `SKILL.md` and `references/`. Paths and manual invocation syntax vary by product/version; consult that agent's current documentation.

## What it does

The skill defaults to Arabic script, avoids literal translations and exaggerated slang, follows the user's spelling preferences, and treats Iraqi varieties as regionally diverse. It does not contain scripts, dependencies, or corpus examples.

## Data and licensing

The `LICENSE` applies to the original skill instructions and documentation in this repository. It does not license upstream datasets or AI-generated corpus rows. See [`CORPUS_STATUS.md`](CORPUS_STATUS.md) for provenance and why the existing dataset is excluded.

## Official compatibility references

- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Codex skills](https://developers.openai.com/codex/skills)
- [OpenCode skills](https://opencode.ai/docs/skills/)
- [Antigravity agent skills](https://antigravity.google/docs/skills/)

---

## بالعراقي

هاي مهارة قابلة للنقل لكتابة وترجمة وتحرير ومراجعة اللهجة العراقية، مع مراعاة اختلاف المناطق ومستوى الرسمية. ملف المهارة موجود بمسار `.agents/skills/iraqi-arabic/SKILL.md` القياسي، والمستودع **ما يتضمن صفوف corpus ولا ملفات التدريب**.

للتثبيت، نزّل المستودع ZIP أو استنسخه، وبعدها انسخ مجلد `.agents/skills/iraqi-arabic/` إلى مجلد المهارات المناسب للوكيل. تعليمات Claude Code وCodex وOpenCode وAntigravity أعلاه؛ مسارات الاستدعاء أو التثبيت ممكن تتغير حسب إصدار الأداة.

ترخيص `LICENSE` يخص تعليمات المهارة والوثائق المكتوبة لهذا المستودع فقط، وما يمنح ترخيصاً لبيانات المصدر أو النصوص المولدة بالذكاء الاصطناعي. راجع [`CORPUS_STATUS.md`](CORPUS_STATUS.md) للتفاصيل.
