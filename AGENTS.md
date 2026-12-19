# AGENTS.md

## Окружение и запуск

uv и поддерживаемая версия Python. Для Kivy нужен графический сеанс, браузерный режим запускается отдельно.

```bash
uv sync
```

Запускайте desktop и веб по отдельности.

```bash
uv run python main.py
```

```bash
uv run cable-span-calc-web --reload
```

## Где начать

[`src/cable_span_calc/cable.py`](src/cable_span_calc/cable.py), [`src/cable_span_calc/plotting.py`](src/cable_span_calc/plotting.py), [`src/cable_span_calc/ui`](src/cable_span_calc/ui). Полная карта в [ARCHITECTURE.md](ARCHITECTURE.md). Сценарии взаимодействия описаны в [DESIGN.md](DESIGN.md).

## Правила изменений

- Общие формулы держите в cable.py. При изменении параметров сверяйте обе точки ввода и единицы измерения.
- Если изменился запуск, внешний контракт или поток данных, обновите соответствующие разделы [README](README.md) или [архитектуры](ARCHITECTURE.md).

## Проверки

```bash
uv run pytest
uv run ruff check .
```
