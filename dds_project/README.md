# Управление ДДС (Движением Денежных Средств) на Django

Это веб-приложение для управления транзакциями ДДС
с иерархическими категориями (Тип → Категория → Подкатегория).
Проект построен на Django с использованием Bootstrap 
для интерфейса и AJAX для динамической фильтрации.

## Предварительные требования
- Python 3.8+
- Git (опционально)
- Текстовый редактор (VS Code, PyCharm)

## Установка
1. Скопируйте репозиторий

2. Создайте виртуальное окружение:
python -m venv dds_env
# На Windows: dds_env\Scripts\activate

3. Установите зависимости:
pip install -r requirements.txt

## Настройка базы данных
1. Создайте миграции:
python manage.py makemigrations

2. Примените миграции:
python manage.py migrate

3. Создайте суперпользователя:
python manage.py createsuperuser

## Запуск
1. Запустите сервер:
python manage.py runserver

2. Откройте браузер: http://127.0.0.1:8000

## Тестирование
- Зайдите в админку: http://127.0.0.1:8000/admin/
- Добавьте данные (Status, Type и т.д.) и протестируйте формы и фильтры.
- 


![dds.png](../../../../Pictures/dds.png)
![dds1.png](../../../../Pictures/dds1.png)
![dds2.png](../../../../Pictures/dds2.png)