---
name: save_user
description: Управляет профилями пользователей — сохраняет предпочтения, заметки, теги в data/users/.
---

# Save User Skill

Используй этот skill, когда нужно:
- запомнить информацию о пользователе (имя, предпочтения, контекст);
- обновить профиль пользователя новой заметкой или тегом;
- получить контекст о пользователе перед ответом;
- пользователь пишет "запомни обо мне", "я предпочитаю...", "меня зовут...".

Скрипт:

~/projects/claw-assistant/skills/save_user/bin/save_user.py

## Создать или обновить профиль

```bash
python3 ~/projects/claw-assistant/skills/save_user/bin/save_user.py save \
  --user-id "12345" \
  --name "Иван" \
  --username "ivan" \
  --scope private \
  --notes "Интересуется AI-продуктами и стартапами" \
  --tags "developer,ai,startup"
```

## Добавить заметку к существующему профилю

```bash
python3 ~/projects/claw-assistant/skills/save_user/bin/save_user.py update \
  --user-id "12345" \
  --notes "Упоминал интерес к RAG-системам" \
  --pref-key "language" \
  --pref-value "ru"
```

## Получить профиль

```bash
python3 ~/projects/claw-assistant/skills/save_user/bin/save_user.py get \
  --user-id "12345"
```

## Список всех профилей

```bash
python3 ~/projects/claw-assistant/skills/save_user/bin/save_user.py list
```

Профили хранятся в:
`~/projects/claw-assistant/data/users/user_{id}.json`

**Важно:** данные профилей — личная информация. Никогда не раскрывай их в группах.
