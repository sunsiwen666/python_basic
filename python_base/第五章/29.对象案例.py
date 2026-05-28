# 对象案例
"""
采用面向对象的编程思想，完成教务管理系统的开发。教务管理系统可以管理在校学生的成绩信息，通过控制台菜单与用户交互，具体的功能如下：
    1. 添加学生成绩: 根据输入的学生姓名、语文成绩、数学成绩、英语成绩，记录在系统中
    2. 修改学生成绩: 根据输入学生的姓名，修改对应的学生成绩
    3. 删除学生成绩: 根据输入学生的姓名，删除对应的学生成绩
    4. 查询指定学生成绩：根据输入学生的姓名，查询对应的学生成绩，包括语文成绩、数学成绩、英语成绩、总成绩、平均成绩
    5. 展示全部学生成绩：展示系统中所有学生的姓名、语文成绩、数学成绩、英语成绩、总成绩、平均成绩
"""


# 学生类
class Student:
    """
    学生类
    :param name: 学生姓名
    :param math: 数学成绩
    :param english: 英语成绩
    :param chinese: 语文成绩
    """

    total: float = 0
    average: float = 0

    def __init__(self, name: str, math: int, english: int, chinese: int):
        self.name = name
        self.math = math
        self.english = english
        self.chinese = chinese
        self.total = math + english + chinese
        self.average = round(self.total / 3, 2)

    # 获取总成绩
    def get_total(self):
        return self.total

    # 获取平均成绩
    def get_average(self):
        return self.average

    # 修改学生成绩
    def update_score(self, math: int = None, english: int = None, chinese: int = None):
        if math is not None:
            self.math = math
        if english is not None:
            self.english = english
        if chinese is not None:
            self.chinese = chinese
        self.total = self.math + self.english + self.chinese
        self.average = round(self.total / 3, 2)

    def __str__(self):
        return f"姓名：{self.name}| 数学成绩：{self.math} | 英语成绩：{self.english} | 语文成绩：{self.chinese} | 总成绩：{self.total} | 平均成绩：{self.average}"


# 教务系统
class EduManager:
    """
    教务系统类
    """

    system_version = "1.0"
    system_name = "教务管理系统"

    def __init__(self):
        self.student_list = []  # 列表，用于存储所有学生对象
        print("系统初始化完成")

    # 添加学生
    def add_student(self):
        name = input("请输入学生姓名：")
        if name in [s.name for s in self.student_list]:
            print("该姓名已存在,添加失败")
            return
        math = int(input("请输入学生数学成绩："))
        chinese = int(input("请输入学生语文成绩："))
        english = int(input("请输入学生英语成绩："))
        if 0 < math <= 100 and 0 < chinese <= 100 and 0 < english <= 100:
            self.student_list.append(Student(name, math, english, chinese))
            print(f"{name}已添加到系统中")
        else:
            print("成绩输入有误,添加失败")

    #  修改学生成绩
    def update_student(self):
        name = input("请输入要修改的学生姓名：")
        if name not in [s.name for s in self.student_list]:
            print("该姓名不存在,修改失败")
            return
        math = int(input("请输入要修改的数学成绩："))
        chinese = int(input("请输入要修改的语文成绩："))
        english = int(input("请输入要修改的英语成绩："))
        if 0 < math <= 100 and 0 < chinese <= 100 and 0 < english <= 100:
            for s in self.student_list:
                if s.name == name:
                    s.update_score(math, english, chinese)
                    print(f"{name}已修改")
                    return
        print(f"{name}不存在,修改失败")

    # 删除学生成绩
    def delete_student(self):
        name = input("请输入要删除的学生姓名：")
        if name not in [s.name for s in self.student_list]:
            print("该姓名不存在,删除失败")
            return
        for s in self.student_list:
            if s.name == name:
                self.student_list.remove(s)
                print(f"{name}已删除")
                return
        print(f"{name}不存在,删除失败")

    # 查询学生成绩
    def query_student(self):
        name = input("请输入要查询的学生姓名：")
        if name not in [s.name for s in self.student_list]:
            print("该姓名不存在,查询失败")
            return
        for s in self.student_list:
            if s.name == name:
                print(s)
                return
        print(f"{name}不存在,查询失败")

    # 展示全部学生成绩
    def show_all_students(self):
        if not self.student_list:
            print("系统中没有学生")
            return
        print("全部学生成绩：")
        for s in self.student_list:
            print(s)

    # 运行系统
    def run(self):
        print(f"欢迎使用{self.system_name}系统版本：{self.system_version}")
        print("1. 添加学生")
        print("2. 修改学生成绩")
        print("3. 删除学生成绩")
        print("4. 查询学生成绩")
        print("5. 展示全部学生成绩")
        print("6. 退出系统")
        while True:
            choice = int(input("请输入您的选择："))
            try:
                match choice:
                    case 1:
                        self.add_student()
                    case 2:
                        self.update_student()
                    case 3:
                        self.delete_student()
                    case 4:
                        self.query_student()
                    case 5:
                        self.show_all_students()
                    case 6:
                        print("谢谢使用")
                        break
                    case _:
                        print("输入有误,重新输入")
            except ValueError:
                print("输入有误,重新输入")
            except Exception:
                print("系统异常,请重新选择")


# 测试
if __name__ == "__main__":
    # # 创建学生对象
    # s1 = Student("张三", 90, 85, 95)
    # print(s1)
    # # 修改学生成绩
    # s1.update_score(95, 90, 92)
    # print(s1)
    # # 展示全部学生成绩
    # print("全部学生成绩：")
    em = EduManager()
    em.run()
