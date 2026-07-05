from sys import argv
from json import load, dump

class TestResults:
    """
    Args:
        values_file_path (str): Путь к файлу с результатами прохождения тестов с уникальными id
        tests_file_path (str): Путь к файлу с структурой для построения отчета на основе прошедших тестов
        report_file_path (str): Путь к файлу для записи результата
    """  
    def __init__(self, values_file_path: str, tests_file_path: str, report_file_path: str) -> None:
        self.values_file_path = values_file_path
        self.tests_file_path = tests_file_path
        self.report_file_path = report_file_path

    @staticmethod
    def fill_values(tests_data, values_dict) -> None:
        for test in tests_data:
            if "value" in test and test["id"] in values_dict:
                test["value"] = values_dict[test["id"]]

            if "values" in test:
                TestResults.fill_values(test["values"], values_dict)

    def build_report(self) -> None:
        with open(self.values_file_path, 'r', encoding='utf-8') as values_file:
            values_data = load(values_file)

        values_dict = {
            item['id']: item['value']
            for item in values_data['values']
        }
        
        with open(self.tests_file_path, 'r', encoding='utf-8') as tests_file:
            tests_data = load(tests_file)
        
        TestResults.fill_values(tests_data["tests"], values_dict)

        with open(self.report_file_path, 'w', encoding='utf-8') as report_file:
            dump(tests_data, report_file, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    """
    Пример запуска: python3 task3.py values.json tests.json results.json
    """    
    values_file_path = argv[1]
    tests_file_path = argv[2]
    report_file_path = argv[3]

    report_json = TestResults(values_file_path,tests_file_path,report_file_path)
    report_json.build_report()