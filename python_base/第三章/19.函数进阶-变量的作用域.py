# 变量的作用域
'''
在函数外定义的变量为全局变量，在函数内定义的变量为局部变量
'''
b = 20 # 全局变量
def func():
    a = 10
    b = 300 # 局部变量b
    print(a) # 局部变量
    print(b) # 全局变量b在函数内可以访问

func()
# print(a) # 报错，局部变量a在函数外不能访问
print(b) # 全局变量b在函数外可以访问

# global 关键字
# global 关键字用于在函数内修改全局变量

def func():
    global b
    b = 40
    print(b) # 40
func()
print(f"b = {b}") # 40