---
name: save_memory
description: Сохраняет идеи и заметки пользователя в локальные markdown-файлы в проекте claw-assistant.
---

# Save Memory Skill

Используй этот skill, когда пользователь явно подтверждает сохранение идеи или заметки.

Для сохранения используй скрипт:

~/projects/claw-assistant/skills/save_memory/bin/save_memory.py

Пример для идеи:

python3 ~/projects/claw-assistant/skills/save_memory/bin/save_memory.py \
  --type idea \
  --title "Название идеи" \
  --content "Полное содержимое оценки идеи"

Пример для заметки:

python3 ~/projects/claw-assistant/skills/save_memory/bin/save_memory.py \
  --type note \
  --title "Название заметки" \
  --content "Текст заметки"

После успешного сохранения сообщи пользователю путь к файлу.
