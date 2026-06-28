from sys import argv

def read_numbers(numbers_file_path):
    with open(numbers_file_path, 'r') as numbers_file:
        nums_array = [int(line.strip()) for line in numbers_file if line.strip()]
    
    return nums_array

def array_median(nums_array):
    nums_array.sort()
    nums_lens = len(nums_array)
    median = nums_array[nums_lens // 2]

    moves = sum(abs(num - median) for num in nums_array)

    return moves

def main():
    """
    Пример запуска: python3 task4.py numbers.txt
    """    
    numbers_file_path = argv[1]

    nums_array = read_numbers(numbers_file_path)
    moves = array_median(nums_array)

    if moves <= 20:
        print(moves)
    else:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")

if __name__ == "__main__":
    main()