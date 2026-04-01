s1 = {100, 50, 60, 64, 5, 6, 7, 8}

s2 = {100, 59, 60, 1, 2, 3, 4}

# s1.add(90)
# print(s1)

# s1.pop()
# print(s1)

# s1.remove(100)
# print(s1)

s1.update({"A","B","C"})
print(s1)

e = s1.intersection(s2) # 交集
print(e)

union1 = s1.union(s2) # 并集
print(union1)

diff = s1.difference(s2) # 差集
print(diff)