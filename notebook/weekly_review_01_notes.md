# 第一周巩固练习总结

**日期**：2026-05-11
**覆盖范围**：Day 1-6（变量、input、if/else、循环、列表、字典）

---

## 正确做法确认

### 1. range 的"含头不含尾"

```python
range(1, 10)    # → 1~9，不包含 10
range(1, 11)    # → 1~10
```

和切片规则一致：**起点包含，终点不包含。**

### 2. 遍历字典的两种方式

```python
# 方式一：遍历键
for key in person:
    print(key, person[key])

# 方式二：遍历键值对（推荐）
for key, value in person.items():
    print(key, value)
```

### 3. 累加器放在循环外面

```python
total = 0
for n in numbers:
    total += n
# 计算和打印在循环外面
ava = total / len(numbers)
print(total, ava)
```

---

## 练习中出现的错误

### ❌ 错误 1：`for x in range(person)` 遍历字典

```python
# 错误
for x in range(person):     # TypeError，range() 不能传字典

# 正确
for x in person:            # 直接遍历字典的键
```

`range()` 只能传数字。遍历字典直接写 `for key in 字典`。

### ❌ 错误 2：计算和打印放在循环里面

```python
# 错误——每加一个数就打印一次
for p in numbers:
    total += p
    print(total)      # 每次都打印

# 正确——循环结束再打印
for p in numbers:
    total += p
print(total)          # 只打印一次
```

### ❌ 错误 3：乘法表 print() 缩进错

```python
# 错误——print 在内层循环里，每打印一个数就换行
for i in range(1, 11):
    for m in range(1, 11):
        print(f"{i}*{m}={i*m}", end="\t")
        print()    # 缩进 8 格，归内层管

# 正确——print 在外层循环里，一行打完再换行
for i in range(1, 11):
    for m in range(1, 11):
        print(f"{i}*{m}={i*m}", end="\t")
    print()    # 缩进 4 格，归外层管
```

### ❌ 错误 4：猜数字判断逻辑

```python
# 错误——跟固定值 50/1 比较，而不是跟随机数比较
elif guess > 50:
    print("大了")
elif guess < 1:
    print("小了")

# 正确——跟目标数比较
elif guess > target:
    print("大了")
elif guess < target:
    print("小了")
```

### ❌ 错误 5：while 条件导致内部 if 永远不成立

```python
# 错误
while guess != target:      # 条件要求 guess ≠ target
    if guess == target:     # 永远不成立（已经在 while 条件排除了）
        ...

# 正确：用 while True + break
while True:
    guess = int(input(...))
    if guess == target:
        print("猜对了")
        break
```

---

## 当日疑问解答

### Q1：`import random` 是什么？

`random` 是 Python 自带的模块（功能包），用来生成随机数。`import random` 就是把它加载进来。不 import 就不能用。

### Q2：`.randint` 是什么？

`random.randint(a, b)` 生成 a~b 之间的随机整数。
- `random` = 模块名
- `.` = "里面的"
- `randint` = random + integer（随机整数）
- `(1, 50)` = 范围 1~50

### Q3：如何控制缩进保证内外循环正确？

**看缩进对齐：**

```python
for i in ...:        # 缩进 0
    for m in ...:    # 缩进 4 → 归 for i 管
        做某事         # 缩进 8 → 归 for m 管
    做某事             # 缩进 4 → 归 for i 管
做某事                 # 缩进 0 → 不归循环管
```

- 想在内层循环**每轮都做** → 缩进到内层
- 想在外层循环**每轮做一次** → 缩进到外层
- 想在**全部结束后做一次** → 缩进到最外层

---

## 知识点自检清单

- [ ] `range(1, 11)` 取到几？ — 1 到 10
- [ ] 遍历字典用哪个方法同时拿键和值？ — `.items()`
- [ ] 累加器的 `total += n` 要放在循环里还是外？ — 里
- [ ] 打印结果要放在循环里还是外？ — 外
- [ ] `import random` 的作用？ — 加载随机数模块
- [ ] `random.randint(1, 50)` 返回什么？ — 1~50 的随机整数
- [ ] else 能不能带条件？ — 不能
- [ ] `for x in range(字典)` 对吗？ — 不对
