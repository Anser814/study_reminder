# Day 4：循环入门

# === 实验1：for 循环基础 ===
print("=== 实验1：for循环 ===")
for i in range(5):
    print("你好")

# range(5) 生成 0,1,2,3,4
for i in range(5):
    print(f"第 {i} 次循环：你好！")

print()  # 空一行

# === 实验2：range 的不同用法 ===
print("=== 实验2：range的不同用法 ===")

# range(3) → 0,1,2
print("range(3)：", end="")
for n in range(3):
    print(n ,end=" ")
print()

# range(1, 6) → 从1到5（到6但不包括6）
print("range(1, 6)", end =" ")
for n in range(1, 6):
    print(n, end =" ")
print( )

# range(0, 10, 2) → 从0到9，每次+2（步长）
print("range(0, 10, 2)", end =" ")
for n in range(0, 10, 2): 
    print(n, end =" ")
print( )

# === 实验3：用循环做累加 ===
print("=== 实验三：累加 ===")
total = 0
for n in range(1, 6):
    total += n 
    print(f"{n} 的累加结果是{total}")

x = 2
for n in range(1, 10):
    m = x * n
    print(f"{n}"+"*"+f"{x}"+"="+f"{m}")

total = 0
for n in range(1, 100, 2):
    total += n
    print(f"{n} 累加奇数结果{total}")

for n in range(10, 0, -1):
    print(f"倒数第{n}")

