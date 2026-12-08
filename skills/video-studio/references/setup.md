# Setup (Mac, Apple Silicon)

| Tool | Needed for | Install |
|---|---|---|
| Claude Code | Running everything on your Mac | Follow docs.claude.com (paid plan) |
| Homebrew | Installing the rest | brew.sh |
| Node.js 22+ | Rendering | brew install node |
| FFmpeg | Video and audio | brew install ffmpeg |
| Git, Git LFS | Downloading tools | brew install git git-lfs && git lfs install |
| Google Chrome | Rendering Shorts, Earth Studio | brew install --cask google-chrome |
| Blender (later) | 3D | brew install --cask blender |

Per Remotion project:
    npx create-video@latest
    cd <project>
    npx skills add remotion-dev/skills

faceless-shorts runs its own setup.sh on first use (downloads a voice of about 340 MB and a speech model of about 0.5 GB).
Optional services: ElevenLabs (voice and effects), vidIQ (research), Google Earth Studio (access request).
Blender control: Blender Lab MCP server (blender.org/lab/mcp-server).
