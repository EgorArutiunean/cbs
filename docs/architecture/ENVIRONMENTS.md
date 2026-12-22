> Исторический инфраструктурный кандидат для платформы. Текущая архитектура — ../architecture.md, текущий релиз — ../current-release.md. Не доказывает готовность или выбор стека R0.

# Среды CBS — кандидат

```mermaid
flowchart LR
  Dev["Developer / local 127.0.0.1"] --> PR["PR + spec IDs"]
  PR --> Checks["Static / dependency audit"]
  Checks --> CI["Disposable Docker + PostgreSQL / tests"]
  CI --> Review["Human review"]
  Review --> Staging["Staging: restricted, noindex, synthetic"]
  Staging --> Gate["Customer acceptance + G4 approval"]
  Gate --> Prod["Production HTTPS / EN RU ZH-CN"]
  Prod --> Search["Webmaster verification + regional test"]
```

```mermaid
flowchart TD
  Browser["Local browser"] -->|loopback HTTP only| App["Apache / PHP 8.4 / Drupal"]
  App -->|private network| DB["PostgreSQL 17 / cbs_local"]
  App --> Public["Public files volume"]
  App --> Private["Private files outside webroot"]
  Secrets["Generated local secret files"] --> App
  Secrets --> DB
  Lock["Composer lock"] --> App
```

| Контур | Локальный | Staging (план) | Production (план) |
|---|---|---|---|
| Адрес | 127.0.0.1 | отдельный закрытый host | cbsbuysell.com HTTPS |
| БД | local only | отдельная, синтетическая | отдельная, доступ ограничен |
| Секреты | локальные файлы 0600 | секреты среды | отдельный secret store |
| Robots | HTTP noindex,nofollow | auth + noindex,nofollow | правила SEO MVP после проверки |
| Почта | отказ системной отправки, сеть закрыта | sink | только согласованные адресаты |
| Deploy | вручную, local | после review | G4, резервное восстановление |
| Измерения | static/smoke | UAT + региональные | smoke, SEO, мониторинг |

Staging — не публичный production. Проверка поисковых роботов по поддельному UA не доказывает доступ реального робота; использовать проверенные источники провайдеров и реальные логи. Технические проверки Китая на разрешённом стенде не равны доступности production. Не переносить noindex заголовок локального Apache в production. Не копировать локальный settings.php, секреты, данные и образ с web installer в production.
