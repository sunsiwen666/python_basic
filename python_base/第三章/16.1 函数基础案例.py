# 1. 定义一个函数：传入的底和高 计算三角形的面积
def triangle_area(b, h):
    """
    计算三角形面积
    :param b: 三角形的底
    :param h: 三角形的高
    :return: 三角形的面积
    """
    return b * h / 2


print(triangle_area(5, 10))

# 2. 定义一个函数：计算传入的字符串中元音字母的个数
def count_vowels(str):
    """
    计算传入的字符串中元音字母的个数
    :param str: 传入的字符串
    :return: 元音字母的个数
    """
    vowels = 'aeiouAEIOU'
    count = 0
    for s in str:
        if s in vowels:
            count+=1
    return count

str = input("请输入一个字符串：")
print(count_vowels(str))


# 3.定义一个函数：计算传入的班级学员高考成绩列表中成绩最高份，最低分，平均分（保留一位小数）
def calculate_scores(scores):
    """
    计算传入的班级学员高考成绩列表中成绩最高份，最低分，平均分（保留一位小数）
    :param scores: ��级学员高考成绩列表
    :return: 最高分,最低分,平均分（保留一位小数）
    """
    max_score = max(scores)
    min_score = min(scores)
    avg_score = round(sum(scores) / len(scores), 1)
    return max_score, min_score, avg_score
print(calculate_scores([80, 90, 75, 95, 88]))
