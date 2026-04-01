# 集合

'''
    集合(set)是一种无序的、重复元素不能存在的数据类型,可以修改集合中的元素。
'''

# 定义集合
s1 = {"C","D","X","T","O","U"}
s2 = set()

print(s1)
print(s2)

# 注意： s3 = {} 定义出来的是字典，所以空set不能使用{}定义
# 注意： set() 是无序的所以不支持索引和切片操作

# 常用方法
# add() 方法：添加元素
s1.add("Y")
print(s1)

# remove() 方法：删除元素
s1.remove("X")
print(s1)

# clear() 方法：清空集合
s1.clear()
print(s1)

# update() 方法：更新集合
s1.update(["A","B","C"])
print(s1)

# union() 方法：并集
s3 = s1.union(s2)
print(s3)

# intersection() 方法：交集
s4 = s1.intersection(s2)
print(s4)

# difference() 方法：差集  只在s1中，不在s2中的元素
s5 = s1.difference(s2)
print(s5)

# symmetric_difference() 方法：对称差集
s6 = s1.symmetric_difference(s2)
print(s6)

# subset() 方法：判断是否为子集
print(s1.issubset(s3))

# superset() 方法：判断是否为超集
print(s1.issuperset(s3))

# disjoint() 方法：判断是否为不相交集
print(s1.isdisjoint(s3))

# copy() 方法：复制集合
s7 = s1.copy()
print(s7)

# pop() 方法：随机删除一个元素
print(s1.pop())
print(s1)

# discard() 方法：删除元素 和 remove() 方法的区别是，discard() 方法不会报错
s1.discard("Y")
print(s1)

