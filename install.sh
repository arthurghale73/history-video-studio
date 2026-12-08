#!/usr/bin/env bash
# One-step install (or update) of history-video-studio for Claude Code.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
command -v claude >/dev/null || { echo "Claude Code is not installed (command 'claude' not found)."; exit 1; }
command -v python3 >/dev/null || { echo "python3 is not installed. Install it first: brew install python"; exit 1; }

# Older separate copies would duplicate the plugin's skills: move them aside (nothing is deleted).
backup="$HOME/.claude/skills-backup-$(date +%Y%m%d-%H%M%S)"
for s in video-studio sound-design media-rights credit-guard channel-learning; do
  if [ -d "$HOME/.claude/skills/$s" ]; then
    mkdir -p "$backup"; mv "$HOME/.claude/skills/$s" "$backup/"; echo "Moved old $s to $backup"
  fi
done

claude plugin uninstall history-video-studio@sheraveer-local >/dev/null 2>&1 || true
claude plugin marketplace remove sheraveer-local >/dev/null 2>&1 || true
claude plugin marketplace add "$here"
claude plugin install history-video-studio@sheraveer-local
echo "Done. Close Claude Code and start it again."
