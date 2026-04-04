# 字典
'''
    字典特点·无序、不可重复、可变，可以存储任意类型的数据
    字典的键不能为可变类型（如：列表、字典、集合组），值可以是任意类型
    字典的key 不能重复，如果重复会覆盖之前的值
'''

# 定义字典
dict1 = {"王林": 670, "韩立": 500}
print(dict1)
print(type(dict1))

# 定义空字典
dict2 = {} # 或 dict2 = dict()
print(dict2)

# 访问
print(dict1["王林"])
print(dict1["韩立"])

# 修改
dict1["王林"] = 900
print(dict1)


# 常用操作
# len() 获取字典元素个数
print(len(dict1))

# in 检查键是否存在
print("王林" in dict1)
print("王二" in dict1)

# get() 获取指定键的值 如果键不存在会返回None
print(dict1.get("王林"))
print(dict1.get("王二"))

# pop() 删除指定键值对
# dict1.pop("王林")
# print(dict1)

# clear() 清空字典
# dict1.clear()
# print(dict1)

# 添加键值对
dict1["王二"] = 800
print(dict1)

# 删除指定键值对
del dict1["王二"]
print(dict1)

# dict1.pop("王林")
# print(dict1)

# 查询
print(dict1.keys()) # 返回字典的所有键
print(dict1.values()) # 返回字典的所有值
print(dict1.items()) # 返回字典的所有键值对
print(dict1["韩立"]) # 返回指定键的值
print(dict1.get("韩立")) # 返回指定键的值

# 遍历字典
# 遍历键
for key in dict1.keys():
    print(key)
# 遍历值
for value in dict1.values():
    print(value)
# 遍历键值对
for item in dict1.items():
    print(item)

for key, value in dict1.items():
    print(key, value)
