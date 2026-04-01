# 根据提供的学生成绩单，完成如下需求
# 1，计算每个学生的总分、平均分、然后一并输出出来
# 2. 统计各科成绩的最低分，最高分，平均分
# 3. 查找成绩优秀（平均份大于90）的学生，并输出

# 学号  姓名  语文  数学  英语
# 1001  张三  80  90  85
# 1002  李四  90  85  95
# 1003  王五  85  90  90
# 1004  赵六  90  85  95
# 1005  王二  80  90  85
# 1006  王三  85  90  95
# 1007  王四  80  90  85

students = (
    [1001, "张三", 80, 90, 85],
    [1002, "李四", 90, 85, 95],
    [1003, "王五", 85, 90, 90],
    [1004, "赵六", 90, 85, 95],
    [1005, "王二", 80, 90, 85],
    [1006, "王三", 85, 90, 95],
    [1007, "王四", 80, 90, 85],
)
print("学号 \t 姓名 \t  语文 \t  数学 \t  英语 \t 总分\t 平均分")
# 计算每个学生的平均分,总分
chinese_scores = [s[2] for s in students]
math_scores = [s[3] for s in students]
english_scores = [s[4] for s in students]
great_students = []

# 方式一、使用for循环遍历每个学生
# for student in students:
#     total = 0
#     avg = 0
#     for i in student[2:]:
#         total += int(i)
#     # 保留小数位
#     avg = total / len(student[2:])
#     if avg >= 90:
#         great_students.append(student[1])
#     # .1f 保留1位小数
#     print(
#         f"{student[0]} \t  {student[1]} \t  {student[2]} \t  {student[3]} \t  {student[4]}  \t {total}  \t{avg:.1f}"
#     )

# 方式二
for id,name,chinese,math,english in students:
    total = chinese + math + english
    avg = total / 3
    if avg >= 90:
        great_students.append(name)
    print(
        f"{id} \t  {name} \t  {chinese} \t  {math} \t  {english}  \t {total}  \t{avg:.1f}"
    )
else:
    print(f"语文最高分：{max(chinese_scores)} 最低分：{min(chinese_scores)} 平均分：{sum(chinese_scores) / len(chinese_scores):.1f}")
    print(f"数学最高分：{max(math_scores)} 最低分：{min(math_scores)} 平均分：{sum(math_scores) / len(math_scores):.1f}")
    print(f"英语最高分：{max(english_scores)} 最低分：{min(english_scores)} 平均分：{sum(english_scores) / len(english_scores):.1f}")
    print(f"成绩优秀的学生：{','.join(great_students)}")
