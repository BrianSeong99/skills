# Writing and improving skills

## Principles

1. **Methodology, not memory.** A skill here must work for anyone. No names, employers, private projects, accounts or personal preferences. If an example needs specifics, invent neutral ones or use well-known public cases.
2. **The description is the trigger.** The agent decides whether to load a skill from `name` and `description` alone. Say what it does and when to use it, including phrasings people actually use. Lean slightly pushy; skills tend to under-trigger.
3. **Explain why, not just what.** Instructions that give reasons generalize better than rules in capital letters.
4. **Progressive disclosure.** Keep `SKILL.md` under ~500 lines. Move detail into `references/` and point to it with a sentence saying when to read it.
5. **One skill, one job.** If a skill starts doing two unrelated things, split it.

## Adding a skill

```bash
cp -r template skills/<skill-name>
# edit skills/<skill-name>/SKILL.md (name must equal the folder name)
python3 scripts/validate.py
```

Then add it to the table in `README.md` and to `.claude-plugin/marketplace.json`.

## The improvement loop

1. **Use it on real questions.** Note where the output was shallow, too long, off-target, or didn't trigger.
2. **Capture the failure as an eval.** Add the prompt to `evals/evals.json` with what a good answer would do (`expected_output`) and checkable `assertions`. Include should-not-trigger or should-stay-short cases too.
3. **Change the smallest thing.** Usually one sentence in the stance, one step, or the description. Big rewrites hide which change helped.
4. **Re-run the evals.** Run each prompt with the skill loaded (and, for important changes, without it as a baseline). Check the assertions. Tools like Anthropic's `skill-creator` can automate runs and description tuning.
5. **Log it.** Add a line to `CHANGELOG.md`: what failed, what changed. Bump the version in `marketplace.json` for user-visible changes.

## Before you commit

- `python3 scripts/validate.py` passes.
- No personal or confidential information (the validator flags common patterns, but read the diff).
- Links inside the skill point to files that exist.
