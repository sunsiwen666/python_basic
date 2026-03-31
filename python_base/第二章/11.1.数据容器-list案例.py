# 将用户输入的10个数字，存储到一个列表中，并将列表中的数字排序，返回最大值和最小值和平均值

# sList = []

# len() 列表长度 sum() 列表元素总和 max() 最大值 min() 最小值
# while len(sList) < 10:
#     num = int(input("请输入一个数字："))
#     sList.append(num)

# sList.sort(reverse=True) # 排序 默认升序 reverse=True 降序
# print("排序后的列表：", sList)

# print("最大值：", max(sList))
# print("最小值：", min(sList))
# print("平均值：", sum(sList) / len(sList))


# 案例： 去重
num_list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

num_list2 = [10, 20, 30, 40, 50, 6, 7, 8, 9, 10, 11, 21, 31, 41, 51, 61, 71, 81, 91, 10]

# num_list3 = list[int](set[int](num_list1 + num_list2)) # set() 去重
# print(num_list3)


# 合并列表
# @方式1 num_list3 = num_list1 + num_list2
print(num_list1 + num_list2)
# 解包 *num_list2
# 组包 [*num_list1 , *num_list2]
print([*num_list1, *num_list2])

# 方式2
for num in num_list2:
    if num not in num_list1:  # 判断num是否在num_list1中
        num_list1.append(num)

print(num_list1)

# 案例3 生成 1 - 20的平方列表

# 方式1
# num_list = []
# for num in range(1, 21):
#     print(num)
#     num_list.append(num ** 2)
# print(num_list)

# 方式2 列表推导式 语法：[要插入列表的数据 for 迭代变量 in 可迭代对象]
num_list1 = [i ** 2 for i in range(1, 21)]
print(num_list1)

# 案例4 从一个数字列表中提取所有的偶数，并计算平方，组成一个新的列表
# 语法：[要插入列表的数据 for 迭代变量 in 可迭代对象 if 条件]
num_list2 = [i ** 2 for i in num_list1 if i % 2 == 0]
print(num_list2)

