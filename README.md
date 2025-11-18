# ЕГЭ-бот + API-сервис

Прототип сервиса для регистрации учеников и хранения их баллов ЕГЭ.
Пользователь взаимодействует через Telegram-бота, а бизнес-логика и работа с данными вынесены в отдельный REST-API сервис.

## 📌 Возможности

### Через бота (Telegram)

* **Регистрация**
  Пользователь вводит имя и фамилию → в API создаётся запись ученика.
* **Ввод баллов**
  Пользователь выбирает предмет → вводит балл → значение сохраняется в БД.
* **Просмотр баллов**
  Бот выводит список всех предметов и соответствующих баллов.

### Команды бота

| Команда         | Описание                                                          |
| --------------- | ----------------------------------------------------------------- |
| `/start`        | Приветствие, предложение зарегистрироваться или продолжить работу |
| `/register`     | Сбор имени и фамилии, отправка данных в API                       |
| `/enter_scores` | Выбор предмета и ввод балла                                       |
| `/view_scores`  | Вывод всех сохранённых баллов                                     |

---

## 🧩 API-сервис (FastAPI)

REST-сервис предоставляет следующие возможности:

* регистрация ученика;
* создание/обновление баллов по предметам;
* получение списка баллов ученика.

API имеет автодокументацию:
`/docs` — Swagger
`/redoc` — ReDoc

---

## 🛠 Технологии

### Основной стек

* **FastAPI** — REST-сервис
* **Aiogram** — Telegram-бот
* **SQLite** — основная БД
* **SQLAlchemy ORM** — работа с данными
* **Alembic** — миграции
* **Docker + docker-compose** — упаковка и запуск

### Дополнительно (опционально реализовано)

* Логирование (Loguru / стандартный logging)
* Тестирование через **pytest**
* Второй клиент для VK на **vkbottle**

---

## 📂 Структура проекта

```
.
├── backend
│   ├── alembic
│   ├── api
│   │   ├── app.py
│   │   ├── base_model.py
│   │   ├── base_repository.py
│   │   ├── base_service.py
│   │   ├── config.py
│   │   ├── db.py
│   │   ├── __init__.py
│   │   ├── log.py
│   │   ├── models
│   │   │   └── __init__.py
│   │   ├── scores
│   │   │   ├── __init__.py
│   │   │   ├── models.py
│   │   │   ├── repository.py
│   │   │   ├── routes.py
│   │   │   ├── schemas.py
│   │   │   ├── service.py
│   │   │   └── tests
│   │   ├── students
│   │   │   ├── __init__.py
│   │   │   ├── models.py
│   │   │   ├── repository.py
│   │   │   ├── routes.py
│   │   │   ├── schemas.py
│   │   │   ├── service.py
│   │   │   └── tests
│   │   └── utils.py
│   ├── file.db
│   └── logs
│       └── app.log
├── .gitignore
├── .pre-commit-config.yaml
├── poetry.lock
├── pyproject.toml
└── README.md
```

---

## 🚀 Запуск проекта

### 1. Заполнить `.env` файлы

Пример для API:

```
DATABASE_URL=postgresql+asyncpg://user:password@db:5432/ege
BOT_API_URL=http://api:8000
```

Пример для бота:

```
TELEGRAM_BOT_TOKEN=your-token
API_BASE_URL=http://api:8000
```

### 2. Запустить docker-compose

```
docker-compose up --build
```

Контейнеры:

* `api` — FastAPI приложение
* `bot` — Telegram-бот
* `db` — PostgreSQL

API будет доступно по адресу:

```
http://localhost:8000
```
