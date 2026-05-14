# Roadmap и риски

> Соответствует Блоку 4 чек-листа НИС: «План развития».
> Три направления развития и системные риски проекта.

## Три направления развития

### Направление 1 — Качество SQL: догнать bare-baseline и обогнать

**Где мы сейчас.** На BIRD Mini-Dev PG наш pipeline на gemini-2.5-flash
даёт 39.4% EX. Bare той же модели — 52.6%. Это «отрицательный лифт» в 13
п.п. — pipeline вычитает качество, а не добавляет (см.
[METRICS.md](METRICS.md)).

**Куда хотим прийти.** Pipeline > bare на 5–10 п.п., т.е. целимся в
**~58% EX** на gemini-2.5-flash.

**Что для этого делать (приоритет по audit_regressions.py):**

1. **Tier 1 — упростить системный промпт.** Атрибуция показала, что
   простой промпт даёт +6 п.п. На 100q-срезе вариант C (упрощённый
   prompt) даёт 44%, против 38% pipeline-default. Эффективная работа.
2. **Tier 2 — отключить mandatory schema alignment.** Атрибуция: TA-SQL
   alignment срабатывает на 94/100 и теряет ~2 п.п. Сделать advisory
   (показывать LLM как hint, не enforce'ить).
3. **Расширить retrieval с 14 до 20 таблиц.** На regression-audit'е
   12% ошибок — missing table. +6 в retrieval — компромисс между
   recall и шумом в промпте.
4. **Bare-fallback после ретраев.** Сейчас 3 ретрая → fail. Добавить
   4-й fallback: single LLM call с `dev_tables.json`-style схемой.
   Атрибуция rescuing 2/100 кейсов.
5. **Промпт-правила по error categories:**
   - «return ONLY columns asked» → −28 кейсов extra_columns;
   - «singular phrasing → LIMIT 1» → −4 кейса wrong_limit;
   - «NULLIF + CAST AS REAL для процентов» → −11 кейсов wrong_aggregate.

**Метрика прогресса:** EX на BIRD Mini-Dev (500 вопросов).
Сейчас 39.4%. Целевая отметка 6 месяцев — 50%, 12 месяцев — 58%.

**Что почитать в коде:** `src/agents/tools/prompt_templates.py`,
`src/agents/tools/init_tools.py`, `bench/audit_regressions.py`.

### Направление 2 — Multi-database: за пределы PostgreSQL

**Зачем.** В типичном enterprise — MySQL для legacy, ClickHouse / Snowflake
для аналитики, MS SQL Server в финансах. Text2SQL сейчас только Postgres.

**Что нужно сделать:**

1. **Абстракция vector-store.** Сейчас pgvector жёстко прибит к
   `notes_<id>` в той же БД. Вынести интерфейс `VectorStore`,
   реализовать:
   - pgvector (текущий) — для Postgres-коннекшнов;
   - faiss / qdrant — для всех остальных, отдельный сервис.
2. **Адаптеры introspection.** `ScannerService` сейчас читает
   `pg_catalog` / `information_schema` Postgres. Сделать стратегию
   per-dialect:
   - MySQL: `information_schema.tables/columns`.
   - SQL Server: `sys.tables` + `sys.columns`.
   - SQLite: `sqlite_master`.
3. **SQL-dialect-aware промпты.** LLM знает диалекты, но текущий
   промпт у нас Postgres-флавор (`ILIKE`, `EXTRACT`, etc.). Добавить
   dialect-флаг в промпт.
4. **Драйверы.** `asyncpg` → `asyncmy` / `aioodbc` / `aiosqlite`.

**Метрика прогресса:** число поддерживаемых СУБД (сейчас 1, цель — 4
за 12 месяцев).

**Что почитать в коде:** `src/services/scanner_service.py`,
`src/services/embedding_service.py`,
`src/agents/tools/required_tables_searcher.py`.

### Направление 3 — Production-grade: tenancy, auth, audit

**Зачем.** MVP — self-hosted single-tenant. Чтобы выйти в SaaS или
давать B2B-сервис нескольким клиентам — нужны базовые
production-фичи.

**Что нужно сделать:**

1. **Auth.** OIDC / OAuth2. Litestar-friendly интеграция —
   `litestar-jwt` или внешний прокси. Per-user сессии вместо
   глобального state.
2. **Multi-tenancy.** Tenant как первичная сущность:
   - схема БД per tenant (`tenant_<id>_notes_<conn_id>` или
     отдельные БД);
   - per-tenant LLM-квоты и rate-limit;
   - per-tenant credentials store (не один `connections.enc` на всё).
3. **Audit log.** Каждый SQL → строка в audit-таблице (кто, когда,
   что спросил, какой SQL получился, что выполнилось, что вернулось
   по объёму). Для compliance.
4. **Observability.** OpenTelemetry trace на каждом шаге pipeline,
   Prometheus metrics, alerting на превышение latency p99 или
   self-correction rate.
5. **Backup/restore для подключений.** Сейчас `connections.enc` —
   один файл. Сделать экспорт/импорт + key rotation.
6. **Read-only role enforcement.** Сейчас рекомендация в README.
   Сделать «hard»: при подключении пытаемся `INSERT` в temp-таблицу,
   если получилось — отказываем в активации.

**Метрика прогресса:** прохождение compliance-чеклиста (SOC 2 Type 1
как минимум).

**Что почитать в коде:** `src/api/messages.py`,
`src/common/credentials.py`, `src/main.py`.

## Риски

### Технические

| Риск | Вероятность | Импакт | Митигация |
|---|---|---|---|
| **LLM-провайдер deprecate'нет дешёвую модель** | высокая | высокий | Фабрика провайдеров; интеграционные тесты на >1 провайдере; locked версии моделей в env |
| **Цены на LLM вырастут × 2-5** | средняя | высокий | Local Ollama для filter-step; prompt caching; кеш ответов на горячие вопросы |
| **API rate-limit при росте трафика** | средняя | средний | Несколько API-ключей; очередь с приоритетом; backpressure в API gateway |
| **Стохастичность LLM ломает регрессионные тесты** | высокая | низкий | Тесты опираются на детерминированную часть (guardrails, factory). LLM-завязанные тесты — в `bench/`, не в pytest |
| **pgvector расширение не доступно у заказчика** | средняя | средний | Альтернативный путь — внешний vector-store (FAISS/Qdrant), уже на roadmap |
| **Длинная схема не лезет в контекст модели** | средняя | средний | Retrieval-фильтр; chunked schema rendering |
| **SQL-инъекция через NL-вход** | низкая | низкий | Гард-рейл блокирует write-операции; роль БД read-only |
| **Hallucination даёт «правдоподобный, но не работающий» SQL** | средняя | средний (UX) | Self-correction loop; результат всегда показывается пользователю |
| **Утечка PII через LLM-промпт** | средняя | критический | Local Ollama для чувствительных контуров; запрет на отправку строк (только схема) |

### Продуктовые

| Риск | Вероятность | Импакт | Митигация |
|---|---|---|---|
| **Пользователи не доверяют сгенерированному SQL** | высокая | высокий | Всегда показываем сгенерированный SQL; кнопка «поправить руками» в UI (roadmap) |
| **EX 39% — слишком низко для production-use без аналитика** | высокая | средний | Позиционирование: «черновик SQL для аналитика», не «замена аналитика»; рост EX по Направлению 1 |
| **Узкая ЦА (только команды с Postgres)** | высокая | средний | Направление 2 (multi-DB) |
| **Конкуренция от Metabase / Snowflake Cortex / etc.** | высокая | средний | Преимущества: self-hosted, on-premise, сменный LLM, прозрачный SQL. Фокус на «доверенный контур» нишу |
| **Дешёвые LLM «обгонят» нашу обвязку** | средняя | средний (стратегический) | Если bare-модель решит задачу за один вызов — pipeline нужен только для production-фичей (multi-conn, audit). Это OK, главное — не делать pipeline тяжелее без причины |

### Операционные

| Риск | Вероятность | Импакт | Митигация |
|---|---|---|---|
| **`CREDENTIAL_ENCRYPTION_KEY` потерян** | низкая | критический | Документация по rotation + backup ключа в KMS / vault |
| **Скан схемы зависает на большой БД** | средняя | средний | Timeout + cancellation в `ScannerService`; batched scanning |
| **Backend крашится — теряются in-memory сессии** | средняя | низкий | Сейчас сессия короткая, теряется только промежуточный state. Долгосрочно — Redis-backed sessions |
| **Никто не понимает почему модель ответила именно так** | высокая (постоянно) | низкий | Логи loguru с полным prompt'ом (sanitized); reproducer в `bench/raw.json` |

## Что вне scope даже long-term

Чтобы roadmap был фокусным:

- **Голосовой ввод, ASR.** Отдельный продукт, не закрывает core-боль.
- **Visualisation / dashboard builder.** Это уже Metabase / Tableau,
  не наша зона.
- **Mobile-приложение.** Web достаточно.
- **Текстовая суммаризация документов (RAG over docs).** Другая
  задача, другой product market fit.

## Что нужно немедленно (next sprint)

Не «направления», а конкретные тикеты:

1. Включить упрощённый системный промпт (Tier 1 из attribution).
   Ожидаемый лифт +6 п.п. EX.
2. Отключить mandatory schema alignment, сделать advisory.
3. `retrieval limit 14 → 20`.
4. Bare-fallback после ретраев.

Все четыре уже исследованы (см. [METRICS.md](METRICS.md) разделы 4.3,
данные `bench/results/bird_mid_*/`), осталось закоммитить.

После — снять новый 500q-замер, зафиксировать в `bench/results/`,
обновить [METRICS.md](METRICS.md).
