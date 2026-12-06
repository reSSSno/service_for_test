# Тестирование сервиса покупки путешествий

## Требования
Docker Desktop или Docker Engine с Compose v2, Python 3.12, Google Chrome.

## Запуск приложения
```bash
docker compose up -d --build
docker compose ps
```
Приложение: http://localhost:8080. Шлюз: http://localhost:9999.
MySQL, банковский эмулятор и Java-приложение запускаются в отдельных контейнерах.

## Запуск тестов
```bash
python -m venv .venv
```
Windows PowerShell: ` .\.venv\Scripts\Activate.ps1 `.
Linux/macOS: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python -m pytest -v tests
```

## Тестовые данные
- APPROVED: 4444 4444 4444 4441.
- DECLINED: 4444 4444 4444 4442.
- Месяц 12, следующий календарный год, Ivan Ivanov, CVC 123.

## Архитектура тестов
- tests/pages/purchase.py — Page Object, заполнение формы и явные ожидания.
- tests/conftest.py — фикстуры запуска и закрытия браузера.
- tests/test_purchase.py — параметризованные сценарии покупки и кредита.

## Найденные дефекты
- [#1 — Отклонённая карта отображается как одобренная](https://github.com/reSSSno/service_for_test/issues/1)
- [#2 — Принимается месяц 00](https://github.com/reSSSno/service_for_test/issues/2)
- [#3 — Некорректное имя владельца принимается](https://github.com/reSSSno/service_for_test/issues/3)

## Остановка
```bash
docker compose down -v
```
Команда удаляет также тома тестовой базы данных.
