# Примеры использования API

Все запросы — против поднятого backend'а на `http://localhost:18001`.
Перед использованием убедитесь, что:

1. Сервис запущен (`uv run python run.py`).
2. В UI создано подключение к БД и сделано активным.

## Файлы в этой папке

| Файл | Что показывает |
|---|---|
| `01-health.sh` | Health-check |
| `02-ask-question.sh` | `POST /api/messages` — обычный вопрос |
| `03-followup.sh` | Follow-up в рамках одной сессии |
| `04-direct-sql.sh` | `POST /api/sql` — прямое выполнение SQL |
| `05-list-connections.sh` | Список подключений |
| `06-create-connection.sh` | Добавление нового подключения |
| `07-set-active.sh` | Активация подключения |
| `08-rescan-schema.sh` | Принудительный пересканирование схемы |
| `requests.http` | Все запросы в формате JetBrains/REST Client |

## Минимальный flow

```bash
# 1. Проверить, что backend жив
bash 01-health.sh

# 2. Список подключений
bash 05-list-connections.sh

# 3. Спросить (на активном подключении)
bash 02-ask-question.sh "Сколько клиентов в каждой стране?"
```
