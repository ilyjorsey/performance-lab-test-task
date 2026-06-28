from sys import argv

def read_ellipse(ellipse_file_path):
    with open(ellipse_file_path,'r') as ellipse_file:
        x0, y0 = map(int, ellipse_file.readline().split())
        a, b = map(int, ellipse_file.readline().split())

    return x0, y0, a, b       

def read_points(points_file_path):
    with open(points_file_path,'r') as points_file:
        point_list = [tuple(map(int, line.split())) for line in points_file]
    
    return point_list

def points_determination(x, x0, y, y0, a, b):
    val = ((x - x0) ** 2) / (a ** 2) + ((y - y0) ** 2) / (b ** 2)

    # if abs(val - 1) <= 1e-28:
    #     return 0
    if val == 1:
        return 0
    elif val < 1:
        return 1
    else:
        return 2


def main():
    """
    Пример запуска: python3 task2.py ellipse.txt points.txt
    """    
    ellipse_file_path = argv[1]
    points_file_path = argv[2]

    x0, y0, a, b = read_ellipse(ellipse_file_path)
    points = read_points(points_file_path)

    for x, y in points:
        print(points_determination(x, x0, y, y0, a, b))

if __name__ == "__main__":
    main()