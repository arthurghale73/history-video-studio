---
name: media-rights
description: Check the licence of every image, video clip, satellite view, map, sound effect and music track before it goes into a video, record its source, and produce the credits list. Use this whenever searching for, downloading, adding or generating any media, editing or delivering a video, or when the user mentions sources, credits, copyright, licence, stock footage, NASA, satellite or archive material, even if they only ask to "find a picture".
---

# Media Rights

No media enters a project unless its licence allows use in a **monetised YouTube video** and the source is recorded.
Judge the licence of the single item, not the website: one site can hold free and protected files.
This lowers risk; it cannot promise there will never be a claim. Never tell the user an item is "100% safe".

## Before downloading anything
1. Open the item's own page and read its licence or rights line. Read `references/sources.md` for that source.
2. Sort it:
   - **Allowed**: licence clearly permits commercial/monetised use.
   - **Check**: permitted with conditions. Tell the user the condition and wait for a yes.
   - **Blocked**: everything else. No licence found = blocked.
3. Tell the user the source before downloading (file, source, size).

## Always blocked
- Anything from other people's YouTube, TikTok, Instagram, films, TV, news sites or games; any video/audio ripping tool.
- Google Images, Pinterest, wallpaper or repost sites (they are not the rights holder).
- Non-commercial (NC) or no-derivatives (ND) licences, "editorial use only", "all rights reserved", watermarked previews.
- "Fair use" as the reason. It is a legal judgement the user must not rely on you for.
- Logos and seals (including NASA's) as decoration or branding.

## Record every item
One row per file in the project's `sources.csv`, written at download time, not afterwards:
`file,type,title,creator,source_url,licence,licence_url,credit_text,checked_on,approved,notes`
`licence` is one of the keys in `references/sources.md`. `approved` = `yes` only after the user accepted a **check** item.
Save a screenshot or PDF of the licence line in `licences/` for check items: terms change.

## Gate before delivery
Run `python3 SKILL/scripts/credits.py <project-folder>`.
It fails if a file under `assets/` or `public/` has no row, a field is missing, or a licence is blocked or unapproved.
Do not deliver or upload while it fails. On success it writes `CREDITS.md`.
Keep all media in those two folders. Never put private or sign-in links in `source_url`.
The script checks the records, not the truth of them, so open the source page before writing a row.

## Deliver with every video
- `CREDITS.md` text for the YouTube description.
- On-screen credit where the source requires it (Google Earth always).
- A list of check items and the condition on each.
- YouTube AI disclosure if realistic synthetic scenes are used. Never present an AI image as a real archive item.

## Study references are not material
Watching a channel to learn pacing or sound style is fine. Taking its footage, audio, script or exact design is not.
