---
name: video-studio
description: Start any new video from scratch - YouTube Short or long-form, documentary, explainer, story, 2D, 3D, map or satellite video - and check what must be installed to make it. Use whenever the user says "make a video", "start a video", "new episode", gives a video topic, or asks what to install for video work. Not for editing a finished video file the user supplied.
---

# Video Studio

Front door for every new video: check tools, ask once, pick the style, plan, get approval, build, check, deliver.
`SKILL` = the folder this file is in.

## Memory
Start every video with the `channel-learning` skill (read the channel memory). After delivery use it again to snapshot, ask what to change and save lessons.
If it is not installed, read `channel-memory/rules.md` in the user's `Skill Development` folder when reachable.

## 0. Check tools (first video on a computer)
Run `bash SKILL/scripts/check_setup.sh` on the user's own computer (Claude Code). It only reads, never installs.
Show what is missing with the printed command, and ask before installing. Details: `references/setup.md`.
If you cannot run commands on their computer, say so and give them the command to run.

## 1. Intake (one message, defaults filled in)
Ask only what is still unknown:
1. Topic, any subject (or offer 3 ideas)
2. Format: Short 9:16, long-form 16:9, or both
3. Style: show ALL options from `references/styles.md` that fit the format
4. Length (default: Short 40 s, long 8 min)
5. Voice: free local voice, ElevenLabs (uses credits), own recording, or captions only
6. References: links or screenshots of looks they like (optional)

Never pick a topic or style silently. The user decides both.

## 2. Route to the engine
Read `references/styles.md`. Short styles use the `faceless-shorts` skill: load it and follow it.
If it is not available, say so and offer the Remotion route.
Long-form, maps and mixed styles use Remotion (load the Remotion skills if installed).

## 3. Project folder
`bash SKILL/scripts/new_project.sh <video-name>` creates the folders and `brief.md`. Write the intake answers into `brief.md`.
For faceless-shorts styles, skip this: that skill makes its own project.

## 4. Plan, then wait
Write `facts.md` (claim, source link, confidence) for factual topics, then `script.md` with a shot table:
time | narration | visual | camera move | sound cue.
Show title, script, shot list, new assets needed and any paid generation. Ask "Build it?" and wait.

## 5. Build
Order: voice -> word timing -> visuals timed to voice -> captions -> sound -> preview.
Sound: follow the `sound-design` skill. Before any paid connector call, follow `credit-guard`.
Media: before searching for, downloading or adding any image, clip, map, satellite view, sound or music, follow `media-rights` and add its row to `sources.csv`. If that skill is not installed, use only items whose own page clearly allows monetised use, record source and licence, and ask when unsure.
Camera, motion and sound wording: `references/prompts.md`.

## 6. Check before showing
Render frames and look at them. Check spelling, names, dates, voice sync, black frames, text overlap,
caption readability, map credits, voice louder than music. Report what you found and fixed.

## 7. Deliver
First run the `media-rights` credits check; do not deliver while it fails. Give `CREDITS.md` with the video.
Final MP4, title options, description with sources, thumbnail frame, and whether YouTube's AI disclosure
applies (realistic synthetic scenes need it).

## Never
- Use media without a recorded licence that allows monetised use, or take it from another creator's video.
- Spend credits or money without a yes.
- Upload or publish without a yes.
- Present an AI image as a real archive photo.
- Copy another creator's script, footage or exact design.
