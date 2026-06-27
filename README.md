# Finance API — Учёт личных финансов

## Описание
REST API для учёта личных финансов. Пользователь заводит счета и категории,
записывает доходы/расходы, ставит месячные бюджеты и смотрит отчёты.

## Стек
- Python 3.12
- Django 6.0
- Django REST Framework
- JWT (SimpleJWT)
- PostgreSQL
- drf-spectacular (Swagger)
- Whitenoise

## Запуск

1. Клонируем репозиторий:
```bash
git clone https://github.com/Akmoorka/Expense-Tracker-API.git
cd Expense-Tracker-API
```

2. Создать виртуальное окружение:
```bash
python -m venv venv
venv\Scripts\activate
```

3. Установиьь зависимости:
```bash
pip install -r requirements.txt
```

4. Создай `.env` файл:
SECRET_KEY=твой_секретный_ключ

DEBUG=True

POSTGRES_NAME=finance_db

POSTGRES_USER=postgres

POSTGRES_PASSWORD=твой_пароль

POSTGRES_HOST=localhost

POSTGRES_PORT=5432

5. Применить миграцию:
```bash
python manage.py migrate
```

6. Запустить сервер:
```bash
python manage.py runserver
```

## Документация Swagger
http://127.0.0.1:8000/api/docs/

## Эндпоинты

| Метод | URL | Описание |
|-------|-----|----------|
| POST | /api/register/ | Регистрация |
| POST | /api/token/ | Получить JWT токен |
| POST | /api/token/refresh/ | Обновить токен |
| GET/POST | /api/accounts/ | Счета |
| GET/POST | /api/categories/ | Категории |
| GET/POST | /api/transactions/ | Транзакции |
| GET/POST | /api/budgets/ | Бюджеты |
| GET | /api/reports/by-category/?month=YYYY-MM | Расходы по категориям |
| GET | /api/reports/monthly/ | Динамика по месяцам |
| GET | /api/reports/budget/?month=YYYY-MM | Бюджет и факт |

## Примеры curl

### Регистрация
```bash
curl -X POST http://127.0.0.1:8000/api/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"user1","password":"pass1234"}'
```

### Получить токен
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"user1","password":"pass1234"}'
```

### Создать счёт
```bash
curl -X POST http://127.0.0.1:8000/api/accounts/ \
  -H "Authorization: Bearer <токен>" \
  -H "Content-Type: application/json" \
  -d '{"name":"Карта","currency":"KGS"}'
```