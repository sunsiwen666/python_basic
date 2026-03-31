# match 模式匹配 python 3.10 以上版本
'''
    match: 基于某个变量的多个固定值进行分支判断时，可以使用match模式匹配
    if: 条件判断设计复杂的逻辑判定、范围比较及组合条件时，可以使用if语句进行判断
'''

# 工作日安排
day = input("请输入星期几：")
# if day == "1":
#     print("今天是星期一，是工作会议日")
# elif day == "2":
#     print("今天是星期二，是学习培训日")
# elif day == "3":
#     print("今天是星期三，是项目开发日")
# elif day == "4":
#     print("今天是星期四，是代码审查日")
# elif day == "5":
#     print("今天是星期五，是总结规划日")
# elif day == "6" or day == "7":
#     print("今天是星期六，是休息日")
# else:
#     print("输入错误")

match day:
    case "1":
        print("今天是星期一，是工作会议日")
    case "2":
        print("今天是星期二，是学习培训日")
    case "3":
        print("今天是星期三，是项目开发日")
    case "4":
        print("今天是星期四，是代码审查日")
    case "5":
        print("今天是星期五，是总结规划日")
    case "6" | "7":  # | 标识或关系
        print("今天是周末，是休息日")
    case _:  # _ 表示任意值
        print("输入错误")


# 案例 实现一个简易的四则运算

num1 = int(input("请输入第一个数字："))
num2 = int(input("请输入第二个数字："))
oper = input("请输入运算符：")

match oper:
    case "+":
        print(f"{num1} + {num2} = {num1 + num2}")
    case "-":
        print(f"{num1} - {num2} = {num1 - num2}")
    case "*":
        print(f"{num1} * {num2} = {num1 * num2}")
    # case "/":
    #     if num2 == 0 or num1 == 0:
    #         print("输入错误")
    #     elif num1 == 5 and num2 == 5:
    #         print("输入错误")
    #     else:
    #         print(f"{num1} / {num2} = {num1 / num2}")
    case "/" if num2 != 0:
        print(f"{num1} / {num2} = {num1 / num2}")
    case _:
        print("输入错误")
