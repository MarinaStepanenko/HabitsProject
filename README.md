# HabitsProject

Трекер полезных привычек: REST API на Django + DRF с JWT-аутентификацией и напоминаниями в Telegram через Celery.

## 🎬 Демо-скринкаст

Основной сценарий работы API (3 мин 16 с, Swagger UI): регистрация → JWT и Authorize → создание приятной и полезной привычки → ошибки бизнес-валидации → список привычек.

▶ **[Смотреть скринкаст](https://marinastepanenko.github.io/habitsproject-demo/)**

## Стек

- Python, Django 6, Django REST Framework
- Simple JWT (аутентификация), drf-spectacular (Swagger / OpenAPI)
- Celery + Redis, Telegram Bot API
- SQLite в dev-режиме, Poetry

## Что умеет

- CRUD привычек: место, время, действие, длительность до 120 секунд
- Валидация бизнес-правил: периодичность 1–7 дней; нельзя одновременно указать связанную привычку и вознаграждение; связанная привычка должна быть приятной
- Личные и публичные привычки: публичные видны всем, личные — только владельцу
- Пагинация по 5 записей
- Регистрация пользователя и JWT-эндпоинты: `/api/token/`, `/api/token/refresh/`
- Swagger UI: `/api/docs/`, OpenAPI-схема: `/api/schema/`
- Celery-задача `check_habits_for_reminders` раз в минуту находит привычки на текущее время и отправляет напоминание в Telegram (chat_id хранится в профиле пользователя)

## Структура

```
config/   — настройки, маршруты, конфигурация Celery
habits/   — модель Habit, сериализатор, ViewSet, права доступа, задача напоминаний
users/    — регистрация и профиль с telegram_chat_id
```

## Запуск

```bash
git clone https://github.com/MarinaStepanenko/HabitsProject.git
cd HabitsProject
poetry install
python manage.py migrate
python manage.py runserver
```

API: `http://127.0.0.1:8000/api/` · Swagger: `http://127.0.0.1:8000/api/docs/`

Напоминания в Telegram (нужен запущенный Redis и токен бота в `.env`):

```bash
celery -A config worker -l info
celery -A config beat -l info
```
