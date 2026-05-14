# BIRD Mini-Dev — BARE MODEL BASELINE — 2026-05-10T23:45:33+00:00

Single LLM call per question. No vector retrieval, no agent loop, no retry, no correction. BIRD's canonical schema from dev_tables.json.

## EX (Execution Accuracy)

| Model | Simple | Moderate | Challenging | **Total** |
|---|---|---|---|---|
| gemini-2.5-flash | 68.24 (148) | 50.80 (250) | 34.31 (102) | 52.60 (500) |

## Soft F1

| Model | Simple | Moderate | Challenging | **Total** |
|---|---|---|---|---|
| gemini-2.5-flash | 69.07 (148) | 50.20 (250) | 36.94 (102) | 53.08 (500) |

## Cost & tokens

| Model | In/Out tokens | Avg/Q | Avg latency | Logged cost |
|---|---|---|---|---|
| gemini-2.5-flash | 382875/203637 | 766/407 | 2.3s | $0.090 |

## Per-DB EX

| DB | gemini-2.5-flash |
|---|---|
| california_schools | 23 (7/30) |
| card_games | 58 (30/52) |
| codebase_community | 61 (30/49) |
| debit_card_specializing | 50 (15/30) |
| european_football_2 | 51 (26/51) |
| financial | 28 (9/32) |
| formula_1 | 42 (28/66) |
| student_club | 77 (37/48) |
| superhero | 85 (44/52) |
| thrombosis_prediction | 36 (18/50) |
| toxicology | 48 (19/40) |