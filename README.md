# Text2SQL — Natural Language → SQL

Сервис, который превращает вопросы на естественном языке (русском или
английском) в SQL-запрос к PostgreSQL, выполняет его в read-only режиме и
возвращает пользователю и таблицу результатов, и текстовый ответ, и CSV.

Проект подан как итоговый по курсу НИС. Содержательная документация и
обоснование оценочных блоков лежат в каталоге [`docs/`](docs/):

- [Формализация задачи, ЦА, сценарии, НФТ](docs/REQUIREMENTS.md)
- [MVP: что вошло, что нет, почему](docs/MVP.md)
- [Обоснование ML и выбора моделей](docs/ML_JUSTIFICATION.md)
- [Архитектура и диаграммы](docs/ARCHITECTURE.md)
- [Метрики, замеры, интерпретация](docs/METRICS.md)
- [Масштабируемость и узкие места](docs/SCALABILITY.md)
- [Roadmap и риски](docs/ROADMAP.md)

## Что это

```
вопрос пользователя
   ↓
векторный поиск релевантных таблиц (pgvector + sentence-transformers)
   ↓
LLM-фильтр (отбрасывает лишние таблицы)
   ↓
LLM-генератор SQL (с гард-рейлами read-only)
   ↓
исполнение в PostgreSQL
   ↓
natural-language ответ + CSV для скачивания
```

Стек:

- **Backend** — Python 3.13, Litestar (async), LangChain/LangGraph, async
  SQLAlchemy + asyncpg, pgvector для хранения эмбеддингов схемы,
  sentence-transformers (all-MiniLM-L6-v2) для построения эмбеддингов.
- **Frontend** — React 18, Vite, Zustand, TanStack Query, Tailwind.
- **LLM-провайдеры** (подключаются через единый интерфейс) — OpenAI,
  Anthropic, Google (Gemini), Oracle Cloud Generative AI, локальный Ollama.

## Быстрый запуск

### Требования

- Python 3.13 и [uv](https://github.com/astral-sh/uv) (`brew install uv`).
- Node.js 18+ и npm.
- Docker Desktop (чтобы поднять PostgreSQL с pgvector локально).
- API-ключ хотя бы одного LLM-провайдера (минимально дешёвый — OpenAI с
  `gpt-4o-mini` или Google с `gemini-2.5-flash`).

### 1. Поднять PostgreSQL с pgvector

```bash
docker compose -f docker-compose.test.yml up -d
```

Поднимет Postgres на `localhost:5433` (БД `testdb`, пользователь `testuser`,
пароль `testpass`) с расширением `vector` и засеянной демо-схемой.

### 2. Подготовить `.env`

```bash
cp .env.example .env
```

Минимально нужно проставить:

```env
# База
USERNAME=testuser
PASSWORD=testpass
DB_HOST=localhost
DB_PORT=5433
DATABASE=testdb

# LLM (выберите одного провайдера)
LLM_PROVIDER=openai
MODEL_ID=gpt-4o-mini
OPENAI_API_KEY=sk-...

# Приложение
PORT=18001
HOST=127.0.0.1
CSV_DOWNLOAD_BASE_URL=http://localhost:18001/files/csv

# Ключ для шифрования сохранённых креденшелов подключений
# (сгенерировать через:
#  python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())")
CREDENTIAL_ENCRYPTION_KEY=<сгенерированный-ключ>
```

Все переменные перечислены и описаны в [`.env.example`](.env.example).

### 3. Установить зависимости и поднять backend

```bash
uv sync
uv run python run.py
```

API доступен на `http://127.0.0.1:18001`. OpenAPI-схема —
`http://127.0.0.1:18001/schema/openapi.json`, Swagger-UI — `/docs`.

### 4. Frontend

```bash
cd frontend
npm install
npm run dev
```

Откройте `http://localhost:13000`. Vite проксирует `/api`, `/ws`, `/files` к
backend на `18001`, никаких URL в UI настраивать не надо.

### 5. Подключить базу и задать вопрос

1. Кнопка статуса подключения (правый верх) → **Add Connection**.
2. Host / port / database / user / password → **Test Connection** → **Save**.
3. В списке подключений (⋮) → **Set Active**.
4. Слева подгрузится дерево таблиц, в чат можно начинать писать вопросы.

Первый вопрос против нового подключения запускает фоновый скан схемы —
сервис собирает имена таблиц, колонки, value-hints (`ENUM` / `CHECK` /
sampling `DISTINCT`), строит эмбеддинги и кладёт в служебную таблицу
`notes_<connection_id>` в той же БД. Дальше каждый вопрос пользуется этими
эмбеддингами для векторного поиска.

## Docker для бэкенда

```bash
make build       # собрать образ
make up          # поднять prod-режим на :18001
make dev         # с live-reload
make logs        # хвост логов
make down        # остановить
```

`docker-compose.yml` поднимает только backend. Frontend разворачивается
рядом (`npm run dev` или сборка `npm run build` под любым прокси).

## API в кратце

| Метод | Маршрут | Назначение |
|---|---|---|
| `GET` | `/health` | health-check |
| `POST` | `/api/messages` | вопрос → ответ + SQL + CSV |
| `POST` | `/api/sql` | прямое выполнение SQL (read-only) |
| `POST` | `/api/schema/connections` | CRUD подключений |
| `POST` | `/api/schema/connections/{id}/activate` | сделать активным |
| `POST` | `/api/schema/connections/{id}/scan` | пересканировать схему |
| `WS` | `/ws/chat` | стриминг прогресса агента |
| `GET` | `/files/csv/{token}` | скачать CSV с результатом |

Полный набор примеров — в [`examples/`](examples/). Минимум:

```bash
curl -X POST http://localhost:18001/api/messages \
  -H 'Content-Type: application/json' \
  -d '{
    "messages": [
      {"role": "user", "content": "Сколько клиентов в каждом регионе?"}
    ]
  }'
```

## Разработка

```bash
# backend
uv run pytest                 # тесты
uv run ruff check . --fix
uv run ruff format .
uv run pyright

# frontend
cd frontend
npm run test:run
npm run type-check
npm run lint
```

## Замер качества: BIRD Mini-Dev

В каталоге [`bench/`](bench/) лежит самописная обвязка над
[BIRD Mini-Dev (PG)](https://bird-bench.github.io). Это публичный
benchmark на 500 вопросов с 11 БД, EX/Soft-F1 grader из официального
репозитория. Результаты замеров и интерпретация — в
[`docs/METRICS.md`](docs/METRICS.md). Готовые отчёты —
[`bench/results/bird_full_20260510_212541/report.md`](bench/results/bird_full_20260510_212541/report.md)
и
[`bench/results/bird_baseline_full_20260510_232535/report.md`](bench/results/bird_baseline_full_20260510_232535/report.md).

## Безопасность

- На SQL висит read-only гард-рейл (`READ_ONLY_DENYLIST` в
  `src/agents/tools/sql_creator.py`) — блокируются `DROP`, `DELETE`,
  `UPDATE`, `INSERT`, `ALTER`, `TRUNCATE`, `MERGE`, `CREATE TABLE`,
  `CREATE INDEX`. Это не замена правам на уровне БД — заведите для
  сервиса read-only роль и выдайте ей только нужные `SELECT`.
- В приложении нет аутентификации. Биндите на `127.0.0.1` или ставьте за
  reverse-proxy с авторизацией.
- Сохранённые креденшелы подключений лежат в `data/connections.enc`,
  зашифрованные Fernet-ключом из `CREDENTIAL_ENCRYPTION_KEY`. Потеряете
  ключ — потеряете возможность их расшифровать.

## Структура

```
src/
├── api/         # Litestar-маршруты (messages, sql, schema, websocket, health)
├── agents/      # агент-конвейер
│   ├── services.py        # MessageService — главный orchestrator
│   └── tools/             # generate_sql_query, show_table, follow_up + SQL gen
├── common/      # настройки, DTO, ошибки, логгер, хранилище креденшелов
├── llm/         # фабрика провайдеров (openai/anthropic/google/oci/ollama)
└── services/    # connection, scanner, embedding, scheduler

frontend/src/
├── components/  # UI (чат, подключения, схема, ошибки)
├── hooks/       # useChat, useConnection, useSchema, useWebSocket
├── services/    # axios-клиент
├── store/       # Zustand-стор
└── utils/       # cn, download, csv

bench/           # BIRD-обвязка + кастомные регрешн-кейсы
docs/            # документация для НИС
examples/        # примеры запросов к API
tests/           # pytest
presentation/    # презентация (LaTeX beamer)
```

## Демонстрация

Скринкаст всего флоу — файл [`demo.mp4`](demo.mp4) в корне репо
(подключение к тестовой БД, два вопроса в чат, follow-up, выгрузка SQL и
CSV). Подробное описание сценария — в [`docs/DEMO.md`](docs/DEMO.md).
