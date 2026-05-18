# 普通参数 ：数字、字符串、元组、列表、字典、集合等

# 函数参数
def callback(a,b):
    print(a+b)

def func(a,b,callback):
    callback(a,b)

func(10,20,callback)
# 30