# Day 8 学习笔记

**日期**：2026-05-14
**主题**：模块与导入（import）

---

## 一、核心知识点

### 1. import 的三种写法

```python
# 写法 1：导入整个模块（推荐）
import math
print(math.sqrt(25))      # 4.0
print(math.pi)            # 3.14159...

# 写法 2：导入某个具体函数
from math import sqrt, ceil
print(sqrt(25))           # 直接写函数名，不用 math.
print(ceil(3.14))         # 4

# 写法 3：导入全部（不推荐，容易命名冲突）
from math import *
print(sqrt(25))           # 不知道 sqrt 从哪来的
```

**推荐写法 1** —— `模块.函数()` 一看就知道来源，代码多了不会乱。

### 2. import 的本质

`import random` 本质上是：Python 找到 `random.py` 这个文件 → 执行它 → 把里面的所有函数打包成一个叫 `random` 的名字空间给你用。

**这意味着：你自己写的 `.py` 文件也能被 import。** 你在练习 4 里创建了 `my_utils.py`，写了 `jiafa` 函数，然后 `from my_utils import jiafa`，和用 Python 自带的模块没任何区别。

### 3. 点号 `.` 的通用规则

`.` 在 Python 里表示"里面的"。这条规则贯穿始终：

```python
模块.函数()          # 模块里面的函数
模块.常量            # 模块里面的常量
对象.属性            # 对象里面的属性（值）
模块.子模块.函数()   # 可以多层嵌套，如 os.path.join()
```

### 4. Python 常用内置模块

| 模块 | 作用 | 常用函数/属性 | 示例 |
|------|------|-------------|------|
| `random` | 随机数 | `randint(a,b)` — 随机整数 | `random.randint(1, 100)` |
| | | `random()` — 0~1 的随机小数 | `random.random()` |
| `math` | 数学运算 | `sqrt(x)` — 平方根 | `math.sqrt(25)` → 5.0 |
| | | `pi` — 圆周率常量 (3.14159...) | `math.pi` |
| | | `ceil(x)` — 向上取整 | `math.ceil(3.14)` → 4 |
| | | `floor(x)` — 向下取整 | `math.floor(3.14)` → 3 |
| | | `pow(x,y)` — x 的 y 次方 | `math.pow(2, 10)` → 1024.0 |
| `datetime` | 日期时间 | `date.today()` — 今天日期 | 返回日期对象 |
| | | `.year` / `.month` / `.day` | 日期对象的属性 |

### 5. 函数 vs 属性 —— 加不加括号是关键

| 类型 | 判断标准 | 写法 | 说明 |
|------|---------|------|------|
| **函数** | 做**动作**（计算、转换、获取） | `random.randint(1, 10)` | 有括号 `()` |
| **属性** | **取值**（就是某个对象的特征） | `today.year` → 2026 | 无括号 |
| **常量** | 固定的数值 | `math.pi` → 3.14159 | 无括号 |

**判断口诀：要"做"一件事 → 函数（加括号）；要"拿"一个值 → 属性（不加括号）。**

```python
# 对比记忆
random.randint(1, 10)    # 函数：做"生成随机数"这个动作，有括号有参数
math.pi                  # 常量：就是一个数，没括号
today.year               # 属性：today 这个日期对象的年份，没括号
math.sqrt(25)            # 函数：做"算平方根"这个动作，有括号有参数
```

### 6. f-string（格式化字符串）完整用法

```python
name = "小明"
age = 18

# f-string 写法：花括号 {} 里放变量或表达式
print(f"我是{name}，今年{age}岁，明年{age + 1}岁")
# → 我是小明，今年18岁，明年19岁

# 等价于逗号写法
print("我是", name, "，今年", age, "岁")
# → 我是 小明 ，今年 18 岁（逗号会自动加空格）
```

**f-string vs 逗号对比：**

| | f-string | 逗号方式 |
|---|---|---|
| 格式 | `f"文字{变量}文字"` | `"文字", 变量, "文字"` |
| 空格 | 精确控制，不加多余空格 | 每个参数之间自动加空格 |
| 表达式 | `{age + 1}` 可以直接算 | 要先算好再传 |
| 适用 | 格式需要精确控制时 | 简单输出 |
| 变量引用 | 花括号里直接写变量名 | 作为 print 的一个参数 |

**f-string 花括号里能放什么：**

```python
import math
r = 5

# ✅ 变量
print(f"半径：{r}")

# ✅ 模块的常量
print(f"圆周率：{math.pi}")

# ✅ 表达式
print(f"面积：{math.pi * r**2}")

# ✅ 函数调用
print(f"随机数：{random.randint(1, 10)}")

# ❌ 语句（if、for 等不能放在花括号里）
print(f"{if x > 0: ...}")     # 语法错误
```

**核心规则：花括号里用的任何东西（变量、模块、函数），必须在花括号外面已经定义或导入过。**

---

## 二、今日代码逻辑拆解

### 日期打印的正确流程

```python
import datetime

# 第 1 步：获取今天的日期对象
today = datetime.date.today()
#        ↑ 模块     ↑ 子模块  ↑ 函数（有括号）

# 第 2 步：从日期对象上取属性
today.year      # 2026    无括号——year 是属性，不是函数
today.month     # 5       无括号——month 是属性
today.day       # 14      无括号——day 是属性
today.weekday() # 4       有括号——weekday() 是函数，返回数字（0=周一，4=周五）
```

### 圆面积计算的两种写法

```python
import math

# 写法 1：f-string
print(f"半径为 5 的圆面积为：{math.pi * 5**2}")
# 花括号里：常量.pi * 表达式(5的平方)

# 写法 2：逗号方式
print("半径为 5 的圆面积为：", math.pi * 5**2)
```

### 为什么 math.pow(2, 10) 有括号但 math.pi 没有

`pow(2, 10)` 是**算 2 的 10 次方**——要做计算，是函数，必须有括号和参数。

`pi` 是**圆周率的值**——就是个数字 3.14159，不需要计算，直接取就行，没有括号。

---

## 三、易错点汇总

### ❌ 错误 1：不 import 就直接用

```python
print(math.pi)       # NameError: name 'math' is not defined
print(random.randint(1, 10))  # NameError

# ✅ 先 import
import math
import random
```

### ❌ 错误 2：把模块本身当函数用

```python
import datetime
datetime.today()     # ❌ AttributeError：datetime 是模块，不能直接调用
datetime.month()     # ❌ AttributeError：没有 month 这个函数

# ✅ 正确的路径：模块 → 子模块/类 → 函数 → 属性
datetime.date.today()      # 获取日期对象
today = datetime.date.today()
today.month                # 从日期对象上取属性，无括号
```

### ❌ 错误 3：函数忘了括号，属性加了括号

```python
today.year()         # ❌ year 是属性不是函数，不能加()
math.sqrt            # ❌ sqrt 是函数，忘加括号和参数，应该是 sqrt(25)

# ✅ 正确
today.year           # 属性 → 无括号
math.sqrt(25)        # 函数 → 有括号有参数
```

### ❌ 错误 4：f-string 用了没导入/没定义的变量

```python
print(f"面积是{math.pi * r**2}")
# ❌ 如果 math 没 import 或 r 没定义，报 NameError

# ✅ 先确保所有变量和模块可用
import math
r = 5
print(f"面积是{math.pi * r**2}")
```

### ❌ 错误 5：print 多个参数时忘了逗号

```python
print("总面积：" total "平方米")   # ❌ 缺逗号，SyntaxError

# ✅ 加逗号
print("总面积：", total, "平方米")
```

---

## 四、经验总结

1. **import 就像借工具**——先借回来再动手，不 import 就没有
2. **`.` 是"里面的"**——从大到小，层层深入：`模块.子模块.函数()`
3. **括号 = 动作**——函数要做事情，必须加括号；属性就是值，不用加
4. **f-string 花括号里只放值/表达式**——不放语句，所有东西必须预先存在
5. **datetime 容易踩坑**——记住两步：先 `date.today()` 拿到对象，再从对象取 `.year` `, .month` `.day`

---

## 五、今日代码文件

- `d:\code\study_reminder\day08_modules.py` —— 导入模块练习（random、math、datetime、自定义模块）
- `d:\code\study_reminder\my_utils.py` —— 自定义模块（被 import 的目标文件）
