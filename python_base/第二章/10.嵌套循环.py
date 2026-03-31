# 嵌套循环
"""
    嵌套循环： 一个循环中再嵌套一个循环
    语法：
        for 变量 in 序列：
            代码块
"""

# 案例 打印 5层每层10个*
# m = int(input("请输入层数："))
# n = int(input("请输入每层个数："))

# for i in range(m):
#     for j in range(n):
#         if j == n-1:
#             print('*', end="\n")
#         else:
#             print('*', end=" ") # end

# print("循环结束")

# for i in range(m):
#     for j in range(n):
#         print('*', end=" ") # end
#     print()

# print("循环结束")


# 案例 打印99乘法表

# for i in range(1, 10):
#     for j in range(1, i + 1):
#        print(f"{j} x {i} = {j * i}" , end = "\t")
#     print()