"""Задача 1 (№8): запись N натуральных чисел в файл f и исключение кратных K."""

from pathlib import Path
import random


def create_numbers_file(file_path: Path, n: int, low: int = 1, high: int = 100, seed: int = 42) -> list[int]:
    """Записывает N случайных натуральных чисел в файл последовательного доступа."""
    if n <= 0:
        raise ValueError("N должно быть натуральным числом (n > 0).")
    rng = random.Random(seed)
    numbers = [rng.randint(low, high) for _ in range(n)]
    with open(file_path, "w", encoding="utf-8") as f:
        for num in numbers:
            f.write(f"{num}\n")
    return numbers


def filter_non_multiples(src_path: Path, dst_path: Path, k: int) -> list[int]:
    """Переписывает в dst_path все числа из src_path, кроме кратных K."""
    if k == 0:
        raise ValueError("K не может быть равно 0.")
    result: list[int] = []
    with open(src_path, "r", encoding="utf-8") as src, open(dst_path, "w", encoding="utf-8") as dst:
        for line in src:
            stripped = line.strip()
            if not stripped:
                continue
            value = int(stripped)
            if value % k != 0:
                dst.write(f"{value}\n")
                result.append(value)
    return result


def solve_task1(base_dir: Path, n: int = 20, k: int = 3, seed: int = 42) -> tuple[list[int], list[int]]:
    """Выполняет задачу №8 и возвращает исходные и отфильтрованные числа."""
    f_path = base_dir / "f.txt"
    g_path = base_dir / "g.txt"
    source_numbers = create_numbers_file(f_path, n=n, seed=seed)
    filtered_numbers = filter_non_multiples(f_path, g_path, k=k)

    print(f"Исходный файл ({f_path.name}, N={n}):")
    print(source_numbers)
    print(f"Результирующий файл ({g_path.name}, исключены кратные K={k}):")
    print(filtered_numbers)
    print(f"Осталось элементов: {len(filtered_numbers)} из {len(source_numbers)}")
    return source_numbers, filtered_numbers
