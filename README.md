# Schedule Loader

Учебный проект для чтения и нормализации расписаний, в которых время начала может находиться в старом поле `startsAt` или в актуальном поле `startAt`.

## Требования

- Python 3.11 или новее;
- Git для клонирования репозитория;
- сторонние Python-пакеты не требуются (используется стандартная библиотека).

## Получение проекта и запуск тестов

```bash
git clone https://github.com/zemcovmax/schedule-loader.git
cd schedule-loader
python --version
python -m unittest discover -v
```

В Windows можно использовать `py -3` вместо `python`:

```powershell
py -3 --version
py -3 -m unittest discover -v
```

## Сквозной сценарий: прочитать и экспортировать расписание

В репозитории есть пример `examples/legacy_schedule.json`. Запустите:

```bash
python schedule_cli.py examples/legacy_schedule.json --output exports/normalized_schedule.json
```

Программа читает JSON, преобразует старое имя поля `startsAt` в каноническое `startAt`, сохраняет остальные поля и записывает результат в `exports/normalized_schedule.json`. Каталог результата создаётся автоматически.

Проверить результат в Windows PowerShell:

```powershell
Get-Content .\exports\normalized_schedule.json
```

Ожидаемая структура результата:

```json
{
  "id": "lesson-101",
  "title": "Практика по Python",
  "startAt": "2026-12-19T10:00:00+03:00"
}
```

Входной файл не изменяется. Без `--output` нормализованный JSON выводится в консоль:

```bash
python schedule_cli.py examples/legacy_schedule.json
```

## Обработка ошибок

При некорректном JSON, отсутствующем файле, отсутствии времени, пустом значении или конфликте `startsAt`/`startAt` программа выводит понятное сообщение в `stderr` и завершается с кодом `2`. При ошибке входных данных файл результата не создаётся.

Пример проверки некорректного файла (PowerShell):

```powershell
'{' | Set-Content .\bad.json
python schedule_cli.py .\bad.json --output .\exports\bad.json
```

## Проверки

```bash
python -m unittest discover -v
```

Тесты проверяют старый и новый форматы, конфликт и отсутствие времени, равные значения в обоих полях, вход неправильного типа, пустое время, нормализацию поля и CLI-экспорт/ошибку некорректного JSON.

GitHub Actions запускает unit-тесты при `push` и `pull_request`.
