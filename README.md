# Iraqi Arabic Agent Skill | مهارة اللهجة العراقية

**Copyright © 2026 arixInc.**

## English

A portable agent skill for writing, translating, editing, and reviewing Iraqi Arabic. It aims for natural phrasing, appropriate formality, and respect for regional variation.

The skill lives at `.agents/skills/iraqi-arabic/`. The repository does **not** include corpus records or training files.

### Install

Download the repository ZIP from GitHub, or clone it, then copy the complete `iraqi-arabic` folder to the location used by your agent.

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

For project-level use, place it under `.agents/skills/` or `.opencode/skills/`. Invoke it by referring to `@iraqi-arabic`.

**Google Antigravity** (personal):

```sh
mkdir -p ~/.gemini/config/skills
cp -R .agents/skills/iraqi-arabic ~/.gemini/config/skills/
```

For a workspace, keep it under `.agents/skills/`. Invoke with `/iraqi-arabic`.

Other agents that support the `SKILL.md` directory format can use the same folder; copy it to their documented skills directory.

## بالعراقي

هاي مهارة قابلة للنقل لكتابة وترجمة وتحرير ومراجعة اللهجة العراقية، وتركّز على التعبير الطبيعي ومستوى الرسمية المناسب ومراعاة اختلاف اللهجات حسب المنطقة.

مكان المهارة هو `.agents/skills/iraqi-arabic/`. المستودع **ما بيه نصوص corpus ولا ملفات تدريب**.

### التثبيت

نزّل المستودع ZIP من GitHub أو استنسخه، وبعدها انسخ مجلد `iraqi-arabic` كامل لمكان المهارات الخاص بالوكيل.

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

للتثبيت داخل مشروع، حطها ضمن `.agents/skills/` أو `.opencode/skills/`. تگدر تستدعيها بذكر `@iraqi-arabic`.

**Google Antigravity** (تثبيت شخصي):

```sh
mkdir -p ~/.gemini/config/skills
cp -R .agents/skills/iraqi-arabic ~/.gemini/config/skills/
```

أما داخل مساحة عمل، خليها ضمن `.agents/skills/`. استدعها بـ `/iraqi-arabic`.

أي وكيل يدعم مجلدات `SKILL.md` يگدر يستخدم نفس المجلد؛ انسخه إلى مسار المهارات الموثق عنده.
