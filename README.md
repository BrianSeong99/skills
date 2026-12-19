# Skills

A small, growing collection of [Agent Skills](https://agentskills.io) for thinking and working with AI agents. Each skill is a folder with a `SKILL.md` and optional references. They follow the open Agent Skills format, so they work in Claude (apps, Claude Code, API) and other agents that read `SKILL.md`.

The focus is methodology: reusable ways of thinking, not personal workflows.

## Skills

| Skill | What it does |
|---|---|
| [problem-essence](skills/problem-essence) | Gets from a fuzzy question to its essence: restate, classify, dig, decompose, strip assumptions, test. |

## Install

**Claude Code (plugin marketplace)**

```
/plugin marketplace add BrianSeong99/skills
/plugin install thinking-skills@open-thinking-skills
```

**Claude Code (manual)**

```bash
git clone https://github.com/BrianSeong99/skills.git
cp -r skills/skills/problem-essence ~/.claude/skills/
```

**Claude apps**: download `problem-essence.skill` from the [Releases](../../releases) page (or run `scripts/package.sh`) and upload it under Settings → Capabilities → Skills.

**Other agents**: copy the skill folder into the agent's skills directory (for example `.cursor/skills/`, `~/.codex/skills/`).

## Repo layout

```
.
├── skills/                 # one folder per skill
│   └── <skill-name>/
│       ├── SKILL.md        # required: frontmatter + instructions
│       ├── references/     # optional: loaded on demand
│       └── evals/          # test prompts used to iterate
├── template/               # starting point for a new skill
├── scripts/
│   ├── validate.py         # checks frontmatter, naming, links
│   └── package.sh          # builds dist/<skill>.skill zips
├── .claude-plugin/         # marketplace manifest for Claude Code
├── CONTRIBUTING.md         # how skills are written and improved
└── CHANGELOG.md
```

## How skills here are improved

Every skill is treated as a living document. The loop is in [CONTRIBUTING.md](CONTRIBUTING.md): use it on real questions, record where it failed in `evals/`, change the smallest thing that fixes it, re-run the evals, log the change in the changelog.

---

## 中文说明

这是一个公开的 Agent Skills 合集，只收录通用的方法论，不包含个人信息。每个 skill 是一个带 `SKILL.md` 的文件夹，遵循开放的 Agent Skills 格式，可以在 Claude 和其他支持该格式的 agent 中使用。

改进方式：在真实问题上使用 → 把失败的案例写进 `evals/` → 只改能修复问题的最小部分 → 重新跑 evals → 在 CHANGELOG 里记录。

## License

MIT. See [LICENSE](LICENSE).
