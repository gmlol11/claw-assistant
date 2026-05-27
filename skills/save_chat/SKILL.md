---
name: save_chat
description: Сохраняет историю диалога в локальный markdown-файл в data/chats/.
---

# Save Chat Skill

Используй этот skill, когда пользователь:
- просит сохранить историю диалога или переписки;
- пишет "запомни этот разговор", "сохрани наш диалог";
- завершает сессию и хочет оставить запись.

Для сохранения используй скрипт:

~/projects/claw-assistant/skills/save_chat/bin/save_chat.py

Пример вызова:

```bash
python3 ~/projects/claw-assistant/skills/save_chat/bin/save_chat.py \
  --chat-id "username_или_id" \
  --scope private \
  --title "Тема разговора" \
  --author "username" \
  --messages '[{"role":"user","text":"..."},{"role":"assistant","text":"..."}]'
```

Параметры:
- `--chat-id` — Telegram ID или username пользователя/группы (обязательно)
- `--scope` — `private` (личный чат) или `group` (групповой чат)
- `--title` — заголовок диалога (опционально, по умолчанию — дата)
- `--author` — имя пользователя
- `--messages` — JSON-массив с ключами `role` (user/assistant) и `text`
- `--messages-file` — путь к файлу с JSON (альтернатива `--messages`)

Файлы сохраняются по пути:
`~/projects/claw-assistant/data/chats/{scope}/{chat_id}/{дата}_chat_{chat_id}.md`

После сохранения сообщи пользователю путь к файлу.

Личные чаты (`scope: private`) никогда не раскрывай в группах.
