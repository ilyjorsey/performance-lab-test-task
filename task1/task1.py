class CircularArray:
    """
    Args:
        n (int): Число массива
        m (int): Длина интервала
    """  
    def __init__(self, n: int, m: int) -> None:
        self.n = n
        self.m = m
    
    def print_path(self) -> None:
        i = 1

        while True:
            print(i, end='')
            i = 1 + (i + m - 2) % n
            if i == 1:
                break
        print()

if __name__ == "__main__":
    """
    Пример запуска: python3 task1.py
    """  
    n, m = map(int, input("Введите число массива и длину интервала через пробел: ").split())

    сircular_array = CircularArray(n, m)
    сircular_array.print_path()