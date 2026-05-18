# ----------------------------------- 函数传参方式 -----------------------------------
"""
函数传参方式有两种：
1. 位置传参
2. 关键字传参
"""


# ----------------------------------- 1. 位置传参 -----------------------------------
def funcA(a, b):
    print(a, b)


# funcA(10, 20)  # 10 20


# ----------------------------------- 2. 关键字传参 -----------------------------------
def funcB(a, b):
    print(a, b)

# funcB(b=20, a=10)  # 10 20


# ----------------------------------- 3. 位置传参和关键字传参可以同时使用 -----------------------------------
def funcC(a, b, c):
    print(a, b, c)


# funcC(10, b=20, c=30)  # 10 20 30


# ----------------------------------- 4. 默认参数 -----------------------------------
"""
    默认参数需要放在 正常参数的后面
"""


def funcD(c, d, a=10, b=20):
    print(a, b)


# funcD(30, 20)  # 10 20

# funcD(30, 20,  b=40)  # 10 40


# ----------------------------------- 不定长参数 / 可变参数 -----------------------------------

# args - 不定长参数
def bu_ding_chang_func(a,b,*args):
    print("不固定参数：")
    print(a,b)
    print(args) # 类型元组
bu_ding_chang_func(10,20,30,40,50)

# 不定长参数 - 关键字参数
def calc_data(*args, **kwargs):
    '''
        计算数据 返回最大值，最小值，平均值
        :param args: 不定长参数
        :param kwargs: 关键字参数
            round: 保留小数位数
            print: 是否打印结果，默认不打印
        :return: 最大值，最小值，平均值
    '''
    min_data = min(args)
    max_data = max(args)
    avg_data = sum(args) / len(args)
    if kwargs.get('print', False): 
        # 嵌套格式化表达式
        print(f"最大值：{max_data:.{kwargs.get('round', 2)}f}")
        print(f"最小值：{min_data:.{kwargs.get('round', 2)}f}")
        print(f"平均值：{avg_data:.{kwargs.get('round', 2)}f}")

calc_data(10,20,30,40,50, round=1, print=True)