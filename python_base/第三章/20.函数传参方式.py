# 函数传参方式
'''
函数传参方式有两种：
1. 位置传参
2. 关键字传参
'''

# 1. 位置传参
def funcA(a, b):
    print(a, b)
funcA(10, 20) # 10 20

# 2. 关键字传参
def funcB(a, b):
    print(a, b)
funcB(b=20, a=10) # 10 20

# 3. 位置传参和关键字传参可以同时使用
def funcC(a, b, c):
    print(a, b, c)
funcC(10, b=20, c=30) # 10 20 30