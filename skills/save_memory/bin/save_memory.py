#!/usr/bin/env python3
import argparse
import datetime
import re
from pathlib import Path

BASE_DIR = Path.home() / "projects" / "claw-assistant" / "data"

def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-zа-яё0-9]+", "_", text, flags=re.IGNORECASE)
    text = re.sub(r"_+", "_", text).strip("_")
    return text[:60] or "untitled"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--type", choices=["idea", "note"], required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--content", required=True)
    parser.add_argument("--scope", default="private")
    parser.add_argument("--author", default="user")
    args = parser.parse_args()

    now = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    folder = BASE_DIR / ("ideas" if args.type == "idea" else "notes")
    folder.mkdir(parents=True, exist_ok=True)

    filename = f"{now}_{args.type}_{slugify(args.title)}.md"
    path = folder / filename

    markdown = f"""# {args.title}

## Metadata
- type: {args.type}
- created_at: {datetime.datetime.now().isoformat(timespec="seconds")}
- author: {args.author}
- scope: {args.scope}
- source: telegram

## Content

{args.content}
"""

    path.write_text(markdown, encoding="utf-8")
    print(str(path))

if __name__ == "__main__":
    main()
