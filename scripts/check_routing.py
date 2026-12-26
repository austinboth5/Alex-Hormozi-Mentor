#!/usr/bin/env python3
"""Check the skills are wired up correctly.

Run from the repo root:  python3 scripts/check_routing.py

Checks:
1. Every skill folder has a SKILL.md whose name matches the folder.
2. Every lookup-table row points at a part file that exists.
3. Every section named in a row exists as a heading or bold label in that part.
4. Every `hormozi-*` skill mentioned anywhere exists.
5. Every row in tests/routing-phrases.md points at a real skill, part, and section.
6. VERSION matches plugin.json, and dist/ is freshly built.
7. The shared "How to talk" and "Updates" blocks are identical in every skill.
"""
import glob
import os
import re
import sys

problems = []
skills = sorted(os.path.dirname(p) for p in glob.glob("skills/*/SKILL.md"))
names = {os.path.basename(s) for s in skills}


def labels(path):
    text = open(path).read()
    heads = [re.sub(r"^#+\s*", "", l).strip().lower() for l in text.splitlines() if l.startswith("#")]
    bold = [b.lower() for b in re.findall(r"\*\*(.+?)\*\*", text)]
    return heads, bold


def section_exists(path, section):
    heads, bold = labels(path)
    s = section.strip().lower()
    return any(s in h or h in s for h in heads) or any(s.rstrip(".") in b for b in bold)


for skill in skills:
    text = open(f"{skill}/SKILL.md").read()
    m = re.search(r"^name:\s*(.+)$", text, re.M)
    if not m or m.group(1).strip() != os.path.basename(skill):
        problems.append(f"{skill}: name in SKILL.md does not match folder")
    if not re.search(r"^description:\s*\S", text, re.M):
        problems.append(f"{skill}: missing description")
    for line in text.splitlines():
        row = re.match(r"\|(.+?)\|\s*`(parts/[a-z0-9-]+\.md)`\s*\|(.+?)\|\s*$", line)
        if not row:
            continue
        part = os.path.join(skill, row.group(2))
        if not os.path.exists(part):
            problems.append(f"{skill}: missing part file {row.group(2)}")
            continue
        for section in row.group(3).split(";"):
            if not section_exists(part, section):
                problems.append(f"{skill}: '{section.strip()}' not found in {row.group(2)}")

for path in glob.glob("skills/**/*.md", recursive=True) + ["README.md", "CLAUDE.md"]:
    if not os.path.exists(path):
        continue
    for ref in set(re.findall(r"`(hormozi-[a-z-]+)`", open(path).read())):
        if ref not in names:
            problems.append(f"{path}: mentions unknown skill {ref}")

tests = "tests/routing-phrases.md"
count = 0
if os.path.exists(tests):
    for line in open(tests):
        row = re.match(r"\|\s*\d+\s*\|(.+?)\|\s*`(hormozi-[a-z-]+)`\s*\|(.*?)\|(.*?)\|\s*$", line)
        if not row:
            continue
        count += 1
        skill, part, section = row.group(2), row.group(3).strip().strip("`"), row.group(4).strip()
        if skill not in names:
            problems.append(f"{tests}: unknown skill {skill}")
            continue
        if part in ("", "-"):
            continue
        path = f"skills/{skill}/{part}"
        if not os.path.exists(path):
            problems.append(f"{tests}: missing {path}")
        elif section not in ("", "-") and not section_exists(path, section):
            problems.append(f"{tests}: '{section}' not found in {path}")

# 6. The version number is the same everywhere, and the one-file copies are fresh.
import json
import subprocess

version = open("VERSION").read().strip() if os.path.exists("VERSION") else ""
plugin_version = json.load(open(".claude-plugin/plugin.json")).get("version")
if version != plugin_version:
    problems.append(f"VERSION says {version!r} but .claude-plugin/plugin.json says {plugin_version!r}")
if subprocess.run([sys.executable, "scripts/build_bundles.py", "--check"], capture_output=True).returncode != 0:
    problems.append("dist/ is out of date. Run: python3 scripts/build_bundles.py")

# 7. The "How to talk" and "Updates" blocks are the same in every skill.
for title in ("How to talk", "Updates"):
    seen = set()
    for s in skills:
        m = re.search(r"## " + title + r"\n.*?\n(?=## )", open(f"{s}/SKILL.md").read(), re.S)
        seen.add(m.group(0) if m else None)
    if len(seen) != 1 or None in seen:
        problems.append(f"The '{title}' block is missing or differs between skills")

if problems:
    print("\n".join(problems))
    sys.exit(1)
print(f"OK: {len(skills)} skills, {count} test phrases, all links resolve.")
