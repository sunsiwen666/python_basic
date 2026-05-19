import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import circle_func  as cf
import module01.testModel as tm

radius = float(input("请输入圆的半径："))
print(cf.calc_area(radius))
print(cf.calc_perimeter(radius))
print(cf.PI)
print(cf.NAME)



# 导入模块
# import random , os # 导入随机数模块和操作系统模块
# import random as rd # 导入随机数模块并重命名为rd  

# 导入模块中的函数
# from circle_func import calc_area, calc_perimeter # 导入圆_func模块中的calc_area和calc_perimeter函数
# from circle_func import * # 导入圆_func模块中的所有函数
# from circle_func import calc_area as area # 导入圆_func模块中的calc_area函数并重命名为area

tm.log_separator1()


'''
    导入包
    import 包名.模块名
    from 包名.模块名 import 函数名, 变量名
    from 包名.模块名 import * # 导入模块中的所有函数和变量
    from 包名 import * # 导入包中的所有模块和变量
    from 包名 import 模块名
'''

