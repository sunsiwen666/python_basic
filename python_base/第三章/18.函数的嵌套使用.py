# 函数的嵌套使用

'''
    函数调用遵循栈结构，先入后出，后入先出 LIFO
'''

def function_a():
    print('函数a___before')
    function_b()
    print('函数a___after')

def function_b():
    print('函数b___before')
    function_c()
    print('函数b___after')

def function_c():
    print('函数c___before')
    print('函数c___after')

function_a()