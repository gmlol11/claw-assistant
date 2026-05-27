# Claw Assistant

Локальный Telegram-ассистент на базе [OpenClaw](https://openclaw.dev).

Хранит память локально в markdown-файлах. Без баз данных, без облаков — всё на твоей машине.

## Возможности

- **Оценка идей** — структурированный анализ продуктов, MVP, архитектуры и трудозатрат
- **История чатов** — сохранение диалогов с разделением личного и группового контекста
- **База знаний** — добавление и поиск документов по категориям
- **Профили пользователей** — хранение предпочтений и контекста
- **Экспорт данных** — выгрузка в markdown, JSON или CSV
- **Сохранение заметок** — быстрые записи из Telegram

## Требования

- [OpenClaw](https://openclaw.dev) (gateway)
- Python 3.10+
- Telegram Bot Token

## Установка

```bash
git clone https://github.com/your-username/claw-assistant.git
cd claw-assistant

# Создай конфиг из примера
cp config/config.example.yaml config/config.local.yaml
# Отредактируй config/config.local.yaml — укажи токен бота, allowlist и модель

# Запусти OpenClaw gateway
openclaw start
```

## Конфигурация

Скопируй и заполни файл конфигурации:

```bash
cp config/config.example.yaml config/config.local.yaml
```

Основные параметры в `config.local.yaml`:

```yaml
telegram:
  token: "ВАШ_BOT_TOKEN"
  allowlist:
    - 123456789        # Telegram ID пользователя
  group_allowlist:
    - -1001234567890   # ID группы
  require_mention: true

model: "openai/gpt-4.1-mini"

openai:
  api_key: "sk-..."
```

**Важно:** `config.local.yaml` и `.env` исключены из git — не добавляй туда реальные токены.

## Структура проекта

```
claw-assistant/
├── openclaw-workspace/
│   └── AGENTS.md             # Системный промпт агента
├── skills/
│   ├── assistant_core.md     # Базовые принципы поведения
│   ├── idea_estimator/       # Скилл оценки идей
│   │   └── SKILL.md
│   ├── save_memory/          # Сохранение заметок и идей
│   │   ├── SKILL.md
│   │   └── bin/save_memory.py
│   ├── save_chat/            # История чатов
│   │   ├── SKILL.md
│   │   └── bin/save_chat.py
│   ├── save_knowledge/       # База знаний
│   │   ├── SKILL.md
│   │   └── bin/save_knowledge.py
│   ├── save_user/            # Профили пользователей
│   │   ├── SKILL.md
│   │   └── bin/save_user.py
│   └── export_data/          # Экспорт данных
│       ├── SKILL.md
│       └── bin/export_data.py
├── templates/
│   ├── idea.md               # Шаблон файла идеи
│   └── note.md               # Шаблон файла заметки
├── data/                     # Локальные данные (gitignored)
│   ├── ideas/                # Сохранённые идеи
│   ├── notes/                # Заметки
│   ├── chats/                # История диалогов
│   ├── knowledge/            # База знаний
│   ├── users/                # Профили пользователей
│   ├── exports/              # Экспорты данных
│   └── logs/                 # Логи
└── config/                   # Конфиги (gitignored)
    └── config.example.yaml   # Пример конфигурации
```

## Скиллы

### idea_estimator
Структурированная оценка любой идеи — реализуемость, MVP, архитектура, трудозатраты, риски.

Триггеры: `оцени идею`, `давай обсудим идею`, `оцени MVP`, описание нового продукта/бота/сервиса.

### save_memory
Сохраняет идеи и заметки в `data/ideas/` или `data/notes/`.

```bash
python3 skills/save_memory/bin/save_memory.py --type idea --title "Название" --content "..."
python3 skills/save_memory/bin/save_memory.py --type note --title "Название" --content "..."
```

### save_chat
Сохраняет историю диалогов в `data/chats/`. Разделяет личные и групповые чаты.

```bash
python3 skills/save_chat/bin/save_chat.py --chat-id 12345 --scope private --messages '[...]'
```

### save_knowledge
Управляет базой знаний в `data/knowledge/`. Поддерживает категории и поиск.

```bash
python3 skills/save_knowledge/bin/save_knowledge.py save --title "..." --content "..." --category tech
python3 skills/save_knowledge/bin/save_knowledge.py search --query "python"
```

### save_user
Хранит профили пользователей (предпочтения, заметки, теги) в `data/users/`.

```bash
python3 skills/save_user/bin/save_user.py save --user-id 12345 --name "Иван" --notes "..."
python3 skills/save_user/bin/save_user.py get --user-id 12345
```

### export_data
Экспортирует данные в markdown, JSON или CSV.

```bash
python3 skills/export_data/bin/export_data.py --type all --format markdown
python3 skills/export_data/bin/export_data.py --type ideas --format json
```

## Приватность

- Папка `data/` полностью исключена из git
- Личные данные пользователей никогда не раскрываются в групповых чатах
- Конфиги с токенами хранятся только локально

## Планы

- [x] Перенос на Mac mini
- [ ] RAG-поиск по базе знаний
- [ ] Веб-интерфейс для просмотра данных
- [ ] Интеграция с календарём и задачами
