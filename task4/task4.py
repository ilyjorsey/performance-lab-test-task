from sys import argv

class ArrayEqual:
    """
    Args:
        numbers_file_path (str): Путь к файлу с числами
    """  
    def __init__(self, numbers_file_path: str) -> None:
        self.numbers_file_path = numbers_file_path
        
    def print_moves(self) -> None:
        with open(self.numbers_file_path, 'r') as numbers_file:
            nums_array = [int(line.strip()) for line in numbers_file if line.strip()]
        
        nums_array.sort()
        nums_lens = len(nums_array)
        median = nums_array[nums_lens // 2]

        moves = sum(abs(num - median) for num in nums_array)

        if moves <= 20:
            print(moves)
        else:
            print("20 ходов недостаточно для приведения всех элементов массива к одному числу")

if __name__ == "__main__":
    """
    Пример запуска: python3 task4.py numbers.txt
    """
    numbers_file_path = argv[1]

    array_equal = ArrayEqual(numbers_file_path)
    array_equal.print_moves()


