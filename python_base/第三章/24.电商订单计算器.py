# 定义一个函数，用于计算传入一批商品信息(商品名称，价格，数量)、优惠（优惠劵、积分抵扣）、运费信息计算订单的总金额
# 1.优惠劵需要商品金额满5000元才能使用，且优惠劵金额不能超过商品总价
# 2. 积分抵扣需要商品总金额满5000才可以使用，100积分抵扣1元(且抵扣金额不能超过商品总价，积分只能整百抵扣)


def calc_order_cost(*args: tuple[str, float, int], coupon: int = 0, score: int = 0, express: float = 0.0) -> float:
    """
    定义一个函数，用于计算传入一批商品信息(商品名称，价格，数量)、优惠（优惠劵、积分抵扣）、运费信息计算订单的总金额
    具体规则如下：
        1.优惠劵需要商品金额满5000元才能使用，且优惠劵金额不能超过商品总价
        2.积分抵扣需要商品总金额满5000才可以使用，100积分抵扣1元(且抵扣金额不能超过商品总价，积分只能整百抵扣)

    params:
        *args: 商品信息(商品名称，价格，数量)
        coupon: 优惠劵金额
        score: 积分抵扣金额
        express: 运费金额
    """
    if not args:
        raise ValueError("商品信息不能为空")

    # 订单的总金额 = 商品总金额 - 优惠卷 - 积分抵扣 + 运费
    old_total_price = sum([item[1] * item[2] for item in args])  # 原价

    total_price = old_total_price

    # 优惠卷
    if old_total_price >= 5000 and coupon <= old_total_price:
        total_price -= coupon

    # 积分抵扣
    if old_total_price >= 5000 and score <= total_price:
        total_price -= score // 100
        print(f"使用积分抵扣{score // 100}元")

    # 运费
    total_price += express

    return total_price


money = calc_order_cost(
    ("鼠标", 1000, 2), ("键盘", 1500, 2), coupon=100, score=100, express=9.9
)

print(money)
