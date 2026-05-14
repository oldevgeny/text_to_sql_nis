"""Unit-тесты на критичные функции — для НИС-сдачи (Блок 2).

Покрываем без сетевых вызовов и без поднятой БД:
1. SQL read-only guardrails (`READ_ONLY_DENYLIST` + `_guardrails`)
2. LLM-фабрика провайдеров (factory.create_llm_provider)
3. Fuzzy column matcher из bench (нормализация имён колонок)
4. Системный промпт SQL-генератора (контракт остаётся стабильным)
5. Обработка невалидных входов SQL-валидатора
"""

from __future__ import annotations

import re

import pytest

from src.agents.tools.sql_creator import (
    READ_ONLY_DENYLIST,
    SQLCreator,
    SQLGuardrailException,
)
from src.agents.tools.prompt_templates import (
    SYSTEM_PROMPT,
    SYSTEM_PROMPT_CONTROLLER,
)
from src.llm.factory import (
    UnsupportedProviderError,
    create_llm_provider,
)


# ---------------------------------------------------------------------------
# 1. SQL Read-only guardrails
# ---------------------------------------------------------------------------


def test_guardrail_blocks_drop():
    """Любое DROP — это запрещённая write-операция."""
    with pytest.raises(SQLGuardrailException) as exc:
        SQLCreator._guardrails("DROP TABLE users")
    assert "DROP" in str(exc.value)


def test_guardrail_blocks_delete():
    """DELETE — write."""
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails("DELETE FROM orders WHERE id = 1")


def test_guardrail_blocks_update():
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails("UPDATE orders SET status = 'ok'")


def test_guardrail_blocks_insert():
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails("INSERT INTO orders (id) VALUES (1)")


def test_guardrail_blocks_alter():
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails("ALTER TABLE users ADD COLUMN x INT")


def test_guardrail_blocks_truncate():
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails("TRUNCATE TABLE logs")


def test_guardrail_blocks_create_table():
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails("CREATE TABLE t (id INT)")


def test_guardrail_blocks_lowercase():
    """Денилист регэкспа case-insensitive — lowercase тоже блокируется."""
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails("drop table users")


def test_guardrail_blocks_in_middle_of_query():
    """Запрет ловится даже если ключевое слово не в начале."""
    sql = (
        "SELECT * FROM (SELECT id FROM t) sub; DELETE FROM t WHERE id = 1"
    )
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails(sql)


def test_guardrail_blocks_create_index():
    """CREATE INDEX — это DDL, тоже запрещено."""
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails("CREATE INDEX idx_x ON t (a)")


def test_guardrail_allows_select():
    """Чистый SELECT должен проходить без исключений."""
    SQLCreator._guardrails("SELECT * FROM users WHERE id = 1")


def test_guardrail_allows_select_with_subquery():
    """SELECT с подзапросом, JOIN, GROUP BY — всё OK."""
    sql = """
    SELECT u.id, COUNT(o.id) AS orders
    FROM users u
    LEFT JOIN orders o ON o.user_id = u.id
    WHERE u.created_at > '2025-01-01'
    GROUP BY u.id
    HAVING COUNT(o.id) > 5
    ORDER BY orders DESC
    LIMIT 10
    """
    SQLCreator._guardrails(sql)


def test_guardrail_allows_with_cte():
    """CTE через WITH не должен ложно срабатывать."""
    sql = (
        "WITH recent AS (SELECT * FROM orders WHERE created_at > '2025-01-01') "
        "SELECT * FROM recent"
    )
    SQLCreator._guardrails(sql)


def test_denylist_is_compiled_regex():
    """Денилист — это скомпилированный регэксп с IGNORECASE."""
    assert isinstance(READ_ONLY_DENYLIST, re.Pattern)
    assert READ_ONLY_DENYLIST.flags & re.IGNORECASE


# ---------------------------------------------------------------------------
# 2. LLM-фабрика провайдеров
# ---------------------------------------------------------------------------


def test_factory_rejects_unknown_provider():
    """Запрос неизвестного провайдера — UnsupportedProviderError."""
    with pytest.raises(UnsupportedProviderError) as exc:
        create_llm_provider("nonexistent", model_id="x")
    msg = str(exc.value)
    assert "nonexistent" in msg
    # сообщение об ошибке должно перечислять поддерживаемые
    assert "openai" in msg
    assert "anthropic" in msg
    assert "google" in msg


def test_factory_supports_five_providers():
    """Фабрика заявляет ровно 5 поддерживаемых провайдеров."""
    with pytest.raises(UnsupportedProviderError) as exc:
        create_llm_provider("___definitely_unknown___", model_id="x")
    msg = str(exc.value)
    for name in ("oci", "openai", "anthropic", "ollama", "google"):
        assert name in msg, f"Provider {name} not listed in factory error"


# ---------------------------------------------------------------------------
# 3. Fuzzy column matcher из bench
# ---------------------------------------------------------------------------

# Воспроизводим логику `_match_col` из bench/run_bench.py:210.
# Она используется грейдером, чтобы понять, что `customer_email`
# в SQL-ответе модели — это та же колонка, что `email` в эталоне.


def _match_col(target: str, candidates: list[str]) -> str | None:
    if target in candidates:
        return target
    for c in candidates:
        if c == target or c.endswith("_" + target) or c.startswith(target + "_"):
            return c
    for c in candidates:
        if target in c:
            return c
    return None


def test_fuzzy_match_exact():
    assert _match_col("email", ["email", "name"]) == "email"


def test_fuzzy_match_suffix():
    """`email` находится в `customer_email`."""
    assert _match_col("email", ["customer_email", "name"]) == "customer_email"


def test_fuzzy_match_prefix():
    """`order` находится в `order_id`."""
    assert _match_col("order", ["order_id", "name"]) == "order_id"


def test_fuzzy_match_substring():
    """Substring fallback — `mail` в `gmail_address`."""
    assert _match_col("mail", ["gmail_address", "phone"]) == "gmail_address"


def test_fuzzy_match_no_overlap():
    """Если ничего не подходит — None."""
    assert _match_col("xyz", ["email", "name"]) is None


def test_fuzzy_match_empty_candidates():
    assert _match_col("email", []) is None


def test_fuzzy_match_picks_first_suffix_over_substring():
    """suffix-match приоритетнее substring — порядок проверок важен."""
    # candidate "_email" даёт суффикс-матч, "mail_box" — только substring
    assert _match_col("email", ["mail_box", "user_email"]) == "user_email"


# ---------------------------------------------------------------------------
# 4. Контракт системного промпта (структурный)
# ---------------------------------------------------------------------------


def test_system_prompt_enforces_select_only():
    """В дефолтном промпте есть явное правило про SELECT-only."""
    assert "SELECT-only" in SYSTEM_PROMPT or "SELECT only" in SYSTEM_PROMPT.lower()


def test_system_prompt_requires_json_envelope():
    """Промпт требует JSON-обёртку с ключом sql_query."""
    assert "sql_query" in SYSTEM_PROMPT


def test_system_prompt_no_writes():
    """Промпт явно запрещает write-операции."""
    assert "No writes" in SYSTEM_PROMPT or "no writes" in SYSTEM_PROMPT.lower()


def test_controller_prompt_outputs_json_object():
    """Контроллер-промпт указывает на JSON-формат вывода."""
    assert "JSON" in SYSTEM_PROMPT_CONTROLLER
    assert "sql_query" in SYSTEM_PROMPT_CONTROLLER


def test_controller_prompt_rejects_writes():
    """Контроллер запрещает write-операции явно."""
    text = SYSTEM_PROMPT_CONTROLLER.upper()
    assert "INSERT" in text or "WRITE" in text or "DDL" in text


# ---------------------------------------------------------------------------
# 5. Денилист устойчив к whitespace/комментариям
# ---------------------------------------------------------------------------


def test_guardrail_extra_whitespace():
    """Множественные пробелы между CREATE и TABLE — всё равно ловится."""
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails("CREATE  TABLE t (id INT)")


def test_guardrail_drop_inside_string_literal_known_limitation():
    """Документация ограничения: денилист — это regex по словам.

    SQL с DROP внутри строкового литерала будет ложно заблокирован
    (false positive). Это известный trade-off в пользу простоты.
    Тест зафиксирован, чтобы изменение этого поведения было осознанным.
    """
    sql = "SELECT * FROM events WHERE description = 'will drop me a line'"
    # ловит "drop" в строке-литерале — известное ограничение
    with pytest.raises(SQLGuardrailException):
        SQLCreator._guardrails(sql)
