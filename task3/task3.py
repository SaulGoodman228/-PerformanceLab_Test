import json
import sys


def fill(tests: list, values: dict) -> None:
    """
    Проставляет поле "value" во всех узлах структуры tests.
    :param tests: список узлов из tests.json
    :param values: словарь {id: value} из values.json
    """
    stack = list(tests)
    while stack:
        node = stack.pop()
        node_id = node.get("id")
        if node_id in values:
            node["value"] = values[node_id]
        stack.extend(node.get("values", []))


def main():
    values_path, tests_path, report_path = sys.argv[1:4]

    with open(values_path, 'r', encoding='utf-8') as f:
        values = {item['id']: item['value'] for item in json.load(f)['values']}

    with open(tests_path, 'r', encoding='utf-8') as f:
        report = json.load(f)

    fill(report['tests'], values)

    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main()