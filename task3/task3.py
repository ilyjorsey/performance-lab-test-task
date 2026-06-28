from sys import argv
from json import load, dump

def read_values(values_file_path):
    with open(values_file_path, 'r', encoding='utf-8') as values_file:
        values_data = load(values_file)

    values_dict = {
        item['id']: item['value']
        for item in values_data['values']
    }
    
    return values_dict


def read_tests(tests_file_path):
    with open(tests_file_path, 'r', encoding='utf-8') as tests_file:
        tests_data = load(tests_file)
    
    return tests_data

def fill_values(tests_data, values_dict):
    for test in tests_data:
        if "value" in test and test["id"] in values_dict:
            test["value"] = values_dict[test["id"]]

        if "values" in test:
            fill_values(test["values"], values_dict)


def write_report(report_file_path, report_data):
    with open(report_file_path, 'w', encoding='utf-8') as report_file:
        dump(report_data, report_file, ensure_ascii=False, indent=2)


def main():
    """
    Пример запуска: python3 task3.py values.json tests.json results.json
    """    
    values_file_path = argv[1]
    tests_file_path = argv[2]
    report_file_path = argv[3]

    values_dict = read_values(values_file_path)
    tests_data = read_tests(tests_file_path)

    fill_values(tests_data['tests'], values_dict)

    write_report(report_file_path, tests_data)


if __name__ == '__main__':
    main()