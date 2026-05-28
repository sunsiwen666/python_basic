# 类：描述的是一组具有相同属性和方法的对象

# 对象：类的实例 ，对象是类的具体实现

# 类的命名规范：首字母大写，其他单词首字母大写，单词之间用空格隔开
# 例如：Car、Circle、Rectangle、CarType
# 变量的命名规范：首字母小写，其他单词首字母小写，单词之间用下划线隔开
# 例如：radius、area、perimeter、car_type


class Car:
    pass


class CarTwo:
    """
    汽车类，用于描述汽车的基本信息

    Attributes:
        name: 汽车名称
        color: 汽车颜色
        brand: 汽车品牌
        price: 汽车价格
    """

    def __init__(self, c_name: str, c_color: str, c_brand: str, c_price: float):
        """
        初始化方法
        :param c_name: 汽车名称
        :param c_color: 汽车颜色
        :param c_brand: 汽车品牌
        :param c_price: 汽车价格
        """
        self.name = c_name
        self.color = c_color
        self.brand = c_brand
        self.price = c_price
        self.running()
        print("初始化方法被调用")

    # 方法 ：对象的方法，用于对象的属性进行操作
    # 方法的定义：def 方法名(self,参数列表)
    # self 表示对象本身，用于访问对象的属性和方法，是第一个参数，标识当前所创建出来的实例对象
    def running(self):
        print(f"{self.name}在跑")

    def total_cost(self, discount: float, rate: float):
        """
        计算汽车的总成本，包括折扣和税率
        :param discount: 折扣
        :param rate: 税率
        """
        return round(self.price * discount * (1 + rate), 2)

    # 魔法方法 
    # 魔法方法不是自己调用，而是系统自动调用，用于实现对象的特殊功能

    # 字符串表示方法
    def __str__(self):
        return f"{self.name}({self.color},{self.brand},{self.price})"
    # 相等方法 用于比较两个对象是否相等
    # 默认实现是根据对象的内存地址进行比较
    def __eq__(self, other):
        return self.price == other.price

    # 大于方法 用于比较两个对象是否大于
    def __gt__(self, other):
        return self.price > other.price
    # 小于方法 用于比较两个对象是否小于
    def __lt__(self, other):
        return self.price < other.price
    # 大于等于方法 用于比较两个对象是否大于等于
    def __ge__(self, other):
        return self.price >= other.price
    # 小于等于方法 用于比较两个对象是否小于等于
    def __le__(self, other):
        return self.price <= other.price

# 创建对象
# 创建对象语法：对象名 = 类名() 不需要new关键字
# c1 = Car()

# 动态为对象添加属性
# 不推荐动态为对象添加属性，因为对象的属性是不固定的，可以随时添加或删除
# c1.name = "奔驰"
# print(c1.name)

# c1.color = "红色"
# print(c1.color)

# c1.brand = "BMW"

# c1.price = 1000000
# print(c1.price)
# print(c1)
# print(c1.__dict__)


# c2 = CarTwo("奔驰", "红色", "BMW", 1000000)
# print(c2.__dict__)
# print(f"提车费用为{c2.total_cost(0.8, 0.1)}")

# c3 = CarTwo("宝马", "黑色", "BM", 1400000)
# print(c3.__dict__)

# print(c2 == c3)
# print(c2 > c3)
# print(c2 < c3)
# print(c2 >= c3)
# print(c2 <= c3)
# print(c2)