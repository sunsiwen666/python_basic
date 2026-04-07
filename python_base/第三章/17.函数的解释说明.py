# 函数的解释说明

# 圆的面积和圆的周长
def circle_area_len(r):
    '''
    计算圆的面积和圆的周长
    :param r: 圆的半径
    :return: 圆的面积,圆的周长
    '''
    return round(3.14 * r**2 , 1), round(2 * 3.14 * r, 1)

circle_area_len(5)

# 查看函数的说明文档
help(circle_area_len)


# 矩形的面积
def rectangle_area(l, w):
    '''
    计算矩形的面积
    :param l: 矩形的长
    :param w: 矩形的宽
    :return: 矩形的面积
    '''
    return l * w

rectangle_area(5, 10)
# 查看函数的说明文档
help(rectangle_area)