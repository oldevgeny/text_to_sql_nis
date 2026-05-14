# Масштабируемость

> Соответствует Блоку 3 чек-листа НИС: «Масштабируемость».
> Отвечаем на три вопроса: где узкое место, как масштабировать,
> какие риски. Опираемся на замеры из [METRICS.md](METRICS.md).

## 1. Узкие места — карта

```mermaid
flowchart LR
    REQ[HTTP запрос<br/>POST /api/messages]
    GW[Litestar handler]
    AG[Agent<br/>LangGraph]
    EMB[Embedding<br/>encode]
    VEC[pgvector<br/>cosine search]
    LLM[LLM API<br/>external]
    SQL[Postgres<br/>EXEC]

    REQ --> GW --> AG
    AG --> EMB --> VEC
    AG -->|3-5 calls| LLM
    AG --> SQL
    LLM -.-> AG
    SQL -.-> AG

    style LLM fill:#f88,color:#000
    style EMB fill:#fb8,color:#000
    style VEC fill:#fb8,color:#000
```

| Узел | Длительность (p50) | Доля в общем latency |
|---|---|---|
| HTTP gateway | <5 мс | <1% |
| Agent оркестрация | 200 мс | 2% |
| Embedding (запрос) | 10 мс | <1% |
| pgvector cosine search | 20 мс | <1% |
| **LLM API (3-5 вызовов)** | **11–13 с** | **~93%** |
| Postgres EXEC SQL | 50–200 мс | 1–2% |

**Главное узкое место — LLM API.** Всё остальное — округление.

## 2. Сценарии нагрузки и где сломается первым

### Сценарий A. Один пользователь, частые вопросы

- ~1 запрос в минуту, p50 latency 12–15 с.
- **Не сломается ничего** — текущая архитектура держит это с запасом.

### Сценарий B. Команда 10–50 человек

- Пиковые ~5 RPS, ~50 одновременных активных сессий.
- **Узкое место первое — LLM rate-limit.** OpenAI/Gemini имеют
  RPM/TPM лимиты на ключ. На gemini-2.5-flash free-tier — 15 RPM,
  paid — 1000 RPM. На 5 RPS = 300 RPM, помещаемся в paid с запасом.
  При росте — нужны ключевые квоты или несколько ключей с round-robin.
- **Узкое место второе — память backend'а.** `MessageService` хранит
  per-connection agent с LLM-клиентом, vector-store, scanner и т.д.
  ~50 MB на коннекшен. На 50 одновременных = 2.5 GB.
- **Узкое место третье — connection pool Postgres.** SQLAlchemy
  default — 5 idle + 10 overflow. На 50 одновременных тут затык:
  expand `pool_size` или ставить PgBouncer.

### Сценарий C. SaaS — 1000+ пользователей

- Пиковые ~50–100 RPS.
- **Multi-tenant изоляция.** Текущий код не tenant-aware. Нужно:
  - префикс схемы / отдельная БД на тенант для `notes_<id>`;
  - изоляция креденшелов (сейчас один `connections.enc` файл);
  - rate-limiting по tenant.
- **LLM-стоимость.** При 100 RPS × $0.008/запрос = $0.8/сек =
  $2880/час реальной стоимости только на LLM.

### Сценарий D. Сильно растущая схема (50 → 500 → 5000 таблиц)

- pgvector cosine на 500 таблиц — 20 мс (sequential scan). На 5000 —
  100–200 мс. На 50 000 — секунда+ — здесь нужны индексы (см. ниже).
- Размер промпта растёт (filter step видит больше кандидатов). После
  ~30 таблиц в промпте качество LLM деградирует.
- Скан схемы 500 таблиц на CPU sentence-transformers — ~5 секунд,
  допустимо. 5000 — минуты, рост линейный.

## 3. Стратегия масштабирования по уровням

### Уровень 0 — single-machine (текущий)

Hostable как один Docker-контейнер с пользовательской БД рядом.
Хватает на команду до 10 человек.

### Уровень 1 — horizontal stateless

```mermaid
flowchart LR
    LB[Load Balancer<br/>Nginx / ALB]
    A1[Text2SQL backend #1]
    A2[Text2SQL backend #2]
    A3[Text2SQL backend #3]
    REDIS[(Redis<br/>session + agent cache)]
    PG[(Postgres<br/>+ pgvector)]
    LLM[LLM API]

    LB --> A1
    LB --> A2
    LB --> A3
    A1 --> REDIS
    A2 --> REDIS
    A3 --> REDIS
    A1 --> PG
    A2 --> PG
    A3 --> PG
    A1 --> LLM
    A2 --> LLM
    A3 --> LLM
```

Изменения:

1. **Stateless процессы.** Сейчас `MessageService` per-connection кеш
   живёт в `app.state` — это in-process. Перенести в Redis: ключ
   = `(tenant_id, connection_id)`, value = сериализованный контекст
   (relevant_tables, last_sql, conversation_id).
2. **Sticky sessions для WS.** WebSocket-сессия должна попадать
   на тот же бэкенд, что начал её. Решается на уровне LB.
3. **Shared pgvector.** Все бэкенды читают/пишут в один pgvector.
   Это уже так, изменений нет.

После уровня 1 узким становится LLM rate-limit и Postgres connection
pool, не backend.

### Уровень 2 — оптимизация retrieval

Когда схема растёт > 1000 таблиц на коннекшен:

1. **HNSW-индекс на pgvector.** Сейчас по умолчанию sequential scan
   на колонке `embedding`. Добавить:
   ```sql
   CREATE INDEX ON notes_<id> USING hnsw (embedding vector_cosine_ops);
   ```
   Latency cosine search падает с O(N) до O(log N). Recall ≈ 95%
   при стандартных параметрах HNSW.
2. **Sharding по domain.** Если у одного клиента 10 «логических» БД,
   каждая на тысячи таблиц — разделять не одной `notes_<id>` таблицей,
   а тематическими (по prefix, schema, owner).
3. **Кеш топ-N для частых вопросов.** Хеш промпта → готовый ответ.
   Полезно для типовых support-кейсов.

### Уровень 3 — ML-side оптимизация

1. **Replace embeddings с CPU на ONNX/quantized.** `all-MiniLM-L6-v2`
   в onnx-runtime ускоряется в 2–3× без потери качества.
2. **Local LLM для дешёвых шагов.** Filter-step (отбраковка таблиц)
   и follow-up rewriting не требуют SOTA-модели. Маленький Llama-3-8B
   в Ollama снимает ~30% LLM-расходов.
3. **Speculative execution.** Параллельно запускать «дорогую» и
   «дешёвую» модель — отдаём первую, если она быстрее, иначе
   ждём дорогую.
4. **Prompt caching.** Anthropic/Google поддерживают prompt caching
   за смешные деньги. Системный промпт + schema rendering можно
   кешировать, экономия до 90% input-токенов.

### Уровень 4 — Multi-region / failover

Когда нужен SLA 99.9%+:

- Активный/пассивный deploy в двух регионах.
- LLM-фабрика c fallback — если основной провайдер 5xx → автопереключение
  на резервный (например, gemini → openai).
- pgvector реплика в каждом регионе.

## 4. Стоимость на масштабе (LLM)

| Пользователей | Запросов/сутки | Cost/сутки (Gemini Flash, real) | Cost/мес |
|---|---|---|---|
| 10 | 200 | $1.60 | $48 |
| 50 | 1500 | $12 | $360 |
| 500 | 20 000 | $160 | $4 800 |
| 5000 | 200 000 | $1 600 | $48 000 |

При переходе на самую дешёвую конфигурацию (filter-step на Ollama,
SQL-step на Gemini Flash, prompt caching) — экономия ~50%.

## 5. Риски при масштабировании

| Риск | Степень | Митигация |
|---|---|---|
| **LLM API outage** (полный отказ провайдера) | критично | LLM-fallback в фабрике; нагрузочно протестировать switch-логику |
| **LLM rate-limit hit** при росте | средне | Несколько ключей с round-robin; отложенная очередь |
| **Стоимость растёт быстрее выручки** | средне | Кеш, переход на дешёвые модели для filter-step, prompt caching |
| **Утечка данных через LLM-prompt** | критично | Self-hosted Ollama для чувствительных контуров; PII-фильтр в API |
| **`notes_<id>` ломает прод-БД** (если её владелец не выделил квоту) | низко | Документируем, что embedding-таблица должна жить в отдельной схеме |
| **Stale embeddings** (схема поменялась, не пересканировали) | средне | Авто-rescan по таймеру (есть в `SCANNER_INTERVAL`); ручной trigger в UI |
| **Hot keys у Redis** при горячих pre-trained сессиях | низко | TTL на сессии, sharded Redis |
| **Vendor-lock LLM API** | средне | Фабрика провайдеров уже снимает риск; нужны интеграционные тесты на каждом провайдере |
| **Hallucinations растут на масштабе** | низко (стабильно) | Сейчас self-correction loop ловит большую часть; будущее — column-validator + alignment |
| **OOM при больших batch-сканах** | средне | streaming + batch size в `ScannerService` |

## 6. Что мониторить (SRE-перспектива)

- **Per-endpoint latency p50/p95/p99** — отдельно для `/api/messages`,
  `/api/sql`, `/api/schema/*`.
- **LLM call success rate** по провайдерам.
- **LLM cost-per-request** — в реальном времени.
- **Token usage** in / out по моделям.
- **Self-correction trigger rate** — высокий = LLM плохо генерит
  SQL, надо менять модель/промпт.
- **pgvector search latency** — растёт = пора HNSW.
- **WS-сессии активные** — индикатор пользовательской нагрузки.

Минимальная сборка — OpenTelemetry → Prometheus → Grafana. Сейчас
не реализовано, на roadmap (см. [ROADMAP.md](ROADMAP.md)).

## 7. Резюме

| Вопрос | Ответ |
|---|---|
| Где главное узкое место? | LLM API latency (~93% времени запроса). Это потолок технологии, ускорить можно только сменой модели/провайдера |
| Как масштабировать? | Stateless backend + Redis для сессий → HNSW на pgvector → split heavy/cheap LLM-вызовы → prompt caching |
| Какие риски? | LLM outage / стоимость / vendor-lock / утечка данных. Митигация — фабрика провайдеров, локальные модели для чувствительных кейсов, мониторинг |
