# while 循环
"""
while 循环：在满足某个条件时，重复执行代码块
语法：
    while 条件：
        代码块
"""

intNum = 0
while intNum < 10:
    print(intNum)
    intNum += 1
    if intNum == 5:
        break
else:  # 循环正常结束 ，break中断不会执行
    print("循环结束")


# 案例 计算 1 - 100 之前所有偶数的累加之和
sum = 0
num = 1
while num <= 100:
    if num % 2 == 0: # 获取偶数
        sum += num
    num += 1
else:
    print(sum)
