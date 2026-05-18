# 命名函数
'''
    匿名函数使用场景
    1. 一次调用的函数
    2. 作为参数传递的函数
'''
# def add(a, b):
#     return a + b

# 匿名函数
# lambda 参数列表: 表达式
# 因为lambda是表达式 所以不能换行
# lambda 回自动return 表达式的结果
# lambda a, b: a + b
# 调用匿名函数
add = lambda a, b: a + b
print(add(10, 20))  # 30

out_line = lambda : print("-----------------")
out_line()

data_list = ["C++", "Python", "Java","JavaScript","Go","PHP","Rust","C"]

print(data_list)

data_list.sort()
print(data_list)

# 根据元素字符格数排序 reverse=True 降序
data_list.sort(key = lambda item: len(item),reverse=True)
print(data_list)
