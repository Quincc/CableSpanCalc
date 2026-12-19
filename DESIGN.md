---
name: CableSpanCalc
colors:
  primary: "#17202a"
  secondary: "#64707d"
  accent: "#e56f1d"
  neutral: "#f4f6f8"
typography:
  body:
    fontFamily: "Inter, system-ui, sans-serif"
---

# Интерфейс CableSpanCalc

## Обзор

Интерфейсы собирают параметры кабеля и опор и показывают рассчитанные показатели с визуализацией. Веб-страница загружает параметры по умолчанию через `GET /api/defaults` и запрашивает расчёт через `POST /api/calculate`.

## Компоненты и оформление

Веб-стили заданы в src/cable_span_calc/web/static/styles.css, desktop-виджеты — в src/cable_span_calc/ui. Для веба Inter и системные шрифты формируют основной набор.

## Проверка взаимодействия

Вводите параметры пролёта и сравнивайте выходные величины и график в интерфейсах.

[Запуск](README.md) · [Поток данных и исходники](ARCHITECTURE.md)
