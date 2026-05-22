"""
Day 8 练习：模块与导入（import）——使用别人写好的代码
学习内容：import、math、datetime、random、自己写模块
"""

# ============================================================
# 练习1：导入整个模块
# ============================================================
import random     # 随机数
import math       # 数学函数
import datetime   # 日期时间

print("--- 练习1：random ---")
print("随机整数(1-10)：", random.randint(1, 10))
print("随机小数：", random.random())

print("\n--- 练习1：math ---")
print("平方根：", math.sqrt(25))        # 5.0
print("圆周率：", math.pi)
print("2 的 10 次方：", math.pow(2, 10))   # 1024.0

print("\n--- 练习1：datetime ---")
today = datetime.date.today()
print("今天日期：", today)
print("年份：", today.year)
print("星期几(0=周一)：", today.weekday())

# ============================================================
# 练习2：from 导入（导入某个函数，不用写模块名）
# ============================================================
from math import ceil, floor

print("\n--- 练习2：from 导入 ---")
print("ceil(3.14) 向上取整：", ceil(3.14))    # 4
print("floor(3.14) 向下取整：", floor(3.14))  # 3

# ============================================================
# 练习3：导入自己的模块
# ============================================================
# 在同一个文件夹新建一个 my_utils.py 文件
# 里面写一个函数：
#   def greet(name):
#       return "你好, " + name
# 然后 import my_utils，调用 my_utils.greet("xxx")

# import my_utils     # 有 my_utils.py 文件后取消注释
# print(my_utils.greet("小明"))

# ============================================================
# 练习4：使用模块重写猜数字游戏
# ============================================================
def play_guess_game():
    """用 random 模块重写的猜数字游戏"""
    target = random.randint(1, 50)
    count = 0

    while True:
        guess = int(input("猜一个 1-50 的数："))
        count += 1
        if guess == target:
            print(f"猜对了！你用了 {count} 次")
            break
        elif guess > target:
            print("大了")
        else:
            print("小了")

# print("\n--- 练习4：猜数字 ---")
# play_guess_game()

# ============================================================
# 练习5：你的任务
# ============================================================

# 1. 用 math 模块计算圆的面积（半径=5）
# 提示：面积 = pi * r²
# 你的代码：
import math 
print(f"半径为5的圆面积为:",math.pi * 5**2)


# 2. 用 datetime 打印"今天是 xxxx 年 xx 月 xx 日"
# 你的代码：
import datetime
today = datetime.date.today()
print(f"今天是：", today.year,"年", today.month,"月", today.day,"日")
print()
import datetime
print("今天是：", 
    datetime.today(),"天" 
    datetime.month(),"月"
    datetime.year(),"年")


# 3. 用 random 模块生成一个 1-100 的随机数，判断它是奇数还是偶数
# 你的代码：
import random
num = random.randint(1, 100)
if num % 2 == 0:
    print(f"{num} 是偶数")
else:
    print(f"{num}是奇数")
# 4. 在项目目录里新建一个 my_utils.py，写一个函数，然后在这里 import 并调用
# 你的代码：
from my_utils import jiafa
print(f"结果是:",jiafa(3, 4))
