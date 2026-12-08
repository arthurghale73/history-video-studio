---
name: sound-design
description: Plan and add sound effects, ambience and music to any video - cue sheet, sourcing (Epidemic Sound or ElevenLabs), timing and mix levels. Use whenever the user asks about SFX, sound effects, music, ambience, whooshes, impacts, audio mixing, "make it sound like Epic History or Atrium", or is building any video that has narration, even if they only mention visuals and narration.
---

# Sound Design

Goal: original sound that follows patterns from the user's reference channels. Copy the pattern, never their audio, music or script.
Read `references/reference-patterns.md` for the patterns, `references/sound-library.md` for prompts and search words.
Before any paid call, follow the `credit-guard` skill (if it is not installed: show the cost and wait for a yes).

## 1. Cue sheet first (free)
Read the sound lessons in the channel memory first (`channel-learning` skill); they override the defaults here, never the licence or credit rules.
From the script's shot table write `cue-sheet.md`:

| time | picture | cue type | sound | source | level vs voice |
|---|---|---|---|---|---|

Cue types: **bed** (music or ambience under a section), **transition** (whoosh into a new place), **foley** (action seen on screen),
**accent** (the one big hit), **silence** (deliberate drop).

Rules:
- Every effect needs a reason on screen or in the story. If unsure, leave it out.
- One bed of music and at most one ambience at a time.
- Maps and explanation stay calm; battles and reveals hit hard. The contrast creates the size.
- Drop sound briefly before the biggest hit.
- Reuse the same effects across episodes: it builds the channel's identity and costs nothing.

Show the cue sheet and wait for approval.

## 2. Source each sound, in this order
1. Already in `sfx-library.csv` -> reuse.
2. Epidemic Sound, if the user has an active subscription -> music and standard effects (search words in the library file).
3. ElevenLabs -> only for a specific effect the library search could not supply. It makes no music on the restricted connector.
4. Never rip audio from another video. Never use a file whose licence is unknown.

Follow the `media-rights` skill: one `sources.csv` row for every file.

## 3. Mix (starting points, adjust by ear)
- Voice is always clearest. Music about 18-22 dB under voice; ambience lower than music.
- Foley under the voice; transitions about equal; accents may be louder, ideally in a gap between sentences.
- Fade beds in and out. Final loudness about -14 LUFS, true peak below -1 dB.

## 4. Check
Measure loudness (`ffmpeg -i out.mp4 -af ebur128=peak=true -f null -`), confirm cues land within a few frames of the picture,
and ask the user to listen on phone speaker and headphones. You cannot hear it: say so rather than claiming it sounds good.

## Licence rules
- Epidemic Sound: publish while the subscription is active and the channel is linked in their account; those videos stay cleared after cancelling, new uploads do not.
- Epidemic audio only as background to the user's own video. No compilations, listening videos, sound packs or sharing the raw files.
- Terms change: check the current terms before the first publish.
