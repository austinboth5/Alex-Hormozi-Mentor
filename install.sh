#!/bin/sh
# Installs the Hormozi Mentor skills for AI tools that read "Agent Skills" (folders with a SKILL.md).
#
# What it does:
#   1. Puts one copy of this repo in ~/.hormozi-mentor (with git, so it can update).
#   2. Links the eight skills into ~/.agents/skills, the shared folder that Codex,
#      Gemini CLI and GitHub Copilot read, and into ~/.claude/skills if you use Claude Code.
# It never overwrites a folder that is already there. Run it again any time; it is safe.
#
# Remove:  sh ~/.hormozi-mentor/install.sh --uninstall
set -e

REPO="${HORMOZI_MENTOR_REPO:-https://github.com/austinboth5/Alex-Hormozi-Mentor.git}"
DIR="$HOME/.hormozi-mentor"
SKILLS="hormozi-mentor hormozi-offers hormozi-leads hormozi-sales hormozi-money hormozi-scale hormozi-team hormozi-founder"

targets() {
  echo "$HOME/.agents/skills"
  [ -d "$HOME/.claude" ] && echo "$HOME/.claude/skills"
  return 0
}

if [ "${1:-}" = "--uninstall" ]; then
  for T in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
    for S in $SKILLS; do
      if [ -L "$T/$S" ]; then rm "$T/$S" && echo "Removed link $T/$S"; fi
    done
  done
  echo "Links removed. To delete the copy too, remove the folder $DIR yourself."
  exit 0
fi

command -v git >/dev/null 2>&1 || { echo "git is needed. Install git, then run this again."; exit 1; }

if [ -d "$DIR/.git" ]; then
  git -C "$DIR" pull --ff-only --quiet || echo "Could not update $DIR. Using the copy that is there."
elif [ -e "$DIR" ]; then
  echo "$DIR already exists and is not a git copy of the skills. Move it away, then run this again."; exit 1
else
  git clone --quiet "$REPO" "$DIR"
fi

for T in $(targets); do
  mkdir -p "$T"
  for S in $SKILLS; do
    if [ -L "$T/$S" ]; then
      ln -sfn "$DIR/skills/$S" "$T/$S"
    elif [ -e "$T/$S" ]; then
      echo "Skipped $T/$S: a folder with that name is already there (not made by this installer)."
    else
      ln -s "$DIR/skills/$S" "$T/$S"
    fi
  done
  echo "Linked the skills into $T"
done

echo
echo "Installed version $(cat "$DIR/VERSION")."
echo "Start a new session in your AI tool and say: mentor me on my business"
echo "Update later with:  sh $DIR/scripts/update.sh"
