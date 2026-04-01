# 案例 根据提供的班级学生选课情况，完成如下操作
# 1.找出同时选修法语和艺术的学生
# 2.找出同时选修了所有四门课程的学生
# 3.找出选秀了足球，但是没有选秀篮球的学生
# 4.统计每一个学生选修的课程数量
# 集合运算符：& 交集 - 差集 | 并集 ^ 对称差集

# 足球学生名单
football_set = {
    "王林",
    "曾牛",
    "徐立国",
    "遁天",
    "天运子",
    "韩立",
    "厉飞雨",
    "乌丑",
    "紫灵",
}

# 选秀篮球的学生名单
basketball_set = {
    "张铁",
    "墨居仁",
    "王林",
    "姜老道",
    "曾牛",
    "王婵",
    "韩立",
    "天运子",
    "李化元",
    "厉飞雨",
    "云露",
}

# 选修法语的学生名单
french_set = {
    "许木",
    "王卓",
    "十三",
    "虎咆",
    "姜老道",
    "天运子",
    "红蝶",
    "厉飞雨",
    "韩立",
    "曾牛",
}

# 选修艺术的学生名单
art_set = {"遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}
# 所有学生名单
# 方式一：union() 方法：并集
# all_set = football_set.union(basketball_set, french_set, art_set)
# print(f"所有学生名单：{all_set}")
# 方式二：| 并集运算符
all_set = football_set | basketball_set | french_set | art_set
print(f"所有学生名单：{all_set}")

# 同时选修了法语和艺术的学生
# 方式一：使用交集方法
# fa_set = french_set.intersection(art_set)
# print(fa_set)
# 方式二、& 交集运算符
fa_set = french_set & art_set
print(f"同时选修了法语和艺术的学生：{fa_set}")

# 同时选修了足球和篮球的学生
bf_set = basketball_set.intersection(football_set)
print(f"同时选修了足球和篮球的学生：{bf_set}")

# 同时选修了所有四门课程的学生
all_in_set = fa_set.intersection(bf_set)
print(f"同时选修了所有四门课程的学生：{all_in_set}")

# 选秀了足球，但是没有选秀篮球的学生
# 方式一、使用差集方法
notBasketball_set = football_set.difference(basketball_set)
print(f"选秀了足球，但是没有选秀篮球的学生：{notBasketball_set}")
# 方式二、- 差集运算符
notBasketball_set = football_set - basketball_set
print(f"选秀了足球，但是没有选秀篮球的学生：{notBasketball_set}")
# 方式三、symmetric_difference() 方法：对称差集 #取出所有不在两个集合交集中的元素
notBasketball_set = (
    football_set.symmetric_difference(basketball_set)
).difference(basketball_set)
print(f"选秀了足球，但是没有选秀篮球的学生：{notBasketball_set}")
# 方式四、集合推导式
notBasketball_set = {
    student for student in football_set if student not in basketball_set
}
print(f"选秀了足球，但是没有选秀篮球的学生：{notBasketball_set}")

# 统计每一个学生选修的课程数量
# 方式一、
# for student in all_set:
#     count = 0
#     if student in football_set:
#         count += 1
#     if student in basketball_set:
#         count += 1
#     if student in french_set:
#         count += 1
#     if student in art_set:
#         count += 1
#     print(f"{student}\t选修的课程数量：{count}")

# 方式二、
all_list = [*football_set, *basketball_set, *french_set, *art_set]

for s in all_set:
    print(f"{s}\t选修的课程数量：{all_list.count(s)}")
