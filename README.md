# CBS — рабочая документация и стартовый сайт
Документация v0.4 · 22.12.2026. Приоритет — подготовка текущего сайта к запуску (R0). Первая рабочая платформа (R1) развивается отдельно по единому ТЗ заказчика.

## Рабочий набор: 10 позиций
| Документ | Назначение | Когда обновлять |
|---|---|---|
| [README.md](README.md) | Точка входа, карта документов, запуск | Структура и команды |
| [AGENTS.md](AGENTS.md) | Правила работы агента | Этап, процесс, инструменты, полномочия |
| [docs/source/](docs/source/) | Исходные ТЗ и история | Добавлять новые версии, оригиналы не менять |
| [docs/project-overview.md](docs/project-overview.md) | Цель, термины, состояние | Бизнес-вводные и готовность |
| [docs/requirements.md](docs/requirements.md) | Требования с ID, источником, приёмкой | Требование или уточнение |
| [docs/roadmap.md](docs/roadmap.md) | Этапы, WBS, зависимости, backlog | Приоритеты и выполнение |
| [docs/current-release.md](docs/current-release.md) | Объём, checklist, проверки, эксплуатация ближайшего релиза | Работа над релизом и выпуск |
| [docs/architecture.md](docs/architecture.md) | Система, данные, роли, интеграции | Существенное техническое изменение |
| [docs/decisions.md](docs/decisions.md) | Решения, вопросы, риски | Решение или новая неопределённость |
| [docs/handoff.md](docs/handoff.md) | Точка продолжения | После задачи и перед передачей |

Это девять Markdown-файлов и каталог источников. WBS и backlog — в roadmap; проверки, checklist и эксплуатация — в current-release; решения, вопросы и риски — в decisions. Отдельные документы добавлять по необходимости, оставляя ссылку вместо дублирования.

## Статус
По AGENTS (D-014) согласуются направление, крупные блоки работ и значимые решения; текущие технические задачи и проверки внутри согласованного объёма агент выполняет самостоятельно. NEXT обозначает ближайшую готовую задачу.

Новое ТЗ SRC-01 заменяет прежнюю спецификацию. SRC-02 разделяет стартовый сайт и платформу. Старые docs/spec, docs/architecture, docs/decisions и infra содержат исследования/кандидаты, а не текущую согласованную спецификацию. [Индекс источников](docs/source/INDEX.md) определяет их статус.

Текущий каталог — репозиторий `EgorArutiunean/cbs`, ветка `main`; рабочая документация импортирована в коммите `5f07e18`. В [инвентаризации R0-01.1](docs/evidence/r0-01.1-inventory.md) перечислены статические версии сайта из GitHub, Sites и локальных прототипов. В [R0-01.2](docs/evidence/r0-01.2-approved-version.md) подтверждён источник R0 — `public-site/` из `b2b7615`, опубликованный по адресу https://egorarutiunean.github.io/cbs/ также в `5f07e18`; Q-01 закрыт. [R0-01.3](docs/evidence/r0-01.3-baseline.md) фиксирует baseline, команды локального запуска и доказательства воспроизводимости.

## Локальный кандидат R0

Текущие исходники находятся в `public-site/`. Они обновлены относительно baseline `b2b7615` по материалам локальной сборки; [сверка и ограничения](docs/handoff.md). Общие вопросы открывают почтовое приложение, адрес кандидата виден на странице контактов. CBS ещё должна подтвердить ящик и доставку.

Из корня репозитория в PowerShell, при установленных Python и Node.js:

    python scripts/check-r0.py
    python -m http.server 8000 --bind 127.0.0.1 --directory public-site

Откройте http://127.0.0.1:8000/ . Для проверки пути GitHub Pages скопируйте public-site в папку cbs внутри отдельного временного каталога и запускайте сервер с `--directory`, указывающим на этот каталог.

Локальный SEO-экспорт создаётся в новом каталоге вне репозитория. Например, в PowerShell:

    python scripts/prepare-r0-seo.py "$env:TEMP/cbs-seo-preview" --origin https://cbsbuysell.com
    python scripts/check-r0.py "$env:TEMP/cbs-seo-preview"

Экспорт сохраняет noindex. Указанный origin служит примером для локальной проверки.

## Исторические сведения о Drupal-кандидате
Команды переданы вместе с документацией предыдущего Drupal starter; необходимая инфраструктура и `requirements-check.txt` в текущем каталоге отсутствуют. Для проверки в соответствующем отдельном окружении требуются Python 3, make, PyYAML из requirements-check.txt; для runtime — Docker Engine/Compose и доступ к registry/Composer. Сначала читать current-release и handoff:

    python3 -m venv .venv
    . .venv/bin/activate
    python3 -m pip install -r requirements-check.txt
    make check
    make init
    make config
    make up
    make audit
    make install
    make smoke

Только local-данные. Адрес http://127.0.0.1:8080, local_admin; пароль создаётся в .local/secrets/admin_password и исключён из Git. Установка отказывает на непустой БД, make down не удаляет volume. Не сбрасывать данные вслепую.

Кандидат платформы: lock POC v0.3, Drupal 11.5.1 / Webform 6.3.2 / PHP 8.4 / PostgreSQL 17. Starter ранее прошёл 17 статических тестов; Docker build/run и свежий runtime-аудит не подтверждены. Теги образов плавающие. Прежний README сохранён в docs/source/starter-readme-v0.1.md.
