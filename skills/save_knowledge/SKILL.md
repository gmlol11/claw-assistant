---
name: save_knowledge
description: Сохраняет документы, ссылки и факты в локальную базу знаний data/knowledge/. Поддерживает поиск по базе.
---

# Save Knowledge Skill

Используй этот skill, когда пользователь:
- просит запомнить статью, документ, ссылку или факт;
- пишет "добавь в базу знаний", "запомни это", "сохрани документ";
- хочет найти что-то в базе знаний: "что ты знаешь о...", "найди в базе".

Скрипт:

~/projects/claw-assistant/skills/save_knowledge/bin/save_knowledge.py

## Сохранить документ

```bash
python3 ~/projects/claw-assistant/skills/save_knowledge/bin/save_knowledge.py save \
  --title "Название документа" \
  --content "Текст или краткое содержание" \
  --category tech \
  --tags "python,api,openai" \
  --source "https://example.com или telegram"
```

Категории (`--category`):
- `general` — общее (по умолчанию)
- `tech` — технические материалы
- `product` — продуктовые решения
- `people` — контакты и люди
- `processes` — процессы и инструкции
- `references` — справочные материалы

## Поиск в базе знаний

```bash
python3 ~/projects/claw-assistant/skills/save_knowledge/bin/save_knowledge.py search \
  --query "ключевое слово" \
  --category tech
```

## Список всех документов

```bash
python3 ~/projects/claw-assistant/skills/save_knowledge/bin/save_knowledge.py list
```

Файлы сохраняются по пути:
`~/projects/claw-assistant/data/knowledge/{category}/{дата}_{заголовок}.md`

После сохранения сообщи пользователю путь к файлу.
