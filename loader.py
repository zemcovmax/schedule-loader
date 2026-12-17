"""Helpers for reading and normalizing schedule data."""


def load_schedule(data):
    """Return the schedule start time from either supported field name."""
    if not isinstance(data, dict):
        raise TypeError("Ожидался JSON-объект с полями расписания")

    has_old = "startsAt" in data
    has_new = "startAt" in data

    if not has_old and not has_new:
        raise ValueError("Отсутствует время начала: ожидается поле startsAt или startAt")

    if has_old and has_new and data["startsAt"] != data["startAt"]:
        raise ValueError("Конфликт времени: startsAt и startAt различаются")

    field = "startAt" if has_new else "startsAt"
    value = data[field]
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Поле {field} должно содержать непустую строку")

    return value


def normalize_schedule(data):
    """Return a copy using the canonical ``startAt`` field name."""
    start_time = load_schedule(data)
    normalized = dict(data)
    normalized.pop("startsAt", None)
    normalized["startAt"] = start_time
    return normalized
