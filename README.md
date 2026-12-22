# CBS — рабочая документация и Drupal Starter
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
Каждая техническая задача требует явного предварительного согласования Егора по AGENTS (D-012). NEXT обозначает предложение, а не разрешение на исполнение.

Новое ТЗ SRC-01 заменяет прежнюю спецификацию. SRC-02 разделяет стартовый сайт и платформу. Старые docs/spec, docs/architecture, docs/decisions и infra содержат исследования/кандидаты, а не текущую согласованную спецификацию. [Индекс источников](docs/source/INDEX.md) определяет их статус.

Локальный Git доступен; remote и коммиты на момент проверки отсутствуют. Этот каталог содержит Drupal starter, но не подтверждённые одобренные исходники главной страницы. Отдельный cbs-deploy.tar.gz в рабочем каталоге — кандидат статического прототипа, ещё не сопоставленный с показанной заказчику версией.

## Проверка существующего Drupal-кандидата
Требуется Python 3, make, PyYAML из requirements-check.txt; для runtime — Docker Engine/Compose и доступ к registry/Composer. Сначала читать current-release и handoff. Команды относятся к экспериментальной инфраструктуре платформы, не к стартовому сайту:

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
