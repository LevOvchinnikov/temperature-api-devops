# Temperature API

Учебный REST API на Python 3.12 и FastAPI. Цель проекта — воспроизводимый
DevOps-процесс: Git → Ruff/Pytest → Docker → GHCR.

## Локальный запуск

Установите Python 3.12.10 и Git. Команды для PowerShell из корня проекта:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --require-hashes -r requirements-dev.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Linux/macOS: используйте `python3.12 -m venv .venv` и `.venv/bin/python`
вместо `.venv\Scripts\python.exe`. Для рабочего запуска достаточно requirements.txt.

## Проверка HTTP

```powershell
curl.exe -f http://localhost:8000/health
# {"status":"ok"}
curl.exe -f "http://localhost:8000/convert?celsius=25"
# {"celsius":25.0,"fahrenheit":77.0}
curl.exe -i "http://localhost:8000/convert?celsius=abc"
# HTTP 422, JSON detail с описанием ошибки
```

Документация: http://localhost:8000/docs. Температура обязательна, конечна,
диапазон от -273.15 до 1000000 °C. Формула F = C × 9/5 + 32.

## Конфигурация

| Переменная | По умолчанию | Назначение |
|---|---|---|
| APP_NAME | Temperature API | Заголовок OpenAPI |
| APP_VERSION | 0.1.0 | Версия OpenAPI |
| UVICORN_HOST | 0.0.0.0 в Docker | Адрес сервера |
| UVICORN_PORT | 8000 в Docker | Порт сервера |
| UVICORN_LOG_LEVEL | info | Уровень журнала |

Пример: `$env:APP_NAME = 'Мой API температуры'`. `.env.example` — справочник;
локальный запуск не загружает .env автоматически. В Docker передайте `--env-file .env`
после копирования примера; секреты приложению не нужны.

## Проверки

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
.\.venv\Scripts\python.exe -m pytest -v
```

Файлы `.in` содержат прямые зависимости; `.txt` фиксируют все версии и SHA256.
Обновляйте оба файла фиксации зависимостей на Python 3.12 через pip-tools 7.4.1:

```powershell
.\.venv\Scripts\python.exe -m pip install pip-tools==7.4.1
.\.venv\Scripts\pip-compile.exe --generate-hashes --strip-extras -o requirements.txt requirements.in
.\.venv\Scripts\pip-compile.exe --generate-hashes --strip-extras -o requirements-dev.txt requirements-dev.in
```

После обновления выполните проверки. Базовый образ Python закреплён по версии;
тег Docker и теги Actions могут обновляться владельцами, поэтому это не гарантия
побитовой идентичности. Контрольную сумму релизного образа GHCR следует сохранить в отчёте.

## Docker

Требуется запущенный Docker Desktop с контейнерами Linux или Docker Engine.

```powershell
docker build -t temperature-api:0.1.0 .
docker run -d --name temperature-api -p 8000:8000 temperature-api:0.1.0
docker logs temperature-api
docker inspect --format '{{.Config.User}}' temperature-api
# 10001:10001
curl.exe -f http://localhost:8000/health
docker rm -f temperature-api
```

Контейнер запускается с UID/GID 10001, имеет HEALTHCHECK и слушает порт 8000.
Compose, /metrics, Prometheus, Grafana и Locust добавляет напарник;
запуск `docker compose up -d --build` станет доступен после его PR.
До этого обязательная часть проекта по Compose и мониторингу не завершена.

## CI и публикация

`.github/workflows/ci.yml` запускается при каждом push и PR в main.
Проверки: установка с хешами, pip check, Ruff, форматирование и Pytest.
JUnit сохраняется в артефактах Actions. Затем задание Docker собирает образ,
проверяет UID, /health, /convert и ошибочный запрос.
PR и рабочие ветки проходят сборку без публикации.
Отправка коммита в main публикует `sha-<полный SHA коммита>`.
Отправка тега `vX.Y.Z` публикует `vX.Y.Z`, `latest` и SHA после проверок;
релизный коммит должен входить в main. `latest` означает последний опубликованный
релиз; не выпускайте старую версию после новой.

После слияния PR и подтверждённого зелёного CI:

```powershell
git switch main
git pull --ff-only
git tag -a v0.1.0 -m 'Релиз 0.1.0'
git push origin v0.1.0
docker pull ghcr.io/levovchinnikov/temperature-api-devops:v0.1.0
docker run --rm -p 8000:8000 ghcr.io/levovchinnikov/temperature-api-devops:v0.1.0
```

Публикация использует временный GITHUB_TOKEN с packages:write, PAT не нужен.
После первой публикации образа проверьте видимость пакета: GHCR → настройки пакета (Package settings) →
изменение видимости (Change visibility) → публичный доступ (Public), чтобы преподаватель мог скачивать без входа.
Успешная публикация сама по себе не подтверждает публичность пакета.

## Демонстрация ошибки CI

В отдельной ветке `demo/ci-failure` добавьте `tests/test_ci_failure.py` с тестом
`def test_demonstration(): assert 1 == 2, "Намеренная ошибка CI"` и отправьте ветку.
Откройте черновик PR в main, сохраните ссылку на красный запуск в REPORT.md,
закройте PR без слияния. Основная ветка останется рабочей.
Публикация образа при ошибке блокируется `needs: checks`.

## Совместная работа и известные проблемы

Правила и интерфейсы: [AGENTS.md](AGENTS.md). Доказательства: [REPORT.md](REPORT.md).
Отказ Docker подключения означает, что Engine не запущен или требуется WSL2/перезагрузка.
На текущем компьютере WSL 3.0.5 установлен, гипервизор запущен, но служба
`vmcompute` отсутствует при включённом VirtualMachinePlatform. После повторного
включения компонента Windows снова требует перезагрузку. Диагностика сохранена
в REPORT; локальный запуск ещё не подтверждён. По решению пользователя демонстрация Docker выполняется в Actions, восстановление Windows прекращено. На исправном окружении проверьте
`docker info` и повторите команды раздела Docker. Успешные сборка и запуск
в Actions уже подтверждены.
При 403 GHCR проверьте packages:write и политику Actions репозитория.
При занятом порте используйте `-p 8001:8000` и обращайтесь к localhost:8001.

## Защита без локального Docker

Откройте успешный запуск Actions: задание checks показывает тесты и Ruff,
задание image — сборку, запуск текущего образа и шаг скачивания опубликованного
релиза v0.1.0 из GHCR. В артефакте docker-release-check сохранены digest и
результаты HTTP-проверок. Ссылки на реальные запуски находятся в REPORT.md.
Демонстрацию Compose, Prometheus и Grafana выполняет напарник в своём окружении.
