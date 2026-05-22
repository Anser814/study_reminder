"""
周巩固练习（覆盖 Day 1-6）
知识点：变量、input、if/else、for/while、列表、字典、嵌套
独立完成，不看之前的代码，不问我
"""

# ============================================================
# 第一关：基础热身（每题 2 分钟）
# ============================================================

# 1. 创建一个变量 name，存你的名字，打印"你好，xxx"
# 你的代码：
name = "UNI"
print("你好, " + name)
      

# 2. 用 input 让用户输入年龄，判断是否成年（>=18），打印对应信息
# 你的代码：
age = int(input("请输入你的年龄："))
if age >= 18:
    print("成年人")
else:
    print("未成年人")


# 3. 用 for 循环打印 1 到 10 每个数的平方
# 你的代码：
for i in range(1, 11):
    print(i**2)


# 4. 创建一个列表，存 5 个你喜欢的食物，用 for 循环逐个打印
# 你的代码：
food = ["pp", "aa", "bb", "cc", "qq"]
for i in food:
    print(i)

# ============================================================
# 第二关：综合应用（每题 5 分钟）
# ============================================================

# 5. 字典练习
# 创建一个字典 person，包含 name、age、city 三个键
# 新增一个键 hobby
# 用 for 循环遍历打印所有键值对
# 你的代码：
person = {"name": "UNI",
          "age": 18,
          "city": "Shanghai"}
person["hobby"] = "coding"
for x in person:
    print(x, person[x])
print( )
for x, y in person.items():
    print(x, y)

# 6. 成绩判定
# 用 input 让用户输入一个分数
# 用 if/elif/else 输出等级：90+ 优秀、80+ 良好、60+ 及格、<60 不及格
# 注意：输入可能是小数（用 float()）
# 你的代码：
score = float(input("请输入分数："))
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

# 7. 列表求和
# 创建一个列表 numbers = [23, 45, 67, 12, 89, 34]
# 用 for 循环算出总和和平均值
# 你的代码：
numbers = [12, 13, 14, 15, 6, 17] 
total = 0
for p in numbers:
    total += p
ava = float(total / len(numbers))
print("总和:" , total, "平均数:", ava)
# ============================================================
# 第三关：综合挑战（10-15 分钟）
# ============================================================

# 8. 多功能菜单
# 要求：用 while 循环做一个菜单，用户选择功能
# 1 → 打印 1-10 的乘法表（用嵌套 for）
# 2 → 猜数字（电脑随机 1-50，用户猜，提示大了/小了）
# 3 → 退出
# 输入其他数字 → 提示"无效选择"
# 你的代码：
while True:
    print("选择功能：")
    print("A", ":打印乘法表")
    print("C", ":退出")
    print("D", ":数字")
    choice = input("请选择你的功能：")
    if choice == "A":
        for i in range (1, 11):
            for m in range (1, 11):
                print(f"{i} * {m} = {i*m}", end= "\t")
            print()
    elif choice == "D":
        print("猜数字")
        import random
        numbers = random.randint(1, 50)
        while True:
            guess = int(input("请输入猜的数字："))
            if guess == numbers:
                print("猜对了")
                break
            elif guess > numbers:
                print("偏大了")
            elif guess < numbers:
                print("偏小了")
                print("正确答案是：", numbers)
                print("恭喜猜对了")
    elif choice == "C":
        print("退出") 


    

