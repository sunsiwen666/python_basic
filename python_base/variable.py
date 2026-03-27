# 变量的定义

# 字面量类型在代码中直接写死，不需要定义变量，直接使用即可

# 数字类型
# 整数类型
print(10)
# 浮点数类型
print(10.56)
# 复杂数类型
cum = 10 + 4
print(str(cum) + "位整数")

# 字符串类型
print("hello")

# 布尔值
print(True)
print(False)

# 空置类型 NoneType 表示无值或空置 None
print(None)

# 布尔类型本质上也是整数类型 True 表示 1 False 表示 0
print(True + 1)

# 变量的定义

# python是动态类型语言，变量的类型是根据赋值的值来确定的
a = 10
a = False
print(a)

# 案例

# base = 20.7  # 基础播放量
# incr = 50  # 每个月的新增播放量
# print("未来第一个月的播放量：", base + incr)
# print("未来第二个月的播放量：", base + incr * 2)

# 生成多个变量的案例
base, incr = 20.7, 50
print("未来第一个月的播放量：", base + incr)
print("未来第二个月的播放量：", base + incr * 2)

# 标识符
# 不能以数字开头 ， 除了_ 不能包含其他字符， 不能使用关键字 如 True,False, None,and ,or，if等
# 严格区分大小写 Age , age 是两个不同的变量

# 命名规范
# 1.见名知意 如：name , age , sex
# 2.驼峰命名法 : 如：userName , userAge , userSex
# 3.下划线命名法: 如：user_name , user_age , user_sex (官方推荐) 英文字母全小写，单词之间使用下划线连接


print("test,----------------------")

a = 10
b = 20

a = b
b = a
print(a)
print(b)


print('变量案例 ： ---------------------------')

# a,b 两个值的变量交换

a = 10 
b = 20 
c = a 
a = b
b = c
print(a , b)

