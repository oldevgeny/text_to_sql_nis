# Презентация

LaTeX beamer-презентация под защиту.

## Сборка

Требуется `pdflatex` с поддержкой кириллицы (T2A) и `babel` russian.
На macOS — установить через MacTeX или BasicTeX.

```bash
# из этой директории
pdflatex -interaction=nonstopmode presentation.tex
pdflatex -interaction=nonstopmode presentation.tex   # второй проход для TOC
```

Результат — `presentation.pdf`.

## Структура

- Титул, план
- Блок 4: Проблема, ЦА, MVP, НФТ
- Блок 3: Архитектура (слои, поток запроса, расширяемость)
- Блок 4 (продолжение): обоснование ML, выбор моделей, ограничения
- Блок 2: датасет, метрики (EX, Soft F1), сравнение с leaderboard,
  latency/cost, performance, тесты
- Масштабируемость, риски, roadmap
- Итоговая таблица + вопросы

Каждая ссылка вида «см. `docs/X.md`» в слайдах ведёт к содержательной
части документации в репозитории.
