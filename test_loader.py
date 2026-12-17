
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from loader import load_schedule, normalize_schedule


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

    def test_rejects_non_object_input_with_clear_message(self):
        with self.assertRaisesRegex(TypeError, "Ожидался JSON-объект"):
            load_schedule(["not", "an", "object"])

    def test_rejects_empty_start_time(self):
        with self.assertRaisesRegex(ValueError, "непустую строку"):
            load_schedule({"startsAt": "   "})

    def test_normalizes_legacy_key_and_preserves_other_fields(self):
        data = {
            "id": "lesson-101",
            "title": "Практика по Python",
            "startsAt": "2026-12-19T10:00:00+03:00",
        }
        result = normalize_schedule(data)

        self.assertNotIn("startsAt", result)
        self.assertEqual(result["startAt"], data["startsAt"])
        self.assertEqual(result["title"], data["title"])
        self.assertIn("startsAt", data)  # исходный объект не изменён


class ScheduleCliTests(unittest.TestCase):
    def run_cli(self, *args):
        script = Path(__file__).with_name("schedule_cli.py")

        # Принудительно включаем UTF-8 для дочернего процесса.
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUTF8"] = "1"

        return subprocess.run(
            [sys.executable, str(script), *map(str, args)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="strict",
            env=env,
            check=False,
        )

    def test_cli_exports_normalized_json(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "input.json"
            output = root / "exports" / "normalized.json"

            source.write_text(
                json.dumps({
                    "title": "Тестовая пара",
                    "startsAt": "2026-12-19T10:00:00+03:00",
                }, ensure_ascii=False),
                encoding="utf-8",
            )

            result = self.run_cli(source, "--output", output)

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(
                "Готово: расписание нормализовано",
                result.stdout,
            )

            exported = json.loads(output.read_text(encoding="utf-8"))
            self.assertIn("startAt", exported)
            self.assertNotIn("startsAt", exported)
            self.assertEqual(exported["title"], "Тестовая пара")

    def test_cli_shows_actionable_error_for_invalid_json(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "broken.json"
            output = root / "exports" / "normalized.json"

            source.write_text("{broken", encoding="utf-8")

            result = self.run_cli(source, "--output", output)

            self.assertEqual(result.returncode, 2)
            self.assertIn("некорректный JSON", result.stderr)
            self.assertIn("строка 1", result.stderr)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
