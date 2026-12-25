"""Задача 2 (№19): удаление лишних пробелов из текстового файла."""

from pathlib import Path
import re


def remove_extra_spaces(src_path: Path, dst_path: Path) -> tuple[str, str]:
    """Оставляет между словами не более одного пробела в каждой строке файла."""
    with open(src_path, "r", encoding="utf-8") as src:
        original_text = src.read()

    cleaned_lines: list[str] = []
    for line in original_text.splitlines():
        normalized = re.sub(r"[ \t]+", " ", line).strip()
        cleaned_lines.append(normalized)
    cleaned_text = "\n".join(cleaned_lines)

    with open(dst_path, "w", encoding="utf-8") as dst:
        dst.write(cleaned_text + "\n")
    return original_text, cleaned_text


def solve_task2(base_dir: Path, input_name: str = "sample_text.txt", output_name: str = "cleaned_text.txt") -> tuple[str, str]:
    """Выполняет задачу №19 и печатает текст до и после очистки."""
    src_path = base_dir / input_name
    dst_path = base_dir / output_name
    original_text, cleaned_text = remove_extra_spaces(src_path, dst_path)

    print(f"Исходный текст ({src_path.name}):")
    print(original_text)
    print("-" * 50)
    print(f"Очищенный текст ({dst_path.name}):")
    print(cleaned_text)
    return original_text, cleaned_text
