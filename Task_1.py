import argparse
from pathlib import Path
import shutil
import sys


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання та сортування файлів за розширенням."
    )
    parser.add_argument("source", type=Path, help="Шлях до вихідної директорії")
    parser.add_argument(
        "destination",
        type=Path,
        nargs="?",
        default=Path("dist"),
        help="Шлях до директорії призначення (за замовчуванням 'dist')",
    )
    return parser.parse_args()


def recursive_copy(src_dir: Path, dest_dir: Path):
    try:
        for item in src_dir.iterdir():
            if item.is_dir():
                # Рекурсивний виклик для піддиректорії
                recursive_copy(item, dest_dir)
            elif item.is_file():
                # Отримуємо розширення файлу (без крапки)
                ext = item.suffix[1:].lower() if item.suffix else "no_extension"

                # Створюємо піддиректорію за розширенням
                target_folder = dest_dir / ext
                target_folder.mkdir(parents=True, exist_ok=True)

                # Копіюємо файл
                shutil.copy2(item, target_folder / item.name)
                print(f"Скопійовано: {item.name} -> {target_folder}")
    except Exception as e:
        print(f"Помилка при обробці {src_dir}: {e}", file=sys.stderr)


def main():
    args = parse_arguments()

    if not args.source.exists() or not args.source.is_dir():
        print(f"Помилка: Вихідна директорія '{args.source}' не існує або не є текою.")
        return

    # Створюємо цільову директорію, якщо її немає
    args.destination.mkdir(parents=True, exist_ok=True)

    recursive_copy(args.source, args.destination)
    print("\nСортування завершено успішно!")


if __name__ == "__main__":
    main()
