#!/usr/bin/env python3
"""Helpers for the channel memory. Commands: init, new-refs, mark-ref, snapshot, changes, video."""
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

MEMORY = Path(os.environ.get("CHANNEL_MEMORY")
              or "~/Desktop/Youtube/Skill Development/channel-memory").expanduser()
SEEN = MEMORY / "seen-refs.json"
TITLES = {"rules.md": "Rules (confirmed by the user)", "observations.md": "Observations (not yet confirmed)",
          "references.md": "Reference patterns", "video-log.md": "Video log"}
TRACKED = ["brief.md", "facts.md", "script.md", "cue-sheet.md", "sources.csv"]
REF_TYPES = {".pages", ".txt", ".md", ".docx", ".pdf", ".srt", ".vtt", ".csv", ".mp4", ".mov"}


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def seen():
    return json.loads(SEEN.read_text()) if SEEN.exists() else {}


def init(_):
    MEMORY.mkdir(parents=True, exist_ok=True)
    for name, title in TITLES.items():
        if not (MEMORY / name).exists():
            (MEMORY / name).write_text(f"# {title}\n\n", encoding="utf-8")
    print(f"Memory ready: {MEMORY}")


def new_refs(args):
    known, found = seen(), 0
    for folder in args:
        if not Path(folder).is_dir():
            sys.exit(f"not a folder: {folder}")
        for p in sorted(Path(folder).rglob("*")):
            if p.is_file() and not p.name.startswith(".") and p.suffix.lower() in REF_TYPES and digest(p) not in known:
                print(f"NEW  {p}")
                found += 1
    print(f"{found} new file(s)")


def mark_ref(args):
    MEMORY.mkdir(parents=True, exist_ok=True)
    known = seen()
    for f in args:
        known[digest(f)] = {"name": Path(f).name, "learned": date.today().isoformat()}
    SEEN.write_text(json.dumps(known, indent=1), encoding="utf-8")
    print(f"Marked {len(args)} file(s)")


def snapshot(args):
    project = Path(args[0])
    present = [n for n in TRACKED if (project / n).is_file()]
    if not present:
        sys.exit("nothing to snapshot: no brief, script, facts, cue sheet or sources file")
    target = project / ".delivered"
    if target.exists():  # keep earlier deliveries
        number = 1
        while (project / f".delivered-{number}").exists():
            number += 1
        target.rename(project / f".delivered-{number}")
    target.mkdir()
    for n in present:
        shutil.copy2(project / n, target / n)
    print("Saved: " + ", ".join(present))


def changes(args):
    project = Path(args[0])
    base = project / ".delivered"
    if not base.is_dir():
        sys.exit("no snapshot in this project: cannot tell what changed")
    any_change = False
    for n in TRACKED:
        old = (base / n).read_text(encoding="utf-8", errors="replace").splitlines() if (base / n).is_file() else []
        new = (project / n).read_text(encoding="utf-8", errors="replace").splitlines() if (project / n).is_file() else []
        if old != new:
            any_change = True
            print("\n".join(difflib.unified_diff(old, new, f"delivered/{n}", f"now/{n}", lineterm="", n=1)))
    if not any_change:
        print("No changes in the text files")


def video(args):
    path = args[0]
    if not Path(path).is_file():
        sys.exit(f"no such file: {path}")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        sys.exit("ffmpeg is not installed")
    info = json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height",
         "-of", "json", path], capture_output=True, text=True, check=True).stdout)
    seconds = float(info["format"]["duration"])
    streams = info["streams"]
    picture = next((s for s in streams if s["codec_type"] == "video"), None)
    print(f"length: {seconds:.1f} s")
    if picture:
        print(f"size: {picture['width']}x{picture['height']}")
        log = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-an", "-vf", "select='gt(scene,0.3)',showinfo",
                              "-f", "null", "-"], capture_output=True, text=True).stderr
        cuts = len(re.findall(r"pts_time:", log))
        print(f"hard cuts (estimate): {cuts}, {cuts / seconds * 60:.1f} per minute")
    if any(s["codec_type"] == "audio" for s in streams):
        log = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-vn", "-af", "ebur128", "-f", "null", "-"],
                             capture_output=True, text=True).stderr
        found = re.findall(r"I:\s+(-?[\d.]+) LUFS", log)
        print(f"loudness: {found[-1]} LUFS" if found else "loudness: not measured")
    else:
        print("no audio track")


COMMANDS = {"init": (init, 0), "new-refs": (new_refs, 1), "mark-ref": (mark_ref, 1),
            "snapshot": (snapshot, 1), "changes": (changes, 1), "video": (video, 1)}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS or len(sys.argv) - 2 < COMMANDS[sys.argv[1]][1]:
        sys.exit("usage: memory.py init | new-refs DIR... | mark-ref FILE... | snapshot PROJECT | changes PROJECT | video FILE")
    COMMANDS[sys.argv[1]][0](sys.argv[2:])
