# 列表List 序列类型
# list1 = [1,2,3,4,5,6,7,8,9,10]
# print(list1)

"""
列表特点·有序、可重复、可变，可以存储任意类型的数据
"""

# list1[4] = 100 # 正向索引 从0开始
# print(list1)

# list1[-1] = 200 # 反向索引 从-1开始 最后一个元素
# print(list1)

# print(type(list1))


# 删除列表元素
# del list1[4]
# print(list1)

# 遍历列表
# for i in list1:
#     print(i)

sList = ["A", "B", "H", "J", "C", "D", "L", "E"]

# 列表切片 列表截取 list[][start:end:step] start:起始位置 end:结束位置 step:步长/间隔
# print(sList[2:5:2])  # 从索引2开始到索引5（不包括5）
# 简写
# print(sList[:5:])  # 从索引0开始到索引5（不包括5） # [:5]


# 列表常用方法

# append() 添加元素到列表末尾
sList.append("F")
print(sList)

# insert() 插入元素到指定位置
sList.insert(2, "G")
print(sList)

# extend() 添加多个元素到列表末尾
sList.extend(["I", "J", "K"])
print(sList)

# remove() 删除指定元素 删除第一个匹配的元素
sList.remove("J")
print(sList)

# pop() 删除指定索引的元素 有返回值 返回删除的元素
e = sList.pop(2)  # 不传参数默认删除最后一个元素
print(e)

# index() 查找指定元素索引 如果元素不存在会报错 如果有多个匹配的元素 只返回第一个匹配的元素的索引
print(sList.index('C'))

# count() 统计指定元素个数
print(sList.count('C'))

# sort() 排序
sList.sort() # 默认升序 reverse=True 降序
print(sList)

# reverse() 反转
sList.reverse()
print(sList)

# copy() 复制列表
sList2 = sList.copy()
print(sList2)

# clear() 清空列表
sList.clear()
print(sList)
