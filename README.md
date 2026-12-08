# history-video-studio

| skill | job |
|---|---|
| video-studio | plan, build and check a video |
| sound-design | effects, music, mix |
| media-rights | licensed media only, credits list |
| credit-guard | ask before spending credits |
| channel-learning | learn from references, edits and feedback |

Automatic (Claude Code): the channel memory is loaded at session start; ElevenLabs, vidIQ and Epidemic Sound tools
that are not known to be free ask for approval.

Install or update (Claude Code, Mac): `bash install.sh` from this folder.
Memory lives outside the plugin: `~/Desktop/Youtube/Skill Development/channel-memory` (or `$CHANNEL_MEMORY`).

Keep this folder where it is after installing: Claude Code reads the plugin from it.
The approval prompt matches connectors whose name contains elevenlabs, vidiq or epidemic. Do not rely on it
in a session where permission prompts are skipped.
