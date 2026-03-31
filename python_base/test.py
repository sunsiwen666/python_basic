# 案例3 生成 1 - 20的平方列表

# 方式1
# num_list = []
# for num in range(1, 21):
#     print(num)
#     num_list.append(num ** 2)
# print(num_list)

# 方式2 列表推导式
num_list1 = [i ** 2 for i in range(1, 21)]
print(num_list1)

# 案例4 从一个数字列表中提取所有的偶数，并计算平方，组成一个新的列表
num_list2 = [i ** 2 for i in num_list1 if i % 2 == 0]
print(num_list2)
