---
name: export_data
description: Экспортирует идеи, заметки, базу знаний и историю чатов в markdown, JSON или CSV.
---

# Export Data Skill

Используй этот skill, когда пользователь:
- просит выгрузить, экспортировать или скачать данные;
- пишет "дай мне все мои идеи", "экспортируй заметки", "сделай дайджест";
- хочет сделать backup или перенести данные.

Скрипт:

~/projects/claw-assistant/skills/export_data/bin/export_data.py

## Примеры

Экспорт всех идей в markdown-дайджест:
```bash
python3 ~/projects/claw-assistant/skills/export_data/bin/export_data.py \
  --type ideas --format markdown
```

Экспорт заметок в JSON:
```bash
python3 ~/projects/claw-assistant/skills/export_data/bin/export_data.py \
  --type notes --format json
```

Экспорт базы знаний по категории в CSV:
```bash
python3 ~/projects/claw-assistant/skills/export_data/bin/export_data.py \
  --type knowledge --category tech --format csv
```

Экспорт всего в один файл:
```bash
python3 ~/projects/claw-assistant/skills/export_data/bin/export_data.py \
  --type all --format markdown
```

Экспорт в конкретный файл:
```bash
python3 ~/projects/claw-assistant/skills/export_data/bin/export_data.py \
  --type ideas --format json --output ~/Desktop/my_ideas.json
```

## Параметры

- `--type` — тип данных: `ideas`, `notes`, `knowledge`, `chats`, `all`
- `--format` — формат: `markdown` (по умолчанию), `json`, `csv`
- `--category` — фильтр по категории (для `knowledge`)
- `--output` — путь к выходному файлу (по умолчанию сохраняется в `data/exports/`)

Скрипт выводит путь к созданному файлу. Сообщи его пользователю.
