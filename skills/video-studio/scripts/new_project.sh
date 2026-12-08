#!/bin/bash
# Usage: new_project.sh <video-name>   (creates under $VIDEO_HOME, default ~/video-studio)
set -e
name="$1"
case "$name" in ""|*/*|.*) echo "Usage: new_project.sh <video-name>  (no slashes)"; exit 1;; esac
dir="${VIDEO_HOME:-$HOME/video-studio}/$name"
[ -e "$dir" ] && { echo "Already exists, not overwriting: $dir"; exit 1; }
mkdir -p "$dir"/{assets/{images,maps,video,sfx,music},voice,renders}
printf '# Brief: %s\n\nTopic:\nFormat:\nStyle:\nLength:\nVoice:\nReferences:\n' "$name" > "$dir/brief.md"
echo "Created $dir"
