# Yatube API

## Описание

REST API для социальной сети Yatube.
Позволяет создавать, просматривать, редактировать
и удалять публикации и комментарии.

## Технологии

- Python
- Django
- Django REST Framework
- SQLite
- Pytest

## Установка и запуск

Создать виртуальное окружение:

```bash
python -m venv venv
```

Активировать окружение на Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Установить зависимости:

```bash
python -m pip install -r requirements.txt
```

Перейти в директорию проекта:

```bash
cd yatube_api
```

Выполнить миграции:

```bash
python manage.py migrate
```

Создать суперпользователя:

```bash
python manage.py createsuperuser
```

Запустить сервер:

```bash
python manage.py runserver
```

## Эндпоинты

| Метод | URL | Назначение |
| --- | --- | --- |
| POST | /api/v1/api-token-auth/ | Получение токена |
| GET, POST | /api/v1/posts/ | Работа с постами |
| GET, PUT, PATCH, DELETE | /api/v1/posts/{id}/ | Работа с конкретным постом |
| GET | /api/v1/groups/ | Список групп |
| GET | /api/v1/groups/{id}/ | Информация о группе |
| GET, POST | /api/v1/posts/{id}/comments/ | Комментарии поста |
| GET, PUT, PATCH, DELETE | /api/v1/posts/{id}/comments/{comment_id}/ | Работа с комментарием |

## Аутентификация

Используется TokenAuthentication.

Для доступа к API необходимо передать токен
в заголовке запроса:

```http
Authorization: Token <token>
```

Изменять и удалять объекты может только их автор.

## Тестирование

Из корневой директории репозитория выполнить:

```bash
python -m pytest
```

## Автор

Борисова Кристина.