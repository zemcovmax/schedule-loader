
from loader import load_schedule

cases = [
    ("Старый формат", {"startsAt": "2026-12-16T19:30:00+03:00"}),
    ("Новый формат", {"startAt": "2026-12-16T19:30:00+03:00"}),
    ("Конфликт", {
        "startsAt": "2026-12-16T19:30:00+03:00",
        "startAt": "2026-12-16T20:00:00+03:00"
    }),
    ("Нет времени", {"title": "Ночное наблюдение"}),
    ("Одинаковые поля", {
        "startsAt": "2026-12-16T19:30:00+03:00",
        "startAt": "2026-12-16T19:30:00+03:00"
    }),
]

for name, data in cases:
    try:
        result = load_schedule(data)
        print(f"{name}: {result}")
    except Exception as error:
        print(f"{name}: {type(error).__name__}: {error}")
