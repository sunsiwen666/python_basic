"""
对象的属性
实例属性：
    实例属性是对象的属性，是对象的特征，是对象的状态
类属性：
    类属性是类的属性，是类的特征，是类的状态
"""


class Car:
    # 类属性
    tax_rate = 0.1
    color = "红色"

    def __init__(self, c_name: str, c_color: str, c_brand: str, c_price: float):
        # 实例属性
        self.name = c_name
        self.color = c_color
        self.brand = c_brand
        self.price = c_price
        self.price = c_price


car1:Car = Car("奔驰", "蓝色", "BMW", 1000000)
print(car1.tax_rate)
print(car1.color) # 通过实例对象，查看属性时，优先查看实例属性，再查看类属性