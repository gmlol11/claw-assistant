#!/usr/bin/env python3
"""
save_chat.py — сохраняет историю диалога в data/chats/

Использование:
    python3 save_chat.py --chat-id 12345 --scope private --messages '[{"role":"user","text":"Привет"},{"role":"assistant","text":"Здравствуй!"}]'
    python3 save_chat.py --chat-id 12345 --scope private --messages-file /tmp/messages.json
"""
import argparse
import datetime
import json
import re
from pathlib import Path

BASE_DIR = Path.home() / "projects" / "claw-assistant" / "data" / "chats"


def slugify(text: str) -> str:
    text = str(text).lower().strip()
    text = re.sub(r"[^a-zа-яё0-9]+", "_", text, flags=re.IGNORECASE)
    text = re.sub(r"_+", "_", text).strip("_")
    return text[:40] or "chat"


def format_messages(messages: list) -> str:
    lines = []
    for msg in messages:
        role = msg.get("role", "unknown")
        text = msg.get("text", msg.get("content", ""))
        ts = msg.get("timestamp", "")
        ts_str = f" [{ts}]" if ts else ""
        prefix = "👤 User" if role == "user" else "🤖 Assistant"
        lines.append(f"### {prefix}{ts_str}\n\n{text}\n")
    return "\n---\n\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Сохранить историю чата")
    parser.add_argument("--chat-id", required=True, help="ID чата или имя пользователя")
    parser.add_argument("--scope", default="private", choices=["private", "group"],
                        help="Контекст: private или group")
    parser.add_argument("--title", default="", help="Заголовок диалога (опционально)")
    parser.add_argument("--messages", default="", help="JSON-массив сообщений")
    parser.add_argument("--messages-file", default="", help="Путь к файлу с JSON-массивом сообщений")
    parser.add_argument("--author", default="user", help="Имя пользователя")
    args = parser.parse_args()

    # Загрузка сообщений
    if args.messages_file:
        messages = json.loads(Path(args.messages_file).read_text(encoding="utf-8"))
    elif args.messages:
        messages = json.loads(args.messages)
    else:
        messages = []

    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d_%H%M")
    folder = BASE_DIR / args.scope / slugify(args.chat_id)
    folder.mkdir(parents=True, exist_ok=True)

    title = args.title or f"Диалог {now.strftime('%d.%m.%Y %H:%M')}"
    filename = f"{date_str}_chat_{slugify(args.chat_id)}.md"
    path = folder / filename

    content = f"""# {title}

## Metadata
- chat_id: {args.chat_id}
- scope: {args.scope}
- author: {args.author}
- created_at: {now.isoformat(timespec="seconds")}
- message_count: {len(messages)}
- source: telegram

## Messages

{format_messages(messages) if messages else "_Сообщений нет_"}
"""

    path.write_text(content, encoding="utf-8")
    print(str(path))


if __name__ == "__main__":
    main()
