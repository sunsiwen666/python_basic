# 根据半径计算圆的面积
def calc_area(radius: float) -> float:
    """
    根据半径计算圆的面积
    :param radius: 圆的半径
    :return: 圆的面积
    """
    pi = 3.14
    return round(pi * radius ** 2, 1)


# 根据半径计算圆的周长
def calc_perimeter(radius: float) -> float:
    """
    根据半径计算圆的周长
    :param radius: 圆的半径
    :return: 圆的周长
    """
    pi = 3.14
    return round(2 * pi * radius, 1)



# 在python 书写习惯中 常量一般大写，变量一般小写, python 本身没有常量类型 所以用大写字母表示常量

# 常量
PI = 3.1415926
NAME = "圆"
