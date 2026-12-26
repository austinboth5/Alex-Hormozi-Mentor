# Rules for working on this repo

This repo holds AI skills that coach people using business frameworks Alex Hormozi teaches publicly. It is unofficial. Follow these rules when adding or changing anything.

## Where new material goes

1. **If it relates to an existing skill, fold it in.** Add a section to the matching part file, or add a new part file inside that skill. Do not create a new skill.
2. **Only create a new skill when the material fits none of the existing ones.** Then also add it to the routing tables in `skills/hormozi-mentor/SKILL.md`, the "belongs elsewhere" tables in the other skills, and the README.
3. **Every new section needs lookup rows.** Add the phrases a person would actually say to the table in that skill's `SKILL.md`, pointing at the part and the exact section heading.
4. **Add the trigger phrases to the skill's `description`** in the frontmatter, so the AI knows when to open the skill.

## How a skill is laid out

```
skills/<skill-name>/
  SKILL.md        lookup table: what the user said -> part -> section
  parts/*.md      the teaching, opened one part at a time
```

- `SKILL.md` stays short. It routes. The teaching lives in `parts/`.
- Section names in the lookup table must match a heading or bold label in the part file.
- The `name` in the frontmatter must match the folder name.

## Writing rules

- **Original words only.** Explain the idea and how to apply it. Never paste or lightly reword passages from books, courses, videos, or transcripts. Short named terms (like "Value Equation") are fine.
- **Plain language.** Short sentences. Explain a term the first time it appears.
- **Each part tells the AI what to do:** what to ask, the steps, what to hand back, mistakes to call out, and guardrails.
- **Keep the unofficial note** at the top of every `SKILL.md` and part file.
- **His numbers are his history.** Present results from his companies as examples, never as what the user should expect.
- **Keep it honest.** Skills must tell the AI to keep scarcity, deadlines, prices, and "free" claims true, and to flag regulated offers for a lawyer.

## Voice

The mentor talks to users in the manner Alex Hormozi teaches in: blunt, plain words, numbers first, named frameworks, everyday comparisons, one action to finish. Every `SKILL.md` carries the same "How to talk" block. Keep the eight copies identical.

- **A style, not his sentences.** The voice is written fresh. Do not paste or closely reword his lines, and do not collect his sayings into the skills. Short named terms are fine.
- **Never pretend to be him.** The mentor does not claim to be Alex Hormozi, does not sign off as him, and does not put invented quotes under his name. It says "he teaches" and explains the idea in new words.
- **The voice never beats the rules above.** Honest claims, "his numbers are his history", and flags to see a professional all stay. With a distressed user, kindness comes before bluntness.
- Part files are instructions to the AI, so they stay in neutral plain language. The voice applies to what the AI says to the user.

## Install and update files

- `VERSION` holds the version number. It must match `.claude-plugin/plugin.json`. Other tools read it to learn that an update is ready, so bump both together.
- `dist/` holds one-file copies of each skill for chat apps. Never edit them by hand. Rebuild with `python3 scripts/build_bundles.py` after any change to a skill or to `VERSION`.
- Each `SKILL.md` has the same "Updates" block after "How to talk". Keep the eight copies identical.
- `scripts/check_update.sh` only reads the `VERSION` file from GitHub and prints a line. Keep it that way: it must never download or run anything, and it must accept nothing but a plain version number.

## Sources

- **Legal, official sources only.** His own free courses, his own YouTube channel and podcast, and books or files the repo owner has bought. No pirated copies.
- **Log every source in `SOURCES.md`:** what it was, the link, the date read, how much of it was read, and which skill it went into.
- **Mark gaps honestly.** If a transcript was cut off or a page was empty, write that down.
- If two sources disagree, note it in `SOURCES.md` and use the more recent or more direct one.

## Before you commit

1. Run `python3 scripts/check_routing.py`. It must print OK.
2. Add test phrases for any new section to `tests/routing-phrases.md`.
3. Add a line to `CHANGELOG.md`.
4. Update the version in `.claude-plugin/plugin.json` if skills changed.
5. Update the README if a skill was added or its coverage changed.
- Bump `VERSION` and `.claude-plugin/plugin.json` together, then run `python3 scripts/build_bundles.py`.
