# 导入包下的模块
# import utils.my_func as mf
# mf.show_str()


# 导入包下的模块中的函数
# from utils.my_func import show_str
# show_str()

# 导入包下的所有模块和变量
# 注：导入包下的所有模块和变量时，需要在 __init__.py 文件中定义 __all__ 列表，列表中包含要导出的模块和变量名
from utils import *

my_func.show_str()


# 包
# 包是一个目录，目录下包含多个模块
# 模块是一个.py文件
# 包的名称就是目录的名称