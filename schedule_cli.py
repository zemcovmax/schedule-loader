"""Command-line interface for normalizing schedule JSON files."""

import argparse
import json
import sys
from pathlib import Path

from loader import normalize_schedule


def build_parser():
    parser = argparse.ArgumentParser(
        description="Проверить и нормализовать JSON-файл расписания."
    )
    parser.add_argument("input", type=Path, help="путь к исходному JSON-файлу")
    parser.add_argument(
        "-o", "--output", type=Path,
        help="путь для сохранения результата (без параметра результат выводится в консоль)",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)

    try:
        with args.input.open("r", encoding="utf-8") as source:
            data = json.load(source)
    except FileNotFoundError:
        print(f"Ошибка: входной файл не найден: {args.input}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(
            f"Ошибка: некорректный JSON в {args.input} "
            f"(строка {exc.lineno}, столбец {exc.colno}): {exc.msg}",
            file=sys.stderr,
        )
        return 2
    except OSError as exc:
        print(f"Ошибка чтения файла {args.input}: {exc}", file=sys.stderr)
        return 2

    try:
        normalized = normalize_schedule(data)
    except (TypeError, ValueError) as exc:
        print(f"Ошибка данных в {args.input}: {exc}", file=sys.stderr)
        return 2

    result = json.dumps(normalized, ensure_ascii=False, indent=2) + "\n"
    if args.output is None:
        sys.stdout.write(result)
        return 0

    try:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result, encoding="utf-8")
    except OSError as exc:
        print(f"Ошибка сохранения результата в {args.output}: {exc}", file=sys.stderr)
        return 2

    print(f"Готово: расписание нормализовано и сохранено в {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
