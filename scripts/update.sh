#!/bin/sh
# Gets the newest version of the skills. Run it yourself, or tell your AI "yes, update".
# Every tool that was linked by install.sh sees the new version straight away.
set -e
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
if [ ! -d "$ROOT/.git" ]; then
  echo "This copy was not installed with git, so it cannot update itself."
  echo "Claude Code plugin: run  /plugin marketplace update alex-hormozi-mentor"
  echo "Copied by hand: download the newest copy from https://github.com/austinboth5/Alex-Hormozi-Mentor"
  exit 1
fi
OLD=$(cat "$ROOT/VERSION" 2>/dev/null || echo "?")
git -C "$ROOT" pull --ff-only --quiet
NEW=$(cat "$ROOT/VERSION" 2>/dev/null || echo "?")
rm -f "${XDG_CACHE_HOME:-$HOME/.cache}/hormozi-mentor/latest" 2>/dev/null || true
if [ "$OLD" = "$NEW" ]; then echo "Already on the newest version ($NEW)."; else echo "Updated $OLD -> $NEW. See CHANGELOG.md for what changed."; fi
