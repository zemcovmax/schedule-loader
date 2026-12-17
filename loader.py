def load_schedule(data):
    has_old = "startsAt" in data
    has_new = "startAt" in data

    if has_old and has_new:
        if data["startsAt"] != data["startAt"]:
            raise ValueError("Конфликт времени: startsAt и startAt различаются")
        return data["startsAt"]

    if has_old:
        return data["startsAt"]

    if has_new:
        return data["startAt"]

    raise ValueError("Отсутствует время начала расписания")