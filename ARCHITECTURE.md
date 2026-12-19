# Архитектура CableSpanCalc

Инженерный калькулятор механических нагрузок на опоры кабельной линии с Kivy- и веб-интерфейсом.

## 1. Структура проекта

- [`src/cable_span_calc/cable.py`](src/cable_span_calc/cable.py) — Модель кабеля и вычисления.
- [`src/cable_span_calc/plotting.py`](src/cable_span_calc/plotting.py) — Построение схем и графиков.
- [`src/cable_span_calc/ui`](src/cable_span_calc/ui) — Десктопные виджеты и сериализация.
- [`src/cable_span_calc/web`](src/cable_span_calc/web) — FastAPI, схемы обмена и статический клиент.
- [`tests`](tests) — Проверки модели, PNG и веб-эндпойнтов.
- [`docs/theory_cable.pdf`](docs/theory_cable.pdf) — Теоретическая справка.

## 2. Поток данных

Ввод через Kivy или веб → преобразование параметров → Cable → расчёт и график → интерфейс.

## 3. Хранение данных

Клиенты обрабатывают параметры и результаты расчёта. В desktop есть пользовательские операции сохранения и загрузки.

## 4. Интеграции и окружение

Модель и график используют NumPy и Matplotlib. Docker Compose описывает варианты запуска. Файлы веб-интерфейса раздаются вместе с FastAPI.

## 5. Разработка и проверка

uv и поддерживаемая версия Python. Для Kivy нужен графический сеанс, браузерный режим запускается отдельно.

```bash
uv run pytest
uv run ruff check .
```

## 6. Репозиторий

[Quincc/CableSpanCalc](https://github.com/Quincc/CableSpanCalc) · [Запуск и примеры](README.md) · [Интерфейс](DESIGN.md)
