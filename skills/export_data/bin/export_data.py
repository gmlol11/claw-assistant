#!/usr/bin/env python3
"""
export_data.py — экспорт данных из claw-assistant

Поддерживаемые форматы: markdown (digest), json, csv

Использование:
    python3 export_data.py --type ideas --format json --output /tmp/ideas_export.json
    python3 export_data.py --type notes --format markdown --output /tmp/notes_digest.md
    python3 export_data.py --type all --format json
    python3 export_data.py --type knowledge --category tech --format markdown
"""
import argparse
import csv
import datetime
import json
import re
import sys
from pathlib import Path

BASE_DIR = Path.home() / "projects" / "claw-assistant" / "data"
EXPORT_DIR = BASE_DIR / "exports"

DATA_TYPES = {
    "ideas": BASE_DIR / "ideas",
    "notes": BASE_DIR / "notes",
    "knowledge": BASE_DIR / "knowledge",
    "chats": BASE_DIR / "chats",
}


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Парсит метаданные из markdown-файла (секция ## Metadata)."""
    meta = {}
    content = text
    lines = text.split("\n")

    # Ищем секцию ## Metadata
    in_meta = False
    meta_lines = []
    content_lines = []
    for line in lines:
        if line.strip() == "## Metadata":
            in_meta = True
            continue
        if in_meta and line.startswith("## "):
            in_meta = False
        if in_meta:
            meta_lines.append(line)
        else:
            content_lines.append(line)

    for line in meta_lines:
        m = re.match(r"^-\s+(\w[\w_-]*):\s*(.+)$", line.strip())
        if m:
            meta[m.group(1)] = m.group(2).strip()

    return meta, "\n".join(content_lines)


def collect_files(data_type: str, category: str = "") -> list[Path]:
    if data_type == "all":
        files = []
        for d in DATA_TYPES.values():
            if d.exists():
                files.extend(sorted(d.rglob("*.md")))
        return files

    base = DATA_TYPES.get(data_type)
    if not base or not base.exists():
        return []

    if category:
        base = base / category

    return sorted(base.rglob("*.md"))


def collect_records(files: list[Path]) -> list[dict]:
    records = []
    for f in files:
        text = f.read_text(encoding="utf-8")
        lines = text.split("\n")
        title = lines[0].lstrip("# ").strip() if lines else str(f.stem)
        meta, body = parse_frontmatter(text)
        records.append({
            "title": title,
            "file": str(f),
            "meta": meta,
            "body": body.strip(),
        })
    return records


def export_json(records: list[dict], output_path: Path):
    data = []
    for r in records:
        data.append({
            "title": r["title"],
            "file": r["file"],
            **r["meta"],
            "content": r["body"],
        })
    output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def export_csv(records: list[dict], output_path: Path):
    if not records:
        output_path.write_text("", encoding="utf-8")
        return

    # Собираем все возможные поля
    all_keys = ["title", "file"]
    for r in records:
        for k in r["meta"]:
            if k not in all_keys:
                all_keys.append(k)
    all_keys.append("content")

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=all_keys, extrasaction="ignore")
        writer.writeheader()
        for r in records:
            row = {"title": r["title"], "file": r["file"], **r["meta"], "content": r["body"]}
            writer.writerow(row)


def export_markdown(records: list[dict], output_path: Path, data_type: str):
    now = datetime.datetime.now().strftime("%d.%m.%Y %H:%M")
    lines = [
        f"# Экспорт: {data_type}",
        f"\nСформировано: {now}  |  Записей: {len(records)}\n",
        "---\n",
    ]

    for i, r in enumerate(records, 1):
        meta_str = "  ".join(f"`{k}: {v}`" for k, v in r["meta"].items())
        lines.append(f"## {i}. {r['title']}\n")
        if meta_str:
            lines.append(f"{meta_str}\n")
        lines.append(r["body"])
        lines.append("\n---\n")

    output_path.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Экспорт данных claw-assistant")
    parser.add_argument("--type", required=True,
                        choices=list(DATA_TYPES.keys()) + ["all"],
                        help="Тип данных для экспорта")
    parser.add_argument("--format", default="markdown",
                        choices=["markdown", "json", "csv"],
                        help="Формат экспорта")
    parser.add_argument("--category", default="",
                        help="Категория (для knowledge)")
    parser.add_argument("--output", default="",
                        help="Путь к выходному файлу (по умолчанию — в data/exports/)")
    args = parser.parse_args()

    files = collect_files(args.type, args.category)
    if not files:
        print(f"Нет данных для экспорта: {args.type}", file=sys.stderr)
        sys.exit(0)

    records = collect_records(files)

    # Определяем путь к файлу
    now_str = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    ext_map = {"markdown": "md", "json": "json", "csv": "csv"}
    ext = ext_map[args.format]

    if args.output:
        output_path = Path(args.output)
    else:
        EXPORT_DIR.mkdir(parents=True, exist_ok=True)
        cat_suffix = f"_{args.category}" if args.category else ""
        output_path = EXPORT_DIR / f"{now_str}_export_{args.type}{cat_suffix}.{ext}"

    if args.format == "json":
        export_json(records, output_path)
    elif args.format == "csv":
        export_csv(records, output_path)
    else:
        export_markdown(records, output_path, args.type)

    print(str(output_path))
    print(f"Экспортировано записей: {len(records)}", file=sys.stderr)


if __name__ == "__main__":
    main()
