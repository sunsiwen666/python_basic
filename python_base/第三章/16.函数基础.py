# 函数
"""
函数的定义
def 函数名(参数1, 参数2, ...):
    函数体
    return 返回值
形参：函数定义时括号里的参数，只能在函数内使用（局部变量）
实参：函数在实际调用时传入的参数
"""
# 函数需要先定义，再调用，python程序是单线程的，需要重上往下执行，如果没有在定义函数之前调用函数，会报错


# 函数的定义
def get_num(num):
    return int(num) + 10


# 函数的调用
print(get_num(10))


# 案例计算圆的面积
def circle_area(r):
    return 3.14 * r**2


# 函数的调用
print(circle_area(5))


# 案例计算矩形面积
def rectangle_area(l, w):
    return l * w


# 函数的调用
print(rectangle_area(5, 10))

# 案例计算圆的面积和圆的周长


# 多个返回值会封装到元组之中
def circle_area_len(r):
    return round(3.14 * r**2 , 1), round(2 * 3.14 * r, 1)

# round() 函数 用于四舍五入

# 函数的调用
area, len = circle_area_len(5)
print(area)
print(len)
