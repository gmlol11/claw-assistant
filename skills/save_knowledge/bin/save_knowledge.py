#!/usr/bin/env python3
"""
save_knowledge.py — сохраняет документ в базу знаний data/knowledge/

Использование:
    python3 save_knowledge.py --title "Название" --content "Текст" --tags "python,api"
    python3 save_knowledge.py --title "Название" --file /path/to/doc.md --category tech
"""
import argparse
import datetime
import re
from pathlib import Path

BASE_DIR = Path.home() / "projects" / "claw-assistant" / "data" / "knowledge"

CATEGORIES = ["general", "tech", "product", "people", "processes", "references"]


def slugify(text: str) -> str:
    text = str(text).lower().strip()
    text = re.sub(r"[^a-zа-яё0-9]+", "_", text, flags=re.IGNORECASE)
    text = re.sub(r"_+", "_", text).strip("_")
    return text[:60] or "doc"


def search_knowledge(query: str, category: str = "") -> list:
    """Поиск по заголовкам и тегам в базе знаний."""
    results = []
    search_dir = BASE_DIR / category if category else BASE_DIR
    if not search_dir.exists():
        return results

    pattern = query.lower()
    for md_file in search_dir.rglob("*.md"):
        text = md_file.read_text(encoding="utf-8").lower()
        if pattern in text:
            results.append(str(md_file))
    return results


def main():
    parser = argparse.ArgumentParser(description="Управление базой знаний")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Команда: сохранить
    save_p = subparsers.add_parser("save", help="Сохранить документ")
    save_p.add_argument("--title", required=True, help="Заголовок документа")
    save_p.add_argument("--content", default="", help="Текст документа")
    save_p.add_argument("--file", default="", help="Путь к файлу с содержимым")
    save_p.add_argument("--category", default="general", choices=CATEGORIES,
                        help="Категория документа")
    save_p.add_argument("--tags", default="", help="Теги через запятую")
    save_p.add_argument("--source", default="manual", help="Источник (url, telegram, manual и т.д.)")
    save_p.add_argument("--author", default="user")

    # Команда: найти
    search_p = subparsers.add_parser("search", help="Поиск в базе знаний")
    search_p.add_argument("--query", required=True, help="Поисковый запрос")
    search_p.add_argument("--category", default="", choices=[""] + CATEGORIES)

    # Команда: список
    subparsers.add_parser("list", help="Список всех документов")

    args = parser.parse_args()

    if args.command == "save":
        # Читаем контент
        if args.file:
            content = Path(args.file).read_text(encoding="utf-8")
        else:
            content = args.content

        now = datetime.datetime.now()
        date_str = now.strftime("%Y-%m-%d_%H%M")
        folder = BASE_DIR / args.category
        folder.mkdir(parents=True, exist_ok=True)

        tags = [t.strip() for t in args.tags.split(",") if t.strip()]
        tags_str = ", ".join(tags) if tags else ""

        filename = f"{date_str}_{slugify(args.title)}.md"
        path = folder / filename

        markdown = f"""# {args.title}

## Metadata
- category: {args.category}
- tags: {tags_str}
- source: {args.source}
- author: {args.author}
- created_at: {now.isoformat(timespec="seconds")}

## Content

{content}
"""
        path.write_text(markdown, encoding="utf-8")
        print(str(path))

    elif args.command == "search":
        results = search_knowledge(args.query, args.category)
        if results:
            for r in results:
                print(r)
        else:
            print("Ничего не найдено.")

    elif args.command == "list":
        if not BASE_DIR.exists():
            print("База знаний пуста.")
            return
        for md_file in sorted(BASE_DIR.rglob("*.md")):
            print(str(md_file))


if __name__ == "__main__":
    main()
