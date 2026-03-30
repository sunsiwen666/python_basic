# if 语句
# a = int(input("请输入一个整数："))

# if a > 5:
#     print("a 大于 5")
# elif a == 5:
#     print("a 等于 5")
# else:
#     print("a 小于 5")

print("--------------------")


"""
    这是一个多行注释
    案例： 输入三个数值，如果两个边相等是等腰三角形，
    如果三个边相等是正边三角形，如果两个边的平方是第三边的平方，那么这个三角形是直角三角形
"""

JA = int(input("请输入第一个边："))
JB = int(input("请输入第二个边："))
JC = int(input("请输入第三个边："))

# if JA == JB == JC:
#     print("这是一个正边三角形")
# elif JA == JB or JA == JC or JB == JC:
#     print("这是一个等腰三角形")
# elif JA**2 + JB**2 == JC**2 or JA**2 + JC**2 == JB**2 or JB**2 + JC**2 == JA**2:
#     print("这是一个直角三角形")
# else:
#     print("这是一个普通三角形")


if JA + JB > JC and JA + JC > JB and JB + JC > JA:
    # pass # 空语句，占位符
    if JA == JB == JC:
        print("这是一个正边三角形")
    elif JA == JB or JA == JC or JB == JC:
        print("这是一个等腰三角形")
    elif JA**2 + JB**2 == JC**2 or JA**2 + JC**2 == JB**2 or JB**2 + JC**2 == JA**2:
        print("这是一个直角三角形")
    else:
        print("这是一个普通三角形")
else:
    print("这不是一个三角形")
