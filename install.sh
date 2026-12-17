#!/usr/bin/env bash
# Install the drawio skill by copying it into an agent's skills directory.
#
#   ./install.sh all | claude | pi
#
# claude: ${CLAUDE_CONFIG_DIR:-~/.claude}/skills/drawio
# pi:     ${PI_CODING_AGENT_DIR:-~/.pi/agent}/skills/drawio
#
# An existing drawio skill at the target is replaced. Re-run after pulling
# to update.
set -eu

src="$(cd "$(dirname "$0")" && pwd)/skills/drawio"

usage() {
  echo "usage: install.sh all|claude|pi" >&2
  exit 2
}

install_to() { # name target-dir
  name=$1
  dest=$2/drawio
  mkdir -p "$2"
  rm -rf "$dest"
  cp -R "$src" "$dest"
  chmod +x "$dest"/scripts/*.py
  echo "$name: installed to $dest"
}

[ $# -eq 1 ] || usage
case "$1" in
  claude) targets="claude" ;;
  pi) targets="pi" ;;
  all) targets="claude pi" ;;
  *) usage ;;
esac

for t in $targets; do
  case "$t" in
    claude) install_to claude "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills" ;;
    pi) install_to pi "${PI_CODING_AGENT_DIR:-$HOME/.pi/agent}/skills" ;;
  esac
done

# python3 on macOS and Linux; on Windows often python or py, and python3 may be a store stub
py=""
for cand in python3 python py; do
  if "$cand" -c 'import sys; sys.exit(sys.version_info < (3, 8))' >/dev/null 2>&1; then
    py=$cand
    break
  fi
done

echo
if [ -z "$py" ]; then
  echo "Python 3.8 or later is required to run the skill's scripts"
  exit 1
fi
"$py" "$src/scripts/check.py" || echo "draw.io is required: see skills/drawio/references/install.md"
