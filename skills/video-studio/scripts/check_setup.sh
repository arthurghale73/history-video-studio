#!/bin/bash
# Read-only check of video tools on macOS. Installs nothing.
missing=0
ok()   { echo "OK       $1"; }
miss() { echo "MISSING  $1  ->  $2"; missing=$((missing+1)); }
has()  { command -v "$1" >/dev/null 2>&1; }

has brew && ok Homebrew || miss Homebrew "see https://brew.sh"
if has node; then
  v=$(node -v | sed 's/^v//' | cut -d. -f1)
  if [ "$v" -ge 22 ]; then ok "Node $(node -v)"; else miss "Node 22+ (found $(node -v))" "brew upgrade node"; fi
else miss "Node 22+" "brew install node"; fi
has ffmpeg && ok FFmpeg || miss FFmpeg "brew install ffmpeg"
has git && ok Git || miss Git "brew install git"
has git-lfs && ok "Git LFS" || miss "Git LFS" "brew install git-lfs && git lfs install"
has claude && ok "Claude Code" || miss "Claude Code" "see https://docs.claude.com"
[ -d "/Applications/Google Chrome.app" ] && ok Chrome || miss Chrome "brew install --cask google-chrome"
[ -d "/Applications/Blender.app" ] && ok Blender || echo "LATER    Blender (3D only)  ->  brew install --cask blender"
echo
if [ "$missing" -eq 0 ]; then echo "All required tools found."; else echo "$missing required tool(s) missing."; fi
