from sys import argv

class PointsEllipse():
    """
    Args:
        ellipse_file_path (str): Путь к файлу с координатами и радиусом эллипса
        points_file_path (str): Путь к файлу с координатами точек
    """  
    def __init__(self, ellipse_file_path: str, points_file_path: str) -> None:
        self.ellipse_file_path = ellipse_file_path
        self.points_file_path = points_file_path

    def print_points(self)-> None:
        with open(self.ellipse_file_path,'r') as ellipse_file:
            x0, y0 = map(int, ellipse_file.readline().split())
            a, b = map(int, ellipse_file.readline().split())

        with open(self.points_file_path,'r') as points_file:
            point_list = [tuple(map(int, line.split())) for line in points_file]
        
        for x, y in point_list:
            val = ((x - x0) ** 2) / (a ** 2) + ((y - y0) ** 2) / (b ** 2)

            # if abs(val - 1) <= 1e-28:
            #     return 0
            if val == 1:
                print(0)
            elif val < 1:
                print(1)
            else:
                print(2)


if __name__ == "__main__":
    """
    Пример запуска: python3 task2.py ellipse.txt points.txt
    """  
    ellipse_file_path = argv[1]
    points_file_path = argv[2]

    points_ellipse = PointsEllipse(ellipse_file_path,points_file_path)
    points_ellipse.print_points()
