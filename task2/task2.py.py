import sys
from decimal import Decimal, getcontext

# Устанавливаем высокую точность для работы с числами до 10^38
getcontext().prec = 50


def main():
    if len(sys.argv) != 3:
        print("Использование: task2.py <файл_эллипса> <файл_точек>")
        sys.exit(1)

    ellipse_file = sys.argv[1]
    points_file = sys.argv[2]

    # Читаем параметры эллипса
    with open(ellipse_file, "r") as f:
        lines = f.read().split()
    cx, cy = Decimal(lines[0]), Decimal(lines[1])
    a, b = Decimal(lines[2]), Decimal(lines[3])

    # Читаем точки и определяем их положение
    with open(points_file, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            px, py = Decimal(parts[0]), Decimal(parts[1])

            # Уравнение эллипса: (x-cx)²/a² + (y-cy)²/b²
            # = 1 на эллипсе, < 1 внутри, > 1 снаружи
            value = ((px - cx) ** 2) / (a ** 2) + ((py - cy) ** 2) / (b ** 2)

            if value == Decimal(1):
                print(0)  # на эллипсе
            elif value < Decimal(1):
                print(1)  # внутри
            else:
                print(2)  # снаружи


if __name__ == "__main__":
    main()
