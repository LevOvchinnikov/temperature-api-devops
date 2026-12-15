# Отчёт Temperature API

## Статус

Моя реализация опубликована, CI проверен, релиз v0.2.0 с мониторингом выпущен в GHCR.
Анонимное получение манифеста подтверждено HTTP 200 и контрольной суммой.
Скачивание и запуск опубликованного релиза подтверждены в GitHub Actions.
Разделы второго участника (Docker Compose, `/metrics`, Prometheus, Grafana, Locust и анализ нагрузки) выполнены и документированы ниже.

## Архитектура и вклад

Python 3.12, FastAPI, Pytest, Ruff, GitHub Actions, Docker, Docker Compose, GHCR, Prometheus, Grafana и Locust.
API не хранит данные; конвертация выполняется внутри HTTP-запроса.
Вклад владельца: приложение, тесты, анализатор, Dockerfile, CI/CD и документация.
Вклад напарника: Compose, /metrics, мониторинг, нагрузка и анализ.

## Доказательства

Относительные ссылки ниже ведут на реальные файлы. Ссылки на внешние результаты
будут добавлены только после их получения.

| Требование ТЗ | Доказательство и состояние |
|---|---|
| Публичный Git | [LevOvchinnikov/temperature-api-devops](https://github.com/LevOvchinnikov/temperature-api-devops) |
| Ветки и коммиты | [PR первого участника](https://github.com/LevOvchinnikov/temperature-api-devops/pull/1) (`feature/ci-cd`), [PR второго участника](https://github.com/LevOvchinnikov/temperature-api-devops/pull/6) (`feature/monitoring`) и `main` |
| Секреты | [.gitignore](.gitignore), [ограниченная проверка истории](docs/evidence/secret-scan.txt), [снимок Settings → Secrets](docs/evidence/secrets-settings.png). Пользовательские секреты репозитория и окружений отсутствуют; полный аудит истории не заявляется |
| Запуск и два эндпоинта | [Команды и ожидаемые ответы](README.md#проверка-http), [код](app/main.py), [фактические HTTP-ответы](docs/evidence/local-http.txt): 200, 200, 422, /docs 200 |
| Тесты | [Финальный CI: 17 успешных тестов](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/49630494383); [ранний локальный JUnit с 15 тестами](docs/evidence/local-tests.xml) — промежуточный этап |
| Статический анализ | [Конфигурация Ruff](pyproject.toml); [локальный вывод](docs/evidence/local-quality.txt): pip check, Ruff check и format прошли |
| CI push/PR | [Конфигурация](.github/workflows/ci.yml); [успешный CI в main после исправлений](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/49630494383) |
| Неуспешный CI | [Красный запуск Pytest](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/48289104023): 1 неуспешный и 15 успешных тестов; задание сборки образа пропущено. [PR №2](https://github.com/LevOvchinnikov/temperature-api-devops/pull/2) закрыт без слияния |
| Docker и непривилегированный пользователь | [Dockerfile](Dockerfile); [сборка, UID и HTTP-проверки](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/49630506175) |
| GHCR и версия исходников | [Пакет](https://github.com/users/LevOvchinnikov/packages/container/package/temperature-api-devops): v0.2.0, latest, sha-44c8103e022c3a10589be355b4b93281557158e5; [публичный доступ](docs/evidence/ghcr-v0.2.0-public.txt), [вывод запуска](docs/evidence/ghcr-v0.2.0-run.txt) |
| Расширение 5.2 | [Успешная публикация по тегу v0.2.0](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/49630506175), [коммит релиза](https://github.com/LevOvchinnikov/temperature-api-devops/commit/44c8103e022c3a10589be355b4b93281557158e5) |
| Docker Compose (запуск одной командой) | [docker-compose.yml](docker-compose.yml), инструкция `docker compose up -d` в [README](README.md#docker-compose-и-мониторинг-prometheus--grafana), workflow [.github/workflows/monitoring.yml](.github/workflows/monitoring.yml), [зелёный запуск `docker compose up -d` в Actions](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/49630494320) |
| Мониторинг (Prometheus + Grafana) | Инструментализация [app/metrics.py](app/metrics.py), автотесты [tests/test_metrics.py](tests/test_metrics.py) (всего 17 зелёных тестов), пример ответа [/metrics](docs/evidence/local-metrics.txt), конфигурация [monitoring/prometheus.yml](monitoring/prometheus.yml), provisioning [источника данных](monitoring/grafana/provisioning/datasources/prometheus.yml) и [дашбордов](monitoring/grafana/provisioning/dashboards/dashboards.yml), дашборд [temperature-api.json](monitoring/grafana/dashboards/temperature-api.json), скриншоты [дашборда Grafana](screenshots/grafana-dashboard.png) и [целей Prometheus (`UP`)](screenshots/prometheus-targets.png) |
| Нагрузочное тестирование (Locust) | Сценарий [load_tests/locustfile.py](load_tests/locustfile.py), результаты [CSV](load_tests/results/locust_stats.csv), [JSON-сводка](load_tests/results/summary.json), [HTML-отчёт](load_tests/results/locust_report.html), скриншоты [статистики Locust](screenshots/locust-statistics.png) и [графиков Locust](screenshots/locust-charts.png) |

Образ: `ghcr.io/levovchinnikov/temperature-api-devops:v0.2.0`.
Контрольная сумма образа: `sha256:778d356c98a851ed3987adf898ed6121bb9b43a3c2ae9ff16277bf18154431fc`.
Снимок настроек Secrets сделан 9 декабря 2026 года. Обрезаны только панели
браузера с посторонними вкладками; содержимое страницы не изменялось.
Отсутствие пользовательских секретов не мешает публикации: GitHub Actions
выдаёт временный `GITHUB_TOKEN` для задания с разрешением `packages: write`.
В релизном процессе CI запускался собранный образ перед публикацией; анонимное
получение манифеста из GHCR проверено отдельно. Локальный docker pull/run
на Windows не выполнен из-за ограничения локального окружения; выбран запуск в Actions.

## Мониторинг и нагрузочное тестирование (раздел второго участника)

### 1. Docker Compose

Файл [docker-compose.yml](docker-compose.yml) поднимает всю инфраструктуру одной командой `docker compose up -d`:
- `api` (порт `127.0.0.1:8000:8000`) — сборка из локального [Dockerfile](Dockerfile), передача `APP_NAME`, `APP_VERSION`, `UVICORN_HOST=0.0.0.0`, `UVICORN_PORT=8000`, `UVICORN_LOG_LEVEL` через переменные окружения; ожидание готовности по встроенному `HEALTHCHECK`.
- `prometheus` (`prom/prometheus:v2.55.1`, порт `127.0.0.1:9090:9090`) — стартует после `service_healthy` у `api`, опрашивает `http://api:8000/metrics` каждые `5s` ([monitoring/prometheus.yml](monitoring/prometheus.yml)).
- `grafana` (`grafana/grafana-oss:11.3.1`, порт `127.0.0.1:3000:3000`) — автоматически подключает источник данных `Prometheus` ([datasources/prometheus.yml](monitoring/grafana/provisioning/datasources/prometheus.yml)) и загружает дашборд `Temperature API — Мониторинг` ([temperature-api.json](monitoring/grafana/dashboards/temperature-api.json)).

Поскольку на Windows-машине второго участника не установлены WSL2 и Docker Engine, живой нагрузочный прогон и снятие скриншотов выполнены локально на официальных portable-сборках Python `3.12.10`, Prometheus `2.55.1` и Grafana OSS `11.3.1` с теми же конфигурациями из `monitoring/`, а воспроизводимость `docker compose up -d` в контейнерной среде Linux проверяется отдельным workflow [.github/workflows/monitoring.yml](.github/workflows/monitoring.yml) в GitHub Actions.

### 2. Инструментализация `/metrics`, Prometheus и Grafana

Модуль [app/metrics.py](app/metrics.py) подключается внутри `create_app()` и экспортирует на `GET /metrics` метрики в формате Prometheus:
- `http_requests_total{method, handler, status}` — счётчик запросов по маршруту и HTTP-коду;
- `http_request_duration_seconds{method, handler}` — гистограмма времени ответа с корзинами от `1 мс` до `5 с`;
- `http_requests_in_progress{method}` — число запросов в обработке.

Служебный эндпоинт `/metrics` исключён из самоподсчёта, а несуществующие пути нормализуются в `handler="unmatched"` для защиты от роста кардинальности меток. Дашборд Grafana отображает все требуемые показатели: доступность (`up{job="temperature-api"}` и доля доступности `%`), общее количество запросов, интенсивность (`RPS`), время ответа (`avg`, `p50`, `p95`) и ошибки (отдельно ошибки сервера `HTTP 5xx` и отказы валидации `HTTP 4xx`). Скриншоты: [дашборд Grafana](screenshots/grafana-dashboard.png), [цели Prometheus в статусе UP](screenshots/prometheus-targets.png).

### 3. Параметры и результаты нагрузочного тестирования (Locust)

- **Инструмент и сценарий:** `Locust 2.32.6`, [load_tests/locustfile.py](load_tests/locustfile.py).
- **Параметры запуска:** `50` одновременных пользователей, скорость набора `10` пользователей/с, длительность `60 с`, пауза между запросами пользователя `0.05–0.20 с`, целевой адрес `http://127.0.0.1:8000`.
- **Артефакты прогона:** [locust_stats.csv](load_tests/results/locust_stats.csv), [locust_failures.csv](load_tests/results/locust_failures.csv), [summary.json](load_tests/results/summary.json), [locust_report.html](load_tests/results/locust_report.html), скриншоты [таблицы Locust](screenshots/locust-statistics.png) и [графиков Locust](screenshots/locust-charts.png).

| Сценарий (вес) | Запросов | Ошибок теста | Средний RPS | Среднее (мс) | p50 (мс) | p95 (мс) | p99 (мс) | Макс. (мс) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `GET /convert [200 valid]` (7) | 15 037 | 0 (0,00 %) | 253,51 | 5,88 | 5 | 12 | 22 | 48,44 |
| `GET /health` (2) | 4 303 | 0 (0,00 %) | 72,54 | 5,79 | 5 | 12 | 20 | 36,24 |
| `GET /convert [422 validation]` (1) | 2 084 | 0 (0,00 %) | 35,13 | 3,57 | 3 | 7 | 10 | 40,26 |
| **Итого (Aggregated)** | **21 424** | **0 (0,00 %)** | **361,18** (плато **372,7**) | **5,64** | **5** | **12** | **21** | **48,44** |

### 4. Сопоставление с метриками Prometheus / Grafana и выводы

1. **Сходимость объёма и интенсивности трафика:** за 60-секундный тест Locust отправил `21 424` запроса (`361,18 RPS` по интервалу статистики Locust; `21 424 / 60 ≈ 357,07 RPS` за номинальные 60 секунд, `372,7 RPS` на установившемся плато). В `/metrics` ([local-metrics.txt](docs/evidence/local-metrics.txt)) и на дашборде Grafana зафиксировано `21 427` запросов (`15 039` — `/convert` 200, `4 304` — `/health` 200, `2 084` — `/convert` 422; разница в 3 запроса — предварительные проверки готовности перед стартом нагрузки) и пиковый RPS `375 req/s`.
2. **Время ответа:** по серверной гистограмме `http_request_duration_seconds` среднее время обработки внутри FastAPI составило `2,76 мс` (`p50 ≈ 2,24–2,51 мс`, `p95 ≈ 8,49–9,88 мс`). Клиентские замеры Locust (`avg = 5,64 мс`, `p50 = 5 мс`, `p95 = 12 мс`) выше примерно на 2,5–3 мс. Возможны накладные расходы клиента и сети; их вклад отдельно не измерялся.
3. **Ошибки и доступность:** серверных ошибок `HTTP 5xx` и сбоев соединений — `0` (`0,00 %`), сервис оставался непрерывно доступен (`up = 1`, `100,0 %`). Невалидные запросы (`2 084` ответа `HTTP 422`, `9,73 %` трафика, что близко к ожидаемым 10 % согласно весам сценариев Locust) корректно отклоняются валидацией FastAPI и отображаются в Grafana отдельно от ошибок сервера `5xx`.

## Демонстрация и ограничения

Порядок защиты: изменение → PR → CI → тег → GHCR → запуск → мониторинг напарника.
Полнота расширения 5.2 требует уточнения у преподавателя: реализуется сборка
и публикация по тегу с проверкой контейнера; автоматической доставки в отдельное
тестовое окружение пока нет. ТЗ перечисляет её отдельным подпунктом 5.2.
Платная инфраструктура не используется. Результаты и внешние ссылки не выдуманы.
Локальные тесты выдали предупреждение DeprecationWarning из Starlette по BlockingPortal AnyIO;
проверки прошли, предупреждение не подавляется. В песочнице TestClient зависал;
повторный запуск с разрешённым доступом завершился за 0.43 секунды.
## Проверка Docker в GitHub Actions

По согласованию с пользователем контейнер демонстрируется на Linux в GitHub
Actions. В workflow проверяется сборка текущего кода, а затем отдельный шаг
скачивает только что опубликованный образ по SHA из GHCR и запускает его на порту 8001.
Проверяются непривилегированный пользователь, /health, конвертация 25 °C в
77 °F, неверный ввод, /docs и /metrics. Вывод сохраняется в артефакт docker-release-check.
[Успешный запуск со скачиванием релиза](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/49630506175).
[Сохранённый вывод из артефакта](docs/evidence/ghcr-v0.2.0-run.txt): скачивание выполнено,
digest совпал с релизом, UID и все HTTP-проверки прошли.
Этот файл сохранён в репозитории и не зависит от срока хранения артефактов Actions.

## Ограничение локального окружения

Docker Desktop и WSL установлены, гипервизор запущен. При включённых компонентах
VirtualMachinePlatform и Hyper-V отсутствуют службы vmcompute и hns.
DISM ScanHealth не обнаружил повреждений хранилища; SFC отказался начинать
проверку из-за ожидающего восстановления Windows. Причина незавершённого
обслуживания не установлена. Локальный запуск Docker не подтверждён.
По решению пользователя дальнейшее восстановление Windows не выполняется.
Это ограничение конкретного компьютера; контейнер проверяется в Actions.

Доказательства диагностики: [состояние пакетов](docs/evidence/windows-virtualization-packages.txt),
[текущее состояние](docs/evidence/windows-current-status.json),
[результат DISM](docs/evidence/windows-component-scan.txt),
[ответ SFC](docs/evidence/windows-system-files-scan.txt).

## Подготовка живой демонстрации

До защиты участник с работающим Docker должен выполнить на своём компьютере:
настроить пароль в .env по README, выполнить docker compose up -d --build,
проверить docker compose ps, /docs, /health, /metrics, Prometheus /targets и
вход в Grafana. После docker compose down повторить запуск и проверить данные.
Дата, компьютер и подтверждение этой репетиции пока не предоставлены.
Успешный запуск Actions подтверждает автоматическую воспроизводимость,
но не является доказательством репетиции на компьютере для защиты.

Проверки после исправлений выполнены 15 декабря 2026 года. Ранний релиз v0.1.0 и его журналы оставлены как исторические материалы; для проверки мониторинга используйте v0.2.0.
