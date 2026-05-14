# Архитектура

> Соответствует Блоку 3 чек-листа НИС: «Архитектура и расширяемость».
> Здесь — диаграммы, описание слоёв и обоснование границ.

## 1. С высоты птичьего полёта (C4: Level 1, System Context)

```mermaid
flowchart LR
    subgraph "Пользователи"
        ANL[Аналитик / продакт]
        SUP[Support-инженер]
        INT[Внешний сервис<br/>через REST]
    end

    subgraph "Text2SQL"
        T2S((Text2SQL<br/>NL→SQL))
    end

    subgraph "Внешние зависимости"
        LLM[LLM API<br/>OpenAI / Gemini / Anthropic / OCI / Ollama]
        DB1[(Postgres БД 1<br/>пользовательская)]
        DB2[(Postgres БД N<br/>пользовательская)]
    end

    ANL -->|HTTP / WS| T2S
    SUP -->|HTTP / WS| T2S
    INT -->|HTTP| T2S
    T2S -->|prompts| LLM
    T2S -->|read-only SQL + embeddings| DB1
    T2S -->|read-only SQL + embeddings| DB2
```

Text2SQL — single-binary backend + frontend. Внешние зависимости: LLM
(любой из 5 провайдеров, как минимум один обязателен) и пользовательские
PostgreSQL-базы (доступ на чтение).

## 2. Контейнеры (C4: Level 2)

```mermaid
flowchart TB
    subgraph "Browser"
        FE[Frontend — React + Vite<br/>:13000]
    end

    subgraph "Backend container"
        API[Litestar API<br/>:18001]
        AG[LangGraph агент<br/>+ tools]
        EMB[Embedding-сервис<br/>sentence-transformers]
        SCAN[Scanner-сервис<br/>schema introspection]
        LLMF[LLM-фабрика]
        CRED[CredentialStorage<br/>Fernet]
    end

    subgraph "Storage"
        FS[(data/connections.enc<br/>зашифрованные creds)]
        UDB[(Пользовательский Postgres<br/>+ pgvector<br/>notes_&lt;id&gt;)]
    end

    subgraph "External"
        LLM[LLM Provider API]
    end

    FE -->|HTTP /api/*<br/>WS /ws/chat<br/>HTTP /files/csv| API
    API --> AG
    AG --> LLMF
    AG --> EMB
    AG --> UDB
    API --> CRED
    API --> SCAN
    SCAN --> EMB
    SCAN --> UDB
    EMB --> UDB
    LLMF -->|chat completions| LLM
    CRED --> FS
```

`notes_<id>` — служебная таблица в пользовательской БД, хранит
эмбеддинги имён таблиц / описаний / колонок. Per-connection.

## 3. Поток одного запроса (sequence)

```mermaid
sequenceDiagram
    autonumber
    actor U as Пользователь
    participant FE as Frontend
    participant API as Litestar API
    participant MS as MessageService
    participant AG as LangGraph Agent
    participant VS as VectorStore (pgvector)
    participant LLM as LLM Provider
    participant DB as User Postgres

    U->>FE: «Сколько клиентов по регионам?»
    FE->>API: POST /api/messages
    API->>MS: process_messages(messages)
    MS->>AG: invoke (LangGraph)
    AG->>LLM: tool-routing prompt
    LLM-->>AG: choose generate_sql_query
    AG->>VS: vector_search(query, top_k=14)
    VS->>DB: SELECT … FROM notes_<id> ORDER BY embedding <-> $q
    DB-->>VS: relevant tables
    VS-->>AG: 14 candidates
    AG->>LLM: filter prompt (14 → ≤7)
    LLM-->>AG: filtered tables
    AG->>LLM: SQL generation prompt
    LLM-->>AG: SELECT … FROM …
    AG->>AG: read-only denylist check
    AG->>DB: EXECUTE generated SQL
    alt SQL ошибся
        DB-->>AG: error: column "X" does not exist
        AG->>LLM: correction prompt + hint
        LLM-->>AG: исправленный SQL
        AG->>DB: повторное выполнение
    end
    DB-->>AG: result rows
    AG->>LLM: NL-answer prompt
    LLM-->>AG: natural-language answer
    AG-->>MS: {answer, sql, rows, csv_url}
    MS-->>API: response
    API-->>FE: 200 OK
    FE-->>U: рендер ответа + таблица + кнопка CSV
```

WS-стриминг (`/ws/chat`) посылает события `tool_started` /
`tool_result` / `sql_generated` / `done` параллельно с шагами 5–17,
UI рисует прогресс-бар.

## 4. Слои и границы ответственности

```mermaid
flowchart TB
    subgraph "L1 Presentation"
        WEB[React UI]
        REST[REST endpoints]
        WS[WebSocket]
    end
    subgraph "L2 Application"
        MSG[MessageService<br/>оркестрация диалога]
        SCH[ConnectionService<br/>управление подключениями]
        SCAN[ScannerService<br/>скан схемы]
    end
    subgraph "L3 Domain (Agent)"
        GRAPH[LangGraph граф]
        TOOLS[Tools:<br/>generate_sql_query,<br/>show_table,<br/>follow_up]
        VAL[SQL validator]
    end
    subgraph "L4 ML / inference"
        FACT[LLM Factory]
        EMB[Embedding model]
        PROV[Providers:<br/>OpenAI / Gemini / Anthropic / OCI / Ollama]
    end
    subgraph "L5 Infrastructure"
        DB[(Postgres + pgvector)]
        CRED[(Fernet-encrypted creds)]
        LOG[loguru → stdout/file]
    end

    WEB --> REST
    WEB --> WS
    REST --> MSG
    REST --> SCH
    REST --> SCAN
    MSG --> GRAPH
    GRAPH --> TOOLS
    TOOLS --> VAL
    TOOLS --> FACT
    TOOLS --> EMB
    FACT --> PROV
    TOOLS --> DB
    SCAN --> DB
    SCAN --> EMB
    SCH --> CRED
    GRAPH --> LOG
```

| Слой | Что внутри | Чего НЕ должно быть |
|---|---|---|
| **L1 Presentation** | Litestar route handlers, React UI, WS endpoints | Бизнес-логика, ML-вызовы напрямую |
| **L2 Application** | `MessageService`, `ConnectionService`, `ScannerService` — оркестрация use-case | Прямые LLM-вызовы, прямые SQL к user-БД |
| **L3 Domain (Agent)** | LangGraph граф, tools, валидаторы SQL | Доступ к настройкам, env, файлам |
| **L4 ML / inference** | LLM-фабрика, embedding-сервис | DB-логика, чтения user-данных |
| **L5 Infrastructure** | Postgres + pgvector клиенты, файловое хранилище, логгер | Бизнес-правила |

## 5. Расширяемость

### Замена LLM-модели

Все провайдеры наследуют `BaseLLMProvider`
(`src/llm/base.py`). Чтобы добавить новый:

1. Создать класс в `src/llm/providers/<name>.py`,
   реализовать `_create_client()`.
2. Зарегистрировать в `providers: dict` в `src/llm/factory.py`.
3. (опц.) Добавить настройки в `src/common/settings.py` и `.env.example`.

Существующий код агента ничего не знает о провайдере — он работает
через `BaseChatModel` интерфейс LangChain. Тест на это —
`tests/test_nis_critical.py::test_llm_factory_provider_switch`.

### Замена embedding-модели

Embedding-логика инкапсулирована в `src/services/embedding_service.py`.
Сменить модель = один `SentenceTransformer(name)` в инициализации,
адаптировать размерность в pgvector-DDL (`notes_<id>` колонка
`embedding vector(N)`).

### Добавление нового tool в агента

Tools — обычные функции с декораторами LangChain
(`src/agents/tools/init_tools.py`). Граф пересобирается при инициализации
`MessageService` (`_build_agent`).

### Поддержка не-Postgres БД

1. Заменить `pgvector` на внешний vector-store (Qdrant/FAISS) для
   not-Postgres коннекшнов.
2. Адаптировать `SCANNER_SERVICE` под introspection-API целевой БД
   (`pg_catalog` → `information_schema` / vendor-specific).
3. Заменить async-driver (`asyncpg` → `asyncmy`/`aiosqlite`).

Это разовая инженерная работа, не требующая перепроектирования —
все интерфейсы уже параметризованы по подключению.

## 6. Конфигурация и инфраструктура

### Конфиг — наружу

Всё, что может меняться между средами, — в `.env`. Pydantic-settings
(`src/common/settings.py`) валидирует на старте, FAILS-FAST если что-то
пропущено.

| Категория | Переменные |
|---|---|
| LLM | `LLM_PROVIDER`, `MODEL_ID`, `*_API_KEY`, `OPENAI_BASE_URL`, `OLLAMA_BASE_URL` |
| БД | `USERNAME`, `PASSWORD`, `DB_HOST`, `DB_PORT`, `DATABASE`, `DATABASE_ECHO` |
| App | `PORT`, `HOST`, `LOG_LEVEL`, `ENVIRONMENT` |
| Безопасность | `CREDENTIAL_ENCRYPTION_KEY`, `CREDENTIAL_STORAGE_PATH` |
| Скан | `SCANNER_ENABLED`, `SCANNER_INTERVAL` |

### Воспроизводимость запуска

- `pyproject.toml` + `uv.lock` фиксируют точные версии Python-зависимостей.
- `package-lock.json` фиксирует node-зависимости.
- `Dockerfile` — production-режим, `docker-compose.yml` — сборка
  backend, `docker-compose.test.yml` — тестовая БД.
- `Makefile` — типовые операции.

### OpenAPI

Litestar генерирует OpenAPI автоматически из Pydantic-моделей
(`src/common/dto.py`). Swagger-UI на `/docs`, JSON-схема на
`/schema/openapi.json`. Можно использовать для генерации клиента
(openapi-codegen и т.д.).

## 7. Что почитать в коде

| Точка входа | Что смотреть |
|---|---|
| `src/main.py` | Litestar app, lifespan, DI |
| `src/api/messages.py` | endpoint `/api/messages` |
| `src/api/schema.py` | управление подключениями |
| `src/api/websocket.py` | стриминг прогресса |
| `src/agents/services.py` | `MessageService` — orchestrator |
| `src/agents/tools/init_tools.py` | три tools агента + self-correction loop |
| `src/agents/tools/sql_creator.py` | LLM-генерация SQL, `READ_ONLY_DENYLIST` |
| `src/agents/tools/sql_validator.py` | подсказки из Postgres-ошибок |
| `src/agents/tools/required_tables_searcher.py` | vector search |
| `src/services/scanner_service.py` | introspection + value-hints |
| `src/services/embedding_service.py` | sentence-transformers wrapper |
| `src/llm/factory.py` | сменный LLM |
| `src/common/settings.py` | конфиг |
| `src/common/credentials.py` | Fernet-шифрование |

## 8. Архитектурные решения (ADR-light)

| Решение | Альтернатива | Почему так |
|---|---|---|
| Litestar, не FastAPI | FastAPI | Litestar быстрее на async-heavy нагрузках, явная DI, OpenAPI без декораторов |
| LangGraph поверх LangChain | Свой orchestrator | Готовые инструменты graph + checkpoint, прозрачные tools |
| pgvector в той же БД, что данные | Отдельный векторный стор (Qdrant/FAISS) | Одна транзакционная зона, нет отдельной инфры. На объёме до 10⁵ таблиц этого хватает (см. [SCALABILITY.md](SCALABILITY.md)) |
| `all-MiniLM-L6-v2` | OpenAI embeddings | Локально, без API-стоимости, latency мс. Качество достаточное |
| Read-only денилист на регэкспе | Полный SQL parser | sqlglot/ANTLR — overkill для пяти ключевых слов. Бэкап — read-only роль БД, что обязательно по политике |
| Хранение паролей Fernet | os keyring / vault | Минимальная зависимость, переносимо. Не годится для multi-tenant — на roadmap |
| Зашитый WS-стриминг прогресса | SSE / polling | UX лучше; latency 8–15 с без feedback'а — UX-проблема |
