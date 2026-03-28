# str 字符串类型

s1 = "hello"

s2 = "hello"

# 多行字符串
s3 = """
    hello
    world
"""
print(s3)

# 转义字符
s4 = "It's a good day"
print(s4)

# \" 双引号
# \' 单引号
# \\ 反斜杠
# \n 换行
# \t 制表符

s5 = "\thello\n\tworld"
print(s5)


# 字符串拼接
s6 = "人生苦短，从头来过"
print(s6)

s7 = s1 + s6
print(s7)


# 案例 str() 函数可以将任何数据类型转换为字符串  + ： 拼接字符串

name = "孙思文"
age = 18
work = "软件工程师"
like = "python、JaveScript"
message = (
    "大家好，我是" + name + ",今年" + str(age) + "岁，是一名" + work + "，我喜欢" + like
)
print(message)


# %s 字符串占位符
# %d 整数占位符
# %f 浮点数占位符
# %c 字符占位符
# %% 百分号占位符


message = "大家好，我是%s,今年%d岁，是一名%s，我喜欢%s" % (name, age, work, like)
print(message)


# f字符串 (主流推荐)
message = f"大家好，我是{name},今年{age}岁，是一名{work},我喜欢{like}"
print(message)