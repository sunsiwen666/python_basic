# 计算传入数字的阶乘

# 递归
'''
    递归函数：
        1. 递归函数必须有一个出口
        2. 递归函数必须调用自己
        3. 递归函数必须有一个返回值
'''
num = int(input("请输入一个数字："))

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(num))

