import sys
import json


def fill_values(node, values_map):
    """
    Рекурсивно обходит структуру tests.json и заполняет поля "value"
    из словаря values_map по ключу "id".
    Вложенность может идти через любое поле, содержащее список или словарь.
    """
    if isinstance(node, dict):
        # Если у узла есть id — ищем значение в values_map
        if "id" in node and node["id"] in values_map:
            node["value"] = values_map[node["id"]]

        # Рекурсируем по всем значениям узла
        for val in node.values():
            if isinstance(val, (dict, list)):
                fill_values(val, values_map)

    elif isinstance(node, list):
        for item in node:
            fill_values(item, values_map)


def main():
    if len(sys.argv) != 4:
        print("Использование: task3.py <values.json> <tests.json> <report.json>")
        sys.exit(1)

    values_path = sys.argv[1]
    tests_path  = sys.argv[2]
    report_path = sys.argv[3]

    # Читаем values.json — поддерживаем {"values": [...]} и просто [...]
    with open(values_path, "r", encoding="utf-8") as f:
        values_data = json.load(f)

    entries = values_data["values"] if isinstance(values_data, dict) else values_data
    values_map = {entry["id"]: entry["value"] for entry in entries}

    # Читаем структуру tests.json
    with open(tests_path, "r", encoding="utf-8") as f:
        tests_data = json.load(f)

    # Заполняем поля value рекурсивно
    fill_values(tests_data, values_map)

    # Записываем результат в report.json
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(tests_data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
