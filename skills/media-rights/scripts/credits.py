#!/usr/bin/env python3
"""Check <project>/sources.csv against <project>/assets and write CREDITS.md."""
import csv
import sys
from pathlib import Path

FIELDS = ["file", "type", "title", "creator", "source_url", "licence",
          "licence_url", "credit_text", "checked_on", "approved", "notes"]
REQUIRED = ["file", "type", "title", "licence", "credit_text", "checked_on"]
SELF_MADE = {"own", "elevenlabs"}  # no public source page needed
ALLOWED = {"nasa", "usgs", "pd-us-gov", "pd", "cc0", "cc-by", "natural-earth", "pexels",
           "pixabay", "youtube-audio-library", "epidemic", "elevenlabs", "own"}
CHECK = {"google-earth", "cc-by-sa", "loc", "nara", "state-gov", "newberry-ahcb", "permission"}


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit("usage: credits.py <project-folder>")
    project = Path(sys.argv[1])
    ledger = project / "sources.csv"
    out = project / "CREDITS.md"
    if not ledger.exists():
        with ledger.open("w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(FIELDS)
        print("Created empty sources.csv")
    with ledger.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing_cols = [c for c in FIELDS if c not in (reader.fieldnames or [])]
        if missing_cols:
            out.unlink(missing_ok=True)
            sys.exit("FAIL: sources.csv lacks columns: " + ", ".join(missing_cols))
        rows = [{k: (v or "").strip() for k, v in r.items() if k} for r in reader]

    errors, listed = [], set()
    for n, r in enumerate(rows, start=2):
        name = r["file"] or f"line {n}"
        for field in REQUIRED:
            if not r[field]:
                errors.append(f"{name}: empty {field}")
        key = r["licence"].lower()
        if key not in SELF_MADE and not r["source_url"]:
            errors.append(f"{name}: empty source_url")
        if key and key not in ALLOWED | CHECK:
            errors.append(f"{name}: licence '{r['licence']}' is blocked")
        if key in CHECK and r["approved"].lower() != "yes":
            errors.append(f"{name}: '{key}' needs the user's approval")
        if key == "cc-by" or key == "cc-by-sa":
            if not r["creator"] or not r["licence_url"]:
                errors.append(f"{name}: {key} needs creator and licence_url")
        if r["file"]:
            listed.add(Path(r["file"]).as_posix())
            if not (project / r["file"]).is_file():
                errors.append(f"{name}: listed but not found in the project")

    files = [p for folder in ("assets", "public") if (project / folder).is_dir()
             for p in (project / folder).rglob("*") if p.is_file() and not p.name.startswith(".")]
    for p in sorted(files):
        rel = p.relative_to(project).as_posix()
        if rel not in listed:
            errors.append(f"{rel}: no row in sources.csv")

    if errors:
        out.unlink(missing_ok=True)  # never leave an out-of-date credits file behind
        print("FAIL")
        print("\n".join("  " + e for e in errors))
        sys.exit(1)

    lines, seen = ["Sources and credits", ""], set()
    for r in rows:
        # own and ElevenLabs links are private (can carry sign-in tokens): never publish them
        url = "" if r["licence"].lower() in SELF_MADE else r["source_url"]
        line = f"- {r['credit_text']}" + (f": {url}" if url else "")
        if r["licence_url"]:
            line += f" (licence: {r['licence_url']})"
        if line not in seen:
            seen.add(line)
            lines.append(line)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"PASS: {len(rows)} items, wrote CREDITS.md")
    for r in rows:
        if r["licence"].lower() in CHECK:
            print(f"  reminder, conditional licence: {r['file']} ({r['licence']})")


if __name__ == "__main__":
    main()
