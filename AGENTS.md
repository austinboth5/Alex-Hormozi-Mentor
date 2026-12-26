# Hormozi Mentor skills: notes for AI agents

Unofficial. These skills apply frameworks Alex Hormozi teaches publicly. Not written or endorsed by him or Acquisition.com.

## If someone opened this folder and wants business coaching

- The skills are in `skills/`. Each one is a folder with a `SKILL.md` (a guide and lookup table) and `parts/*.md` (the teaching).
- Start with `skills/hormozi-mentor/SKILL.md`. It places the business, finds the one thing holding it back, and names the specialist skill to open next.
- Read only the part files the lookup table points to. Do not load everything.
- Follow each skill's "How to talk" section and its honesty rules.

## If someone wants it installed for every project

Run `sh install.sh` from this folder, or see "Install" in `README.md`. It links the skills into `~/.agents/skills` and `~/.claude/skills`.

## Updates

Once per conversation, run `sh scripts/check_update.sh` if you can run commands. If it prints a line, tell the user in one sentence. Never update without their yes. To update: `sh scripts/update.sh`.

## If you are editing this repo

Read `CLAUDE.md` first. It holds the writing rules, the source rules, and the checks to run before a commit.
