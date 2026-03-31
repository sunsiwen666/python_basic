# 案例1：
# 邮箱格式校验 （包含@和.） 输入正确返回正确，输入错误重启输入

# 方式一
while True:
    email = input("请输入邮箱：")
    if not email.count("@") == 1 or email.count(".") == 0:
        print("邮箱格式错误")
    else:
        print("邮箱格式正确")
        break

# 方式二
while True:
    email = input("请输入邮箱：")
    if "." not in email or not email.count("@") == 1:
        print("邮箱格式错误")
    else:
        print("邮箱格式正确")
        break