# 介绍字符串 字符串是一种有序的字符序列 可以用引号或双引号
# 特点：不可变，字符串中的字符不能被修改，字符串的拼接和截取会产生新的字符串
#  定义字符串
str1 = "hello world"
#str1[0] = "H" # 报错，字符串不可变
print(str1) # 输出字符串

# 索引
print(str1[0]) # 输出字符串的第一个字符
print(str1[-1]) # 输出字符串的最后一个字符

# 切片
# 切片 缩写 [开始:结束:步长]  开始索引不包含（不写默认0），结束索引包含（不写默认-1），步长默认为1
print(str1[0:5]) # 输出字符串的第一个字符到第五个字符
print(str1[:5]) # 输出字符串的第一个字符到第五个字符，步长为1

print(str1[4::-1]) # 输出字符串的第一个字符到第五个字符，步长为-1，即反向输出,需要将开始和结束索引反向写

# 遍历字符串
# for i in str1:
#     print(i)



# 常用方法
# len()  返回字符串的长度
print(len(str1)) # 输出字符串的长度

# find()  返回子字符串在字符串中的第一个索引，如果不存在则返回-1
print(str1.find("l")) # 输出子字符串l在字符串中的第一个索引

# count()  返回子字符串在字符串中出现的次数
print(str1.count("l")) # 输出子字符串l在字符串中出现的次数

# replace()  替换字符串中的子字符串
print(str1.replace("l", "L")) # 输出字符串中的l替换为L
print

# split()  将字符串按指定的分隔符进行分割，返回一个列表
print(str1.split("l")) # 输出字符串中的l分割后的列表
print

# join()  将列表中的元素用指定的分隔符连接起来，返回一个新的字符串
print("".join(["hello", "world"])) # 输出hello world
print

# upper()  将字符串中的所有字符转换为大写
print(str1.upper()) # 输出HELLO WORLD
print

# lower()  将字符串中的所有字符转换为小写
print(str1.lower()) # 输出hello world
print

# title()  将字符串中的每个单词的第一个字符转换为大写，其他字符转换为小写
print(str1.title()) # 输出Hello World
print

# strip()  移除字符串首尾的空格
print(str1.strip()) # 输出hello world
print

# lstrip()  移除字符串左侧的空格
print(str1.lstrip()) # 输出hello world
print

# rstrip()  移除字符串右侧的空格
print(str1.rstrip()) # 输出hello world
print

#.startswith()  判断字符串是否以指定的子字符串开头，返回布尔值
print(str1.startswith("l")) # 输出字符串是否以l开头
print


# 案例
