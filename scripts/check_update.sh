#!/bin/sh
# Tells you when a newer version of these skills is out. It only reads one small
# file from GitHub (the VERSION file) and prints a line. It never changes anything.
#
#   sh scripts/check_update.sh          print a line if an update is ready
#   sh scripts/check_update.sh --hook   same, as JSON for a Claude Code plugin hook
#   sh scripts/check_update.sh --force  skip the once-a-day cache
#
# Turn it off:  export HORMOZI_MENTOR_NO_UPDATE_CHECK=1

[ -n "${HORMOZI_MENTOR_NO_UPDATE_CHECK:-}" ] && exit 0

URL="https://raw.githubusercontent.com/austinboth5/Alex-Hormozi-Mentor/main/VERSION"
MODE="${1:-}"
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." 2>/dev/null && pwd) || exit 0
[ -f "$ROOT/VERSION" ] || exit 0
LOCAL=$(tr -d ' \n\r' < "$ROOT/VERSION")

valid() { printf '%s' "$1" | grep -Eq '^[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4}$'; }
valid "$LOCAL" || exit 0

CACHE_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/hormozi-mentor"
CACHE="$CACHE_DIR/latest"
REMOTE=""
if [ "$MODE" != "--force" ] && [ -f "$CACHE" ] && [ -n "$(find "$CACHE" -mmin -1440 2>/dev/null)" ]; then
  REMOTE=$(tr -d ' \n\r' < "$CACHE")
fi
if ! valid "$REMOTE"; then
  command -v curl >/dev/null 2>&1 || exit 0
  REMOTE=$(curl -fsSL --max-time 4 "$URL" 2>/dev/null | head -c 20 | tr -d ' \n\r') || exit 0
  # The answer comes from the internet, so accept nothing but a plain version number.
  valid "$REMOTE" || exit 0
  mkdir -p "$CACHE_DIR" 2>/dev/null && printf '%s\n' "$REMOTE" > "$CACHE" 2>/dev/null
fi

NEWER=$(printf '%s %s\n' "$LOCAL" "$REMOTE" | awk '{
  split($1, a, "."); split($2, b, ".");
  for (i = 1; i <= 3; i++) { if (b[i] + 0 > a[i] + 0) { print "yes"; exit } if (b[i] + 0 < a[i] + 0) exit }
}')
[ "$NEWER" = "yes" ] || exit 0

if [ "$MODE" = "--hook" ]; then
  MSG="Hormozi Mentor skills: version $REMOTE is ready (you have $LOCAL). To update, run: /plugin marketplace update alex-hormozi-mentor"
  printf '{"systemMessage":"%s","hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"%s Mention this to the user once, in one sentence, then carry on. Do not update without their yes."}}\n' "$MSG" "$MSG"
else
  echo "Hormozi Mentor skills: version $REMOTE is ready (you have $LOCAL). To update, run: sh $ROOT/scripts/update.sh"
fi
exit 0
