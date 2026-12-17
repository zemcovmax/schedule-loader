import unittest

from loader import load_schedule


class LoadScheduleTests(unittest.TestCase):
    def test_supports_legacy_format(self):
        value = "2026-12-16T19:30:00+03:00"
        self.assertEqual(load_schedule({"startsAt": value}), value)

    def test_supports_current_format(self):
        value = "2026-12-16T19:30:00+03:00"
        self.assertEqual(load_schedule({"startAt": value}), value)

    def test_rejects_conflicting_values(self):
        with self.assertRaisesRegex(ValueError, "Конфликт времени"):
            load_schedule({
                "startsAt": "2026-12-16T19:30:00+03:00",
                "startAt": "2026-12-16T20:00:00+03:00",
            })

    def test_rejects_missing_time(self):
        with self.assertRaisesRegex(ValueError, "Отсутствует время"):
            load_schedule({"title": "Ночное наблюдение"})

    def test_accepts_equal_values_in_both_fields(self):
        value = "2026-12-16T19:30:00+03:00"
        self.assertEqual(
            load_schedule({"startsAt": value, "startAt": value}), value
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
