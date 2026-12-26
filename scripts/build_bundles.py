#!/usr/bin/env python3
"""Build one-file copies of each skill for chat apps that cannot read folders.

Run from the repo root:
    python3 scripts/build_bundles.py           write dist/<skill>.md
    python3 scripts/build_bundles.py --check   fail if dist/ is out of date

Each file in dist/ is a skill's SKILL.md followed by all of its part files.
Upload it to a chat app (a Grok project, a Perplexity Space, a ChatGPT project,
a Gemini Gem) as a knowledge file. Never edit dist/ by hand.
"""
import glob
import os
import re
import sys

REPO = "https://github.com/austinboth5/Alex-Hormozi-Mentor"
RAW = "https://raw.githubusercontent.com/austinboth5/Alex-Hormozi-Mentor/main/VERSION"


def build(skill_dir, version):
    name = os.path.basename(skill_dir)
    skill = open(os.path.join(skill_dir, "SKILL.md")).read()
    skill = re.sub(r"\A---\n.*?\n---\n", "", skill, flags=re.S).lstrip("\n")
    out = [
        f"<!-- Built by scripts/build_bundles.py. Do not edit. Version {version}. -->",
        "",
        f"# {name}, version {version} (one-file copy)",
        "",
        "How to use this file, for the AI reading it:",
        "",
        "- This is one skill from the unofficial Hormozi Mentor set. The first section is the guide and lookup table. The sections after it, each starting with a line like `# FILE: parts/<name>.md`, are the part files the lookup table points to. When the guide says to open a part, read that section of this file.",
        f"- When the guide sends the user to another `hormozi-*` skill, that skill is a separate file in {REPO}/tree/main/dist. If it has not been uploaded, say which file to add.",
        f"- Updates: this copy is version {version}. If you can browse the web, read {RAW} once per conversation. If the number there is higher, tell the user in one sentence that a newer copy is at {REPO}/tree/main/dist, then carry on. If you cannot browse, skip this.",
        "",
        "---",
        "",
        skill.rstrip("\n"),
    ]
    for part in sorted(glob.glob(os.path.join(skill_dir, "parts", "*.md"))):
        out += ["", "---", "", f"# FILE: parts/{os.path.basename(part)}", "", open(part).read().rstrip("\n")]
    return "\n".join(out) + "\n"


def main():
    check = "--check" in sys.argv
    version = open("VERSION").read().strip()
    stale = []
    os.makedirs("dist", exist_ok=True)
    wanted = set()
    for skill_dir in sorted(os.path.dirname(p) for p in glob.glob("skills/*/SKILL.md")):
        path = os.path.join("dist", os.path.basename(skill_dir) + ".md")
        wanted.add(path)
        text = build(skill_dir, version)
        current = open(path).read() if os.path.exists(path) else None
        if current != text:
            stale.append(path)
            if not check:
                open(path, "w").write(text)
    for extra in set(glob.glob("dist/*.md")) - wanted:
        stale.append(extra)
        if not check:
            os.remove(extra)
    if check and stale:
        print("dist/ is out of date. Run: python3 scripts/build_bundles.py")
        for s in stale:
            print("  " + s)
        sys.exit(1)
    print(f"dist/ {'is up to date' if check else 'built'}: {len(wanted)} files, version {version}.")


if __name__ == "__main__":
    main()
