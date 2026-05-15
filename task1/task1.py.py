import sys


def get_path(n, m):
    """
    Возвращает путь — список начальных элементов интервалов при обходе
    кругового массива [1..n] с шагом m.
    Конец каждого интервала является началом следующего.
    Останавливаемся, когда конец интервала совпадает с первым элементом (индекс 0).
    """
    path = []
    idx = 0  # 0-based индекс начала текущего интервала

    while True:
        path.append(idx + 1)          # добавляем начало интервала (1-based)
        next_idx = (idx + m - 1) % n  # конец интервала = начало следующего
        if next_idx == 0:             # вернулись к первому элементу — конец
            break
        idx = next_idx

    return path


def main():
    args = sys.argv[1:]

    if len(args) != 4:
        print("Использование: task1.py n1 m1 n2 m2")
        sys.exit(1)

    n1, m1 = int(args[0]), int(args[1])
    n2, m2 = int(args[2]), int(args[3])

    path1 = get_path(n1, m1)
    path2 = get_path(n2, m2)

    result = "".join(str(x) for x in path1) + "".join(str(x) for x in path2)
    print(result)


if __name__ == "__main__":
    main()
