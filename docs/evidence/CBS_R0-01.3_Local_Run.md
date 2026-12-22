# CBS · Локальный запуск версии R0

**R0-01.3 · 22 декабря 2026 года · PASS на уровне HTTP**

Проверена чистая копия `public-site/` из сохранённого архива ревизии `5f07e18191d56bf8e984329c446099abe6caf27e`. SHA-256 списка 44 файлов совпал с [решением D-013](CBS_R0-01.2_Baseline.md).

```text
9557938b033dd29d18de7022294734f633d667663908734af4efdc05331b8922
```

## Запуск

Из корня чистой копии указанной ревизии выполните команды в Bash с Python 3. Сервер публикует только копию каталога сайта под префиксом `/cbs/`.

```bash
cbs_preview_dir=$(mktemp -d)
cp -R public-site "$cbs_preview_dir/cbs"
python3 -m http.server 8000 --bind 127.0.0.1 --directory "$cbs_preview_dir"
```

Откройте `http://127.0.0.1:8000/cbs/`. Остановка сервера — Ctrl+C. Для автоматической проверки использовался тот же обработчик стандартной библиотеки Python, привязанный к свободному порту.

## Результат

| Путь | Ожидаемый язык HTML | Фактический язык HTML | HTTP |
|---|---|---|---|
| `/cbs/` | `en` | `en` | 200 OK |
| `/cbs/en/consolidated-purchasing/index.html` | `en` | `en` | 200 OK |
| `/cbs/ru/consolidated-purchasing/index.html` | `ru` | `ru` | 200 OK |
| `/cbs/zh/consolidated-purchasing/index.html` | `zh-CN` | `zh-CN` | 200 OK |

Для каждой страницы проверены статус, тип ответа и совпадение байтов с архивом. Ссылки на ресурсы разрешались относительно фактических URL страниц, а ссылки в CSS — относительно URL таблицы стилей.

| Ресурс относительно `/cbs/` | HTTP | Тип ответа | Байты |
|---|---|---|---:|
| `assets/port.webp` | 200 OK | `image/webp` | 260768 |
| `assets/trade-grid.webp` | 200 OK | `image/webp` | 348464 |
| `contact-forms.js` | 200 OK | `text/javascript` | 2564 |
| `inner-pages.js` | 200 OK | `text/javascript` | 28882 |
| `page-directory.js` | 200 OK | `text/javascript` | 1517 |
| `script.js` | 200 OK | `text/javascript` | 28606 |
| `style.css` | 200 OK | `text/css` | 17976 |

Все четыре JS-файла прошли `node --check`. Вёрстка в браузере, выполнение JavaScript, отправка формы, доступность из материкового Китая и готовность к выпуску требуют отдельных проверок.
