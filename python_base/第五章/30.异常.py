# 异常处理
# 异常：程序在运行过程中，出现的错误或异常情况
# 异常处理：程序在出现异常时，能够正常运行，而不是崩溃

try:
    a = 10 / 0
    print(name)
except ZeroDivisionError as e:
    print(f"除数不能为0：{e}")
except NameError as e:
    print(f"变量未定义：{e}")
except Exception as e: # 捕获所有异常
    print(f"其他异常：{e}") 
# except : # 捕获所有异常 简写
#     print("其他异常")
finally: # 无论是否有异常，都会执行
    print("finally")



# 捕捉的异常类别
# Exception 所有异常的基类
# ValueError 值错误异常
# KeyError 键错误异常
# TypeError 类型错误异常
# NameError 名称错误异常
# IndexError 索引错误异常
# ImportError 导入错误异常
# FileNotFoundError 文件错误异常
# AttributeError 属性不存在错误异常
# IOError 输入输出错误异常
# ZeroDivisionError 除数为0错误异常


# 异常的传递
# 异常的传递：异常在函数调用中层层上报的过程，直到有人处理 或 程序崩溃
def fun1():
    print("fun1")
    fun2()

def fun2():
    print("fun2")
    fun3()

def fun3():
    print("fun3")
    a = 10 / 0
    print(a)

if __name__ == "__main__":
    try:
        fun1()
    except Exception as e:
        print(f"主程序异常,请练习管理员,{e}")
    finally:
        print("finally")
