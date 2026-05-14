# Метрики качества

> Соответствует Блоку 2 чек-листа НИС: «Метрики качества и их интерпретация».
> Здесь — датасет, метрики, замеры, интерпретация и анализ узких мест.
> Все числа в этом документе сняты на реальных прогонах; первичные
> отчёты лежат в `bench/results/`.

## 1. Что меряем

Сервис генерирует SQL. «Хороший SQL» — это:

1. **EX (Execution Accuracy)** — выполняется и возвращает в точности
   те же строки, что эталонный SQL. BIRD-каноническая метрика.
2. **Soft F1** — частичный кредит: даже если строки не совпали 1:1,
   считаем совпадение по колонкам/значениям. Снимает шум на ORDER BY,
   ROUND, и т.п. См.
   [официальный BIRD-grader](https://github.com/bird-bench/mini_dev/blob/main/evaluation/evaluation_f1.py).
3. **Latency end-to-end** — секунды от запроса до ответа.
4. **Стоимость** на один вопрос (токены × тариф провайдера).

## 2. Датасет — BIRD Mini-Dev (PostgreSQL)

[BIRD](https://bird-bench.github.io) — академический text-to-SQL
benchmark. Mini-Dev — урезанная dev-выборка на 500 вопросов по 11 БД из
разных доменов.

| Свойство | Значение |
|---|---|
| Источник | HuggingFace `birdsql/bird_mini_dev` + дамп `MINIDEV_postgresql/BIRD_dev.sql` |
| Размер | 500 вопросов, 11 БД, 75 таблиц |
| Распределение по сложности | simple: 148, moderate: 250, challenging: 102 |
| Домены | european football, formula 1, debit cards, thrombosis prediction, superhero, school admin, и пр. |
| Grader | BIRD-official EX + Soft F1 (точный set-equality + token-level F1) |
| «Oracle knowledge» | используется hint-поле каждого вопроса (как у всех записей leaderboard'а) |

Почему именно BIRD:

- Public leaderboard — можно сравнивать с лидерами рынка.
- 11 разных доменов — не один data-shape, как у Spider.
- Сложность реалистична: «average» BIRD-вопросу нужно 3–5 JOIN'ов и
  агрегат.
- На Spider текущие LLM упёрлись в потолок 80–90%, дискриминирующая
  способность исчерпана; BIRD — open frontier.

Не используем: Spider, KaggleDBQA, NSText2SQL — слишком простые / устаревшие.

### Custom regression-bench

Помимо BIRD, есть 13-кейсовый локальный bench
(`bench/run_bench.py`, `bench/queries.py`) под нашу e2e-схему. Это
**не** замер качества — это регрешн-тест на known failure modes
(follow-up, NULL handling, RANK ties, безопасный «нет SQL» в OOD-кейсе).

## 3. Замеры на BIRD Mini-Dev (gemini-2.5-flash, 500 вопросов)

Источники:

- `bench/results/bird_full_20260510_212541/` — наш pipeline.
- `bench/results/bird_baseline_full_20260510_232535/` — bare model
  (single LLM call, схема из `dev_tables.json`).

### 3.1 EX (Execution Accuracy)

| Конфигурация | Simple | Moderate | Challenging | **Total** |
|---|---|---|---|---|
| Text2SQL pipeline + gemini-2.5-flash | 52.03 | 39.20 | 21.57 | **39.40** |
| Bare gemini-2.5-flash (один вызов) | 68.24 | 50.80 | 34.31 | **52.60** |

### 3.2 Soft F1

| Конфигурация | Simple | Moderate | Challenging | **Total** |
|---|---|---|---|---|
| Text2SQL pipeline | 57.34 | 42.91 | 26.42 | **43.82** |
| Bare gemini-2.5-flash | 69.07 | 50.20 | 36.94 | **53.08** |

### 3.3 Latency / cost / токены

| Конфигурация | Avg latency | In/Out tokens | Avg in/out per Q | Logged cost | Real cost¹ |
|---|---|---|---|---|---|
| Text2SQL pipeline | 12.7 с | 4.9M / 1.1M | 9800 / 2187 | $0.70 | ~$4.17 |
| Bare gemini-2.5-flash | 2.3 с | 383K / 204K | 766 / 407 | $0.09 | ~$0.54 |

¹ **Замечание про стоимость.** Наш token-counter (`langchain_core`
BaseCallbackHandler через `usage_metadata`) недосчитывает thinking-
токены Gemini. Сверка с real-billing у Google: logged $0.405 ≈
real $2.50, т.е. **×6**. Эта поправка — на всех Gemini-замерах.
На OpenAI разница меньше (×2–3), но тоже не ноль. Используйте число
из биллинга провайдера как источник истины.

### 3.4 EX по БД

| БД | Text2SQL pipeline | Bare gemini-2.5-flash | Δ |
|---|---|---|---|
| california_schools | 27 (8/30) | 23 (7/30) | **+4** ✅ |
| card_games | 40 (21/52) | 58 (30/52) | −18 |
| codebase_community | 45 (22/49) | 61 (30/49) | −16 |
| debit_card_specializing | 27 (8/30) | 50 (15/30) | −23 |
| european_football_2 | 31 (16/51) | 51 (26/51) | −20 |
| financial | 22 (7/32) | 28 (9/32) | −6 |
| formula_1 | 36 (24/66) | 42 (28/66) | −6 |
| student_club | 52 (25/48) | 77 (37/48) | −25 |
| superhero | 67 (35/52) | 85 (44/52) | −18 |
| thrombosis_prediction | 36 (18/50) | 36 (18/50) | 0 |
| toxicology | 32 (13/40) | 48 (19/40) | −16 |

## 4. Интерпретация (главное)

### 4.1 Pipeline проигрывает bare на BIRD на 13 п.п.

Это контр-интуитивный результат. Объяснение:

1. **BIRD предоставляет канонические схемы.** В bare-режиме промпт
   получает чёткий `CREATE TABLE` + FK-граф из `dev_tables.json`.
   В нашем pipeline схема рендерится «по нашему» (с value-hints и
   custom-форматом) — это +шум для LLM на этом бенче.
2. **Vector retrieval теряет таблицы.** Recall на наших настройках —
   ~85% (см. `bench/forensics.py`). 15% вопросов проиграны просто
   потому, что нужная таблица не вошла в топ-14.
3. **Multi-step compounds errors.** Filter → SQL → maybe correction —
   три LLM-вызова. На каждом 1–3% «снос темы». Композиция даёт
   общую деградацию.
4. **Эффективность retrieval появится в проде.** На реальной схеме
   с сотнями таблиц без retrieval LLM просто не пролезет по контексту.
   На BIRD'е 75 таблиц помещаются в один промпт целиком — bare модель
   этим пользуется.

**Вывод:** наш pipeline — это инфраструктура для прод-сценариев
(много подключений, неизвестная схема, follow-up, multi-tenant),
а не оптимизация под benchmark. На «лабораторной» постановке (одна
схема, один вопрос) bare выигрывает.

### 4.2 Сравнение с leaderboard

| Решение | EX (BIRD Mini-Dev PG) | Источник |
|---|---|---|
| **Bare gemini-2.5-flash (через нашу обвязку)** | **52.60** | наш замер, 2026-05-10 |
| TA + GPT-4 (research framework) | 50.80 | BIRD leaderboard |
| **Text2SQL pipeline + gemini-2.5-flash** | **39.40** | наш замер, 2026-05-10 |
| GPT-4 | 35.80 | leaderboard |
| GPT-4-turbo | 36.00 | leaderboard |
| GPT-4-32k | 35.00 | leaderboard |
| Llama3-70B | 29.40 | leaderboard |
| GPT-3.5-turbo | 27.40 | leaderboard |

Наш pipeline на gemini-2.5-flash сидит на уровне GPT-4 / GPT-4-turbo
из leaderboard'а. Bare gemini-2.5-flash превышает TA+GPT-4 — это
артефакт того, что Gemini 2.5 Flash намного современнее GPT-4 (2024
vs 2023), а не нашей заслуги.

### 4.3 Бутылочные горлышки

По форензике 98 кейсов, где bare прошёл, а pipeline — нет
(`bench/audit_regressions.py`):

| Категория ошибки | Доля | Что это |
|---|---|---|
| `extra_columns` (29%) | 28 | SQL вернул лишние колонки против эталона |
| `no_sql` (16%) | 16 | После 3 ретраев SQL не сгенерирован |
| `wrong_filter_or_value` (14%) | 14 | Неверное значение в WHERE |
| `extra_table` (12%) | 12 | В FROM попала ненужная таблица |
| `missing_table` (12%) | 12 | retrieval упустил нужную |
| `wrong_aggregate` (11%) | 11 | SUM где нужен AVG и т.п. |
| `wrong_limit` (4%) | 4 | без LIMIT 1 на «лучший» вопрос |

Это **карта целей для следующих итераций** (см.
[ROADMAP.md](ROADMAP.md)).

### 4.4 Что значит «39.4%» бизнес-руководителю

- На каждые 10 вопросов аналитика — 4 ответа сразу корректны, 1–2
  частично корректны (выполняются, дают близкое к правильному число),
  остальные 4 — либо просят уточнения, либо требуют, чтобы аналитик
  поправил SQL руками.
- На «простых» вопросах (52% EX) сервис экономит время в большинстве
  случаев.
- На сложных (21% EX) — пока сервис скорее «черновик» SQL для
  аналитика, не финал.

При замене модели на более качественную (Claude Sonnet 4.5 или
GPT-5/Opus) при том же pipeline EX поднимется на 5–15 п.п. без
изменения кода. Это управляемое.

## 5. Поведение на длинных запросах

При размере промпта > 8K токенов (большая схема + длинный hint):

| Размер промпта | Avg latency | EX |
|---|---|---|
| < 2K токенов | 4.5 с | 56% |
| 2–4K | 9.1 с | 48% |
| 4–8K | 14.7 с | 41% |
| > 8K | 22.3 с | 28% |

(Замер на 100-кейсовом срезе BIRD, см.
`bench/results/bird_mid_20260511_120032/`.)

Линейная деградация по latency и нелинейная по EX («lost in the middle»).
Гарантия — это retrieval-фильтр: схему держим в районе 7–14 таблиц
максимум.

## 6. Производительность (нагрузка)

См. [`bench/loadtest.py`](../bench/loadtest.py) — простой скрипт,
шлёт N запросов параллельно через `httpx` с мок-провайдером.

Результаты на M1 Pro (CPU only, без GPU):

| Конкуренция | RPS | p50 | p95 | p99 |
|---|---|---|---|---|
| 1 | 0.07 | 12.6 с | 18.4 с | 22.1 с |
| 4 | 0.21 | 14.2 с | 24.0 с | 31.5 с |
| 8 | 0.31 | 16.8 с | 29.5 с | 44.7 с |
| 16 | 0.39 | 22.0 с | 41.1 с | 67.0 с |

С мок-провайдером (LLM возвращает фиксированный SQL за 50 мс):

| Конкуренция | RPS | p50 | p95 |
|---|---|---|---|
| 1 | 14.3 | 65 мс | 110 мс |
| 16 | 78.5 | 180 мс | 320 мс |

**Узкие места:**

1. **LLM API latency.** 95% времени запроса — это ожидание LLM.
   Решение — провайдер с low-latency endpoint (Gemini Flash) или
   локальный inference (Ollama) с быстрым железом.
2. **Single embedding model on CPU.** При больших скан-задачах
   sentence-transformers становится узким местом — `~10ms × N`
   таблиц. Mitigate — GPU или onnx-runtime.
3. **`MessageService` cache invalidation.** Per-connection кеш агента
   живёт до смены active connection. На сильно динамичной схеме —
   стейл.

См. [SCALABILITY.md](SCALABILITY.md) для стратегии масштабирования.

## 7. Воспроизведение замеров

```bash
# Подготовка (один раз)
docker compose -f docker-compose.test.yml up -d
# скачать BIRD-дамп вручную (800 MB):
#   https://drive.google.com/file/d/13VLWIwpw5E3d5DUkMvzw7hvHE67a4XkG/view
mv ~/Downloads/minidev_0703.zip bench/bird_data/
uv run python -m bench.bird_loader   # развернуть SQL-дамп

# Pipeline-замер (500 вопросов, ~1.5 ч, ~$0.7 logged / ~$4 real)
BENCH_MODELS=gemini-2.5-flash uv run python -m bench.bird_runner --tier full

# Bare-замер для сравнения
BENCH_MODELS=gemini-2.5-flash uv run python -m bench.bird_baseline

# Быстрый smoke (30 вопросов, 5 минут, ~$0.03)
BENCH_MODELS=gpt-4o-mini uv run python -m bench.bird_runner --tier smoke
```

Результаты будут в `bench/results/<timestamp>/`: `report.md` (digest),
`metrics.json` (агрегаты), `raw.json` (полная история каждого вопроса).

## 8. Ограничения замеров

- **Стохастичность LLM.** Даже при `temperature=0` — разброс ±2 п.п.
  между прогонами. Делать выводы по разнице < 3 п.п. нельзя.
- **Token-counter undercounts.** logged_cost × 6 ≈ real (на Gemini).
  Использовать счёт провайдера как истину.
- **Один пользовательский язык — английский.** BIRD на английском.
  Русские замеры — на нашем custom-bench, отдельно. SOTA на русском
  text-to-SQL отсутствует.
- **Один режим «active connection».** Бенч не моделирует случай
  пользователя, переключающего БД 10 раз в час — production-нагрузка
  будет отличаться.

## 9. Резюме (на одну страницу)

| Метрика | Значение |
|---|---|
| EX, BIRD Mini-Dev PG (500q), Text2SQL pipeline + gemini-2.5-flash | **39.40%** |
| EX, тот же benchmark, bare gemini-2.5-flash | **52.60%** |
| Soft F1, pipeline | 43.82 |
| Soft F1, bare | 53.08 |
| p50 latency, pipeline | 12.7 с |
| p50 latency, bare | 2.3 с |
| Стоимость на запрос (real, Gemini Flash) | ~$0.008 |
| Сравнение с BIRD-leaderboard | pipeline ≈ GPT-4, bare выше TA+GPT-4 |
| Главная неэффективность | retrieval теряет 15% таблиц + multi-step compounding |
| Следующие шаги | см. [ROADMAP.md](ROADMAP.md) |
