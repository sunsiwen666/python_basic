# 输入输出
# input() 函数可以获取用户输入的内容
# print() 函数可以输出内容


# input函数执行时 会终端后续代码的执行，直到用户输入内容后，才会继续执行

# name = input("请输入您的姓名：")
# age = int(input("请输入您的年龄："))
# print(f"您的姓名是：{name},您的年龄是：{age}")

# key = "123456"
# print(key)


# str() 函数可以将任何数据类型转换为字符串
# int() 函数可以将字符串转换为整数
# float() 函数可以将字符串转换为浮点数
# bool() 函数可以将字符串转换为布尔值

# 案例
total = 10000
password = input("请输入密码：")
money = input("请输入您取出的金额：")
count = total - float(money)

print(f"您的余额为：{count}")
