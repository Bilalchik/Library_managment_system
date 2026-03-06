# Система управления библиотекой (Django API)

Простой API для тестового задания.

Что есть в проекте:
- регистрация и JWT-авторизация;
- CRUD авторов;
- CRUD книг;
- избранные книги;
- фильтры/поиск/сортировка книг;
- фоновые задачи Celery;
- тесты (`pytest`).

## 1) Что нужно установить

- Python 3.12+
- PostgreSQL (если запускаете не через Docker)
- Redis (если запускаете не через Docker)
- (опционально) Docker + Docker Compose

## 2) Запуск локально (без Docker)

1. Создайте и активируйте виртуальное окружение:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Установите зависимости:

```bash
pip install -r requirements.txt
```

3. Создайте файл `.env` из шаблона:

```bash
cp .env.example .env
```

4. Примените миграции:

```bash
python manage.py migrate
```

5. Запустите сервер:

```bash
python manage.py runserver
```

API будет доступен по адресу: `http://127.0.0.1:8000/api/v1/`

## 3) Запуск через Docker

1. Создайте `.env`:

```bash
cp .env.example .env
```

2. Запустите проект:

```bash
docker compose up --build
```

API будет доступен по адресу: `http://127.0.0.1:8000/api/v1/`

## 4) Как запустить Celery (локально)

В разных терминалах:

```bash
celery -A config worker -l info
```

```bash
celery -A config beat -l info
```

## 5) Как запустить тесты

```bash
pytest
```

## 6) Основные endpoint'ы

### Auth
- `POST /api/v1/auth/register/`
- `POST /api/v1/auth/token/`
- `POST /api/v1/auth/token/refresh/`
- `POST /api/v1/auth/logout/`

### Authors
- `GET /api/v1/authors/`
- `POST /api/v1/authors/`
- `GET /api/v1/authors/{id}/`
- `PATCH /api/v1/authors/{id}/`
- `DELETE /api/v1/authors/{id}/`

### Books
- `GET /api/v1/books/`
- `POST /api/v1/books/`
- `GET /api/v1/books/{id}/`
- `PATCH /api/v1/books/{id}/`
- `DELETE /api/v1/books/{id}/`

Фильтры/поиск/сортировка для книг:
- `search`
- `author`
- `genre`
- `genre_id`
- `publication_date_from`
- `publication_date_to`
- `ordering`

### Favorites
- `GET /api/v1/favorites/`
- `POST /api/v1/favorites/{book_id}/`
- `DELETE /api/v1/favorites/{book_id}/`
- `DELETE /api/v1/favorites/clear/`

## 7) Важно перед запуском

- В `.env` обязательно задайте свой `SECRET_KEY`.
- Для продакшн-режима поставьте `DEBUG=False`.
- Не коммитьте `.env` с реальными секретами.
