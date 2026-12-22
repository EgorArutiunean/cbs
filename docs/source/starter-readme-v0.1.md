# CBS — Drupal MVP Starter v0.1
**22.12.2026 / инженерный кандидат, не релиз.**

Репозиторий для подготовки MVP Global Trade & Sourcing Company (cbsbuysell.com). Спецификация прежде кода. EN/RU/ZH-CN, Drupal first. Консолидированные закупки, каталог, RFQ, роли и бизнес-правила не реализованы и ждут согласованных спецификаций. Этот пакет не заменяет полное ТЗ.

## Что внутри
- `docs/spec/SEO_MVP.md` — новая версия требований индексации, полученная от пользователя; `SEO_ACCEPTANCE.csv` — 13 проверок, все ещё NOT_RUN.
- `docs/decisions/decisions.csv` — исходный реестр R-07–40 (OPEN).
- `composer.json` и `composer.lock` — точная копия кандидата POC v0.3, не новая установка.
- `compose.yaml`, `infra/app` — локальная Docker-сборка, PostgreSQL, private files, настройки, CLI install (кандидат).
- `infra/ci/workflow.yml.template` — CI-шаблон (не активирован, SHA для checkout требует проверки).
- `docs/architecture/ENVIRONMENTS.md`, `infra/environments/RELEASE_GATES.md` — схема и разделение Dev/Staging/Prod, без deploy в production.
- `AGENTS.md`, `.codex/config.toml` — правила разработки и кандидат конфигурации Codex.
- `tests/test_scaffold.py` — тесты самого каркаса, не бизнес-логики.

## Запуск — только локальный одноразовый стенд
Требуется Git, Python 3, make, Docker Engine + Compose v2, доступ к registry и Composer repositories. Проверить версии и базовые образы перед выполнением. Не применять к рабочему сайту; не указывать производственную БД, данные или секреты.

```sh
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
```

Веб: http://127.0.0.1:8080 (или локальный CBS_HTTP_PORT). После успешного CLI install логин local_admin, пароль только из .local/secrets/admin_password — не публиковать и не пересылать. Форма web install блокируется Apache. Local HTTP ответ имеет X-Robots-Tag noindex,nofollow; это не профиль production. БД и хранилища принадлежат Compose проекту cbs-starter. make install отказывает на непустой БД (в том числе частичной установке). При сбое не повторять установку вслепую; изучить ошибку и отдельно согласовать сброс. make down останавливает контейнеры, не удаляет DB volume. Нет команды автоматического уничтожения данных.

`make audit` требует внешнего доступа к Composer advisory API; запускает Composer в отдельном контейнере без Compose секретов или хранилищ. Если аудит недоступен или обнаружил advisory — остановка, не подавлять ошибку.

## Что делать дальше
1. На машине с Docker выполнить весь локальный smoke; при необходимости исправить CLI install и runtime permissions, сохранить логи и версии.
2. Выбрать и подтвердить проверенный локальный runtime, pin образов, свежий audit; перенести CI template в .github/workflows только после review, не раньше.
3. Реализовать EN/RU/ZH-CN, типы публичных страниц и SEO acceptance в отдельной синтетической ветке; уточнить missing translation и точный URL design до production.
4. После согласования требований реализовать бизнес-модули и покрыть сценарии тестами, не активируя внешние интеграции.
5. Пройти staging, UAT и отдельный release gate; только после запуска реальные индексация, submit, подтверждённые роботы, региональный тест.

## Ограничения
В этой сессии Docker, PHP CLI и Composer не установлены. Конфигурация проверена YAML-парсером и статическими тестами, но Docker Compose config, build, install, audit, HTTP smoke и SEO-проверки не выполнялись. Базовые теги плавающие, не окончательно pinned; образ не production-ready. Реальные региональные тесты, браузеры, Drupal language config, тексты, настройки поисковиков, CDN, CI и деплой ещё не выполнены. 
