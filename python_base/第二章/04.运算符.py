# 算数运算符
# a = 10
# b = 20
# c= a + b # 加
# print(f"加法结果为：{c}")
# c = b - a # 减
# print(f"减法结果为：{c}")
# c = a * b # 乘
# print(f"乘法结果为：{c}")
# c = a / b # 除
# print(f"除法结果为：{c}")
# c = a // b # 整除
# print(f"整除结果为：{c}")
# c = a % b # 取余
# print(f"取余结果为：{c}")
# c = a ** 10 # 幂 a 的 10 次方
# print(f"幂结果为：{c}")

# # 运算符优先级 ** -->  * / // % --> +-
# print("0.1 + 10 / 4 ** 2" , 0.1 + 10 / 4 ** 2)


# 精度问题 除法结果为浮点数时，会保留小数位
# x = input("请输入一个数字x：")
# y = input("请输入一个数字y：")
# print(f"{float(x) + float(y)} {float(x) - float(y)}")

# 解决 0.5 - 0.4的 精度问题
# print(f"{0.5 - 0.4}")

# 解决方案1：使用decimal模块
# from decimal import Decimal, getcontext
# 设置精度
# getcontext().prec = 20
# result = Decimal('0.5') - Decimal('0.4')
# print(f"使用decimal模块的结果：{result}")

# 解决方案2：使用fractions模块
# from fractions import Fraction
# result = Fraction('0.5') - Fraction('0.4')
# print(f"使用fractions模块的结果：{result} = {float(result)}")

# 解决方案3：四舍五入
# result = round(0.5 - 0.4, 10)
# print(f"使用四舍五入的结果：{result}")

# 赋值运算符
# 赋值运算符在运算过程中如果计算包含小数，会保留小数位转换为float类型
# num = 10
# num += 1 # 等价于 num = num + 1
# num -= 1 # 等价于 num = num - 1
# num *= 2 # 等价于 num = num * 2
# num /= 2 # 等价于 num = num / 2
# num //= 2 # 等价于 num = num // 2
# num %= 2 # 等价于 num = num % 2
# num **= 2 # 等价于 num = num ** 2


# 比较运算符
# > 大于
# < 小于
# >= 大于等于
# <= 小于等于
# == 等于
# != 不等于
# is 是
# is not 不是
# in 在
# not in 不在

# 案例 判断一个数是否为偶数
# num = int(input("请输入一个数字："))
# print(f"{num}是否为偶数：{num % 2 == 0}")

# 逻辑运算符
# and 逻辑与
# or 逻辑或
# not 逻辑非

a = 10
b = 7
print(f"{a > b and a < 20}")
print(f"{10 <= a < 20}") # 简写
print(f"{a < b or a > b}")
print(f"{not (a > b and a < 20)}")
