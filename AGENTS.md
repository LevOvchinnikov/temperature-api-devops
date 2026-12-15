# Temperature API

## Архитектура и интерфейсы
Python 3.12, FastAPI, порт 8000. `app/main.py` содержит фабрику
`create_app()` и ASGI-объект `app`. Базы данных и внешних зависимостей нет.
GET /health → 200 {"status":"ok"}; GET /convert?celsius=25 →
200 {"celsius":25.0,"fahrenheit":77.0}. Отсутствующее, нечисловое,
нефинитное значение или температура вне [-273.15, 1000000] → 422.
GET /docs и /openapi.json предоставляет FastAPI.
Верхний предел защищает от переполнения; нижний — абсолютный ноль.

## Разделение ответственности
Владелец feature/ci-cd: приложение, Pytest, Ruff, Dockerfile, CI/CD,
публикация GHCR, README и его часть REPORT.
Напарник feature/monitoring: Compose, /metrics, инструментализация,
Prometheus, Grafana provisioning, Locust, анализ нагрузки и свои разделы отчёта.
Не реализовывать и не редактировать файлы напарника без согласования.
Для метрик напарник добавляет инструментализацию внутри create_app перед return;
Точка входа ASGI и текущие ответы API сохраняются. GET /metrics реализован в app/metrics.py и предоставляет метрики Prometheus.
Зависимости меняются в .in с последующим обновлением обоих файлов фиксации зависимостей с хешами.

## Совместная разработка
main — стабильная ветка; feature/ci-cd и feature/monitoring — рабочие ветки.
Изменения через осмысленные коммиты и PR, после зелёного CI.
Не использовать принудительную отправку истории (force push). Перед слиянием обновлять ветку из main.
Не коммитить секреты, .env, виртуальное окружение и чужие результаты.
Конфигурация: APP_NAME, APP_VERSION, UVICORN_HOST, UVICORN_PORT,
UVICORN_LOG_LEVEL. В Compose сохранять внутренний порт 8000 и прослушивание адреса 0.0.0.0.
Отрицательную демонстрацию выполнять только в demo/ci-failure.
Проверки: python -m pip check; python -m ruff check .;
python -m ruff format --check .; python -m pytest.
