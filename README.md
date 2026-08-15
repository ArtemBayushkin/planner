# Planner
Планировщик задач на базе FastAPI с хранением данных в SQLite с асинхронным драйвером aiosqlite. Проект предоставляет REST API для управления задачами.

## 🚀 Быстрый старт
Запуск через Docker
bash
### Клонируйте репозиторий
``` 
git clone https://github.com/ArtemBayushkin/planner.git
cd planner
```


###  Соберите и запустите контейнер
``` 
docker build -t planner .
docker run -p 8000:8000 planner
```
После запуска API будет доступно по адресу: http://localhost:8000

## Локальный запуск
1. Установите зависимости:
```
pip install -r requirements.txt
```
2. Настройте подключение к базе данных PostgreSQL в файле database.py
3. Запустите сервер:
```
uvicorn main:app --reload
``` 

# 📚 Документация API
После запуска сервера интерактивная документация будет доступна по адресу:

Swagger UI: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc

# 🗂️ Структура проекта
```
planner/
├── main.py          # Точка входа в приложение
├── router.py        # Маршруты API
├── schemas.py       # Pydantic схемы данных
├── repository.py    # Взаимодействие с БД
├── database.py      # Настройка подключения к БД
├── requirements.txt # Зависимости проекта
└── Dockerfile       # Инструкции для сборки Docker-образа
```
# 🛠️ Используемые технологии
**FastAPI** — современный веб-фреймворк

**PostgreSQL** — реляционная база данных

**SQLAlchemy** — ORM для работы с БД

**Alembic** — управление миграциями

**Docker** — контейнеризация

# 📦 Зависимости
Все зависимости перечислены в файле [requirements.txt](https://github.com/ArtemBayushkin/planner/blob/master/requirements.txt). Основные из них:
* fastapi
* uvicorn
* sqlalchemy
* asyncpg
* pydantic

Автор: [ArtemBayushkin](https://github.com/ArtemBayushkin)

Дата последнего обновления: 15 августа 2026 года
