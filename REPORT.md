# Отчёт Temperature API

## Статус

Моя реализация опубликована, CI проверен, релиз v0.1.0 выпущен в GHCR.
Анонимное получение манифеста подтверждено HTTP 200 и контрольной суммой.
Скачивание и запуск опубликованного релиза подтверждены в GitHub Actions.
Разделы напарника ещё не заполнены;
весь командный проект пока не завершён.

## Архитектура и вклад

Python 3.12, FastAPI, Pytest, Ruff, GitHub Actions, Docker и GHCR.
API не хранит данные; конвертация выполняется внутри HTTP-запроса.
Вклад владельца: приложение, тесты, анализатор, Dockerfile, CI/CD и документация.
Вклад напарника: Compose, /metrics, мониторинг, нагрузка и анализ.

## Доказательства

Относительные ссылки ниже ведут на реальные файлы. Ссылки на внешние результаты
будут добавлены только после их получения.

| Требование ТЗ | Доказательство и состояние |
|---|---|
| Публичный Git | [LevOvchinnikov/temperature-api-devops](https://github.com/LevOvchinnikov/temperature-api-devops) |
| Ветки и коммиты | [PR реализации](https://github.com/LevOvchinnikov/temperature-api-devops/pull/1), main и feature/ci-cd |
| Секреты | [.gitignore](.gitignore), [ограниченная проверка истории](docs/evidence/secret-scan.txt), [снимок Settings → Secrets](docs/evidence/secrets-settings.png). Пользовательские секреты репозитория и окружений отсутствуют; полный аудит истории не заявляется |
| Запуск и два эндпоинта | [Команды и ожидаемые ответы](README.md#проверка-http), [код](app/main.py), [фактические HTTP-ответы](docs/evidence/local-http.txt): 200, 200, 422, /docs 200 |
| Тесты | [Сценарии](tests/test_api.py); [JUnit](docs/evidence/local-tests.xml): 15 успешных тестов, 9 декабря 2026; Python 3.12.10, Windows |
| Статический анализ | [Конфигурация Ruff](pyproject.toml); [локальный вывод](docs/evidence/local-quality.txt): pip check, Ruff check и format прошли |
| CI push/PR | [Конфигурация CI](.github/workflows/ci.yml); [зелёный PR CI](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/48289092768) |
| Неуспешный CI | [Красный запуск Pytest](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/48289104023): 1 неуспешный и 15 успешных тестов; задание сборки образа пропущено. [PR №2](https://github.com/LevOvchinnikov/temperature-api-devops/pull/2) закрыт без слияния |
| Docker и непривилегированный пользователь | [Dockerfile](Dockerfile); [успешная сборка, UID и проверки HTTP](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/48289092768) |
| GHCR и версия исходников | [Пакет](https://github.com/users/LevOvchinnikov/packages/container/package/temperature-api-devops), теги v0.1.0, latest, sha-f08fcde4ceeadfed50b60affd72a1f868dbd39ec; [анонимное получение манифеста](docs/evidence/ghcr-public.txt) |
| Расширение 5.2 | [Успешная публикация по тегу v0.1.0](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/48289511361), [исходный коммит релиза](https://github.com/LevOvchinnikov/temperature-api-devops/commit/f08fcde4ceeadfed50b60affd72a1f868dbd39ec) |

Образ: `ghcr.io/levovchinnikov/temperature-api-devops:v0.1.0`.
Контрольная сумма образа: `sha256:10fc46e7d74076c6d22160d7037e9860ed99002f48f39baa2dbecfbe9eebab20`.
Снимок настроек Secrets сделан 9 декабря 2026 года. Обрезаны только панели
браузера с посторонними вкладками; содержимое страницы не изменялось.
Отсутствие пользовательских секретов не мешает публикации: GitHub Actions
выдаёт временный `GITHUB_TOKEN` для задания с разрешением `packages: write`.
В релизном процессе CI запускался собранный образ перед публикацией; анонимное
получение манифеста из GHCR проверено отдельно. Локальный docker pull/run
на Windows не выполнен из-за ограничения локального окружения; выбран запуск в Actions.

## Разделы напарника — не заполнены

- Docker Compose: НЕ ЗАПОЛНЕНО — ссылка на конфигурацию и доказательство запуска одной командой.
- Инструментализация /metrics и Prometheus: НЕ ЗАПОЛНЕНО — конфигурация и доступная цель сбора метрик со статусом UP.
- Grafana: НЕ ЗАПОЛНЕНО — автоматическая загрузка конфигурации, JSON дашборда и скриншот с данными.
- Locust: НЕ ЗАПОЛНЕНО — сценарий, параметры окружения, длительность и интенсивность.
- Результаты нагрузки: НЕ ЗАПОЛНЕНО — RPS, ошибки, p50/p95/p99 и анализ метрик.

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
скачивает опубликованный релиз v0.1.0 из GHCR и запускает его на порту 8001.
Проверяются непривилегированный пользователь, /health, конвертация 25 °C в
77 °F, неверный ввод и /docs. Вывод сохраняется в артефакт docker-release-check.
[Успешный запуск со скачиванием релиза](https://github.com/LevOvchinnikov/temperature-api-devops/actions/runs/48297333750).
[Сохранённый вывод из артефакта](docs/evidence/ghcr-run.txt): скачивание выполнено,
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
