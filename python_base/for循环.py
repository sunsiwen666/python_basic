# for 循环：在满足某个条件时，重复执行代码块
# 语法：
#     for 变量 in 序列：
#         代码块
# """

# 遍历字符
message = "hello world"
for char in message:
    print(char)
else:
    print("遍历完成")

'''
    while 循环： 用于在某个条件满足时使用，循环次数未知，只根据条件进行判断
    for 循环： 用于遍历序列中的每个元素，循环次数已知 （关注于遍历每一个元素）
'''

# 案例 1 - 100 奇数之和
sum = 0
num = 1

'''
    range() 函数： 用于生成一个整数序列
    语法：
        range(起始值, 结束值, 步长) 步长：间隔几个数，默认是 1
    用法：
        range(10)： 生成 0 - 9 的整数序列
        range(1, 10)： 生成 1 - 9 的整数序列
        range(1, 10, 2)： 生成 1 - 9 的偶数序列
'''

for i in range(1,101):
    if i % 2 == 1:
        sum += i
else:
    print(sum)

# 案例 100 - 500 之前所有3的倍数之和
sum = 0
for i in range(100,501):
    if i % 3 == 0:
        sum += i
else:
    print(sum)