Личный финансовый трекер. Пользователь заводит счета и категории,
записывает доходы/расходы, ставит месячные бюджеты и смотрит отчёты. Данные строго
приватные — каждый видит только своё.
## Стек
- Python
- Django
- Django REST Framework
- JWT (SimpleJWT)
- PostgreSQL
- drf-spectacular (Swagger)
## Запуск
# 1. Создать виртуальное окружение
python -m venv venv
venv\Scripts\activate

# 2. Установить
pip install django djangorestframework

# 3. Применить миграции
python manage.py migrate

# 4. Создать пользователя
python manage.py createsuperuser

# 5. Запустить сервер
python manage.py runserver  

## Документация
http://127.0.0.1:8000/api/docs/

## Эндпоинты
GET/POST /api/accounts/
GET /api/accounts/{id}/
GET/POST /api/categories/
GET/POST /api/transactions/?account=&category=&kind=&date_from=&date_to=м
GET/POST /api/budgets/
GET /api/reports/by-category/?month=YYYY-MM 
GET /api/reports/monthly/           
GET /api/reports/budget/?month=YYYY-MM
## Примеры запросов
POST /api/transactions/
{ "account": 1, 
"category": 4, 
"amount": "1500.00",
"kind": "expense",
"date": "2026-06-20",
"note": "Продукты" 
}
## Отчёт по категориям:
GET /api/reports/by-category/?month=2026-06

## Тесты

python manage.py test finance