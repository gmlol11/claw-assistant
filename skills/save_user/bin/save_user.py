#!/usr/bin/env python3
"""
save_user.py — управляет профилями пользователей в data/users/

Использование:
    python3 save_user.py save --user-id 12345 --name "Иван" --username "ivan" --notes "Интересуется AI"
    python3 save_user.py update --user-id 12345 --notes "Добавлено: любит Python"
    python3 save_user.py get --user-id 12345
    python3 save_user.py list
"""
import argparse
import datetime
import json
import re
from pathlib import Path

BASE_DIR = Path.home() / "projects" / "claw-assistant" / "data" / "users"


def slugify(text: str) -> str:
    text = str(text).lower().strip()
    text = re.sub(r"[^a-zа-яё0-9]+", "_", text, flags=re.IGNORECASE)
    text = re.sub(r"_+", "_", text).strip("_")
    return text[:40] or "user"


def get_user_path(user_id: str) -> Path:
    return BASE_DIR / f"user_{slugify(user_id)}.json"


def load_profile(user_id: str) -> dict:
    path = get_user_path(user_id)
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def save_profile(user_id: str, profile: dict):
    BASE_DIR.mkdir(parents=True, exist_ok=True)
    path = get_user_path(user_id)
    path.write_text(json.dumps(profile, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def profile_to_markdown(profile: dict) -> str:
    uid = profile.get("user_id", "—")
    name = profile.get("name", "—")
    username = profile.get("username", "—")
    scope = profile.get("scope", "private")
    lang = profile.get("language", "ru")
    created = profile.get("created_at", "—")
    updated = profile.get("updated_at", "—")
    notes = profile.get("notes", [])
    prefs = profile.get("preferences", {})
    tags = ", ".join(profile.get("tags", []))

    notes_str = "\n".join(f"- {n}" for n in notes) if notes else "—"
    prefs_str = "\n".join(f"- {k}: {v}" for k, v in prefs.items()) if prefs else "—"

    return f"""User Profile: {name} (@{username})

ID: {uid}
Scope: {scope}
Language: {lang}
Tags: {tags}
Created: {created}
Updated: {updated}

Notes:
{notes_str}

Preferences:
{prefs_str}
"""


def main():
    parser = argparse.ArgumentParser(description="Управление профилями пользователей")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Команда: сохранить / создать
    save_p = subparsers.add_parser("save", help="Создать или полностью обновить профиль")
    save_p.add_argument("--user-id", required=True)
    save_p.add_argument("--name", default="")
    save_p.add_argument("--username", default="")
    save_p.add_argument("--scope", default="private", choices=["private", "group"])
    save_p.add_argument("--language", default="ru")
    save_p.add_argument("--notes", default="", help="Заметка о пользователе")
    save_p.add_argument("--tags", default="", help="Теги через запятую")

    # Команда: обновить (добавить заметку)
    upd_p = subparsers.add_parser("update", help="Добавить заметку к существующему профилю")
    upd_p.add_argument("--user-id", required=True)
    upd_p.add_argument("--notes", default="", help="Новая заметка")
    upd_p.add_argument("--pref-key", default="", help="Ключ предпочтения")
    upd_p.add_argument("--pref-value", default="", help="Значение предпочтения")
    upd_p.add_argument("--tags", default="", help="Добавить теги (через запятую)")

    # Команда: получить
    get_p = subparsers.add_parser("get", help="Показать профиль пользователя")
    get_p.add_argument("--user-id", required=True)

    # Команда: список
    subparsers.add_parser("list", help="Список всех профилей")

    args = parser.parse_args()
    now = datetime.datetime.now().isoformat(timespec="seconds")

    if args.command == "save":
        profile = load_profile(args.user_id) or {}
        profile.update({
            "user_id": args.user_id,
            "name": args.name or profile.get("name", ""),
            "username": args.username or profile.get("username", ""),
            "scope": args.scope,
            "language": args.language,
            "created_at": profile.get("created_at", now),
            "updated_at": now,
        })
        if args.notes:
            notes = profile.get("notes", [])
            notes.append(f"[{now}] {args.notes}")
            profile["notes"] = notes
        if args.tags:
            new_tags = [t.strip() for t in args.tags.split(",") if t.strip()]
            existing = profile.get("tags", [])
            profile["tags"] = list(set(existing + new_tags))

        path = save_profile(args.user_id, profile)
        print(str(path))

    elif args.command == "update":
        profile = load_profile(args.user_id)
        if not profile:
            print(f"Профиль {args.user_id} не найден. Создайте его командой save.")
            return

        profile["updated_at"] = now

        if args.notes:
            notes = profile.get("notes", [])
            notes.append(f"[{now}] {args.notes}")
            profile["notes"] = notes

        if args.pref_key and args.pref_value:
            prefs = profile.get("preferences", {})
            prefs[args.pref_key] = args.pref_value
            profile["preferences"] = prefs

        if args.tags:
            new_tags = [t.strip() for t in args.tags.split(",") if t.strip()]
            existing = profile.get("tags", [])
            profile["tags"] = list(set(existing + new_tags))

        path = save_profile(args.user_id, profile)
        print(str(path))

    elif args.command == "get":
        profile = load_profile(args.user_id)
        if profile:
            print(profile_to_markdown(profile))
        else:
            print(f"Профиль {args.user_id} не найден.")

    elif args.command == "list":
        if not BASE_DIR.exists() or not list(BASE_DIR.glob("*.json")):
            print("Профилей нет.")
            return
        for f in sorted(BASE_DIR.glob("*.json")):
            p = json.loads(f.read_text(encoding="utf-8"))
            name = p.get("name", "—")
            uid = p.get("user_id", "—")
            username = p.get("username", "")
            print(f"{uid}  {name}  @{username}  → {f}")


if __name__ == "__main__":
    main()
