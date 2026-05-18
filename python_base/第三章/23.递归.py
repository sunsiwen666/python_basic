# 计算传入数字的阶乘
num = int(input("请输入一个数字："))

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(num))
