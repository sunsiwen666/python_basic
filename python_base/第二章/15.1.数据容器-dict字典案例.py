# 案例：

menu = """
########## 购物车系统 ##########
#       1. 添加购物车          #
#       2. 修改购物车          #
#       3. 删除购物车          #
#       4. 查询购物车          #
#       5. 退出购物车          #
###############################
"""
print(menu)

shopping_cart = {}  # 购物车列表

while True:
    chiose = input("请选择你要执行的操作(1-5):")
    match chiose:
        case "1":
            name = input("请输入商品名称:")
            num = int(input("请输入商品数量:"))
            price = float(input("请输入商品价格:"))
            if name in shopping_cart:
                print("商品已存在")
            else:
                shopping_cart[name] = { "num": num, "price": price }
                print("添加成功")
        case "2":
            name = input("请输入需要修改的商品名称:")
            num = int(input("请输入商品数量:"))
            price = float(input("请输入商品价格:"))
            if name in shopping_cart:
                shopping_cart[name] = { "num": num, "price": price }
                print("修改成功")
            else:
                print("商品不存在")
        case "3":
            name = input("请输入需要删除的商品名称:")
            if name in shopping_cart:
                del shopping_cart[name]
                print("删除成功")
            else:
                print("商品不存在")
        case "4":
            for name in shopping_cart.keys():
                print(f"商品名称:{name},商品数量:{shopping_cart[name]['num']},商品价格:{shopping_cart[name]['price']}")
        case "5":
            break
        case _:
            print("输入错误")
