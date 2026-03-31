# 案例
"""
1.正确的用户名和密码： admin/666888 、 zhangsan/123456、 taoge/888666
2.输入正确的用户名和密码进行登录,直到登录成功，程序结束；如果登录失败，则继续输入用户名和密码进行登录
3.输入的用户名和密码不能为空
4.登录成功 输出“登录成功，进入b站首页”
5.登录失败 输入”登录失败，请重新登录！“

break 语句： 退出当前循环
continue 语句： 跳过当前循环，继续下一次循环
"""

# while True:
#     username = input("请输入用户名：")
#     password = input("请输入密码：")
#     match username:
#         case "" | None if username == "" or password == "":
#             print("用户名或密码不能为空，请重新输入")
#             continue
#         case "admin" if username == "admin" and password == "666888":
#             print("登录成功，进入b站首页")
#             break
#         case "zhangsan" if username == "zhangsan" and password == "123456":
#             print("登录成功，进入b站首页")
#             break
#         case "taoge" if username == "taoge" and password == "888666":
#             print("登录成功，进入b站首页")
#             break
#         case _:
#             print("登录失败，请重新登录！")


# 案例2
"""
   1. 系统随机生成一个随机数
   2. 用户输入一个数字，判断输入的数字是否等于随机数
   3. 系统提示猜大了 还是 猜小了
   4. 用户可以继续输入数字，直到猜对为止
"""

# import random  # 生成随机数
# random_number = random.randint(1, 101)

# while True:
#     guess = int(input("请输入你猜的数字："))
#     if guess == random_number:
#         print("恭喜你猜对了！")
#         break
#     elif guess > random_number:
#         print("你猜的数字太大了")
#     else:
#         print("你猜的数字太小了")

# print(f"随机生成的数字是：{random_number}")
