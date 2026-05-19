"""
类型注解是python中的一种语法特性，用于明确的标识变量，函数参数和返回值的数据类型，从而使代码更清晰，更安全，更便于维护

python 包含默认类型推断功能

python 是动态类型语言，变量的类型可以在运行时改变，而不需要在编译时指定 所以类型注解只提供类型提示，不提供类型检查
"""

a: int = 100
b: float = 100.0
c: str = "hello类型注解"
d: bool = True
e: None = None

name: list[str] = ["张三", "李四", "王五"]
options: dict[str, int] = {"a": 1, "b": 2, "c": 3}
phone: set[int] = {13800000000, 13900000000, 13700000000}
person: tuple[str, int] = ("张三", 18)


name.append("赵六")
print(name)


# --------------------------- 函数的类型注解 ---------------------------
def add(a: int, b: int) -> int:
    return a + b
print(add(1, 2))