import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# from circle_func import calc_area, calc_perimeter

# 在python 书写习惯中 常量一般大写，变量一般小写, python 本身没有常量类型 所以用大写字母表示常量

# 常量
PI = 3.1415926
NAME = "圆"

# 函数
def log_separator1(): # 打印分隔线
    print("*" * 30) # 打印30个*号


# 测试函数
# __name__ : Python 中的内置变量, 当前模块的名称 , 当前模块被导入时, __name__ 为 "__main__"
# 当改模块被导入时, __name__ 为模块的名称

if __name__ == "__main__":
    log_separator1()
# print(__name__)
# log_separator1() 

#__all__ 用于指定模块中可以被导入的函数
# 指定from ... import * 时导入的函数
__all__ = ["log_separator1", "PI", "NAME"]

# __init__.py 用于初始化模块

# 模块级别导入应该放在文件顶部
# 绝对路径：项目根目录下的模块路径
from 第四章.utils.my_func import *

show_str()