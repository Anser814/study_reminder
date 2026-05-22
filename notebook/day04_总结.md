# Day 4：循环 — 完整学习笔记

## 一、踩坑记录（遇到的所有问题）

### 坑1：中文乱码
终端运行 Python 文件时中文显示乱码。
**原因**：Windows 终端编码不是 UTF-8。
**解决**：运行命令前加 `PYTHONIOENCODING=utf-8`。

### 坑2：`end=""` 和 `"end="` 傻傻分不清
```python
print(n, end=" ")     # ✅ 关键字参数：结尾不换行，改成空格
print(n, "end=")      # ❌ 普通字符串：把"end="当作内容打印出来
```
前者改变了 print 的行为，后者只是多印了一段文字。

### 坑3：`==` 和 `=` 搞混
```python
m == x * n   # ❌ 比较：m 和 x*n 相等吗？返回 True/False（然后丢掉结果）
m = x * n    # ✅ 赋值：把 x*n 的结果存进 m
```
新手最常犯的错误之一。`==` 是问"相等吗"，`=` 是说"存进去"。

### 坑4：f-string 不能放赋值语句
```python
print(f"{n} 结果为 {x *= n}")   # ❌ 报错！
x *= n                           # ✅ 先赋值
print(f"{n} 结果为 {x}")        # ✅ 再引用
```
f-string 的 `{}` 里只能放**表达式**（有值的），不能放**赋值语句**（没值的）。

### 坑5：`range()` 只收整数
```python
range("x")        # ❌ TypeError: 'str' object cannot be interpreted as an integer
range("x *= n")   # ❌ 同上
range(5)          # ✅ 正确
```
带引号的是字符串，不是变量。`range()` 只接受整数参数。

### 坑6：while 死循环
```python
i = 1
while i <= 5:
    print("停不下来了！")
    # 忘了 i += 1 → i 永远 <= 5 → 永远不停
```
while 循环里必须让条件朝 False 方向变化，否则死循环。
**救命键**：Ctrl+C 强制终止程序。

### 坑7：变量污染
```python
# 第一段：累乘
total = 2
for n in range(1, 10):
    total *= n       # 算完后 total = 725760

# 第二段：累加奇数
for n in range(1, 100, 2):
    total += n       # 在 725760 基础上再加，结果不对！
```
变量不会自动重置，用完记得重新初始化。

### 坑8：嵌套循环缩进地狱（踩得最深的坑）
```python
i = 1
while i <= 9:  
    j = 1
    while j <= 9:      # 缩进 1 层（属于 while i）
     x = i * j         # 缩进 1.5 层（属于 while j）
    print(...)         # 缩进 1 层（和 while j 平级！不属于它）
    j += 1             # 也在 while j 外面
```
结果：内层 `while j` 的循环体只有 `x = i * j` 一行，`j` 永远不变 → 死循环。

**正确写法**：所有属于内层循环的代码必须对齐到同一缩进级别：
```python
    while j <= 9:       # 内层 while
        x = i * j       # ← 属于内层
        print(...)      # ← 属于内层
        j += 1          # ← 属于内层
    print()             # ← 属于外层
    i += 1              # ← 属于外层
```

### 坑9：`end` 不是保留字
```python
end = 123    # ✅ 完全合法，不会报错
```
`end` 只是 `print()` 的一个参数名，不是 Python 的保留关键字。
真正的保留字如 `if`、`for`、`while` 不能当变量名。

---

## 二、学到的核心概念

### 1. for 循环
```python
for 变量 in range(次数):
    重复执行的代码
```
**执行流程**：range() 生成一个数字序列，变量依次取每个值，每取一次执行一次循环体。

### 2. range() 的三种用法
```python
range(5)          # 0,1,2,3,4
range(1, 6)       # 1,2,3,4,5
range(0, 10, 2)   # 0,2,4,6,8
range(10, 0, -1)  # 10,9,8,...,1（步长为负数 = 倒序）
```

### 3. 累加器模式
```python
total = 0                     # 初始化累加器
for n in range(1, 101):
    total += n                # total = total + n 的简写
```
**+= 家族**（通用简写运算符）：
```python
x += 5    # x = x + 5
x -= 3    # x = x - 3
x *= 2    # x = x * 2
x /= 2    # x = x / 2
```

### 4. while 循环
```python
i = 1
while i <= 5:     # 条件 → 真就继续，假就停
    print(i)
    i += 1        # ★ 必须写，否则死循环
```

### 5. for vs while 对比
| | for | while |
|--|-----|-------|
| 适用场景 | 知道循环次数 | 知道什么时候停 |
| 变量管理 | 自动 | 手动 |
| 安全性 | 安全 | 容易死循环 |
| 类比 | 全自动 | 手动挡 |

### 6. 嵌套循环
**铁律**：外层每跑 1 次，内层完整跑完所有次数。

```python
for i in range(1, 4):      # 外层 3 次
    for j in range(1, 5):  # 内层每次跑 4 遍
        print(f"({i},{j})", end=" ")
    print()  # 内层跑完才换行
```
执行顺序拆解：
```
i=1 → j=1,2,3,4 → 换行
i=2 → j=1,2,3,4 → 换行
i=3 → j=1,2,3,4 → 换行
```

### 7. 九九乘法表（两个版本）

**for 版（三角）**：
```python
for i in range(1, 10):
    for j in range(1, i+1):   # 内层只到 i，形成三角
        print(f"{j}x{i}={i*j}", end="\t")
    print()
```

**while 版（全表）**：
```python
i = 1
while i <= 9:
    j = 1
    while j <= 9:             # 内层到 9，形成全表
        print(f"{i}*{j}={i*j}", end="\t")
        j += 1
    print()
    i += 1
```

---

## 三、检验清单

- [ ] 能说出 `for` 和 `while` 各自适合什么场景
- [ ] 能写出 1+2+...+100 的累加（用 for 和 while 各写一遍）
- [ ] 能解释 `range(5)`、`range(2, 7)`、`range(0, 10, 2)` 分别生成什么
- [ ] 能写出 1~100 之间所有偶数之和
- [ ] 能不翻笔记写出九九乘法表
- [ ] 知道为什么 `while` 里必须写 `i += 1`
- [ ] 能区分 `==` 和 `=`
- [ ] 知道什么是嵌套循环的执行顺序
