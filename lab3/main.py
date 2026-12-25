from pathlib import Path
from mypackage import module1, module2


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    print("=== Задача 1 (№8): фильтрация файла чисел ===")
    module1.solve_task1(base_dir, n=20, k=3, seed=42)
    print("\n=== Задача 2 (№19): удаление лишних пробелов ===")
    module2.solve_task2(base_dir)


if __name__ == "__main__":
    main()
