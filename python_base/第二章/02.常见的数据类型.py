# 基础数据类型
# int 整数类型
print(10)

# float 浮点数类型
print(10.56)

# str 字符串类型
print("hello")

# bool 布尔类型
print(True)
print(False)

# list 列表类型
print([1, 2, 3, 4, 5])

# tuple 元组类型
print((1, 2, 3, 4, 5))

# set 集合类型
print({1, 2, 3, 4, 5})

# dict 字典类型
print({"a": 1, "b": 2, "c": 3})

# NoneType 空类型
print(None)


# type() 函数可以查看变量的数据类型
a = "hello"
print(type(a))

# isinstance() 函数可以判断一个变量是否是某个类型 参数（变量，类型）
print(isinstance(a, str))
print(isinstance(a, int))