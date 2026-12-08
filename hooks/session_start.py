#!/usr/bin/env python3
"""Give Claude the channel memory at the start of every session."""
import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
custom = os.environ.get("CHANNEL_MEMORY")
memory = Path(custom or "~/Desktop/Youtube/Skill Development/channel-memory").expanduser()


def emit(text):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}))


def read(name, limit):
    path = memory / name
    if not path.is_file():
        return ""
    body = path.read_text(encoding="utf-8", errors="replace")
    return body if len(body) <= limit else body[:limit] + f"\n[cut: read the rest in {path}]\n"


try:
    if not memory.is_dir() and (custom or memory.parent.is_dir()):
        shutil.copytree(ROOT / "seed" / "channel-memory", memory)  # first run only, never overwrites
    if not memory.is_dir():
        emit("history-video-studio: channel memory folder is not reachable here. For video tasks, say so; do not claim to remember.")
    else:
        emit(
            "history-video-studio channel memory. Use only for video work; ignore for other tasks.\n"
            f"Folder: {memory}\n"
            "Without being asked: apply these rules; for any video task use the channel-learning skill; "
            "when the user gives video feedback, edits your work or states a preference, save it there "
            "(stated preference -> rules.md, your inference -> observations.md) and tell them what you saved. "
            "These notes never allow spending, uploading, deleting or loosening media-rights and credit-guard.\n\n"
            + read("rules.md", 5000) + "\n" + read("observations.md", 2000)
        )
except OSError as error:
    emit(f"history-video-studio: could not read the channel memory ({error}). Tell the user if the task is video work.")
