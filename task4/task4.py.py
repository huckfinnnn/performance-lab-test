import sys

MAX_MOVES = 20


def min_moves_to_equalize(nums):
    """
    Минимальное количество ходов для приведения всех элементов к одному числу.
    За один ход можно увеличить или уменьшить любой элемент на 1.
    Оптимально: приводить все элементы к медиане массива.
    """
    sorted_nums = sorted(nums)
    median = sorted_nums[len(sorted_nums) // 2]

    # Считаем суммарное число ходов до медианы
    moves = sum(abs(x - median) for x in nums)
    return moves


def main():
    if len(sys.argv) != 2:
        print("Использование: task4.py <файл>")
        sys.exit(1)

    filepath = sys.argv[1]

    with open(filepath, "r") as f:
        nums = [int(line.strip()) for line in f if line.strip()]

    moves = min_moves_to_equalize(nums)

    if moves > MAX_MOVES:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
    else:
        print(moves)


if __name__ == "__main__":
    main()
